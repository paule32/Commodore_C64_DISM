# -*- coding: utf-8 -*-
"""Stage 714: O3 size-oriented outlining and conservative generated ASM cleanup.

Only exact compiler templates are matched. Dynamic output operands are passed
by address and read AFTER the possibly reentrant visibility callback, exactly
as in the original code. No new runtime DLL entry point is required.
"""
from collections import Counter, defaultdict
import re
from windows_asm_line_directives import _LINE
from dbase_output_compactor import _START

_WORD = re.compile(r'[A-Za-z_.$?@][\w.$?@]*')
_LABEL = re.compile(r'([A-Za-z_.$?@][\w.$?@]*):')
_OUTPUT_LABEL = re.compile(r'__dbase_output_(?:override_ready|console|show_done|already_visible|done)_\d+:')
_PLACEHOLDERS = frozenset(('; O1: entfallene Instruktion', '; O1: zentraler Ausgabeaufruf', '; O2: statische Ausgabe'))
_HELPER = '__dbase_o3_write_indirect'


def _output_block(code, i, bits):
    """Match the complete dynamic selector, including both identical loads."""
    def get(offset):
        return code[i+offset] if i+offset < len(code) else ''
    def cap(offset, pattern):
        m = re.fullmatch(pattern, get(offset))
        return m.group(1) if m else None
    ready = cap(1, r'jne (__dbase_output_override_ready_\d+)')
    console = cap(3, r'je (__dbase_output_console_\d+)')
    show = cap(4, r'jmp (__dbase_output_show_done_\d+)')
    visible = cap(10, r'jne (__dbase_output_already_visible_\d+)')
    if not all((ready, console, show, visible)):
        return None
    prefix = ['cmp dword ptr [__dbase_output_debug_override], -1', 'jne '+ready,
              'cmp dword ptr [__dbase_output_format_screen], 0', 'je '+console,
              'jmp '+show, ready+':', 'cmp dword ptr [__dbase_output_debug_override], 0',
              'je '+console, show+':', 'cmp dword ptr [__dbase_output_debug_visible], 0',
              'jne '+visible, 'mov dword ptr [__dbase_output_debug_visible], 1']
    if bits == 32:
        prefix += ['push 1','call dbaseqtsetdebugvisible','add esp, 4',visible+':']
        n = len(prefix)
        size = cap(n, r'push dword ptr \[(__dbase_\w+)\]')
        ptr = cap(n+1, r'push dword ptr \[(__dbase_\w+)\]')
        done = cap(n+4, r'jmp (__dbase_output_done_\d+)')
        if not all((ptr,size,done)):
            return None
        args = [f'push dword ptr [{size}]',f'push dword ptr [{ptr}]']
        tail = args+['call dbaseqtappenddebug','add esp, 8','jmp '+done,console+':']+args+['call dbaseconsolewrite','add esp, 8',done+':']
        call = [f'push {size}',f'push {ptr}',f'call {_HELPER}','add esp, 8']
    else:
        prefix += ['mov ecx, 1','sub rsp, 40','call dbaseqtsetdebugvisible','add rsp, 40',visible+':']
        n = len(prefix)
        ptr = cap(n, r'mov rcx, qword ptr \[(__dbase_\w+)\]')
        size = cap(n+1, r'mov edx, dword ptr \[(__dbase_\w+)\]')
        done = cap(n+5, r'jmp (__dbase_output_done_\d+)')
        if not all((ptr,size,done)):
            return None
        args = [f'mov rcx, qword ptr [{ptr}]',f'mov edx, dword ptr [{size}]']
        tail = args+['sub rsp, 40','call dbaseqtappenddebug','add rsp, 40','jmp '+done,console+':']+args+['sub rsp, 40','call dbaseconsolewrite','add rsp, 40',done+':']
        call = [f'mov rcx, {ptr}',f'mov rdx, {size}','sub rsp, 40',f'call {_HELPER}','add rsp, 40']
    expected = prefix+tail
    if code[i:i+len(expected)] != expected:
        return None
    return i+len(expected), call, (ready, console, show, visible, done)


