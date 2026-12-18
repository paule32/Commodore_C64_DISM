%include "String.generated.pe32.extern.inc"
%line 42
%line 46
%line 60
%line 69
%line 75
bits 32


%line 78
section .text


__dbase_raise_exception:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    test eax, eax
    jnz __dbase_method_throw_text_30
    mov eax, __dbase_cls_empty
__dbase_method_throw_text_30:
    mov dword ptr [__dbase_exception_message_ptr], eax
    push eax
    call __dbase_exc_strlenA
    mov dword ptr [__dbase_exception_message_len], eax
    mov dword ptr [__dbase_exception_class_ptr], __dbase_native_throw_class_exception
    mov dword ptr [__dbase_exception_class_len], 9
    mov dword ptr [__dbase_exception_id], 2
    mov dword ptr [__dbase_exception_code], 0
    mov dword ptr [__dbase_exception_object_ptr], 0
    mov ecx, dword ptr [__dbase_exception_message_len]
    inc ecx
    push ecx
    call __dbase_malloc
    add esp, 4
    mov dword ptr [__dbase_exception_cstr_ptr], eax
    test eax, eax
    je __dbase_exception_oom_31
    push dword ptr [__dbase_exception_message_len]
    push dword ptr [__dbase_exception_message_ptr]
    push eax
    call __dbase_memcpy
    add esp, 12
    mov edx, dword ptr [__dbase_exception_cstr_ptr]
    mov eax, dword ptr [__dbase_exception_message_len]
    mov byte ptr [edx+eax], 0
__dbase_exception_oom_31:
    call __dbase_cls_exception_create
    mov dword ptr [__dbase_exception_object_ptr], eax
    cmp dword ptr [__dbase_exception_object_ptr], 0
    je __dbase_exception_no_object_32
    push dword ptr [__dbase_exception_cstr_ptr]
    push dword ptr [__dbase_exception_object_ptr]
    call __dbase_cls_exception_set_message
    add esp, 8
__dbase_exception_no_object_32:
    cmp dword ptr [__dbase_exception_object_ptr], 0
    je __dbase_exception_message_ready_33
    push dword ptr [__dbase_exception_object_ptr]
    call __dbase_cls_exception_get_message
    add esp, 4
    test eax, eax
    jz __dbase_exception_message_ready_33
    mov dword ptr [__dbase_exception_message_ptr], eax
    push eax
    call __dbase_exc_strlenA
    mov dword ptr [__dbase_exception_message_len], eax
__dbase_exception_message_ready_33:
    cmp dword ptr [__dbase_exception_object_ptr], 0
    je __dbase_exception_track_done_34
    push 8
    call __dbase_malloc
    add esp, 4
    test eax, eax
    jz __dbase_exception_track_done_34
    mov ecx, dword ptr [__dbase_exception_object_ptr]
    mov dword ptr [eax], ecx
    mov ecx, dword ptr [__dbase_exception_objects_head]
    mov dword ptr [eax+4], ecx
    mov dword ptr [__dbase_exception_objects_head], eax
__dbase_exception_track_done_34:
    push dword ptr [__dbase_exception_cstr_ptr]
    call __dbase_exc_free
    add esp, 4
    mov dword ptr [__dbase_exception_cstr_ptr], 0
    mov esp, ebp
    pop ebp
    ret
%line 407
; Stage 602: dBASE source methods / JitVmt C ABI
__dbase_cls_tobject___ini__:
    ret
__dbase_cls_tobject___del__:
    ret
__dbase_cls_tobject_free:
    push dword ptr [esp+4]
    call __dbase_obj_jit_object_free
    add esp, 4
    ret
__dbase_cls_tobject_freeinstance:
    push dword ptr [esp+4]
    call __dbase_obj_jit_object_instance_free
    add esp, 4
    ret
__dbase_cls_tobject_classtype:
    push dword ptr [esp+4]
    call __dbase_obj_jit_object_class_type
    add esp, 4
    ret
__dbase_cls_tobject_classparent:
    push dword ptr [esp+4]
    call __dbase_obj_jit_object_class_type
    add esp, 4
    push eax
    call __dbase_obj_jit_class_parent
    add esp, 4
    ret
__dbase_cls_tobject_classnameaddress:
    push dword ptr [esp+4]
    call __dbase_obj_jit_object_class_type
    add esp, 4
    push eax
    call __dbase_obj_jit_class_name
    add esp, 4
    ret
