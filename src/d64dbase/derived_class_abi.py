"""Stage 612 – typed dBASE native derived CLASS/PROPERTY support.

Uses the existing JitVmt ABI. The first pointer in every instance is its
VMT; instance fields follow it in declaration order (including ancestors).
String fields have an adjacent ownership word. No source-manager state is
emitted into the PE image.
"""
from __future__ import annotations

import ast
import re

from .object_abi import _NativeSourceEmitter, method_label, vmt_label


def property_default(prop):
    """Return (type, value) for a statically initialized native field."""
    value = prop.initial_value.strip()
    if not value or value.casefold() == 'null':
        return 'pointer', 0
    if value[0] in ('"', "'"):
        try:
            parsed = ast.literal_eval(value)
        except (SyntaxError, ValueError):
            parsed = None
        if not isinstance(parsed, str):
            raise ValueError(f'PROPERTY {prop.name}: ungueltiger String-Startwert')
        return 'string', parsed
    try:
        return 'number', int(value, 0)
    except ValueError:
        raise ValueError(f'PROPERTY {prop.name}: Initialisierung erwartet String- oder Ganzzahl-Literal') from None


def field_layout(name, classes, word):
    """List (property, declaring-class, byte-offset, type) including ancestors."""
    current = classes[name.casefold()]
    ancestry = []
    seen = set()
    while current is not None:
        key = current.name.casefold()
        if key in seen:
            raise ValueError('Zyklische CLASS-Vererbung: ' + current.name)
        seen.add(key)
        ancestry.append(current)
        parent = str(getattr(current, 'parent', '') or '')
        current = classes.get(parent.casefold()) if parent else None
        if parent and current is None:
            raise ValueError(f'Unbekannte Elternklasse: {parent}')
    result = []
    for cls in reversed(ancestry):
        for prop in getattr(cls, 'properties', ()):
            if any(p.name.casefold() == prop.name.casefold() for p, *_ in result):
                raise ValueError(f'PROPERTY darf geerbte Felder nicht verdecken: {cls.name}.{prop.name}')
            result.append((prop, cls.name, word * (1 + 2 * len(result)), property_default(prop)[0]))
    return result


def native_constructor(classes, name):
    """Find the nearest source constructor and its declaring class."""
    seen = set()
    while name and name.casefold() not in seen:
        key = name.casefold()
        seen.add(key)
        cls = classes.get(key)
        if cls is None:
            break
        method = next((m for m in getattr(cls, 'methods', ())
                       if m.name.casefold() == '__ini__'), None)
        if method is not None:
            return cls.name, method
        name = getattr(cls, 'parent', '')
    return 'TObject', None


def constructor_arg_kind(classes, name):
    """Root's single parameter is an owner pointer, not an ANSI string.

    Inherited constructors keep their ABI; a derived constructor explicitly
    forwarding its parameter to an owner constructor also uses that ABI.
    Explicitly named AOwner/Owner parameters use the pointer ABI, even when
    not forwarded. Other one-argument constructors retain the ANSI string ABI.
    """
    owner, method = native_constructor(classes, name)
    if method is None or not method.parameters:
        return None
    if owner.casefold() == 'tobject':
        return 'pointer'
    # Stage 709: an explicitly named owner argument is an object reference,
    # even if the constructor forwards Self (or does not forward its argument).
    # Otherwise TPersistent(AOwner) is misclassified as an ANSI constructor
    # and TComponent's super().__ini__(Self) is rejected.
    if len(method.parameters) == 1 and method.parameters[0].casefold() in ('aowner', 'owner'):
        return 'pointer'
    parent = getattr(classes[owner.casefold()], 'parent', '')
    parameter = re.escape(method.parameters[0])
    if parent and constructor_arg_kind(classes, parent) == 'pointer' and any(
            re.fullmatch(r'super\s*\(\s*\)\s*\.\s*__ini__\s*\(\s*' + parameter + r'\s*\)', raw.strip(), re.I)
            for _, raw in method.body):
        return 'pointer'
    return 'string'


def method_uses_type_tags(method):
    """Only user methods with a dynamic argument and a type query need a tag.

    The compiler owns the call sites of source constructors and ordinary
    user methods. Destructors and public TObject VMT methods keep their ABI.
    """
    from .object_abi import METHOD_BY_NAME
    return bool(method.parameters and method.name.casefold() not in
                {'__del__', *METHOD_BY_NAME} and any(
        re.search(r'(?i)\b(?:type|vartype|isstring|isnumeric|islogical|isobject|isnull|isarray|isdate|isinstance)\s*\(', raw)
        for _,raw in method.body))


def _literal_data(label, value):
    # dBASE/Win32 strings are 8-bit ANSI and nul terminated.
    octets = value.encode('cp1252') + b'\x00'
    return [f'{label}:', '    db ' + ', '.join(str(ch) for ch in octets)]


def _concat3_assembly(is64):
    """One allocation for up to 3 parts: LocalAlloc + lstrcpyA/lstrcatA."""
    code = ['__dbase_cls_concat3:']
    if is64:
        code += [
            '    push rbp', '    mov rbp, rsp', '    sub rsp, 96',
            '    mov qword ptr [rbp-8], rcx',
            '    mov qword ptr [rbp-16], rdx',
            '    mov qword ptr [rbp-24], r8',
        ]
        for offset in (8, 16, 24):
            prefix = f'__dbase_cls_concat3_part{offset}'
            code += [f'    cmp qword ptr [rbp-{offset}], 0',
                     f'    jne {prefix}',
                     '    mov rax, __dbase_cls_empty',
                     f'    mov qword ptr [rbp-{offset}], rax',
                     f'{prefix}:']
        code += [
            '    mov rcx, qword ptr [rbp-8]', '    call __dbase_cls_api_lstrlenA',
            '    mov dword ptr [rbp-32], eax',
            '    mov rcx, qword ptr [rbp-16]', '    call __dbase_cls_api_lstrlenA',
            '    add dword ptr [rbp-32], eax',
            '    mov rcx, qword ptr [rbp-24]', '    call __dbase_cls_api_lstrlenA',
            '    add eax, dword ptr [rbp-32]', '    add eax, 1',
            '    mov edx, eax', '    mov ecx, 64', '    call __dbase_cls_api_LocalAlloc',
            '    mov qword ptr [rbp-40], rax', '    test rax, rax',
            '    jz __dbase_cls_concat3_done',
            '    mov rcx, rax', '    mov rdx, qword ptr [rbp-8]',
            '    call __dbase_cls_api_lstrcpyA',
            '    mov rcx, qword ptr [rbp-40]', '    mov rdx, qword ptr [rbp-16]',
            '    call __dbase_cls_api_lstrcatA',
            '    mov rcx, qword ptr [rbp-40]', '    mov rdx, qword ptr [rbp-24]',
            '    call __dbase_cls_api_lstrcatA',
            '    mov rax, qword ptr [rbp-40]',
            '__dbase_cls_concat3_done:', '    mov rsp, rbp', '    pop rbp', '    ret',
        ]
    else:
        code += [
            '    push ebp', '    mov ebp, esp', '    push ebx',
            '    push esi', '    push edi',
            '    mov esi, dword ptr [ebp+8]',
            '    mov edi, dword ptr [ebp+12]',
            '    mov edx, dword ptr [ebp+16]',
            '    test esi, esi', '    jnz __dbase_cls_concat3_first',
            '    mov esi, __dbase_cls_empty',
            '__dbase_cls_concat3_first:',
            '    test edi, edi', '    jnz __dbase_cls_concat3_second',
            '    mov edi, __dbase_cls_empty',
            '__dbase_cls_concat3_second:',
            '    test edx, edx', '    jnz __dbase_cls_concat3_third',
            '    mov edx, __dbase_cls_empty',
            '__dbase_cls_concat3_third:',
            '    push edx',  # keep third part on stack through API calls
            '    push esi', '    call __dbase_cls_api_lstrlenA',
            '    mov ebx, eax',
            '    push edi', '    call __dbase_cls_api_lstrlenA',
            '    add ebx, eax',
            '    push dword ptr [esp]', '    call __dbase_cls_api_lstrlenA',
            '    add ebx, eax', '    add ebx, 1',
            '    push ebx', '    push 64', '    call __dbase_cls_api_LocalAlloc',
            '    mov ebx, eax', '    test eax, eax',
            '    jz __dbase_cls_concat3_done',
            '    push esi', '    push ebx', '    call __dbase_cls_api_lstrcpyA',
            '    push edi', '    push ebx', '    call __dbase_cls_api_lstrcatA',
            '    push dword ptr [esp]', '    push ebx',
            '    call __dbase_cls_api_lstrcatA',
            '__dbase_cls_concat3_done:',
            '    add esp, 4', '    mov eax, ebx',
            '    pop edi', '    pop esi', '    pop ebx',
            '    mov esp, ebp', '    pop ebp', '    ret',
        ]
    return code