def _helper(bits):
    # Windows x64 entry RSP is 8 mod 16; 56 bytes supplies shadow space,
    # two private pointer slots and the correct alignment for nested calls.
    h = _HELPER
    pro = [] if bits == 32 else ['sub rsp, 56','mov qword ptr [rsp+32], rcx','mov qword ptr [rsp+40], rdx']
    show = ['push 1','call DBaseQtSetDebugVisible','add esp, 4'] if bits == 32 else ['mov ecx, 1','call DBaseQtSetDebugVisible']
    args = ['mov eax, dword ptr [esp+8]','push dword ptr [eax]', 'mov eax, dword ptr [esp+8]','push dword ptr [eax]'] if bits == 32 else ['mov rcx, qword ptr [rsp+32]', 'mov rcx, qword ptr [rcx]', 'mov rdx, qword ptr [rsp+40]', 'mov edx, dword ptr [rdx]']
    end = ['add esp, 8','ret'] if bits == 32 else ['add rsp, 56','ret']
    body = [h+':']+pro+['cmp dword ptr [__dbase_output_debug_override], -1', 'jne '+h+'_override',
            'cmp dword ptr [__dbase_output_format_screen], 0', 'je '+h+'_console', 'jmp '+h+'_debug',
            h+'_override:', 'cmp dword ptr [__dbase_output_debug_override], 0','je '+h+'_console',
            h+'_debug:', 'cmp dword ptr [__dbase_output_debug_visible], 0','jne '+h+'_visible',
            'mov dword ptr [__dbase_output_debug_visible], 1']+show+[h+'_visible:']+args+['call DBaseQtAppendDebug']+end+[h+'_console:']+args+['call DBaseConsoleWrite']+end
    return ['; Stage 714 / O3: shared dynamic output (late operand loads)','section .text']+[s if s.endswith(':') else '    '+s for s in body]



_EXCEPTION_LABEL = re.compile(r'__dbase_exception_(?:oom|no_object|message_ready|track_done)_\d+')
_EXCEPTION_CALL = re.compile(r'call (?:__dbase_malloc|__dbase_memcpy|__dbase_exc_free|__dbase_exc_strlena|__dbase_cls_\w+_(?:create(?:_with_code)?|set_message|get_message))')


def _exception_groups(code, refs, bits):
    """Find identical copies of the native object materialization template.

    This is not general function merging: the only normalized names are its
    four private control-flow labels. Constructor, flags, and all operands
    must otherwise be identical. No frame-relative accesses or foreign entry
    points are accepted.
    """
    groups = defaultdict(list)
    section = ''
    end_line = 'mov '+('qword' if bits==64 else 'dword')+' ptr [__dbase_exception_cstr_ptr], 0'
    for i,x in enumerate(code):
        if x.startswith('section '):
            section=x.split()[1]
        if section!='.text' or x!='mov ecx, dword ptr [__dbase_exception_message_len]':
            continue
        for j in range(i+1,min(i+120,len(code))):
            row=code[j]
            if row==end_line:
                end=j+1
                break
            if not row or row.startswith(('%','section ','global ','entry ','export ','import ')):
                break
            if row.endswith(':'):
                if not _EXCEPTION_LABEL.fullmatch(row[:-1]):
                    break
            elif row.startswith('call '):
                if not _EXCEPTION_CALL.fullmatch(row):
                    break
            elif re.match(r'j\w+ ',row):
                if not re.fullmatch(r'j(?:e|z|nz|ne) '+_EXCEPTION_LABEL.pattern,row):
                    break
            elif not re.match(r'(?:mov|inc|push|test|cmp|xor|add|sub) ',row):
                break
            if re.search(r'\[(?:e|r)(?:sp|bp)\b',row):
                break
            if bits==64 and re.search(r'\brsp\b',row) and row not in ('sub rsp, 40','add rsp, 40'):
                break
        else:
            continue
        if code[j]!=end_line:
            continue
        body=code[i:end]
        labels=[x[:-1] for x in body if x.endswith(':')]
        if not any(x.startswith('__dbase_exception_oom_') for x in labels) or not any(x.startswith('__dbase_exception_track_done_') for x in labels):
            continue
        if len(set(labels))!=len(labels) or not any(re.fullmatch(r'call __dbase_cls_\w+_create(?:_with_code)?',x) for x in body):
            continue
        local=Counter(w for x in body for w in _WORD.findall(x))
        if any(refs[l]!=local[l] for l in labels):
            continue
        if any(x.split()[-1] not in labels for x in body if re.match(r'j\w+ ',x)):
            continue
        # All copies terminate with the same cleanup. On x64 the caller's
        # shadow-space adjustment changes flags; the generated continuation
        # must be a catch dispatch or a function epilogue, not a condition.
        following=next((x for x in code[end:] if x and not x.startswith('%line ')), '')
        if not (re.fullmatch(r'jmp __dbase_(?:catch_dispatch|exception_(?:unhandled|finally))_\d+',following) or following in ('mov esp, ebp','mov rsp, rbp','leave')):
            continue
        normalized=tuple(_EXCEPTION_LABEL.sub(lambda m: re.sub(r'_\d+$','_N',m.group()),x) for x in body)
        groups[normalized].append((i,end))
    return [g for g in groups.values() if len(g)>=2]

def _compact_rows(rows, replacements, deleted, newline):
    """Retain logical locations, including existing filename and increment."""
    logical = actual = 1
    step = actual_step = 1
    filename = actual_file = None
    output = []
    for i, row in enumerate(rows):
        marker = _LINE.fullmatch(row.rstrip('\r\n'))
        if marker:
            logical = int(marker.group(1))
            step = int(marker.group(2) or 1)
            if marker.group(3):
                filename = marker.group(3)
            continue
        if i not in deleted:
            if (actual,actual_step,actual_file) != (logical,step,filename):
                directive = f'%line {logical}'+(f'+{step}' if step != 1 else '')
                if filename is not None and filename != actual_file:
                    directive += ' '+filename
                output.append(directive+newline)
                actual,actual_step,actual_file = logical,step,filename
            replacement = replacements.get(i,row)
            output.append(replacement)
            actual += step * len(replacement.splitlines())
        logical += step
    return ''.join(output)