__dbase_cls_tobject_classname:
    push dword ptr [esp+4]
    call __dbase_obj_jit_object_class_type
    add esp, 4
    push eax
    call __dbase_obj_jit_class_name
    add esp, 4
    ret
__dbase_cls_tobject_instancesize:
    push dword ptr [esp+4]
    call __dbase_obj_jit_object_class_type
    add esp, 4
    push eax
    call __dbase_obj_jit_class_instance_size
    add esp, 4
    ret
__dbase_cls_tobject_inheritsfrom:
    push dword ptr [esp+8]
    push dword ptr [esp+8]
    call __dbase_obj_jit_inherits_from_object
    add esp, 8
    ret
__dbase_cls_tstring___ini__:
    push ebp
    mov ebp, esp
    sub esp, 28
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_cls_tobject___ini__
    add esp, 4
    cmp dword ptr [__dbase_exception_id], 0
    jne __dbase_cls_tstring___ini___source_end
%line 476
__dbase_cls_tstring___ini___exception_clear_1:
    mov eax, dword ptr [ebp+16]
    cmp eax, 2
    je __dbase_cls_tstring___ini___type_yes_4
    cmp eax, 3
    je __dbase_cls_tstring___ini___type_yes_4
    xor eax, eax
    jmp __dbase_cls_tstring___ini___type_done_5
__dbase_cls_tstring___ini___type_yes_4:
    mov eax, 1
__dbase_cls_tstring___ini___type_done_5:
    test eax, eax
    sete al
    movzx eax, al
    test eax, eax
    jz __dbase_cls_tstring___ini___else_2
    mov eax, __dbase_cls_tstring___ini___string_0
    push eax
    call __dbase_raise_exception
    add esp, 4
    jmp __dbase_cls_tstring___ini___source_end
%line 498
__dbase_cls_tstring___ini___else_2:
    mov eax, __dbase_cls_tstring___ini___string_2
    push eax
    mov eax, dword ptr [ebp+12]
    cmp dword ptr [ebp+16], 2
    je __dbase_cls_tstring___ini___typed_ctor_arg_ok_8
    cmp dword ptr [ebp+16], 3
    je __dbase_cls_tstring___ini___typed_ctor_arg_ok_8
    mov eax, __dbase_cls_empty
__dbase_cls_tstring___ini___typed_ctor_arg_ok_8:
    push eax
    call __dbase_cls_strcmp
    push eax
    pop eax
    add esp, 8
    test eax, eax
    sete al
    movzx eax, al
    test eax, eax
    jz __dbase_cls_tstring___ini___else_6
    mov eax, 1
    push eax
    mov eax, dword ptr [ebp+8]
    mov edx, eax
    pop eax
    mov dword ptr [edx+4], eax
    mov eax, __dbase_cls_tstring___ini___string_4
    push __dbase_cls_empty
    push __dbase_cls_empty
    push eax
    call __dbase_cls_concat3
    add esp, 12
    push eax
    mov eax, dword ptr [ebp+8]
    mov edx, eax
    pop eax
    cmp dword ptr [edx+16], 0
    je __dbase_cls_tstring___ini___skip_free_9
    push eax
    push edx
    push dword ptr [edx+12]
    call __dbase_cls_api_LocalFree
    pop edx
    pop eax
__dbase_cls_tstring___ini___skip_free_9:
    mov dword ptr [edx+12], eax
    mov dword ptr [edx+16], 1
    jmp __dbase_cls_tstring___ini___endif_7
__dbase_cls_tstring___ini___else_6:
    mov eax, dword ptr [ebp+12]
    cmp dword ptr [ebp+16], 2
    je __dbase_cls_tstring___ini___typed_ctor_arg_ok_10
    cmp dword ptr [ebp+16], 3
    je __dbase_cls_tstring___ini___typed_ctor_arg_ok_10
    mov eax, __dbase_cls_empty
__dbase_cls_tstring___ini___typed_ctor_arg_ok_10:
    push __dbase_cls_empty
    push __dbase_cls_empty
    push eax
    call __dbase_cls_concat3
    add esp, 12
    push eax
    mov eax, dword ptr [ebp+8]
    mov edx, eax
    pop eax
    cmp dword ptr [edx+16], 0
    je __dbase_cls_tstring___ini___skip_free_11
    push eax
    push edx
    push dword ptr [edx+12]
    call __dbase_cls_api_LocalFree
    pop edx
    pop eax