class DerivedMethodEmitter(_NativeSourceEmitter):
    def __init__(self, cls, method, *, target, prototypes, filename,
                 classes, optimize_null_comparisons=False):
        super().__init__(method, target=target, prototypes=prototypes,
                         filename=filename, optimize_null_comparisons=optimize_null_comparisons)
        self.cls = cls
        self.classes = classes
        self.fields = {p.name.casefold(): (p, owner, offset, typ)
                       for p, owner, offset, typ in field_layout(cls.name, classes, 8 if self.is64 else 4)}
        self.label_prefix = method_label(cls.name, method.name)
        self.end_label = self.label_prefix + '_source_end'
        self.literal_data = []
        self.concat_needed = False
        self.locals = {}
        self.for_headers = {}
        self.loops = []
        self._prepare_locals()
        self.local_tags = {}
        if any(re.search(r'(?i)\b(?:type|vartype|isstring|isnumeric|islogical|isobject|isnull|isarray|isdate|isinstance)\s*\(',raw) for _,raw in method.body):
            word = 8 if self.is64 else 4
            for index, key in enumerate(tuple(self.locals)):
                tag = f'__stage707_local_type_{index}'
                while tag in self.locals: tag += '_'
                self.local_tags[key] = tag
                self.locals[tag] = ('number', (len(self.locals)+1)*word+(16 if self.is64 else 0))
        self.tagged_argument = method_uses_type_tags(method)

    def _prepare_locals(self):
        from .compiler import _parse_for_header, _tokenize_dbase_statement
        for line, raw in self.method.body:
            text = raw.strip()
            if re.match(r'(?i)^local\b', text):
                m = re.fullmatch(r'(?i)local\s+([A-Za-z_]\w*)(?:\s*=\s*(.+))?', text)
                if not m: self.error('LOCAL erwartet einen Namen [= Ausdruck].',line)
                key = m[1].casefold()
                if key in self.locals or key in self.params or key in self.fields or key == 'self':
                    self.error('Doppelter LOCAL-Name: '+m[1],line)
                self.locals[key] = None
            elif re.match(r'(?i)^for\b', text):
                tokens = _tokenize_dbase_statement(text, filename=self.filename, base_offset=line-1, source='\n'*(line-1)+text)
                name, start, limit, step = _parse_for_header(tokens,self.filename)
                key = name.casefold()
                if key not in self.fields and key not in self.locals:
                    self.locals[key] = 'number'
                elif key in self.locals:
                    self.locals[key] = 'number'
                e,t = f'__for_limit_{line}',f'__for_step_{line}'
                self.locals[e] = self.locals[t] = 'number'
                self.for_headers[line] = (name,start,limit,step,e,t)
        for line, raw in self.method.body:
            m = re.fullmatch(r'(?i)(?:local\s+)?([A-Za-z_]\w*)\s*=\s*(.+)',raw.strip())
            if m and m[1].casefold() in self.locals and self.locals[m[1].casefold()] is None:
                self.locals[m[1].casefold()] = self._expr_kind(self._expression(m[2],line)) or 'number'
        self.locals = {k:(v or 'number', (i+1)*(8 if self.is64 else 4)+(16 if self.is64 else 0)) for i,(k,v) in enumerate(self.locals.items())}

    def _expr_kind(self, expr):
        from .compiler import DBaseLiteralExpression,DBaseIdentifierExpression,DBaseCallExpression,DBaseBinaryExpression,DBaseUnaryExpression,DBaseCondition
        if isinstance(expr,DBaseLiteralExpression):
            return 'string' if expr.value_type in ('string','char','text','date') else 'number'
        if isinstance(expr,DBaseIdentifierExpression):
            key=expr.name.casefold()
            if key in self.locals:
                v=self.locals[key]; return v[0] if isinstance(v,tuple) else v
            field=self._field_reference(expr.name,expr.line)
            if field: return field[3]
            if key == 'self':
                return 'pointer'
            if key in self.params and self.method.name.casefold() == '__ini__':
                return constructor_arg_kind(self.classes, self.cls.name) or 'string'
        if isinstance(expr,DBaseCallExpression):
            from .compiler import _TYPE_QUERIES
            if expr.name.casefold() in _TYPE_QUERIES:
                return 'string' if expr.name.casefold() in ('type','vartype') else 'number'
            if expr.name.casefold()=='len': return 'number' 
            if expr.name=='$': return 'string'
        if isinstance(expr,DBaseBinaryExpression):
            if expr.operator=='+':
                return 'number' if self._expr_kind(expr.left)==self._expr_kind(expr.right)=='number' else 'string'
            return 'number'
        if isinstance(expr,(DBaseCondition,DBaseUnaryExpression)): return 'number'
        return None

    def _type_tag(self, expr, line):
        """Emit the tag in EAX. Do not dereference untyped scalar parameters."""
        from .compiler import (DBaseLiteralExpression, DBaseIdentifierExpression,
            DBaseCallExpression, DBaseCondition, DBaseUnaryExpression, DBaseBinaryExpression,
            _is_null_literal, _TYPE_PREDICATES)
        if isinstance(expr,DBaseLiteralExpression):
            tag = 6 if _is_null_literal(expr) else {'number':1,'string':2,'char':3,'logical':4,'date':5}.get(expr.value_type,0)
            self.emit(f'    mov eax, {tag}')
            return
        if isinstance(expr,DBaseIdentifierExpression):
            key=expr.name.casefold()
            if key in self.local_tags:
                off=self.locals[self.local_tags[key]][1]
                self.emit(f'    mov eax, dword ptr [{"rbp" if self.is64 else "ebp"}-{off}]')
                return
            if key in self.params and self.tagged_argument:
                self.emit('    mov eax, dword ptr [rbp+32]' if self.is64 else '    mov eax, dword ptr [ebp+16]')
                return
            if key not in self.params and key not in self.locals and key != 'self' and self._field_reference(expr.name,line) is None:
                self.emit('    xor eax, eax')
                return
        kind = self._expr_kind(expr)
        if kind == 'pointer':
            self._emit_expr(expr,line)
            null, done = self.label('type_null'), self.label('type_pointer_done')
            self.emit(f'    test {self.reg}, {self.reg}',f'    jz {null}',
                      '    mov eax, 7',f'    jmp {done}',f'{null}:','    mov eax, 6',f'{done}:')
            return
        logical = (isinstance(expr,DBaseCondition) or
            isinstance(expr,DBaseUnaryExpression) and expr.operator=='.not.' or
            isinstance(expr,DBaseBinaryExpression) and expr.operator in ('.and.','.or.','.xor.') or
            isinstance(expr,DBaseCallExpression) and expr.name.casefold() in {*_TYPE_PREDICATES,'isinstance'})
        if kind is None:
            self.error('Typinformation fuer diesen nativen Ausdruck nicht verfuegbar.',line)
        self.emit(f'    mov eax, {4 if logical else {"number":1,"string":2,"logical":4,"date":5}.get(kind,0)}')

    def _emit_type_query(self, expr, line):
        from .compiler import (DBaseIdentifierExpression, _dbase_type_query_name,
                               _TYPE_LETTERS, _TYPE_PREDICATES)
        name=expr.name.casefold(); args=expr.arguments
        if len(args)!=(2 if name=='isinstance' else 1):
            self.error(name.upper()+': falsche Parameterzahl.',line)
        arg=args[0]
        if name=='type':
            key=_dbase_type_query_name(arg)
            if key is None: self.error('TYPE erwartet einen konstanten Variablennamen.',line)
            arg=DBaseIdentifierExpression(arg.line,arg.column,key)
        self._type_tag(arg,line)
        if name=='isinstance':
            target=_dbase_type_query_name(args[1])
            if not target or target not in self.classes:
                self.error('ISINSTANCE erwartet einen bekannten konstanten Klassennamen.',line)
            no, loop, yes, done=(self.label('isinstance_'+x) for x in ('no','loop','yes','done'))
            self.emit('    cmp eax, 7',f'    jne {no}')
            # Only typed object values can reach the pointer traversal.
            # A scalar expression is never interpreted as a VMT pointer.
            if self._expr_kind(arg)=='pointer' or (isinstance(arg,DBaseIdentifierExpression) and (arg.name.casefold() in self.local_tags or arg.name.casefold() in self.params and self.tagged_argument)):
                if isinstance(arg,DBaseIdentifierExpression) and arg.name.casefold() in self.params and self.tagged_argument:
                    super()._load(arg.name,line)  # raw, validated by object tag above
                else:
                    self._emit_expr(arg,line)
            else:
                self.emit(f'    xor {self.reg}, {self.reg}')
            self.emit(f'    test {self.reg}, {self.reg}',f'    jz {no}',
                      f'    mov {self.reg}, {self.ptr} [{self.reg}]',f'{loop}:',
                      f'    test {self.reg}, {self.reg}',f'    jz {no}',
                      f'    mov {self.other}, {vmt_label(target)}',f'    cmp {self.reg}, {self.other}',f'    je {yes}',
                      f'    mov {self.reg}, {self.ptr} [{self.reg}]',f'    jmp {loop}',
                      f'{yes}:','    mov eax, 1',f'    jmp {done}',f'{no}:','    xor eax, eax',f'{done}:')
        elif name in _TYPE_PREDICATES:
            tags=[n for n,l in _TYPE_LETTERS.items() if l==_TYPE_PREDICATES[name]]
            if len(tags)==2:
                yes,done=self.label('type_yes'),self.label('type_done')
                self.emit(f'    cmp eax, {tags[0]}',f'    je {yes}',f'    cmp eax, {tags[1]}',f'    je {yes}',
                          '    xor eax, eax',f'    jmp {done}',f'{yes}:','    mov eax, 1',f'{done}:')
            else:
                self.emit(f'    cmp eax, {tags[0]}','    sete al','    movzx eax, al')
        else:
            done=self.label('type_done')
            labels={letter:self.label('type_'+letter.lower()) for letter in dict.fromkeys([*_TYPE_LETTERS.values(),'U'])}
            for tag,letter in _TYPE_LETTERS.items():
                self.emit(f'    cmp eax, {tag}',f'    je {labels[letter]}')
            self.emit(f'    jmp {labels["U"]}')
            for letter,label in labels.items():
                literal=label+'_text'
                self.literal_data.extend(_literal_data(literal,letter))
                self.emit(f'{label}:',f'    mov {self.reg}, {literal}',f'    jmp {done}')
            self.emit(f'{done}:')

    def _owned_expr(self, expr):
        from .compiler import DBaseCallExpression,DBaseBinaryExpression
        return (isinstance(expr,DBaseCallExpression) and expr.name=='$' or
                isinstance(expr,DBaseBinaryExpression) and expr.operator=='+' and self._expr_kind(expr)=='string')

    def _call_string_helper(self,label,args,line):
        # Retain owned input strings until after the helper returns.
        for arg in reversed(args):
            self._emit_expr(arg,line); self._push()
        count=len(args)
        if self.is64:
            pad=8 if self.stack_words%2 else 0
            self.emit(f'    sub rsp, {32+pad}')
            for i,r in enumerate(('rcx','rdx','r8')[:count]):
                self.emit(f'    mov {r}, qword ptr [rsp+{32+pad+8*i}]')
            self.emit(f'    call {label}',f'    add rsp, {32+pad}')
        else:
            self.emit(f'    call {label}')
        self._push()
        for i,arg in enumerate(args):
            if self._owned_expr(arg): self._free_concat_stack_part(i+1)
        self.emit(f'    pop {self.reg}',f'    add {self.sp}, {count*(8 if self.is64 else 4)}')
        self.stack_words-=count+1

    def _field_reference(self, name, line):
        """Resolve a field against Self or the immediate parent's ancestry."""
        parts = str(name).split('.', 1)
        qualifier = parts[0].casefold() if len(parts) == 2 else ''
        key = parts[1] if qualifier in {'self', 'this', 'super'} else name
        field = self.fields.get(key.casefold())
        if qualifier == 'super':
            if not self.cls.parent or self.cls.parent.casefold() not in self.classes:
                self.error('SUPER() ist nur in einer abgeleiteten CLASS verfuegbar.', line)
            if field is None or field[1].casefold() == self.cls.name.casefold():
                self.error(f'SUPER().{key} ist kein geerbtes PROPERTY.', line)
        return field

    def _load(self, name, line):
        if name.casefold() in self.locals:
            _,offset=self.locals[name.casefold()]
            self.emit(f'    mov {self.reg}, {self.ptr} [{"rbp" if self.is64 else "ebp"}-{offset}]')
            return
        field = self._field_reference(name, line)
        if field is not None:
            prop, owner, offset, _typ = field
            if owner.casefold() != self.cls.name.casefold() and prop.visibility == 'private':
                self.error(f'PRIVATE PROPERTY {owner}.{prop.name} ist in {self.cls.name} nicht sichtbar.', line)
            super()._load('Self', line)
            self.emit(f'    mov {self.reg}, {self.ptr} [{self.reg}+{offset}]')
        else:
            super()._load(name, line)
            if self.tagged_argument and name.casefold() in self.params and self.method.name.casefold() == '__ini__':
                expected = constructor_arg_kind(self.classes, self.cls.name)
                tag = 'dword ptr [rbp+32]' if self.is64 else 'dword ptr [ebp+16]'
                ok = self.label('typed_ctor_arg_ok')
                if expected == 'string':
                    self.concat_needed = True
                    self.emit(f'    cmp {tag}, 2', f'    je {ok}',
                              f'    cmp {tag}, 3', f'    je {ok}',
                              f'    mov {self.reg}, __dbase_cls_empty', f'{ok}:')
                elif expected == 'pointer':
                    self.emit(f'    cmp {tag}, 7', f'    je {ok}',
                              f'    xor {self.reg}, {self.reg}', f'{ok}:')

    def _is_numeric_concat_part(self, expr):
        from .compiler import DBaseLiteralExpression, DBaseIdentifierExpression
        if isinstance(expr, DBaseLiteralExpression):
            return expr.value_type == 'number'
        if isinstance(expr, DBaseIdentifierExpression):
            field = self._field_reference(expr.name, expr.line)
            return field is not None and field[3] == 'number'
        return False

    def _emit_uint32_to_text(self):
        # __dbase_cls_u32toa returns an allocated ANSI buffer in EAX/RAX.
        if self.is64:
            pad = 8 if self.stack_words % 2 else 0
            self.emit('    mov ecx, eax', f'    sub rsp, {32 + pad}',
                      '    call __dbase_cls_u32toa', f'    add rsp, {32 + pad}')
        else:
            self.emit('    push eax', '    call __dbase_cls_u32toa', '    add esp, 4')

    def _free_concat_stack_part(self, offset):
        size = 8 if self.is64 else 4
        if self.is64:
            pad = 8 if self.stack_words % 2 else 0
            self.emit(f'    mov rcx, qword ptr [rsp+{size * offset}]',
                      f'    sub rsp, {32 + pad}',
                      '    call __dbase_cls_api_LocalFree',
                      f'    add rsp, {32 + pad}')
        else:
            self.emit(f'    push dword ptr [esp+{size * offset}]',
                      '    call __dbase_cls_api_LocalFree')

    def _emit_expr(self, expr, line):
        from .compiler import DBaseLiteralExpression, DBaseBinaryExpression, DBaseCallExpression, DBaseCondition, DBaseUnaryExpression
        from .compiler import _TYPE_QUERIES
        if isinstance(expr,DBaseCallExpression) and expr.name.casefold() in _TYPE_QUERIES:
            self._emit_type_query(expr,line)
            return
        if isinstance(expr,DBaseLiteralExpression) and expr.value_type=='logical':
            self.emit(f'    mov {self.reg}, {int(bool(expr.value))}')
            return
        if isinstance(expr,DBaseCallExpression) and expr.name.casefold() in ('len','$'):
            args=expr.arguments
            if expr.name.casefold()=='len':
                if len(args)!=1: self.error('LEN erwartet genau einen String.',line)
                if self._expr_kind(args[0]) not in ('string',None): self.error('LEN erwartet einen String.',line)
                label='__dbase_cls_strlen'
            else:
                if len(args) not in (2,3): self.error('$ erwartet String, Start [, Anzahl].',line)
                if self._expr_kind(args[0]) not in ('string',None): self.error('$ erwartet einen String.',line)
                if any(self._expr_kind(arg) not in ('number',None) for arg in args[1:]):
                    self.error('$ erwartet numerische Position und Anzahl.',line)
                if len(args)==2: args=(*args,DBaseLiteralExpression(line,1,'number',2147483647,'2147483647'))
                label='__dbase_cls_substring'
            self.concat_needed=True
            self._call_string_helper(label,args,line)
            return
        if isinstance(expr,DBaseCondition) and self._expr_kind(expr.left)==self._expr_kind(expr.right)=='string':
            self.concat_needed=True
            self._call_string_helper('__dbase_cls_strcmp',(expr.left,expr.right),line)
            self.emit('    test eax, eax',f'    set{ {"==":"e","=":"e","!=":"ne","<>":"ne","#":"ne","<":"l",">":"g","<=":"le",">=":"ge"}[expr.operator]} al','    movzx eax, al')
            return
        if isinstance(expr,DBaseBinaryExpression) and expr.operator in ('+','-','*','/') and self._expr_kind(expr)=='number':
            self._emit_background_numeric(expr,line)
            return
        if isinstance(expr,DBaseBinaryExpression) and expr.operator in ('.and.','.or.','.xor.'):
            self._emit_expr(expr.left,line)
            self.emit(f'    test {self.reg}, {self.reg}','    setne al','    movzx eax, al')
            if expr.operator in ('.and.', '.or.'):
                done = self.label('logic_done')
                self.emit('    test eax, eax', f'    {"jz" if expr.operator==".and." else "jnz"} {done}')
                self._emit_expr(expr.right,line)
                self.emit(f'    test {self.reg}, {self.reg}','    setne al','    movzx eax, al', f'{done}:')
            else:
                self._push()
                self._emit_expr(expr.right,line)
                self.emit(f'    test {self.reg}, {self.reg}','    setne al','    movzx eax, al')
                self._pop_other()
                self.emit(f'    xor {self.reg}, {self.other}')
            return
        if isinstance(expr,DBaseUnaryExpression) and expr.operator=='.not.':
            self._emit_expr(expr.operand,line); self.emit(f'    test {self.reg}, {self.reg}','    sete al','    movzx eax, al'); return
        if isinstance(expr, DBaseLiteralExpression) and expr.value_type in ('string', 'char', 'text', 'date'):
            label = self.label_prefix + f'_string_{len(self.literal_data)}'
            self.literal_data.extend(_literal_data(label, str(expr.value)))
            self.emit(f'    mov {self.reg}, {label}')
            return
        if isinstance(expr, DBaseBinaryExpression) and expr.operator == '+':
            parts = []
            def flatten(node):
                if isinstance(node, DBaseBinaryExpression) and node.operator == '+' and self._expr_kind(node) == 'string':
                    flatten(node.left)
                    flatten(node.right)
                else:
                    parts.append(node)
            flatten(expr)
            self.concat_needed = True
            # Preserve ownership of each temporary. Conversions of numeric
            # Code values and intermediate concatenations are heap strings;
            # LocalFree them after the next join, never before lstrcatA.
            prior_owned = False
            for index, part in enumerate(parts):
                self._emit_expr(part, line)
                numeric = self._is_numeric_concat_part(part) or self._expr_kind(part)=='number'
                own = numeric or self._owned_expr(part)
                if numeric:
                    self._emit_uint32_to_text()
                self._push()  # current part, or accumulated text
                if index == 0:
                    prior_owned = own
                    continue
                if self.is64:
                    self.emit('    mov rcx, qword ptr [rsp+8]',
                              '    mov rdx, qword ptr [rsp]',
                              '    mov r8, __dbase_cls_empty',
                              f'    sub rsp, {32 + (8 if self.stack_words % 2 else 0)}', '    call __dbase_cls_concat3',
                              f'    add rsp, {32 + (8 if self.stack_words % 2 else 0)}')
                else:
                    self.emit('    mov edx, dword ptr [esp+4]',
                              '    mov ecx, dword ptr [esp]',
                              '    push __dbase_cls_empty',
                              '    push ecx', '    push edx',
                              '    call __dbase_cls_concat3', '    add esp, 12')
                self._push()  # new owned result, saved during LocalFree
                if prior_owned:
                    self._free_concat_stack_part(2)
                if own:
                    self._free_concat_stack_part(1)
                self.emit(f'    pop {self.reg}',
                          f'    add {self.sp}, {16 if self.is64 else 8}')
                self.stack_words -= 3
                self._push()  # carry new result to the following join
                prior_owned = True
            self.emit('    pop ' + self.reg)
            self.stack_words -= 1
            return
        super()._emit_expr(expr, line)

    def _emit_background_numeric(self, expr, line):
        """Integer-only class expressions, including Self.PROPERTY and methods."""
        from .compiler import (DBaseLiteralExpression, DBaseBinaryExpression,
                               DBaseCallExpression, DBaseIdentifierExpression,
                               DBaseUnaryExpression)
        if isinstance(expr, DBaseIdentifierExpression):
            field = self.fields.get(expr.name.casefold())
            if field is not None and field[3] == 'string':
                self.error('SET BACKGROUND TO: String-PROPERTY ist kein DOS-Farbcode.', line)
            self._emit_expr(expr, line)
        elif isinstance(expr, DBaseCallExpression):
            method = next((m for m in getattr(self.cls, 'methods', ())
                          if m.name.casefold() == expr.name.casefold()), None)
            if method is not None:
                if method.kind != 'function' or method.parameters or expr.arguments:
                    self.error('SET BACKGROUND TO: Klassenfunktion muss parameterlos sein.', line)
                if self.is64:
                    # While evaluating argument #2/#3 earlier operands may
                    # remain on the stack. Preserve Win64 16-byte alignment.
                    pad = 8 if self.stack_words % 2 else 0
                    self.emit('    mov rcx, qword ptr [rbp-8]',
                              f'    sub rsp, {32 + pad}',
                              f'    call {method_label(self.cls.name, method.name)}',
                              f'    add rsp, {32 + pad}')
                else:
                    self.emit('    push dword ptr [ebp+8]',
                              f'    call {method_label(self.cls.name, method.name)}',
                              '    add esp, 4')
            else:
                self._emit_expr(expr, line)
        elif isinstance(expr, DBaseBinaryExpression) and expr.operator in ('+', '-', '*', '/'):
            self._emit_background_numeric(expr.left, line)
            self._push()
            self._emit_background_numeric(expr.right, line)
            self._pop_other()
            if expr.operator == '+':
                self.emit(f'    add {self.reg}, {self.other}')
            elif expr.operator == '-':
                self.emit(f'    sub {self.other}, {self.reg}',
                          f'    mov {self.reg}, {self.other}')
            elif expr.operator == '*':
                self.emit(f'    imul {self.reg}, {self.other}')
            else:
                # Signed integer division; a zero divisor is rejected by
                # the generated CPU instruction (same as other native code).
                self.emit(f'    push {self.reg}',
                          f'    mov {self.reg}, {self.other}',
                          '    cqo' if self.is64 else '    cdq',
                          f'    idiv {self.ptr} [{self.sp}]',
                          f'    add {self.sp}, {8 if self.is64 else 4}')
        elif isinstance(expr, DBaseUnaryExpression):
            self._emit_background_numeric(expr.operand, line)
            if expr.operator == '-':
                self.emit(f'    neg {self.reg}')
        elif isinstance(expr, DBaseLiteralExpression) and expr.value_type != 'number':
            self.error('SET BACKGROUND TO: numerischer Ausdruck erwartet.', line)
        else:
            self._emit_expr(expr, line)

    def _emit_set_background(self, source, line):
        from .compiler import _tokenize_dbase_statement, _DBaseExpressionParser
        # Field access in the native class emitter is already resolved by
        # _load(PROPERTY), so Self.PROPERTY is an explicit spelling of it.
        source = re.sub(r'\bself\s*\.\s*([A-Za-z_]\w*)', r'\1', source,
                        flags=re.I)
        tokens = _tokenize_dbase_statement(source, filename=self.filename,
                                           base_offset=line - 1, source="\n" * (line - 1) + source)
        parser = _DBaseExpressionParser(tokens, filename=self.filename)
        args = [parser.parse_expression()]
        while parser.take('COMMA') is not None:
            args.append(parser.parse_expression())
        parser._expect_eof()
        if len(args) not in (1, 3):
            self.error('SET BACKGROUND TO erwartet genau 1 oder 3 Argumente.', line)
        for index, expr in enumerate(args):
            from .compiler import DBaseLiteralExpression
            max_value = 255 if len(args) == 1 or index == 2 else 15
            if isinstance(expr, DBaseLiteralExpression) and expr.value_type == 'number':
                value = expr.value
                if value != int(value) or not 0 <= value <= max_value:
                    self.error(f'SET BACKGROUND TO: Wert muss von 0 bis {max_value} reichen.', line)
            self._emit_background_numeric(expr, line)
            self._push()
        if self.is64:
            self.emit('    pop r8')
            if len(args) == 3:
                self.emit('    pop rdx', '    pop rcx')
            else:
                self.emit('    mov edx, -1', '    mov ecx, -1')
            self.stack_words -= len(args)
            self.emit('    sub rsp, 32', '    call DBaseQtFillBackground', '    add rsp, 32')
        else:
            self.emit('    pop edx')
            if len(args) == 3:
                self.emit('    pop ecx', '    pop eax')
                self.emit('    push edx', '    push ecx', '    push eax')
            else:
                self.emit('    push edx', '    push -1', '    push -1')
            self.stack_words -= len(args)
            self.emit('    call DBaseQtFillBackground', '    add esp, 12')

    def _emit_super_init(self, argument, line):
        parent = str(self.cls.parent or '')
        parent, init = native_constructor(self.classes, parent)
        arg_kind = constructor_arg_kind(self.classes, parent)
        expected = len(init.parameters) if init else 0
        tagged = bool(init and method_uses_type_tags(init))
        argument = argument.strip()
        if expected == 0 and argument.casefold() == 'self':
            # The explicitly supplied Self is an ABI receiver, not an extra arg.
            argument = ''
        if expected == 0 and argument:
            self.error('SUPER().__ini__ erwartet keinen zusaetzlichen Parameter.', line)
        if expected == 1 and not argument:
            if arg_kind == 'pointer':
                argument = 'NULL'  # backward-compatible ownerless construction
            else:
                self.error('SUPER().__ini__ erwartet einen Parameter.', line)
        if expected:
            expr = self._expression(argument, line)
            if not tagged and arg_kind == 'pointer' and not (self._expr_kind(expr) == 'pointer' or self._is_zero_operand(expr)):
                self.error('SUPER().__ini__ erwartet einen Objektzeiger oder NULL.', line)
            if not tagged and arg_kind == 'string' and self._expr_kind(expr) == 'pointer':
                self.error('SUPER().__ini__ erwartet einen String.', line)
            if tagged:
                self._type_tag(expr,line)
                self._push()
                from .compiler import DBaseIdentifierExpression
                if isinstance(expr,DBaseIdentifierExpression) and expr.name.casefold() in self.params and self.tagged_argument:
                    super()._load(expr.name,line)
                else:
                    self._emit_expr(expr,line)
            else:
                self._emit_expr(expr, line)
            self._push()
        super()._load('Self', line)
        if self.is64:
            self.emit('    mov rcx, rax')
            if expected:
                self.emit('    pop rdx')
                self.stack_words -= 1
            if tagged:
                self.emit('    pop r8')
                self.stack_words -= 1
            self.emit('    sub rsp, 32',
                      f'    call {method_label(parent, "__ini__")}',
                      '    add rsp, 32')
        else:
            self._push()
            self.emit(f'    call {method_label(parent, "__ini__")}',
                      f'    add esp, {4 * (1 + expected + int(tagged))}')
            self.stack_words -= 1 + expected + int(tagged)

    def _emit_super_del(self, argument, line):
        """Call the inherited destructor body directly with the same Self.

        Never dispatch through the instance VMT here: it still describes the
        most-derived class. The runtime Free operation owns finalization and
        deallocation, after the complete destructor chain has returned.
        """
        if argument.strip():
            self.error('SUPER().__del__ erwartet keine Parameter.', line)
        ancestor = str(self.cls.parent or '').casefold()
        visited = {self.cls.name.casefold()}
        owner = None
        while ancestor and ancestor in self.classes and ancestor not in visited:
            visited.add(ancestor)
            parent = self.classes[ancestor]
            # Match the destructor slot resolution in emit_classes: a
            # signature-only or absent destructor inherits the next body.
            if ancestor == 'tobject' or any(
                    m.name.casefold() == '__del__' and m.body
                    and m.kind == 'procedure' and not m.parameters
                    for m in getattr(parent, 'methods', ())):
                owner = parent.name
                break
            ancestor = str(parent.parent or '').casefold()
        if owner is None:
            self.error('SUPER().__del__ benoetigt eine gueltige Basisklasse.', line)
        super()._load('Self', line)
        if self.is64:
            self.emit('    mov rcx, rax', '    sub rsp, 32',
                      f'    call {method_label(owner, "__del__")}', '    add rsp, 32')
        else:
            self._push()
            self.emit(f'    call {method_label(owner, "__del__")}', '    add esp, 4')
            self.stack_words -= 1

    def _emit_assignment(self, name, expression, line):
        expression_ast = self._expression(expression,line) if isinstance(expression,str) else expression
        if name.casefold() in self.locals:
            typ, offset = self.locals[name.casefold()]
            actual = self._expr_kind(expression_ast)
            if actual is not None and actual != typ:
                self.error('LOCAL-Typwechsel nicht unterstuetzt: '+name,line)
            if name.casefold() in self.local_tags:
                self._type_tag(expression_ast,line)
                tag_offset=self.locals[self.local_tags[name.casefold()]][1]
                self.emit(f'    mov dword ptr [{"rbp" if self.is64 else "ebp"}-{tag_offset}], eax')
            self._emit_expr(expression_ast,line)
            if typ=='string':
                self.concat_needed=True
                if not self._owned_expr(expression_ast): self._copy_string_result()
                self._push()
                self.emit(f'    mov {self.reg}, {self.ptr} [{"rbp" if self.is64 else "ebp"}-{offset}]')
                self._free_register()
                self.emit(f'    pop {self.reg}'); self.stack_words-=1
            self.emit(f'    mov {self.ptr} [{"rbp" if self.is64 else "ebp"}-{offset}], {self.reg}')
            return
        field = self.fields.get(name.casefold())
        if field is None:
            self.error('Nur Klassen-PROPERTY kann in einer nativen Methode zugewiesen werden: ' + name, line)
        prop, owner, offset, typ = field
        if owner.casefold() != self.cls.name.casefold() and prop.visibility == 'private':
            self.error(f'PRIVATE PROPERTY {owner}.{prop.name} kann nicht geerbt werden.', line)
        if typ == 'pointer' and not (self._expr_kind(expression_ast) == 'pointer' or self._is_zero_operand(expression_ast)):
            self.error(f'PROPERTY {name} erwartet einen Objektzeiger oder NULL.', line)
        if typ != 'pointer' and self._expr_kind(expression_ast) == 'pointer':
            self.error(f'PROPERTY {name} erwartet keinen Objektzeiger; mit NULL initialisieren.', line)
        allocate = self._owned_expr(expression_ast)
        if typ=='number' and self._expr_kind(expression_ast)=='string':
            self.error('Numerisches PROPERTY erwartet eine Zahl: '+name,line)
        if typ=='string' and self._expr_kind(expression_ast)=='number':
            self.error('String-PROPERTY erwartet einen String: '+name,line)
        if typ == 'string' and not allocate:
            # Native method arguments and string literals are borrowed. Copy
            # them into an owned allocation before replacing a member slot.
            self._emit_expr(expression_ast, line)
            if self.is64:
                self.emit('    mov rcx, rax',
                          '    mov rdx, __dbase_cls_empty',
                          '    mov r8, __dbase_cls_empty',
                          '    sub rsp, 32', '    call __dbase_cls_concat3', '    add rsp, 32')
            else:
                self.emit('    push __dbase_cls_empty', '    push __dbase_cls_empty',
                          '    push eax', '    call __dbase_cls_concat3', '    add esp, 12')
            self.concat_needed = True
            allocate = True
        else:
            self._emit_expr(expression_ast, line)
        self._push()  # preserve value while inspecting receiver
        super()._load('Self', line)
        self.emit(f'    mov {self.other}, {self.reg}',
                  f'    pop {self.reg}')
        self.stack_words -= 1
        # Existing ownership: do not overwrite a heap pointer without freeing
        # it. Retain caller-volatile registers across the Windows API call.
        if typ == 'string':
            self.emit(f'    cmp {self.ptr} [{self.other}+{offset + (8 if self.is64 else 4)}], 0')
            skip = self.label('skip_free')
            self.emit(f'    je {skip}')
            if self.is64:
                self.emit('    push rax', '    push rdx',
                          f'    mov rcx, qword ptr [rdx+{offset}]',
                          '    sub rsp, 32', '    call __dbase_cls_api_LocalFree',
                          '    add rsp, 32', '    pop rdx', '    pop rax')
            else:
                self.emit('    push eax', '    push edx',
                          f'    push dword ptr [edx+{offset}]',
                          '    call __dbase_cls_api_LocalFree',
                          '    pop edx', '    pop eax')
            self.emit(f'{skip}:')
        self.emit(f'    mov {self.ptr} [{self.other}+{offset}], {self.reg}')
        if typ == 'string':
            self.emit(f'    mov {self.ptr} [{self.other}+{offset + (8 if self.is64 else 4)}], {1 if allocate else 0}')

    def _copy_string_result(self):
        if self.is64:
            pad=8 if self.stack_words%2 else 0
            self.emit('    mov rcx, rax','    mov rdx, __dbase_cls_empty','    mov r8, __dbase_cls_empty',f'    sub rsp, {32+pad}','    call __dbase_cls_concat3',f'    add rsp, {32+pad}')
        else:
            self.emit('    push __dbase_cls_empty','    push __dbase_cls_empty','    push eax','    call __dbase_cls_concat3','    add esp, 12')

    def _free_register(self):
        if self.is64:
            pad=8 if self.stack_words%2 else 0
            self.emit('    mov rcx, rax',f'    sub rsp, {32+pad}','    call __dbase_cls_api_LocalFree',f'    add rsp, {32+pad}')
        else:
            self.emit('    push eax','    call __dbase_cls_api_LocalFree')

    def _for_test(self,name,e,t,line,end):
        negative=self.label('for_negative'); body=self.label('for_body')
        self._load(t,line); self.emit(f'    test {self.reg}, {self.reg}',f'    jz {end}',f'    jl {negative}')
        self._load(e,line); self._push(); self._load(name,line); self._pop_other()
        self.emit(f'    cmp {self.reg}, {self.other}',f'    jg {end}',f'    jmp {body}',f'{negative}:')
        self._load(e,line); self._push(); self._load(name,line); self._pop_other()
        self.emit(f'    cmp {self.reg}, {self.other}',f'    jl {end}',f'{body}:')

    def _loop_scope(self):
        return ()

    def _emit_text(self, statement, line):
        """Write an ANSI string to the IDE debug output (both method backends)."""
        expression = statement.strip()
        owned = False
        if expression:
            item = self._expression(expression, line)
            if self._expr_kind(item) in ('number', 'pointer'):
                self.error('Native CLASS-Ausgabe erwartet einen String.', line)
            self._emit_expr(item, line)
            owned = self._owned_expr(item)
        else:
            label = self.label_prefix + f'_string_{len(self.literal_data)}'
            self.literal_data.extend(_literal_data(label, ''))
            self.emit(f'    mov {self.reg}, {label}')
        # Preserve the pointer across lstrlenA and the Qt callback. The Win32
        # lstrlenA import is stdcall; DBaseQtAppendDebug is cdecl.
        if self.is64:
            self.emit('    sub rsp, 48', '    mov qword ptr [rsp+40], rax',
                      '    mov rcx, rax', '    call __dbase_ffi_lstrlenA',
                      '    mov edx, eax', '    mov rcx, qword ptr [rsp+40]',
                      '    call DBaseQtAppendDebug')
            if owned:
                self.emit('    mov rax, qword ptr [rsp+40]')
            self.emit('    add rsp, 48')
        else:
            self.emit('    push eax', '    push eax', '    call __dbase_ffi_lstrlenA',
                      '    push eax', '    push dword ptr [esp+4]',
                      '    call DBaseQtAppendDebug', '    add esp, 8', '    pop eax')
        if owned:
            self._free_register()

    def _emit_return_value(self, text, line):
        from .compiler import DBaseIdentifierExpression, DBaseCallExpression
        expr = self._expression(text, line)
        if (isinstance(expr, DBaseCallExpression) and expr.name == "$") or (isinstance(expr, DBaseIdentifierExpression) and
                expr.name.casefold() in self.locals and self.locals[expr.name.casefold()][0] == 'string'):
            self.error('Rueckgabe eines lokalen Heap-Strings ueber die native ABI noch nicht unterstuetzt; PROPERTY verwenden.', line)
        self._emit_expr(expr, line)

    def _initialize_locals(self):
        for typ,offset in self.locals.values():
            self.emit(f'    mov {self.ptr} [{"rbp" if self.is64 else "ebp"}-{offset}], 0')
            if typ=='string': self.concat_needed=True

    def _cleanup_locals(self):
        if any(t=='string' for t,o in self.locals.values()):
            self._push()
            for typ,offset in self.locals.values():
                if typ=='string':
                    self.emit(f'    mov {self.reg}, {self.ptr} [{"rbp" if self.is64 else "ebp"}-{offset}]')
                    self._free_register()
            self.emit(f'    pop {self.reg}')
            self.stack_words-=1

    def _compile_loop_control(self, lineno, statement):
        bits=statement.split(None,1)
        op=bits[0].casefold()
        expr_text=bits[1].strip() if len(bits)>1 else ''
        if op=='local':
            m=re.fullmatch(r'(?i)local\s+([A-Za-z_]\w*)(?:\s*=\s*(.+))?',statement)
            if m[2]: self._emit_assignment(m[1],m[2],lineno)
        elif op=='do' and re.match(r'(?i)^while\b',expr_text):
            begin,advance,end=(self.label(x) for x in ('loop_test','loop_next','loop_end'))
            self.emit(f'{begin}:')
            self._emit_conditional_jump_false(self._expression(re.sub(r'(?i)^while\s+','',expr_text),lineno),lineno,end)
            self.loops.append((begin,advance,end,None,len(self.condition_stack), self._loop_scope()))
        elif op=='for':
            name,start,limit,step,e,t=self.for_headers[lineno]
            if name.casefold() in self.fields and self.fields[name.casefold()][3] != 'number':
                self.error('FOR erwartet einen numerischen Zaehler.',lineno)
            for n,v in ((name,start),(e,limit),(t,step)): self._emit_assignment(n,v,lineno)
            begin,advance,end=(self.label(x) for x in ('for_test','for_next','for_end'))
            self.emit(f'{begin}:'); self._for_test(name,e,t,lineno,end)
            self.loops.append((begin,advance,end,(name,t),len(self.condition_stack), self._loop_scope()))
        elif op in ('enddo','next','endfor'):
            if not self.loops: self.error('Schleifenabschluss ohne Schleife.',lineno)
            begin,advance,end,for_data,depth,scope=self.loops.pop()
            if scope!=self._loop_scope() or depth!=len(self.condition_stack) or (op=='enddo')!=(for_data is None) or (expr_text and (not for_data or expr_text.casefold()!=for_data[0].casefold())):
                self.error('Falscher Schleifenabschluss.',lineno)
            self.emit(f'{advance}:')
            if for_data:
                name,t=for_data; self._emit_assignment(name,f'{name} + {t}',lineno)
            self.emit(f'    jmp {begin}',f'{end}:')
        elif op in ('loop','exit'):
            if not self.loops or expr_text: self.error('LOOP/EXIT nur innerhalb einer Schleife.',lineno)
            if self.loops[-1][5] != self._loop_scope():
                self.error('LOOP/EXIT ueber TRY-Grenzen wird nicht unterstuetzt.',lineno)
            self.emit(f'    jmp {self.loops[-1][1 if op=="loop" else 2]}')
        else:
            return False
        return True

    def compile(self):
        self.emit(f'{self.label_prefix}:')
        if self.is64:
            frame=max(32,((16+8*len(self.locals)+15)//16)*16)
            self.emit('    push rbp', '    mov rbp, rsp', f'    sub rsp, {frame}',
                      '    mov qword ptr [rbp-8], rcx',
                      '    mov qword ptr [rbp-16], rdx')
        else:
            self.emit('    push ebp', '    mov ebp, esp')
            if self.locals: self.emit(f'    sub esp, {4*len(self.locals)}')
        if self.is64 and self.tagged_argument:
            self.emit('    mov dword ptr [rbp+32], r8d')
        self._initialize_locals()
        for lineno, raw in self.method.body:
            statement = raw.strip()
            bits = statement.split(None, 1)
            op = bits[0].casefold()
            expr_text = bits[1].strip() if len(bits) > 1 else ''
            if self._compile_loop_control(lineno, statement):
                continue
            if op == 'if':
                if not expr_text:
                    self.error('IF benoetigt eine Bedingung.', lineno)
                condition = self._expression(expr_text, lineno)
                false_label = self.label('else')
                end_label = self.label('endif')
                self._emit_conditional_jump_false(condition, lineno, false_label)
                self.condition_stack.append((false_label, end_label, False))
            elif op == 'else':
                if expr_text or not self.condition_stack:
                    self.error('ELSE ohne IF oder mit unerwarteten Argumenten.', lineno)
                false_label, end_label, done = self.condition_stack.pop()
                if done:
                    self.error('Doppeltes ELSE in Klassenmethode.', lineno)
                self.emit(f'    jmp {end_label}', f'{false_label}:')
                self.condition_stack.append((false_label, end_label, True))
            elif op == 'endif':
                if expr_text or not self.condition_stack:
                    self.error('ENDIF ohne IF in Klassenmethode.', lineno)
                false_label, end_label, done = self.condition_stack.pop()
                self.emit(f'{end_label if done else false_label}:')
            elif statement.startswith('?'):
                newline = not statement.startswith('??')
                self._emit_text(statement[1 if newline else 2:].strip(), lineno)
                if newline:
                    self._emit_text('"\\r\\n"', lineno)
            elif re.fullmatch(r'(?i)set\s+background\s+to\s+.+', statement):
                expression_text = re.sub(r'(?i)^set\s+background\s+to\s+', '', statement)
                self._emit_set_background(expression_text, lineno)
            elif op == 'return':
                if expr_text:
                    if self.method.kind != 'function' and self.method.name.casefold() != '__ini__':
                        self.error(f'PROCEDURE {self.method.name} darf keinen Wert zurueckgeben.', lineno)
                    self._emit_return_value(expr_text, lineno)
                elif self.method.kind == 'function':
                    self.error(f'FUNCTION {self.method.name} muss einen Wert zurueckgeben.', lineno)
                self.emit(f'    jmp {self.end_label}')
            elif re.fullmatch(r'super\s*\(\s*\)\s*\.\s*__ini__\s*\((.*)\)\s*', statement, re.I):
                match = re.fullmatch(r'super\s*\(\s*\)\s*\.\s*__ini__\s*\((.*)\)\s*', statement, re.I)
                self._emit_super_init(match.group(1), lineno)
            elif (match := re.fullmatch(r'(?i)super\s*\(\s*\)\s*\.\s*__del__\s*\((.*)\)\s*', statement)):
                self._emit_super_del(match.group(1), lineno)
            elif re.fullmatch(r'(?i)(?:self\.|this\.)?[A-Za-z_]\w*\s*=\s*.+', statement):
                name, rhs = statement.split('=', 1)
                name = name.strip()
                if name.casefold().startswith(('self.', 'this.')):
                    name = name.split('.', 1)[1]
                self._emit_assignment(name, rhs.strip(), lineno)
            else:
                expression = self._expression(statement, lineno)
                from .compiler import DBaseCallExpression
                if not isinstance(expression, DBaseCallExpression):
                    self.error('Klassenmember: Funktionsaufruf, PROPERTY-Zuweisung oder RETURN erwartet.', lineno)
                self._call(expression.name, expression.arguments, lineno)
        if self.loops: self.error('Schleifenabschluss fehlt in Klassenmethode.')
        if self.condition_stack:
            self.error('ENDIF fehlt in Klassenmethode.')
        if self.stack_words:
            self.error('Stackbilanz der Klassenmethode ist nicht ausgeglichen.')
        self.emit(f'{self.end_label}:')
        self._cleanup_locals()
        self.emit('    mov rsp, rbp' if self.is64 else '    mov esp, ebp',
                  '    pop rbp' if self.is64 else '    pop ebp', '    ret')
        return self.lines, self.literal_data, self.concat_needed


def emit_derived_class(cls, *, classes, target, prototypes, filename,
                       optimize_null_comparisons=False):
    """Emit method bodies, VMT property init/finalize, factory + public getters."""
    is64 = target == 'pe64'
    word = 8 if is64 else 4
    ptr = 'qword ptr' if is64 else 'dword ptr'
    reg = 'rax' if is64 else 'eax'
    slots = field_layout(cls.name, classes, word)
    own_fields = [(p, owner, off, typ) for p, owner, off, typ in slots
                  if owner.casefold() == cls.name.casefold()]
    imports = []
    code, data = [], []
    uses_strings = False
    methods = {method.name.casefold(): method for method in getattr(cls, 'methods', ())}
    # Existing plain CLASS methods retain their unchanged ABI and assembly.
    # Only a program containing managed TRY/THROW needs status propagation
    # through every native method, including intermediate callers.
    managed_exceptions = any(
        re.match(r'(?i)^\s*(?:try|throw)\b', raw)
        for definition in classes.values()
        for member in getattr(definition, 'methods', ())
        for _line, raw in member.body)
    for method in getattr(cls, 'methods', ()):
        if cls.name.casefold() == 'tobject' and method.name.casefold() not in ('__ini__', '__del__'):
            continue  # keep the stable standard-method ABI
        if managed_exceptions:
            from .native_method_exceptions import NativeExceptionMethodEmitter
            from .compiler import _dbase_exception_hierarchy
            emitter = NativeExceptionMethodEmitter(cls, method, target=target,
                prototypes=prototypes, filename=filename, classes=classes,
                exception_types=_dbase_exception_hierarchy(tuple(classes.values())),
                optimize_null_comparisons=optimize_null_comparisons)
        else:
            emitter = DerivedMethodEmitter(cls, method, target=target,
                prototypes=prototypes, filename=filename, classes=classes,
                optimize_null_comparisons=optimize_null_comparisons)
        emitted, strings, concat = emitter.compile()
        code.extend(emitted)
        data.extend(strings)
        uses_strings |= concat

    parent = str(cls.parent or '')
    inherit_fields = bool(parent.casefold() in classes and
                          len(field_layout(parent, classes, word)) > 0)
    init = method_label(cls.name, 'fields_init')
    fini = method_label(cls.name, 'fields_done')
    label_prefix = method_label(cls.name, 'default')
    code += [f'{init}:']
    if is64:
        code += ['    push rbp', '    mov rbp, rsp', '    sub rsp, 32',
                 '    mov qword ptr [rbp-8], rcx']
        if inherit_fields:
            code += [f'    call {method_label(parent, "fields_init")}']
        code += ['    mov rax, qword ptr [rbp-8]']
    else:
        code += ['    push ebp', '    mov ebp, esp']
        if inherit_fields:
            code += ['    push dword ptr [ebp+8]',
                     f'    call {method_label(parent, "fields_init")}',
                     '    add esp, 4']
        code += ['    mov eax, dword ptr [ebp+8]']
    for prop, _owner, offset, typ in own_fields:
        field_type, default = property_default(prop)
        if field_type == 'string':
            uses_strings = True
            name = label_prefix + '_' + prop.name.casefold()
            data.extend(_literal_data(name, default))
            code += [f'    mov {"rdx" if is64 else "edx"}, {name}',
                     f'    mov {ptr} [{reg}+{offset}], {"rdx" if is64 else "edx"}']
        elif default:
            code += [f'    mov {ptr} [{reg}+{offset}], {default}']
        # calloc gives a zeroed ownership slot.
    code += ['    mov rsp, rbp' if is64 else '    mov esp, ebp',
             '    pop rbp' if is64 else '    pop ebp', '    ret']
    code += [f'{fini}:']
    if is64:
        code += ['    push rbp', '    mov rbp, rsp', '    sub rsp, 32',
                 '    mov qword ptr [rbp-8], rcx']
    else:
        code += ['    push ebp', '    mov ebp, esp']
    for prop, _owner, offset, typ in own_fields:
        if typ != 'string':
            continue
        skip = fini + '_' + prop.name.casefold() + '_skip'
        if is64:
            code += ['    mov rax, qword ptr [rbp-8]',
                     f'    cmp qword ptr [rax+{offset+word}], 0',
                     f'    je {skip}',
                     f'    mov rcx, qword ptr [rax+{offset}]',
                     '    call __dbase_cls_api_LocalFree', f'{skip}:']
        else:
            code += ['    mov eax, dword ptr [ebp+8]',
                     f'    cmp dword ptr [eax+{offset+word}], 0',
                     f'    je {skip}',
                     f'    push dword ptr [eax+{offset}]',
                     '    call __dbase_cls_api_LocalFree', f'{skip}:']
    if inherit_fields:
        if is64:
            code += ['    mov rcx, qword ptr [rbp-8]',
                     f'    call {method_label(parent, "fields_done")}']
        else:
            code += ['    push dword ptr [ebp+8]',
                     f'    call {method_label(parent, "fields_done")}', '    add esp, 4']
    code += ['    mov rsp, rbp' if is64 else '    mov esp, ebp',
             '    pop rbp' if is64 else '    pop ebp', '    ret']

    # Public members have ABI-safe getters and setters. PRIVATE fields get
    # no public accessor and are checked again at every source call site.
    for prop, _owner, offset, typ in own_fields:
        if prop.visibility != 'public':
            continue
        getter = method_label(cls.name, 'get_' + prop.name)
        setter = method_label(cls.name, 'set_' + prop.name)
        if is64:
            code += [f'{getter}:', f'    mov rax, qword ptr [rcx+{offset}]', '    ret']
        else:
            code += [f'{getter}:', '    mov eax, dword ptr [esp+4]',
                     f'    mov eax, dword ptr [eax+{offset}]', '    ret']
        code += [f'{setter}:']
        if typ == 'string':
            uses_strings = True
            # Copy borrowed input string before replacing an owned field.
            if is64:
                code += ['    push rbp', '    mov rbp, rsp', '    sub rsp, 64',
                         '    mov qword ptr [rbp-8], rcx',
                         '    mov rcx, rdx', '    mov rdx, __dbase_cls_empty',
                         '    mov r8, __dbase_cls_empty',
                         '    call __dbase_cls_concat3',
                         '    mov qword ptr [rbp-16], rax',
                         '    mov rax, qword ptr [rbp-8]',
                         f'    cmp qword ptr [rax+{offset + word}], 0',
                         f'    je {setter}_store',
                         f'    mov rcx, qword ptr [rax+{offset}]',
                         '    call __dbase_cls_api_LocalFree',
                         f'{setter}_store:',
                         '    mov rax, qword ptr [rbp-8]',
                         '    mov rdx, qword ptr [rbp-16]',
                         f'    mov qword ptr [rax+{offset}], rdx',
                         f'    mov qword ptr [rax+{offset + word}], 1',
                         '    mov rsp, rbp', '    pop rbp', '    ret']
            else:
                code += ['    push ebp', '    mov ebp, esp', '    push ebx',
                         '    push __dbase_cls_empty', '    push __dbase_cls_empty',
                         '    push dword ptr [ebp+12]',
                         '    call __dbase_cls_concat3', '    add esp, 12',
                         '    mov ebx, eax',
                         '    mov eax, dword ptr [ebp+8]',
                         f'    cmp dword ptr [eax+{offset + word}], 0',
                         f'    je {setter}_store',
                         f'    push dword ptr [eax+{offset}]',
                         '    call __dbase_cls_api_LocalFree',
                         f'{setter}_store:',
                         '    mov eax, dword ptr [ebp+8]',
                         f'    mov dword ptr [eax+{offset}], ebx',
                         f'    mov dword ptr [eax+{offset + word}], 1',
                         '    pop ebx', '    mov esp, ebp', '    pop ebp', '    ret']
        else:
            if is64:
                code += [f'    mov qword ptr [rcx+{offset}], rdx', '    ret']
            else:
                code += ['    mov eax, dword ptr [esp+4]',
                         '    mov edx, dword ptr [esp+8]',
                         f'    mov dword ptr [eax+{offset}], edx', '    ret']

    # Stage 640: derived classes inherit their nearest __ini__ constructor,
    # including its single string parameter.  A DbException subclass which
    # declares no constructor must still run Exception.__ini__(AMessage).
    ctor = methods.get('__ini__')
    ctor_owner = cls.name
    if ctor is None:
        visited = {cls.name.casefold()}
        ancestor = str(cls.parent or '').casefold()
        while ancestor and ancestor in classes and ancestor not in visited:
            visited.add(ancestor)
            parent_class = classes[ancestor]
            ctor = next((m for m in getattr(parent_class, 'methods', ())
                         if m.name.casefold() == '__ini__'), None)
            if ctor is not None:
                ctor_owner = parent_class.name
                break
            ancestor = str(getattr(parent_class, 'parent', '') or '').casefold()
    factory = method_label(cls.name, 'create')
    code += [f'global {factory}', f'{factory}:']
    if ctor is not None and ctor.parameters:
        tagged = method_uses_type_tags(ctor)
        if is64:
            code += ['    push rbp', '    mov rbp, rsp', '    sub rsp, 64',
                     '    mov qword ptr [rbp-8], rcx',
                     *(['    mov dword ptr [rbp-24], edx'] if tagged else []),
                     f'    mov rcx, {vmt_label(cls.name)}',
                     '    call __dbase_obj_jit_object_instance_new',
                     '    mov qword ptr [rbp-16], rax',
                     '    test rax, rax', f'    jz {factory}_done',
                     '    mov rcx, rax', '    mov rdx, qword ptr [rbp-8]',
                     *(['    mov r8d, dword ptr [rbp-24]'] if tagged else []),
                     f'    call {method_label(ctor_owner, "__ini__")}',
                     f'{factory}_done:', '    mov rax, qword ptr [rbp-16]',
                     '    mov rsp, rbp', '    pop rbp', '    ret']
        else:
            code += ['    push ebp', '    mov ebp, esp', '    push ebx',
                     f'    push {vmt_label(cls.name)}',
                     '    call __dbase_obj_jit_object_instance_new',
                     '    add esp, 4', '    mov ebx, eax',
                     '    test eax, eax', f'    jz {factory}_done',
                     *(['    push dword ptr [ebp+12]'] if tagged else []),
                     '    push dword ptr [ebp+8]', '    push ebx',
                     f'    call {method_label(ctor_owner, "__ini__")}',
                     f'    add esp, {12 if tagged else 8}',
                     f'{factory}_done:', '    mov eax, ebx',
                     '    pop ebx', '    mov esp, ebp', '    pop ebp', '    ret']
    elif ctor is not None and (getattr(classes.get('tobject'), 'properties', ()) or
            constructor_arg_kind(classes, 'TObject') == 'pointer'):
        # The VMT callback initializes fields only; a zero-arg source ctor
        # still needs to run exactly once after allocation.
        if is64:
            code += ['    push rbp', '    mov rbp, rsp', '    sub rsp, 48',
                     f'    mov rcx, {vmt_label(cls.name)}',
                     '    call __dbase_obj_jit_object_instance_new',
                     '    mov qword ptr [rbp-8], rax', '    test rax, rax',
                     f'    jz {factory}_done', '    mov rcx, rax',
                     f'    call {method_label(ctor_owner, "__ini__")}',
                     f'{factory}_done:', '    mov rax, qword ptr [rbp-8]',
                     '    mov rsp, rbp', '    pop rbp', '    ret']
        else:
            code += ['    push ebx', f'    push {vmt_label(cls.name)}',
                     '    call __dbase_obj_jit_object_instance_new', '    add esp, 4',
                     '    mov ebx, eax', '    test eax, eax', f'    jz {factory}_done',
                     '    push eax', f'    call {method_label(ctor_owner, "__ini__")}',
                     '    add esp, 4', f'{factory}_done:', '    mov eax, ebx', '    pop ebx', '    ret']
    else:
        if is64:
            code += [f'    mov rcx, {vmt_label(cls.name)}',
                     '    sub rsp, 40', '    call __dbase_obj_jit_object_instance_new',
                     '    add rsp, 40', '    ret']
        else:
            code += [f'    push {vmt_label(cls.name)}',
                     '    call __dbase_obj_jit_object_instance_new',
                     '    add esp, 4', '    ret']

    # Stage 647: Win32Raise supplies Code BEFORE invoking __ini__. A
    # dedicated factory preserves the ABI of ordinary NEW and DLL callers.
    if cls.name.casefold() in ('win32exception', 'win32fileexception') and ctor is not None and ctor.parameters and constructor_arg_kind(classes, cls.name) == 'string':
        code_field = next(((p, offset) for p, owner, offset, typ in slots
                           if p.name.casefold() == 'code' and typ == 'number'), None)
        if code_field is not None:
            off = code_field[1]
            coded = method_label(cls.name, 'create_with_code')
            code += [f'{coded}:']
            if is64:
                code += ['    push rbp', '    mov rbp, rsp', '    sub rsp, 64',
                         '    mov qword ptr [rbp-8], rcx',
                         '    mov dword ptr [rbp-16], edx',
                         f'    mov rcx, {vmt_label(cls.name)}',
                         '    call __dbase_obj_jit_object_instance_new',
                         '    mov qword ptr [rbp-24], rax',
                         '    test rax, rax', f'    jz {coded}_done',
                         '    mov edx, dword ptr [rbp-16]',
                         f'    mov dword ptr [rax+{off}], edx',
                         '    mov rcx, rax', '    mov rdx, qword ptr [rbp-8]',
                         *(['    mov r8d, 2'] if method_uses_type_tags(ctor) else []),
                         f'    call {method_label(ctor_owner, "__ini__")}',
                         f'{coded}_done:',
                         '    mov rax, qword ptr [rbp-24]',
                         '    mov rsp, rbp', '    pop rbp', '    ret']
            else:
                code += ['    push ebp', '    mov ebp, esp', '    push ebx',
                         f'    push {vmt_label(cls.name)}',
                         '    call __dbase_obj_jit_object_instance_new',
                         '    add esp, 4', '    mov ebx, eax',
                         '    test eax, eax', f'    jz {coded}_done',
                         '    mov edx, dword ptr [ebp+12]',
                         f'    mov dword ptr [ebx+{off}], edx',
                         *(['    push 2'] if method_uses_type_tags(ctor) else []),
                         '    push dword ptr [ebp+8]', '    push ebx',
                         f'    call {method_label(ctor_owner, "__ini__")}',
                         f'    add esp, {12 if method_uses_type_tags(ctor) else 8}', f'{coded}_done:',
                         '    mov eax, ebx', '    pop ebx',
                         '    mov esp, ebp', '    pop ebp', '    ret']
    return imports, code, data, slots, uses_strings


def _uint32_to_text_assembly(is64):
    """Convert an unsigned Win32 DWORD to a LocalAlloc-owned ANSI string."""
    if is64:
        return [
            '__dbase_cls_u32toa:',
            '    push rbp', '    mov rbp, rsp', '    push rbx', '    sub rsp, 72',
            '    mov dword ptr [rbp-16], ecx',
            '    mov ecx, 64', '    mov edx, 16',
            '    call __dbase_cls_api_LocalAlloc',
            '    mov qword ptr [rbp-24], rax', '    test rax, rax',
            '    jz __dbase_cls_u32toa64_done',
            '    lea r8, [rax+15]', '    mov byte ptr [r8], 0',
            '    mov eax, dword ptr [rbp-16]', '    mov ebx, 10',
            '__dbase_cls_u32toa64_digits:',
            '    xor edx, edx', '    div ebx', '    add edx, 48',
            '    dec r8', '    mov byte ptr [r8], dl',
            '    test eax, eax', '    jne __dbase_cls_u32toa64_digits',
            '    mov r9, qword ptr [rbp-24]',
            '__dbase_cls_u32toa64_copy:',
            '    movzx edx, byte ptr [r8]', '    mov byte ptr [r9], dl',
            '    inc r8', '    inc r9', '    test edx, edx',
            '    jne __dbase_cls_u32toa64_copy',
            '    mov rax, qword ptr [rbp-24]',
            '__dbase_cls_u32toa64_done:',
            '    mov rbx, qword ptr [rbp-8]',
            '    mov rsp, rbp', '    pop rbp', '    ret',
        ]
    return [
        '__dbase_cls_u32toa:',
        '    push ebp', '    mov ebp, esp',
        '    push ebx', '    push esi', '    push edi',
        '    push 16', '    push 64',
        '    call __dbase_cls_api_LocalAlloc',
        '    mov edi, eax', '    test eax, eax',
        '    jz __dbase_cls_u32toa32_done',
        '    lea esi, [edi+15]', '    mov byte ptr [esi], 0',
        '    mov eax, dword ptr [ebp+8]', '    mov ebx, 10',
        '__dbase_cls_u32toa32_digits:',
        '    xor edx, edx', '    div ebx', '    add edx, 48',
        '    dec esi', '    mov byte ptr [esi], dl',
        '    test eax, eax', '    jne __dbase_cls_u32toa32_digits',
        '    mov edx, edi',
        '__dbase_cls_u32toa32_copy:',
        '    movzx ebx, byte ptr [esi]', '    mov byte ptr [edx], bl',
        '    inc esi', '    inc edx', '    test ebx, ebx',
        '    jne __dbase_cls_u32toa32_copy',
        '    mov eax, edi',
        '__dbase_cls_u32toa32_done:',
        '    pop edi', '    pop esi', '    pop ebx',
        '    mov esp, ebp', '    pop ebp', '    ret',
    ]


def runtime_string_support(is64, native_ops=()):
    imports = [f'import __dbase_cls_api_{name}, "kernel32.dll", "{name}"'
               for name in ('lstrlenA', 'lstrcpyA', 'lstrcatA', 'LocalAlloc', 'LocalFree')]
    from .native_string_loops import native_string_helpers
    return imports, _concat3_assembly(is64) + _uint32_to_text_assembly(is64) + native_string_helpers(is64, native_ops), [
        '__dbase_cls_empty:', '    db 0']
