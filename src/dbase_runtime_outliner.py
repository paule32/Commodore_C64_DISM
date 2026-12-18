# -*- coding: utf-8 -*-
"""Stage 715: replace verified Stage-714 helpers with DLL calls.

Exact template matching keeps custom constructors and arbitrary inline ASM on
the old path. All state and callable addresses are relocatable module data.
"""
from collections import Counter
import re
from dbase_compact_codegen import _helper, _compact_rows, _WORD
from windows_asm_line_directives import _LINE

WRITE = 'DBaseQtWriteIndirect'
MATERIALIZE = 'DBaseQtMakeException'
H = '__dbase_o3_write_indirect'
EXC = re.compile(r'__dbase_o3_exception_materialize_\d+')

_EXCEPTION32 = """
    mov ecx, dword ptr [__dbase_exception_message_len]
    inc ecx
    push ecx
    call __dbase_malloc
    add esp, 4
    mov dword ptr [__dbase_exception_cstr_ptr], eax
    test eax, eax
    je @oom
    push dword ptr [__dbase_exception_message_len]
    push dword ptr [__dbase_exception_message_ptr]
    push eax
    call __dbase_memcpy
    add esp, 12
    mov edx, dword ptr [__dbase_exception_cstr_ptr]
    mov eax, dword ptr [__dbase_exception_message_len]
    mov byte ptr [edx+eax], 0
@oom:
    call @factory
    mov dword ptr [__dbase_exception_object_ptr], eax
    cmp dword ptr [__dbase_exception_object_ptr], 0
    je @no_object
    push dword ptr [__dbase_exception_cstr_ptr]
    push dword ptr [__dbase_exception_object_ptr]
    call __dbase_cls_exception_set_message
    add esp, 8
@no_object:
    cmp dword ptr [__dbase_exception_object_ptr], 0
    je @message_ready
    push dword ptr [__dbase_exception_object_ptr]
    call __dbase_cls_exception_get_message
    add esp, 4
    test eax, eax
    jz @message_ready
    mov dword ptr [__dbase_exception_message_ptr], eax
    push eax
    call __dbase_exc_strlena
    mov dword ptr [__dbase_exception_message_len], eax
@message_ready:
    cmp dword ptr [__dbase_exception_object_ptr], 0
    je @track_done
    push 8
    call __dbase_malloc
    add esp, 4
    test eax, eax
    jz @track_done
    mov ecx, dword ptr [__dbase_exception_object_ptr]
    mov dword ptr [eax], ecx
    mov ecx, dword ptr [__dbase_exception_objects_head]
    mov dword ptr [eax+4], ecx
    mov dword ptr [__dbase_exception_objects_head], eax
@track_done:
    push dword ptr [__dbase_exception_cstr_ptr]
    call __dbase_exc_free
    add esp, 4
    mov dword ptr [__dbase_exception_cstr_ptr], 0
    ret
""".strip().splitlines()

_EXCEPTION64 = """
    mov ecx, dword ptr [__dbase_exception_message_len]
    inc rcx
    sub rsp, 40
    call __dbase_malloc
    add rsp, 40
    mov qword ptr [__dbase_exception_cstr_ptr], rax
    test rax, rax
    je @oom
    mov rcx, rax
    mov rdx, qword ptr [__dbase_exception_message_ptr]
    mov r8d, dword ptr [__dbase_exception_message_len]
    sub rsp, 40
    call __dbase_memcpy
    add rsp, 40
    mov r11, qword ptr [__dbase_exception_cstr_ptr]
    mov eax, dword ptr [__dbase_exception_message_len]
    mov byte ptr [r11+rax], 0
@oom:
    sub rsp, 40
    call @factory
    add rsp, 40
    mov qword ptr [__dbase_exception_object_ptr], rax
    mov rcx, qword ptr [__dbase_exception_object_ptr]
    test rcx, rcx
    jz @no_object
    mov rdx, qword ptr [__dbase_exception_cstr_ptr]
    sub rsp, 40
    call __dbase_cls_exception_set_message
    add rsp, 40
@no_object:
    mov rcx, qword ptr [__dbase_exception_object_ptr]
    test rcx, rcx
    jz @message_ready
    sub rsp, 40
    call __dbase_cls_exception_get_message
    add rsp, 40
    test rax, rax
    jz @message_ready
    mov qword ptr [__dbase_exception_message_ptr], rax
    mov rcx, rax
    sub rsp, 40
    call __dbase_exc_strlena
    add rsp, 40
    mov dword ptr [__dbase_exception_message_len], eax
@message_ready:
    cmp qword ptr [__dbase_exception_object_ptr], 0
    je @track_done
    mov ecx, 16
    sub rsp, 40
    call __dbase_malloc
    add rsp, 40
    test rax, rax
    jz @track_done
    mov r11, qword ptr [__dbase_exception_object_ptr]
    mov qword ptr [rax], r11
    mov r11, qword ptr [__dbase_exception_objects_head]
    mov qword ptr [rax+8], r11
    mov qword ptr [__dbase_exception_objects_head], rax
@track_done:
    mov rcx, qword ptr [__dbase_exception_cstr_ptr]
    sub rsp, 40
    call __dbase_exc_free
    add rsp, 40
    mov qword ptr [__dbase_exception_cstr_ptr], 0
    ret
""".strip().splitlines()