__dbase_cls_tstring___ini___skip_free_11:
    mov dword ptr [edx+12], eax
    mov dword ptr [edx+16], 1
    mov eax, dword ptr [ebp+12]
    cmp dword ptr [ebp+16], 2
    je __dbase_cls_tstring___ini___typed_ctor_arg_ok_12
    cmp dword ptr [ebp+16], 3
    je __dbase_cls_tstring___ini___typed_ctor_arg_ok_12
    mov eax, __dbase_cls_empty
__dbase_cls_tstring___ini___typed_ctor_arg_ok_12:
    push eax
    call __dbase_cls_strlen
    push eax
    pop eax
    add esp, 4
    push eax
    mov eax, dword ptr [ebp+8]
    mov edx, eax
    pop eax
    mov dword ptr [edx+4], eax
__dbase_cls_tstring___ini___endif_7:
%line 593
__dbase_cls_tstring___ini___source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tstring___del__:
    push ebp
    mov ebp, esp
    sub esp, 28
    xor eax, eax
    push eax
    mov eax, dword ptr [ebp+8]
    mov edx, eax
    pop eax
    mov dword ptr [edx+4], eax
    mov eax, __dbase_cls_tstring___del___string_0
    push __dbase_cls_empty
    push __dbase_cls_empty
    push eax
    call __dbase_cls_concat3
    add esp, 12
    push eax
    mov eax, dword ptr [ebp+8]
    mov edx, eax
    pop eax
    cmp dword ptr [edx+16], 0
    je __dbase_cls_tstring___del___skip_free_1
    push eax
    push edx
    push dword ptr [edx+12]
    call __dbase_cls_api_LocalFree
    pop edx
    pop eax
__dbase_cls_tstring___del___skip_free_1:
    mov dword ptr [edx+12], eax
    mov dword ptr [edx+16], 1
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_cls_tobject___del__
    add esp, 4
    cmp dword ptr [__dbase_exception_id], 0
    jne __dbase_cls_tstring___del___source_end
%line 635
__dbase_cls_tstring___del___exception_clear_2:
%line 637
__dbase_cls_tstring___del___source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tstring_fields_init:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    mov edx, __dbase_cls_tstring_default_string
    mov dword ptr [eax+12], edx
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tstring_fields_done:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    cmp dword ptr [eax+16], 0
    je __dbase_cls_tstring_fields_done_string_skip
    push dword ptr [eax+12]
    call __dbase_cls_api_LocalFree
__dbase_cls_tstring_fields_done_string_skip:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tstring_get_length:
    mov eax, dword ptr [esp+4]
    mov eax, dword ptr [eax+4]
    ret
__dbase_cls_tstring_set_length:
    mov eax, dword ptr [esp+4]
    mov edx, dword ptr [esp+8]
    mov dword ptr [eax+4], edx
    ret
__dbase_cls_tstring_get_string:
    mov eax, dword ptr [esp+4]
    mov eax, dword ptr [eax+12]
    ret
__dbase_cls_tstring_set_string:
    push ebp
    mov ebp, esp
    push ebx
    push __dbase_cls_empty
    push __dbase_cls_empty
    push dword ptr [ebp+12]
    call __dbase_cls_concat3
    add esp, 12
    mov ebx, eax
    mov eax, dword ptr [ebp+8]
    cmp dword ptr [eax+16], 0
    je __dbase_cls_tstring_set_string_store
    push dword ptr [eax+12]
    call __dbase_cls_api_LocalFree
__dbase_cls_tstring_set_string_store:
    mov eax, dword ptr [ebp+8]
    mov dword ptr [eax+12], ebx
    mov dword ptr [eax+16], 1
    pop ebx
    mov esp, ebp
    pop ebp
    ret
global __dbase_cls_tstring_create
__dbase_cls_tstring_create:
    push ebp
    mov ebp, esp
    push ebx
    push __dbase_vmt_tstring
    call __dbase_obj_jit_object_instance_new
    add esp, 4
    mov ebx, eax
    test eax, eax
    jz __dbase_cls_tstring_create_done
    push dword ptr [ebp+12]
    push dword ptr [ebp+8]
    push ebx
    call __dbase_cls_tstring___ini__
    add esp, 12
