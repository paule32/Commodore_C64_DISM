"""ANSI (CP1252) native CLASS string helpers. Owned substring uses LocalAlloc."""


def _all_helpers(is64):
    # Private cdecl/Win64 ABI, all nonvolatile registers preserved.
    if is64:
        return [
            '__dbase_cls_strlen:',
            '    xor eax, eax', '    test rcx, rcx', '    jz __dbase_cls_strlen_end',
            '__dbase_cls_strlen_scan:', '    cmp byte ptr [rcx+rax], 0', '    je __dbase_cls_strlen_end',
            '    inc rax', '    jmp __dbase_cls_strlen_scan', '__dbase_cls_strlen_end:', '    ret',
            '__dbase_cls_strcmp:',
            '    test rcx, rcx', '    jnz __dbase_cls_strcmp_left', '    mov rcx, __dbase_cls_empty', '__dbase_cls_strcmp_left:',
            '    test rdx, rdx', '    jnz __dbase_cls_strcmp_scan', '    mov rdx, __dbase_cls_empty',
            '__dbase_cls_strcmp_scan:', '    movzx eax, byte ptr [rcx]', '    movzx r8d, byte ptr [rdx]', '    sub eax, r8d',
            '    jnz __dbase_cls_strcmp_end', '    test r8d, r8d', '    jz __dbase_cls_strcmp_end',
            '    inc rcx', '    inc rdx', '    jmp __dbase_cls_strcmp_scan', '__dbase_cls_strcmp_end:', '    ret',
            '__dbase_cls_substring:', '    push rbp', '    mov rbp, rsp', '    sub rsp, 64',
            '    mov qword ptr [rbp-8], rcx', '    mov qword ptr [rbp-16], rdx', '    mov qword ptr [rbp-24], r8',
            '    call __dbase_cls_strlen',
            '    mov rdx, qword ptr [rbp-16]', '    cmp rdx, 1', '    jge __dbase_cls_substring_start', '    mov edx, 1',
            '__dbase_cls_substring_start:', '    dec rdx', '    cmp rdx, rax', '    jae __dbase_cls_substring_empty',
            '    sub rax, rdx', '    add qword ptr [rbp-8], rdx', '    mov r8, qword ptr [rbp-24]',
            '    test r8, r8', '    jle __dbase_cls_substring_empty', '    cmp r8, rax', '    jae __dbase_cls_substring_size', '    mov rax, r8', '    jmp __dbase_cls_substring_size',
            '__dbase_cls_substring_empty:', '    xor eax, eax', '__dbase_cls_substring_size:',
            '    mov qword ptr [rbp-24], rax', '    lea rdx, [rax+1]', '    mov ecx, 64', '    call __dbase_cls_api_LocalAlloc',
            '    test rax, rax', '    jz __dbase_cls_substring_done', '    mov rcx, qword ptr [rbp-8]', '    mov rdx, qword ptr [rbp-24]', '    xor r8d, r8d',
            '__dbase_cls_substring_copy:', '    cmp r8, rdx', '    jae __dbase_cls_substring_zero', '    mov r9b, byte ptr [rcx+r8]', '    mov byte ptr [rax+r8], r9b', '    inc r8', '    jmp __dbase_cls_substring_copy',
            '__dbase_cls_substring_zero:', '    mov byte ptr [rax+r8], 0', '__dbase_cls_substring_done:', '    mov rsp, rbp', '    pop rbp', '    ret',
        ]
    return [
        '__dbase_cls_strlen:', '    mov ecx, dword ptr [esp+4]', '    xor eax, eax', '    test ecx, ecx', '    jz __dbase_cls_strlen_end',
        '__dbase_cls_strlen_scan:', '    cmp byte ptr [ecx+eax], 0', '    je __dbase_cls_strlen_end', '    inc eax', '    jmp __dbase_cls_strlen_scan', '__dbase_cls_strlen_end:', '    ret',
        '__dbase_cls_strcmp:', '    push ebx', '    mov ecx, dword ptr [esp+8]', '    mov edx, dword ptr [esp+12]',
        '    test ecx, ecx', '    jnz __dbase_cls_strcmp_left', '    mov ecx, __dbase_cls_empty', '__dbase_cls_strcmp_left:',
        '    test edx, edx', '    jnz __dbase_cls_strcmp_scan', '    mov edx, __dbase_cls_empty',
        '__dbase_cls_strcmp_scan:', '    movzx eax, byte ptr [ecx]', '    movzx ebx, byte ptr [edx]', '    sub eax, ebx',
        '    jnz __dbase_cls_strcmp_end', '    test ebx, ebx', '    jz __dbase_cls_strcmp_end', '    inc ecx', '    inc edx', '    jmp __dbase_cls_strcmp_scan', '__dbase_cls_strcmp_end:', '    pop ebx', '    ret',
        '__dbase_cls_substring:', '    push ebp', '    mov ebp, esp', '    push esi', '    push edi', '    push ebx',
        '    mov esi, dword ptr [ebp+8]', '    push esi', '    call __dbase_cls_strlen', '    add esp, 4',
        '    mov edx, dword ptr [ebp+12]', '    cmp edx, 1', '    jge __dbase_cls_substring_start', '    mov edx, 1',
        '__dbase_cls_substring_start:', '    dec edx', '    cmp edx, eax', '    jae __dbase_cls_substring_empty', '    sub eax, edx', '    add esi, edx',
        '    mov ebx, dword ptr [ebp+16]', '    test ebx, ebx', '    jle __dbase_cls_substring_empty', '    cmp ebx, eax', '    jbe __dbase_cls_substring_size', '    mov ebx, eax', '    jmp __dbase_cls_substring_size',
        '__dbase_cls_substring_empty:', '    xor ebx, ebx', '__dbase_cls_substring_size:', '    lea eax, [ebx+1]', '    push eax', '    push 64', '    call __dbase_cls_api_LocalAlloc',
        '    test eax, eax', '    jz __dbase_cls_substring_done', '    mov edi, eax', '    xor ecx, ecx', '__dbase_cls_substring_copy:',
        '    cmp ecx, ebx', '    jae __dbase_cls_substring_zero', '    mov dl, byte ptr [esi+ecx]', '    mov byte ptr [edi+ecx], dl', '    inc ecx', '    jmp __dbase_cls_substring_copy',
        '__dbase_cls_substring_zero:', '    mov byte ptr [edi+ecx], 0', '__dbase_cls_substring_done:', '    pop ebx', '    pop edi', '    pop esi', '    mov esp, ebp', '    pop ebp', '    ret',
    ]


def native_string_helpers(is64, operations):
    needed = set(operations)
    if 'substring' in needed:
        needed.add('strlen')
    result = []
    enabled = False
    for line in _all_helpers(is64):
        for op in ('strlen', 'strcmp', 'substring'):
            if line == f'__dbase_cls_{op}:':
                enabled = op in needed
                break
        if enabled:
            result.append(line)
    return result