def compact_generated_code(assembly: str) -> tuple[str,int]:
    rows = assembly.splitlines(keepends=True)
    code = [r.split(';',1)[0].strip().casefold() for r in rows]
    arch = [x for x in code if x in ('bits 32','bits 64')]
    if len(arch) != 1 or any(x.startswith('%') and not _LINE.fullmatch(rows[i].rstrip('\r\n')) for i,x in enumerate(code)):
        return assembly,0
    bits = int(arch[0][-2:])
    # Only the compiler's own translation units; not arbitrary inline ASM.
    if not any(x.startswith('__dbase_') and x.endswith(':') for x in code):
        return assembly,0
    newline = '\r\n' if '\r\n' in assembly else '\n'
    refs = Counter(w for x in code for w in _WORD.findall(x))
    section = ''
    candidates = []
    last_text = ''
    for i,x in enumerate(code):
        if x.startswith('section '):
            section = x.split()[1]
        elif section == '.text':
            if x and not x.endswith(':') and not x.startswith(('%','global ','entry ','export ','import ')):
                last_text = x
            if _START.fullmatch(x):
                b = _output_block(code,i,bits)
                if b:
                    end, call, labels = b
                    inner = Counter(w for s in code[i:end] for w in _WORD.findall(s))
                    if all(refs[l] == inner[l] for l in labels):
                        candidates.append((i,end,call))
    # Outlining only pays for itself with repeated blocks. Never create a
    # fallthrough path into the outlined code at the end of .text.
    terminal = last_text=='ret' or last_text.startswith(('ret ','jmp ')) or last_text=='call exitprocess'
    outline = len(candidates)>=3 and not refs[_HELPER] and terminal
    extra_helpers = []
    deleted = set()
    replacements = {}
    count = 0
    def replace(start,end,new):
        nonlocal count
        count += sum(bool(x) and not x.endswith(':') for x in code[start:end])-len(new)
        for k,s in enumerate(new,start):
            replacements[k] = '    '+s+newline
        deleted.update(range(start+len(new),end))
    if outline:
        for start,end,call in candidates:
            replace(start,end,call)
        count -= sum(not s.endswith(':') and not s.startswith((';','section ')) for s in _helper(bits))
    if terminal:
        for k,group in enumerate(_exception_groups(code,refs,bits),1):
            name=f'__dbase_o3_exception_materialize_{k}'
            if refs[name] or any(any(i in deleted or i in replacements for i in range(a,b)) for a,b in group):
                continue
            a,b=group[0]
            body=[_EXCEPTION_LABEL.sub(lambda m: name+'_'+m.group().removeprefix('__dbase_exception_'),row.rstrip('\r\n')) for row in rows[a:b]]
            wrapper=[f'call {name}'] if bits==32 else ['sub rsp, 40',f'call {name}','add rsp, 40']
            for a,b in group:
                replace(a,b,wrapper)
            count-=sum(not x.endswith(':') for x in code[group[0][0]:group[0][1]])+1
            extra_helpers+=['; Stage 714 / O3: shared exception object construction','section .text',name+':']+body+['    ret']
    # Do not let a peephole cross a label, a directive or any instruction.
    section = ''
    i = 0
    while i < len(code):
        x=code[i]
        if x.startswith('section '):
            section=x.split()[1]
        if section == '.text' and i not in deleted and i not in replacements:
            if i+1<len(code) and not any(k in deleted or k in replacements for k in (i,i+1)):
                if x=='push eax' and code[i+1]=='pop eax' and bits==32:
                    replace(i,i+2,[]); i+=2; continue
                if (x,code[i+1]) == (('mov esp, ebp','pop ebp') if bits==32 else ('mov rsp, rbp','pop rbp')):
                    replace(i,i+2,['leave']); i+=2; continue
            if bits==32 and code[i:i+4]==['push eax','mov eax, dword ptr [ebp+8]','mov edx, eax','pop eax'] and not any(k in deleted or k in replacements for k in range(i,i+4)):
                replace(i,i+4,['mov edx, dword ptr [ebp+8]']); i+=4; continue
            if _OUTPUT_LABEL.fullmatch(x) and refs[x[:-1]]==1:
                deleted.add(i)
        if rows[i].strip() in _PLACEHOLDERS:
            deleted.add(i)
        i+=1
    if not deleted and not replacements:
        return assembly,0
    result=_compact_rows(rows,replacements,deleted,newline)
    if outline or extra_helpers:
        if not result.endswith('\n'):
            result+=newline
        result+=newline.join((_helper(bits) if outline else [])+extra_helpers)+newline
    return result,max(0,count)