__dbase_cls_tstring_create_done:
    mov eax, ebx
    pop ebx
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_exception_fields_init:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    mov edx, __dbase_cls_exception_default_message
    mov dword ptr [eax+4], edx
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_exception_fields_done:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    cmp dword ptr [eax+8], 0
    je __dbase_cls_exception_fields_done_message_skip
    push dword ptr [eax+4]
    call __dbase_cls_api_LocalFree
__dbase_cls_exception_fields_done_message_skip:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_exception_get_message:
    mov eax, dword ptr [esp+4]
    mov eax, dword ptr [eax+4]
    ret
__dbase_cls_exception_set_message:
    push ebp
    mov ebp, esp
    push ebx
    push __dbase_cls_empty
    push __dbase_cls_empty
    push dword ptr [ebp+12]
    call __dbase_cls_concat3
    add esp, 12
    mov ebx, eax
    mov eax, dword ptr [ebp+8]
    cmp dword ptr [eax+8], 0
    je __dbase_cls_exception_set_message_store
    push dword ptr [eax+4]
    call __dbase_cls_api_LocalFree
__dbase_cls_exception_set_message_store:
    mov eax, dword ptr [ebp+8]
    mov dword ptr [eax+4], ebx
    mov dword ptr [eax+8], 1
    pop ebx
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_exception_get_code:
    mov eax, dword ptr [esp+4]
    mov eax, dword ptr [eax+12]
    ret
__dbase_cls_exception_set_code:
    mov eax, dword ptr [esp+4]
    mov edx, dword ptr [esp+8]
    mov dword ptr [eax+12], edx
    ret
global __dbase_cls_exception_create
__dbase_cls_exception_create:
    push __dbase_vmt_exception
    call __dbase_obj_jit_object_instance_new
    add esp, 4
    ret
__dbase_cls_dbexception_fields_init:
    push ebp
    mov ebp, esp
    push dword ptr [ebp+8]
    call __dbase_cls_exception_fields_init
    add esp, 4
    mov eax, dword ptr [ebp+8]
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_dbexception_fields_done:
    push ebp
    mov ebp, esp
    push dword ptr [ebp+8]
    call __dbase_cls_exception_fields_done
    add esp, 4
    mov esp, ebp
    pop ebp
    ret
global __dbase_cls_dbexception_create
__dbase_cls_dbexception_create:
    push __dbase_vmt_dbexception
    call __dbase_obj_jit_object_instance_new
    add esp, 4
    ret
__dbase_cls_win32exception_fields_init:
    push ebp
    mov ebp, esp
    push dword ptr [ebp+8]
    call __dbase_cls_exception_fields_init
    add esp, 4
    mov eax, dword ptr [ebp+8]
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_win32exception_fields_done:
    push ebp
    mov ebp, esp
    push dword ptr [ebp+8]
    call __dbase_cls_exception_fields_done
    add esp, 4
    mov esp, ebp
    pop ebp
    ret
global __dbase_cls_win32exception_create
__dbase_cls_win32exception_create:
    push __dbase_vmt_win32exception
    call __dbase_obj_jit_object_instance_new
    add esp, 4
    ret
__dbase_cls_win32fileexception_fields_init:
    push ebp
    mov ebp, esp
    push dword ptr [ebp+8]
    call __dbase_cls_win32exception_fields_init
    add esp, 4
    mov eax, dword ptr [ebp+8]
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_win32fileexception_fields_done:
    push ebp
    mov ebp, esp
    push dword ptr [ebp+8]
    call __dbase_cls_win32exception_fields_done
    add esp, 4
    mov esp, ebp
    pop ebp
    ret
global __dbase_cls_win32fileexception_create
__dbase_cls_win32fileexception_create:
    push __dbase_vmt_win32fileexception
    call __dbase_obj_jit_object_instance_new
    add esp, 4
    ret
__dbase_cls_concat3:
    push ebp
    mov ebp, esp
    push ebx
    push esi
    push edi
    mov esi, dword ptr [ebp+8]
    mov edi, dword ptr [ebp+12]
    mov edx, dword ptr [ebp+16]
    test esi, esi
    jnz __dbase_cls_concat3_first
    mov esi, __dbase_cls_empty