def _exception_descriptor(body, name, bits):
    """Match every instruction; only zero-argument and null-owner factories."""
    factory = [x.split()[1] for x in body if re.fullmatch(r'call __dbase_cls_\w+_create', x)]
    if len(factory) != 1:
        return None
    factory = factory[0]
    local = re.compile(re.escape(name) + r'_(oom|no_object|message_ready|track_done)_\d+')
    normalized = [local.sub(lambda m: '@'+m[1],x).replace(factory,'@factory') for x in body]
    expected = [x.strip() for x in (_EXCEPTION32 if bits == 32 else _EXCEPTION64)]
    if normalized == expected:
        return factory, False
    k = expected.index('call @factory')
    if bits == 32:
        expected[k:k+1] = ['push 0','call @factory','add esp, 4']
    else:
        expected.insert(k-1,'xor ecx, ecx')
    if normalized == expected:
        return factory, True
    return None


def externalize_runtime_helpers(assembly: str) -> tuple[str, int]:
    rows = assembly.splitlines(keepends=True)
    code = [r.split(';',1)[0].strip().casefold() for r in rows]
    arch = [x for x in code if x in ('bits 32','bits 64')]
    if len(arch) != 1 or any(x.startswith('%') and not _LINE.fullmatch(rows[i].rstrip('\r\n')) for i,x in enumerate(code)):
        return assembly, 0
    bits = int(arch[0][-2:]); word = 'dd' if bits == 32 else 'dq'
    newline = '\r\n' if '\r\n' in assembly else '\n'
    refs = Counter(w for x in code for w in _WORD.findall(x))
    defined = {x[:-1] for x in code if x.endswith(':')}
    deleted = set(); replacements = {}; data = []; imports = []; saved = 0
    # Skip a unit with user-defined collisions; keep original imports on conflict.
    if any(refs[x.casefold()] for x in (WRITE, MATERIALIZE)):
        return assembly, 0
    def replace(i, lines):
        replacements[i] = ''.join('    '+x+newline for x in lines)
    def descriptor(name, fields):
        data.extend([f'    align {bits//8}',name+':']+[f'    {word} {x}' for x in fields])
    def remove_helper(i, j):
        deleted.update(range(i,j+1))
        # The outliner appends each helper in its own .text section. Keep the
        # section directive if it also contains later unrelated instructions.
        if i >= 2 and code[i-1] == 'section .text' and rows[i-2].strip().startswith('; Stage 714 / O3: shared'):
            nextrow = next((x for x in code[j+1:] if x and not x.startswith('%line ')), '')
            if not nextrow or nextrow.startswith('section '):
                deleted.update((i-2,i-1))
    for i, x in enumerate(code):
        if x != H+':' and not (x.endswith(':') and EXC.fullmatch(x[:-1])):
            continue
        name=x[:-1]
        if i < 2 or code[i-1] != 'section .text' or not rows[i-2].strip().startswith('; Stage 714 / O3: shared'):
            continue
        # Require contiguous generated body, with no external entry to its
        # internal labels, no global/export aliases and no non-call uses.
        j=i+1
        while j<len(code) and code[j]!='ret':
            if code[j].startswith(('section ','global ','entry ','export ','import ','%')):
                break
            j+=1
        if j>=len(code) or code[j]!='ret':
            continue
        # Output has two RETs. Its exact full body comes from Stage 714.
        if name == H:
            template=[s.strip().casefold() for s in _helper(bits)[2:]]
            j=i+len(template)-1
            if code[i:j+1]!=template:
                continue
        body=code[i:j+1]
        local=Counter(w for row in body for w in _WORD.findall(row))
        labels=[r[:-1] for r in body if r.endswith(':')]
        if len(set(labels))!=len(labels) or any(refs[l]!=local[l] for l in labels[1:]):
            continue
        calls=[k for k,r in enumerate(code) if r=='call '+name and not i<=k<=j]
        if not calls or refs[name]!=local[name]+len(calls):
            continue
        if name==H:
            state='__dbase_o2_output_state'
            fields=['__dbase_output_debug_override','__dbase_output_format_screen','__dbase_output_debug_visible']
            if not all(f in defined for f in fields):
                continue
            if state in defined:
                k=code.index(state+':')
                if code[k+1:k+4]!=[word+' '+f for f in fields]:
                    continue
            else:
                state='__dbase_o3_indirect_state'
                if refs[state]:
                    continue
            # Only the compiler's exact call sites, so adding a third argument
            # cannot overwrite live registers or alter a foreign stack frame.
            if bits==32:
                if not all(k>=2 and k+1<len(code) and re.fullmatch(r'push __dbase_\w+',code[k-2]) and re.fullmatch(r'push __dbase_\w+',code[k-1]) and code[k+1]=='add esp, 8' for k in calls):
                    continue
                for k in calls:
                    # Push the state BEFORE the two existing pointer arguments.
                    replace(k-2,[f'push {state}',rows[k-2].strip()])
                    replace(k,[f'call {WRITE}']); replace(k+1,['add esp, 12'])
            else:
                if not all(k>=3 and k+1<len(code) and re.fullmatch(r'mov rcx, __dbase_\w+',code[k-3]) and re.fullmatch(r'mov rdx, __dbase_\w+',code[k-2]) and code[k-1]=='sub rsp, 40' and code[k+1]=='add rsp, 40' for k in calls):
                    continue
                for k in calls:
                    replace(k,[f'mov r8, {state}',f'call {WRITE}'])
            if state not in defined:
                descriptor(state,fields)
            imports.append(WRITE)
        else:
            match=_exception_descriptor(body[1:],name,bits)
            if not match:
                continue
            factory,owner=match
            state=name+'_bindings'
            fields=['__dbase_exception_message_ptr','__dbase_exception_message_len','__dbase_exception_cstr_ptr','__dbase_exception_object_ptr','__dbase_exception_objects_head',
                    '__dbase_malloc','__dbase_exc_free','__dbase_memcpy','__dbase_exc_strlenA',
                    '0' if owner else factory, factory if owner else '0',
                    '__dbase_cls_exception_set_message','__dbase_cls_exception_get_message']
            if refs[state] or not all(f in defined for f in fields[:5]+[factory]+fields[-2:]):
                continue
            # PE64 imports use native Win64 thunk aliases, not Pascal adapters.
            wanted={'__dbase_malloc':('msvcrt.dll','malloc'),'__dbase_exc_free':('msvcrt.dll','free'),'__dbase_memcpy':('msvcrt.dll','memcpy'),'__dbase_exc_strlena':('kernel32.dll','lstrlena')}
            if not all(f'import {n}, "{dll}", "{fn}"' in code for n,(dll,fn) in wanted.items()):
                continue
            if bits==64 and not all(k>0 and k+1<len(code) and code[k-1]=='sub rsp, 40' and code[k+1]=='add rsp, 40' for k in calls):
                continue
            for k in calls:
                replace(k,[f'push {state}',f'call {MATERIALIZE}','add esp, 4'] if bits==32 else [f'mov rcx, {state}',f'call {MATERIALIZE}'])
            descriptor(state,fields)
            if MATERIALIZE not in imports:
                imports.append(MATERIALIZE)
        saved+=sum(not r.endswith(':') for r in body)-len(calls)*(1 if name==H or bits==64 else 2)
        remove_helper(i,j)
    if not deleted:
        return assembly,0
    # Remove only the original runtime imports that disappeared with the
    # helper. Account for all remaining instructions and data references.
    remaining=Counter(w for k,row in enumerate(code) if k not in deleted and k not in replacements for w in _WORD.findall(row))
    remaining.update(w for row in replacements.values() for w in _WORD.findall(row.casefold()))
    remaining.update(w for row in data for w in _WORD.findall(row.casefold()))
    for k,row in enumerate(code):
        match=re.fullmatch(r'import (dbaseqtappenddebug|dbaseconsolewrite|dbaseqtsetdebugvisible), "libd64_qt5.dll", "\1"',row)
        if match and remaining[match[1]]==2: # import alias + member only
            deleted.add(k)
    result=_compact_rows(rows,replacements,deleted,newline)
    additions=['; Stage 715 / O3: runtime DLL bindings']
    if data:
        additions+=['section .data']+data
    additions += [f'import {n}, "libd64_qt5.dll", "{n}"' for n in imports]
    return result.rstrip('\r\n')+newline+newline.join(additions)+newline,max(0,saved)