__dbase_cls_concat3_first:
    test edi, edi
    jnz __dbase_cls_concat3_second
    mov edi, __dbase_cls_empty
__dbase_cls_concat3_second:
    test edx, edx
    jnz __dbase_cls_concat3_third
    mov edx, __dbase_cls_empty
__dbase_cls_concat3_third:
    push edx
    push esi
    call __dbase_cls_api_lstrlenA
    mov ebx, eax
    push edi
    call __dbase_cls_api_lstrlenA
    add ebx, eax
    push dword ptr [esp]
    call __dbase_cls_api_lstrlenA
    add ebx, eax
    add ebx, 1
    push ebx
    push 64
    call __dbase_cls_api_LocalAlloc
    mov ebx, eax
    test eax, eax
    jz __dbase_cls_concat3_done
    push esi
    push ebx
    call __dbase_cls_api_lstrcpyA
    push edi
    push ebx
    call __dbase_cls_api_lstrcatA
    push dword ptr [esp]
    push ebx
    call __dbase_cls_api_lstrcatA
__dbase_cls_concat3_done:
    add esp, 4
    mov eax, ebx
    pop edi
    pop esi
    pop ebx
    mov esp, ebp
    pop ebp
    ret
%line 954
__dbase_cls_strlen:
    mov ecx, dword ptr [esp+4]
    xor eax, eax
    test ecx, ecx
    jz __dbase_cls_strlen_end
__dbase_cls_strlen_scan:
    cmp byte ptr [ecx+eax], 0
    je __dbase_cls_strlen_end
    inc eax
    jmp __dbase_cls_strlen_scan
__dbase_cls_strlen_end:
    ret
__dbase_cls_strcmp:
    push ebx
    mov ecx, dword ptr [esp+8]
    mov edx, dword ptr [esp+12]
    test ecx, ecx
    jnz __dbase_cls_strcmp_left
    mov ecx, __dbase_cls_empty
__dbase_cls_strcmp_left:
    test edx, edx
    jnz __dbase_cls_strcmp_scan
    mov edx, __dbase_cls_empty
__dbase_cls_strcmp_scan:
    movzx eax, byte ptr [ecx]
    movzx ebx, byte ptr [edx]
    sub eax, ebx
    jnz __dbase_cls_strcmp_end
    test ebx, ebx
    jz __dbase_cls_strcmp_end
    inc ecx
    inc edx
    jmp __dbase_cls_strcmp_scan
__dbase_cls_strcmp_end:
    pop ebx
    ret
global __dbase_cls_tobject_create
__dbase_cls_tobject_create:
    push __dbase_vmt_tobject
    call __dbase_obj_jit_object_instance_new
    add esp, 4
    ret

; Stage 679: O3 runtime ABI import guard
__dbase_o3_abi_guard:
    call __dbase_o3_default_vmt_abi
    ret
%line 997
section .data
; Stage 600: JitVmt headers: parent, name, instance_size, init, finalize, destroy
__dbase_cls_tstring___ini___string_0:
    db 83, 116, 114, 105, 110, 103, 32, 101, 114, 119, 97, 114, 116, 101, 116, 0
__dbase_cls_tstring___ini___string_2:
    db 0
__dbase_cls_tstring___ini___string_4:
    db 0
__dbase_cls_tstring___del___string_0:
    db 0
__dbase_cls_tstring_default_string:
    db 0
__dbase_cls_exception_default_message:
    db 69, 114, 114, 111, 114, 46, 0
__dbase_cls_empty:
    db 0
; Stage 679: TObject builtin virtual methods; DLL fallback safe
; Stage 670: shared VMT method tables
    ; O3: TObject Standardtabelle liegt in libd64_qt5.dll
%line 1025
global __dbase_vmt_tobject
__dbase_vmt_tobject:
    dd 0
    dd __dbase_vmt_tobject_name
    dd 0x80000004
    dd __dbase_cls_tobject___ini__
    dd 0
    dd 0
__dbase_vmt_tobject_name:
    db 84, 79, 98, 106, 101, 99, 116, 0
__dbase_class_methods_1:
    dd __dbase_cls_tstring___del__
    dd __dbase_cls_tobject_free
    dd __dbase_cls_tobject_freeinstance
    dd __dbase_cls_tobject_classtype
    dd __dbase_cls_tobject_classparent
    dd __dbase_cls_tobject_classnameaddress
    dd __dbase_cls_tobject_classname
    dd __dbase_cls_tobject_instancesize
    dd __dbase_cls_tobject_inheritsfrom
global __dbase_vmt_tstring
__dbase_vmt_tstring:
    dd __dbase_vmt_tobject
    dd __dbase_vmt_tstring_name
    dd 0x80000014
    dd __dbase_cls_tstring_fields_init
    dd __dbase_cls_tstring_fields_done
    dd __dbase_class_methods_1
__dbase_vmt_tstring_name:
    db 84, 83, 116, 114, 105, 110, 103, 0
global __dbase_vmt_exception
__dbase_vmt_exception:
    dd __dbase_vmt_tobject
    dd __dbase_vmt_exception_name
    dd 0x80000014
    dd __dbase_cls_exception_fields_init
    dd __dbase_cls_exception_fields_done
    dd 0
__dbase_vmt_exception_name:
    db 69, 120, 99, 101, 112, 116, 105, 111, 110, 0
global __dbase_vmt_dbexception
__dbase_vmt_dbexception:
    dd __dbase_vmt_exception
    dd __dbase_vmt_dbexception_name
    dd 0x80000014
    dd __dbase_cls_dbexception_fields_init
    dd __dbase_cls_dbexception_fields_done
    dd 0
__dbase_vmt_dbexception_name:
    db 68, 98, 69, 120, 99, 101, 112, 116, 105, 111, 110, 0
global __dbase_vmt_win32exception
__dbase_vmt_win32exception:
    dd __dbase_vmt_exception
    dd __dbase_vmt_win32exception_name
    dd 0x80000014
    dd __dbase_cls_win32exception_fields_init
    dd __dbase_cls_win32exception_fields_done
    dd 0
__dbase_vmt_win32exception_name:
    db 87, 105, 110, 51, 50, 69, 120, 99, 101, 112, 116, 105, 111, 110, 0
global __dbase_vmt_win32fileexception
__dbase_vmt_win32fileexception:
    dd __dbase_vmt_win32exception
    dd __dbase_vmt_win32fileexception_name
    dd 0x80000014
    dd __dbase_cls_win32fileexception_fields_init
    dd __dbase_cls_win32fileexception_fields_done
    dd 0
__dbase_vmt_win32fileexception_name:
    db 87, 105, 110, 51, 50, 70, 105, 108, 101, 69, 120, 99, 101, 112, 116, 105, 111, 110, 0
__dbase_native_throw_class_exception:
    db 69, 120, 99, 101, 112, 116, 105, 111, 110, 0
%line 1103

%line 1113
__dbase_output_format_screen:
    dd 1
__dbase_output_debug_override:
    dd -1
__dbase_workstation_lazy_console_marker:
    db 68, 54, 52, 68, 66, 65, 83, 69, 95, 76, 65, 90, 89, 95, 67, 79, 78, 83, 79, 76, 69, 95, 86, 49, 0

section .bss

__dbase_ffi_return:
    resq 1
__dbase_temp_number:
    resd 1
__dbase_temp_number_hi:
    resd 1
__dbase_int_cw:
    resw 1
__dbase_int_cw_trunc:
    resw 1
__dbase_call_number:
    resq 1
__dbase_format_buffer:
    resd 1
__dbase_exit_code:
    resd 1
__dbase_output_debug_visible:
    resd 1
__dbase_console_number_len:
    resd 1
__dbase_exception_id:
    resd 1
__dbase_exception_code:
    resd 1
__dbase_exception_message_type:
    resd 1
__dbase_exception_message_num:
    resq 1
__dbase_exception_message_ptr:
    resd 1
__dbase_exception_message_len:
    resd 1
__dbase_exception_class_type:
    resd 1
__dbase_exception_class_num:
    resq 1
__dbase_exception_class_ptr:
    resd 1
__dbase_exception_class_len:
    resd 1
__dbase_exception_object_type:
    resd 1
__dbase_exception_object_num:
    resq 1
__dbase_exception_object_ptr:
    resd 1
__dbase_exception_object_len:
    resd 1
__dbase_exception_cstr_type:
    resd 1
__dbase_exception_cstr_num:
    resq 1
__dbase_exception_cstr_ptr:
    resd 1
__dbase_exception_cstr_len:
    resd 1
__dbase_exception_objects_head:
    resd 1
