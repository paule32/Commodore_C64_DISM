%include "App001.generated.pe32.extern.inc"
bits 32

%line 5
%line 11
%line 13
%line 18
%line 27
%line 43
%line 51
%line 53
%line 63
; __d64_dbase_startup_begin__
global _start
entry _start

%line 84
section .text

_start:
    push __dbase_format_buffer
    push 0
    push 0
    push 0
    push __dbase_text_0
    call DBaseQtRuntimeStartup
    add esp, 20
    test eax, eax
    jne __dbase_qt_init_ok_2
    push 1
    call ExitProcess
__dbase_qt_init_ok_2:
    push __dbase_o2_output_state
    call DBaseQtBindOutputState
    add esp, 4
    push 0
    call DBaseQtSetDebugVisible
    add esp, 4
    call DBaseQtEnsureDefaultMenu
    call DBaseQtShowWindow
    call DBaseQtProcessEvents
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    mov dword ptr [__dbase_output_debug_override], 1
    mov dword ptr [__dbase_output_debug_visible], 1
    push 1
    call DBaseQtSetDebugVisible
    add esp, 4
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    mov dword ptr [__dbase_output_format_screen], 1
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    fld qword ptr [__dbase_num_0]
    fistp dword ptr [__dbase_background_arg_11_num]
    fld qword ptr [__dbase_num_1]
    fistp dword ptr [__dbase_background_arg_12_num]
    fld qword ptr [__dbase_num_2]
    fistp dword ptr [__dbase_background_arg_13_num]
    push dword ptr [__dbase_background_arg_13_num]
    push dword ptr [__dbase_background_arg_12_num]
    push dword ptr [__dbase_background_arg_11_num]
    call DBaseQtFillBackground
    add esp, 12
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    xor eax, eax
    mov eax, __dbase_text_1
    mov dword ptr [__dbase_typed_ctor_arg_14_ptr], eax
    mov dword ptr [__dbase_typed_ctor_arg_14_len], 14
    mov dword ptr [__dbase_typed_ctor_arg_14_type], 2
    mov eax, dword ptr [__dbase_typed_ctor_arg_14_len]
    inc eax
    push eax
    call __dbase_malloc
    add esp, 4
    test eax, eax
    jnz __dbase_native_cstr_allocated_16
    push 8
    call ExitProcess
__dbase_native_cstr_allocated_16:
    mov dword ptr [__dbase_native_cstr_15_ptr], eax
    cmp dword ptr [__dbase_typed_ctor_arg_14_len], 0
    je __dbase_native_cstr_terminate_17
    push dword ptr [__dbase_typed_ctor_arg_14_len]
    push dword ptr [__dbase_typed_ctor_arg_14_ptr]
    push eax
    call __dbase_memcpy
    add esp, 12
__dbase_native_cstr_terminate_17:
    mov eax, dword ptr [__dbase_native_cstr_15_ptr]
    mov edx, dword ptr [__dbase_typed_ctor_arg_14_len]
    mov byte ptr [eax+edx], 0
    mov eax, dword ptr [__dbase_native_cstr_15_ptr]
    push dword ptr [__dbase_typed_ctor_arg_14_type]
    push eax
    call __dbase_cls_tstring_create
    add esp, 8
    mov dword ptr [__dbase_object_ostring], eax
    push dword ptr [__dbase_native_cstr_15_ptr]
    call __dbase_native_cstr_free
    add esp, 4
    mov dword ptr [__dbase_native_cstr_15_ptr], 0
    cmp dword ptr [__dbase_exception_id], 0
    je __dbase_exception_clear_18
    fninit
    jmp __dbase_catch_dispatch_8
__dbase_exception_clear_18:
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    cmp dword ptr [__dbase_object_ostring], 0
    je __dbase_native_field_null_20
    push dword ptr [__dbase_object_ostring]
    call __dbase_cls_tstring_get_string
    add esp, 4
    jmp __dbase_native_field_done_21
__dbase_native_field_null_20:
    xor eax, eax
__dbase_native_field_done_21:
    mov dword ptr [__dbase_ffi_return], eax
    test eax, eax
    jz __dbase_native_field_ansi_22_empty
    push eax
    call __dbase_ffi_lstrlenA
    test eax, eax
    js __dbase_native_field_ansi_22_failure
    cmp eax, 16777216
    ja __dbase_native_field_ansi_22_failure
    mov dword ptr [__dbase_native_field_print_19_len], eax
    inc eax
    push eax
    call __dbase_malloc
    add esp, 4
    test eax, eax
    jz __dbase_native_field_ansi_22_failure
    mov dword ptr [__dbase_native_field_print_19_ptr], eax
    mov edx, dword ptr [__dbase_native_field_print_19_len]
    inc edx
    push edx
    push dword ptr [__dbase_ffi_return]
    push eax
    call __dbase_memcpy
    add esp, 12
    mov dword ptr [__dbase_native_field_print_19_type], 2
    jmp __dbase_native_field_ansi_22_done
__dbase_native_field_ansi_22_empty:
    mov dword ptr [__dbase_native_field_print_19_ptr], 0
    mov dword ptr [__dbase_native_field_print_19_len], 0
    mov dword ptr [__dbase_native_field_print_19_type], 2
    jmp __dbase_native_field_ansi_22_done
__dbase_native_field_ansi_22_failure:
    push 13
    call ExitProcess
__dbase_native_field_ansi_22_done:
    cmp dword ptr [__dbase_output_debug_override], -1
    jne __dbase_output_override_ready_23
    cmp dword ptr [__dbase_output_format_screen], 0
    je __dbase_output_console_24
    jmp __dbase_output_show_done_25
__dbase_output_override_ready_23:
    cmp dword ptr [__dbase_output_debug_override], 0
    je __dbase_output_console_24
__dbase_output_show_done_25:
    cmp dword ptr [__dbase_output_debug_visible], 0
    jne __dbase_output_already_visible_27
    mov dword ptr [__dbase_output_debug_visible], 1
    push 1
    call DBaseQtSetDebugVisible
    add esp, 4
__dbase_output_already_visible_27:
    push dword ptr [__dbase_native_field_print_19_len]
    push dword ptr [__dbase_native_field_print_19_ptr]
    call DBaseQtAppendDebug
    add esp, 8
    jmp __dbase_output_done_26
__dbase_output_console_24:
    push dword ptr [__dbase_native_field_print_19_len]
    push dword ptr [__dbase_native_field_print_19_ptr]
    call DBaseConsoleWrite
    add esp, 8
__dbase_output_done_26:
    push __dbase_o2_dbase_text_2
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_30:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_32:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_29:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_31:
    push __dbase_o2_dbase_text_3
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_35:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_37:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_34:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_36:
    call DBaseQtProcessEvents
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    cmp dword ptr [__dbase_object_ostring], 0
    je __dbase_native_property_skip_38
    push dword ptr [__dbase_object_ostring]
    call __dbase_cls_tstring_get_length
    add esp, 4
    jmp __dbase_native_property_done_39
__dbase_native_property_skip_38:
    xor eax, eax
__dbase_native_property_done_39:
    mov dword ptr [__dbase_temp_number], eax
    fild dword ptr [__dbase_temp_number]
    fstp qword ptr [__dbase_temp_number]
    push dword ptr [__dbase_format_buffer]
    push 15
    push dword ptr [__dbase_temp_number_hi]
    push dword ptr [__dbase_temp_number]
    call __dbase_gcvt
    add esp, 16
    mov ecx, dword ptr [__dbase_format_buffer]
    xor edx, edx
__dbase_strlen_loop_40:
    movzx eax, byte ptr [ecx]
    test eax, eax
    je __dbase_strlen_done_41
    inc ecx
    inc edx
    jmp __dbase_strlen_loop_40
__dbase_strlen_done_41:
    test edx, edx
    jz __dbase_number_text_done_42
    cmp byte ptr [ecx-1], 46
    jne __dbase_number_text_done_42
    mov byte ptr [ecx-1], 0
    dec edx
__dbase_number_text_done_42:
    mov dword ptr [__dbase_console_number_len], edx
    cmp dword ptr [__dbase_output_debug_override], -1
    jne __dbase_output_override_ready_43
    cmp dword ptr [__dbase_output_format_screen], 0
    je __dbase_output_console_44
    jmp __dbase_output_show_done_45
__dbase_output_override_ready_43:
    cmp dword ptr [__dbase_output_debug_override], 0
    je __dbase_output_console_44
__dbase_output_show_done_45:
    cmp dword ptr [__dbase_output_debug_visible], 0
    jne __dbase_output_already_visible_47
    mov dword ptr [__dbase_output_debug_visible], 1
    push 1
    call DBaseQtSetDebugVisible
    add esp, 4
__dbase_output_already_visible_47:
    push dword ptr [__dbase_console_number_len]
    push dword ptr [__dbase_format_buffer]
    call DBaseQtAppendDebug
    add esp, 8
    jmp __dbase_output_done_46
__dbase_output_console_44:
    push dword ptr [__dbase_console_number_len]
    push dword ptr [__dbase_format_buffer]
    call DBaseConsoleWrite
    add esp, 8
__dbase_output_done_46:
    push __dbase_o2_dbase_text_3
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_50:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_52:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_49:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_51:
    call DBaseQtProcessEvents
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    cmp dword ptr [__dbase_object_ostring], 0
    je __dbase_native_method_null_53
    push 0
    push dword ptr [__dbase_object_ostring]
    call __dbase_obj_jit_get_virtual_object
    add esp, 8
    test eax, eax
    jz __dbase_native_method_null_53
    mov edx, eax
    push dword ptr [__dbase_object_ostring]
    call edx
    add esp, 4
    jmp __dbase_native_method_done_54
__dbase_native_method_null_53:
    xor eax, eax
__dbase_native_method_done_54:
    mov dword ptr [__dbase_object_ostring], 0
    cmp dword ptr [__dbase_exception_id], 0
    je __dbase_exception_clear_55
    fninit
    jmp __dbase_catch_dispatch_8
__dbase_exception_clear_55:
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    cmp dword ptr [__dbase_output_debug_override], -1
    jne __dbase_output_override_ready_56
    cmp dword ptr [__dbase_output_format_screen], 0
    je __dbase_output_console_57
    jmp __dbase_output_show_done_58
__dbase_output_override_ready_56:
    cmp dword ptr [__dbase_output_debug_override], 0
    je __dbase_output_console_57
__dbase_output_show_done_58:
    cmp dword ptr [__dbase_output_debug_visible], 0
    jne __dbase_output_already_visible_60
    mov dword ptr [__dbase_output_debug_visible], 1
    push 1
    call DBaseQtSetDebugVisible
    add esp, 4
__dbase_output_already_visible_60:
    jmp __dbase_output_done_59
__dbase_output_console_57:
    push 0
    push __dbase_text_4
    call DBaseConsoleWrite
    add esp, 8
__dbase_output_done_59:
    push __dbase_o2_dbase_text_3
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_63:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_65:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_62:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_64:
    call DBaseQtProcessEvents
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    push __dbase_o2_dbase_text_5
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_68:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_70:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_67:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_69:
    push __dbase_o2_dbase_text_3
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_73:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_75:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_72:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_74:
    call DBaseQtProcessEvents
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    push __dbase_o2_dbase_text_6
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_78:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_80:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_77:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_79:
    push __dbase_o2_dbase_text_3
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_83:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_85:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_82:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_84:
    call DBaseQtProcessEvents
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    mov eax, __dbase_text_7
    mov dword ptr [__dbase_exception_message_ptr], eax
    mov dword ptr [__dbase_exception_message_len], 10
    mov dword ptr [__dbase_exception_message_type], 2
    mov eax, __dbase_text_8
    mov dword ptr [__dbase_exception_class_ptr], eax
    mov dword ptr [__dbase_exception_class_len], 9
    mov dword ptr [__dbase_exception_class_type], 2
    mov dword ptr [__dbase_exception_id], 2
    mov dword ptr [__dbase_exception_code], 0
    mov ecx, dword ptr [__dbase_exception_message_len]
    inc ecx
    push ecx
    call __dbase_malloc
    add esp, 4
    mov dword ptr [__dbase_exception_cstr_ptr], eax
    test eax, eax
    je __dbase_exception_oom_86
    push dword ptr [__dbase_exception_message_len]
    push dword ptr [__dbase_exception_message_ptr]
    push eax
    call __dbase_memcpy
    add esp, 12
    mov edx, dword ptr [__dbase_exception_cstr_ptr]
    mov eax, dword ptr [__dbase_exception_message_len]
    mov byte ptr [edx+eax], 0
__dbase_exception_oom_86:
    push 0
    call __dbase_cls_exception_create
    add esp, 4
    mov dword ptr [__dbase_exception_object_ptr], eax
    cmp dword ptr [__dbase_exception_object_ptr], 0
    je __dbase_exception_no_object_87
    push dword ptr [__dbase_exception_cstr_ptr]
    push dword ptr [__dbase_exception_object_ptr]
    call __dbase_cls_exception_set_message
    add esp, 8
__dbase_exception_no_object_87:
    cmp dword ptr [__dbase_exception_object_ptr], 0
    je __dbase_exception_message_ready_88
    push dword ptr [__dbase_exception_object_ptr]
    call __dbase_cls_exception_get_message
    add esp, 4
    test eax, eax
    jz __dbase_exception_message_ready_88
    mov dword ptr [__dbase_exception_message_ptr], eax
    push eax
    call __dbase_exc_strlenA
    mov dword ptr [__dbase_exception_message_len], eax
__dbase_exception_message_ready_88:
    cmp dword ptr [__dbase_exception_object_ptr], 0
    je __dbase_exception_track_done_89
    push 8
    call __dbase_malloc
    add esp, 4
    test eax, eax
    jz __dbase_exception_track_done_89
    mov ecx, dword ptr [__dbase_exception_object_ptr]
    mov dword ptr [eax], ecx
    mov ecx, dword ptr [__dbase_exception_objects_head]
    mov dword ptr [eax+4], ecx
    mov dword ptr [__dbase_exception_objects_head], eax
__dbase_exception_track_done_89:
    push dword ptr [__dbase_exception_cstr_ptr]
    call __dbase_exc_free
    add esp, 4
    mov dword ptr [__dbase_exception_cstr_ptr], 0
    jmp __dbase_catch_dispatch_8
%line 669
__dbase_catch_dispatch_8:
    cmp dword ptr [__dbase_exception_id], 2
    je __dbase_catch_handler_90
    cmp dword ptr [__dbase_exception_id], 1
    je __dbase_catch_handler_90
    cmp dword ptr [__dbase_exception_id], 3
    je __dbase_catch_handler_90
    cmp dword ptr [__dbase_exception_id], 4
    jne __dbase_catch_next_91
%line 679
__dbase_catch_handler_90:
    push esi
    push edi
    lea esi, [__dbase_exception_message_type]
    lea edi, [__dbase_caught_190_5_message_type]
    mov ecx, 10
    rep movsd
    pop edi
    pop esi
    mov eax, dword ptr [__dbase_exception_object_ptr]
    mov dword ptr [__dbase_caught_190_5_object_ptr], eax
    mov dword ptr [__dbase_exception_object_ptr], 0
    mov dword ptr [__dbase_caught_190_5_object_type], 7
    test eax, eax
    jnz __dbase_catch_object_type_ready_92
    mov dword ptr [__dbase_caught_190_5_object_type], 6
__dbase_catch_object_type_ready_92:
    mov eax, dword ptr [__dbase_exception_id]
    mov dword ptr [__dbase_caught_190_5_id_num], eax
    fild dword ptr [__dbase_exception_code]
    fstp qword ptr [__dbase_caught_190_5_code_num]
    mov dword ptr [__dbase_caught_190_5_code_type], 1
    mov dword ptr [__dbase_exception_id], 0
    cmp dword ptr [__dbase_output_debug_override], -1
    jne __dbase_output_override_ready_93
    cmp dword ptr [__dbase_output_format_screen], 0
    je __dbase_output_console_94
    jmp __dbase_output_show_done_95
__dbase_output_override_ready_93:
    cmp dword ptr [__dbase_output_debug_override], 0
    je __dbase_output_console_94
__dbase_output_show_done_95:
    cmp dword ptr [__dbase_output_debug_visible], 0
    jne __dbase_output_already_visible_97
    mov dword ptr [__dbase_output_debug_visible], 1
    push 1
    call DBaseQtSetDebugVisible
    add esp, 4
__dbase_output_already_visible_97:
    push dword ptr [__dbase_caught_190_5_message_len]
    push dword ptr [__dbase_caught_190_5_message_ptr]
    call DBaseQtAppendDebug
    add esp, 8
    jmp __dbase_output_done_96
__dbase_output_console_94:
    push dword ptr [__dbase_caught_190_5_message_len]
    push dword ptr [__dbase_caught_190_5_message_ptr]
    call DBaseConsoleWrite
    add esp, 8
__dbase_output_done_96:
    push __dbase_o2_dbase_text_3
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_100:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_102:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_99:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_101:
    call DBaseQtProcessEvents
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    jmp __dbase_exception_finally_9
__dbase_catch_next_91:
__dbase_exception_finally_9:
    cmp dword ptr [__dbase_exception_id], 0
    je __dbase_exception_clear_103
    fninit
    jmp __dbase_catch_dispatch_5
__dbase_exception_clear_103:
__dbase_exception_after_10:
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    jmp __dbase_exception_finally_6
__dbase_catch_dispatch_5:
__dbase_exception_finally_6:
    push __dbase_o2_dbase_text_9
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_106:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_108:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_105:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_107:
    push __dbase_o2_dbase_text_3
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_111:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_113:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_110:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_112:
    call DBaseQtProcessEvents
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    cmp dword ptr [__dbase_exception_id], 0
    je __dbase_exception_clear_114
    fninit
    jmp __dbase_exception_unhandled_3
__dbase_exception_clear_114:
__dbase_exception_after_7:
    call DBaseQtShutdownRequested
    test eax, eax
    jne __dbase_program_cleanup_1
    jmp __dbase_exception_continue_4
__dbase_exception_unhandled_3:
    push __dbase_o2_dbase_text_10
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_117:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_119:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_116:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_118:
    cmp dword ptr [__dbase_output_debug_override], -1
    jne __dbase_output_override_ready_120
    cmp dword ptr [__dbase_output_format_screen], 0
    je __dbase_output_console_121
    jmp __dbase_output_show_done_122
__dbase_output_override_ready_120:
    cmp dword ptr [__dbase_output_debug_override], 0
    je __dbase_output_console_121
__dbase_output_show_done_122:
    cmp dword ptr [__dbase_output_debug_visible], 0
    jne __dbase_output_already_visible_124
    mov dword ptr [__dbase_output_debug_visible], 1
    push 1
    call DBaseQtSetDebugVisible
    add esp, 4
__dbase_output_already_visible_124:
    push dword ptr [__dbase_exception_class_len]
    push dword ptr [__dbase_exception_class_ptr]
    call DBaseQtAppendDebug
    add esp, 8
    jmp __dbase_output_done_123
__dbase_output_console_121:
    push dword ptr [__dbase_exception_class_len]
    push dword ptr [__dbase_exception_class_ptr]
    call DBaseConsoleWrite
    add esp, 8
__dbase_output_done_123:
    push __dbase_o2_dbase_text_11
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_127:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_129:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_126:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_128:
    cmp dword ptr [__dbase_output_debug_override], -1
    jne __dbase_output_override_ready_130
    cmp dword ptr [__dbase_output_format_screen], 0
    je __dbase_output_console_131
    jmp __dbase_output_show_done_132
__dbase_output_override_ready_130:
    cmp dword ptr [__dbase_output_debug_override], 0
    je __dbase_output_console_131
__dbase_output_show_done_132:
    cmp dword ptr [__dbase_output_debug_visible], 0
    jne __dbase_output_already_visible_134
    mov dword ptr [__dbase_output_debug_visible], 1
    push 1
    call DBaseQtSetDebugVisible
    add esp, 4
__dbase_output_already_visible_134:
    push dword ptr [__dbase_exception_message_len]
    push dword ptr [__dbase_exception_message_ptr]
    call DBaseQtAppendDebug
    add esp, 8
    jmp __dbase_output_done_133
__dbase_output_console_131:
    push dword ptr [__dbase_exception_message_len]
    push dword ptr [__dbase_exception_message_ptr]
    call DBaseConsoleWrite
    add esp, 8
__dbase_output_done_133:
    push __dbase_o2_dbase_text_3
    call DBaseQtRuntimeWriteText
    add esp, 4
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O2: statische Ausgabe
    ; O1: zentraler Ausgabeaufruf
__dbase_output_show_done_137:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_already_visible_139:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_console_136:
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
    ; O1: zentraler Ausgabeaufruf
__dbase_output_done_138:
    call DBaseQtProcessEvents
__dbase_exception_continue_4:
    call DBaseQtMarkProgramFinished
    call DBaseQtExec
    mov dword ptr [__dbase_exit_code], eax
__dbase_program_cleanup_1:
    push 0
    call DBaseQtBindOutputState
    add esp, 4
    call __dbase_exception_cleanup_all
    call DBaseConsoleShutdown
    push __dbase_format_buffer
    call DBaseQtRuntimeShutdown
    add esp, 4
    push dword ptr [__dbase_exit_code]
    call ExitProcess
; __d64_dbase_startup_end__

__dbase_raise_exception:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    test eax, eax
    jnz __dbase_method_throw_text_140
    mov eax, __dbase_cls_empty
__dbase_method_throw_text_140:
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
    je __dbase_exception_oom_141
    push dword ptr [__dbase_exception_message_len]
    push dword ptr [__dbase_exception_message_ptr]
    push eax
    call __dbase_memcpy
    add esp, 12
    mov edx, dword ptr [__dbase_exception_cstr_ptr]
    mov eax, dword ptr [__dbase_exception_message_len]
    mov byte ptr [edx+eax], 0
__dbase_exception_oom_141:
    push 0
    call __dbase_cls_exception_create
    add esp, 4
    mov dword ptr [__dbase_exception_object_ptr], eax
    cmp dword ptr [__dbase_exception_object_ptr], 0
    je __dbase_exception_no_object_142
    push dword ptr [__dbase_exception_cstr_ptr]
    push dword ptr [__dbase_exception_object_ptr]
    call __dbase_cls_exception_set_message
    add esp, 8
__dbase_exception_no_object_142:
    cmp dword ptr [__dbase_exception_object_ptr], 0
    je __dbase_exception_message_ready_143
    push dword ptr [__dbase_exception_object_ptr]
    call __dbase_cls_exception_get_message
    add esp, 4
    test eax, eax
    jz __dbase_exception_message_ready_143
    mov dword ptr [__dbase_exception_message_ptr], eax
    push eax
    call __dbase_exc_strlenA
    mov dword ptr [__dbase_exception_message_len], eax
__dbase_exception_message_ready_143:
    cmp dword ptr [__dbase_exception_object_ptr], 0
    je __dbase_exception_track_done_144
    push 8
    call __dbase_malloc
    add esp, 4
    test eax, eax
    jz __dbase_exception_track_done_144
    mov ecx, dword ptr [__dbase_exception_object_ptr]
    mov dword ptr [eax], ecx
    mov ecx, dword ptr [__dbase_exception_objects_head]
    mov dword ptr [eax+4], ecx
    mov dword ptr [__dbase_exception_objects_head], eax
__dbase_exception_track_done_144:
    push dword ptr [__dbase_exception_cstr_ptr]
    call __dbase_exc_free
    add esp, 4
    mov dword ptr [__dbase_exception_cstr_ptr], 0
    mov esp, ebp
    pop ebp
    ret
%line 1305
__dbase_exception_cleanup_all:
    push ebp
    mov ebp, esp
    push ebx
__dbase_exception_cleanup_next:
    mov ebx, dword ptr [__dbase_exception_objects_head]
    test ebx, ebx
    jz __dbase_exception_cleanup_done
    mov eax, dword ptr [ebx+4]
    mov dword ptr [__dbase_exception_objects_head], eax
    mov eax, dword ptr [ebx]
    test eax, eax
    jz __dbase_exception_cleanup_node
    push eax
    call __dbase_exc_object_free
    add esp, 4
__dbase_exception_cleanup_node:
    push ebx
    call __dbase_exc_free
    add esp, 4
    jmp __dbase_exception_cleanup_next
__dbase_exception_cleanup_done:
    pop ebx
    mov esp, ebp
    pop ebp
    ret
; Stage 602: dBASE source methods / JitVmt C ABI
__dbase_cls_tobject_free:
    push ebp
    mov ebp, esp
    xor eax, eax
    push eax
    mov eax, dword ptr [ebp+8]
    pop edx
    cmp eax, edx
    setne al
    movzx eax, al
    test eax, eax
    jz __dbase_cls_tobject_free_else_1
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_ffi_jit_object_free
    add esp, 4
__dbase_cls_tobject_free_else_1:
%line 1350
__dbase_cls_tobject_free_source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tobject_freeinstance:
    push ebp
    mov ebp, esp
    xor eax, eax
    push eax
    mov eax, dword ptr [ebp+8]
    pop edx
    cmp eax, edx
    setne al
    movzx eax, al
    test eax, eax
    jz __dbase_cls_tobject_freeinstance_else_1
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_ffi_jit_object_instance_free
    add esp, 4
__dbase_cls_tobject_freeinstance_else_1:
%line 1372
__dbase_cls_tobject_freeinstance_source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tobject_classtype:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_ffi_jit_object_class_type
    add esp, 4
%line 1384
__dbase_cls_tobject_classtype_source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tobject_classparent:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_ffi_jit_object_class_type
    add esp, 4
    push eax
    call __dbase_ffi_jit_class_parent
    add esp, 4
%line 1399
__dbase_cls_tobject_classparent_source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tobject_classnameaddress:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_ffi_jit_object_class_type
    add esp, 4
    push eax
    call __dbase_ffi_jit_class_name
    add esp, 4
%line 1414
__dbase_cls_tobject_classnameaddress_source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tobject_classname:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_cls_tobject_classnameaddress
    add esp, 4
%line 1426
__dbase_cls_tobject_classname_source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tobject_instancesize:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_ffi_jit_object_class_type
    add esp, 4
    push eax
    call __dbase_ffi_jit_class_instance_size
    add esp, 4
%line 1441
__dbase_cls_tobject_instancesize_source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tobject_inheritsfrom:
    push ebp
    mov ebp, esp
    xor eax, eax
    push eax
    mov eax, dword ptr [ebp+12]
    push eax
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_ffi_jit_inherits_from_object
    add esp, 8
    pop edx
    cmp eax, edx
    setne al
    movzx eax, al
%line 1461
__dbase_cls_tobject_inheritsfrom_source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tobject___ini__:
    push ebp
    mov ebp, esp
    sub esp, 28
    mov eax, dword ptr [ebp+12]
    push eax
    mov eax, dword ptr [ebp+8]
    mov edx, eax
    pop eax
    mov dword ptr [edx+4], eax
%line 1476
__dbase_cls_tobject___ini___source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tobject___del__:
    push ebp
    mov ebp, esp
    sub esp, 28
__dbase_cls_tobject___del___source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tobject_fields_init:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tobject_fields_done:
    push ebp
    mov ebp, esp
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tobject_get_parent:
    mov eax, dword ptr [esp+4]
    mov eax, dword ptr [eax+4]
    ret
__dbase_cls_tobject_set_parent:
    mov eax, dword ptr [esp+4]
    mov edx, dword ptr [esp+8]
    mov dword ptr [eax+4], edx
    ret
global __dbase_cls_tobject_create
__dbase_cls_tobject_create:
    push ebp
    mov ebp, esp
    push ebx
    push __dbase_vmt_tobject
    call __dbase_obj_jit_object_instance_new
    add esp, 4
    mov ebx, eax
    test eax, eax
    jz __dbase_cls_tobject_create_done
    push dword ptr [ebp+8]
    push ebx
    call __dbase_cls_tobject___ini__
    add esp, 8
__dbase_cls_tobject_create_done:
    mov eax, ebx
    pop ebx
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tstring___ini__:
    push ebp
    mov ebp, esp
    sub esp, 28
    mov eax, dword ptr [ebp+8]
    push eax
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_cls_tobject___ini__
    add esp, 8
    cmp dword ptr [__dbase_exception_id], 0
    jne __dbase_cls_tstring___ini___source_end
%line 1544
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
%line 1566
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
    mov dword ptr [edx+12], eax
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
    cmp dword ptr [edx+24], 0
    je __dbase_cls_tstring___ini___skip_free_9
    push eax
    push edx
    push dword ptr [edx+20]
    call __dbase_cls_api_LocalFree
    pop edx
    pop eax
__dbase_cls_tstring___ini___skip_free_9:
    mov dword ptr [edx+20], eax
    mov dword ptr [edx+24], 1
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
    cmp dword ptr [edx+24], 0
    je __dbase_cls_tstring___ini___skip_free_11
    push eax
    push edx
    push dword ptr [edx+20]
    call __dbase_cls_api_LocalFree
    pop edx
    pop eax
__dbase_cls_tstring___ini___skip_free_11:
    mov dword ptr [edx+20], eax
    mov dword ptr [edx+24], 1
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
    mov dword ptr [edx+12], eax
__dbase_cls_tstring___ini___endif_7:
%line 1661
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
    mov dword ptr [edx+12], eax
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
    cmp dword ptr [edx+24], 0
    je __dbase_cls_tstring___del___skip_free_1
    push eax
    push edx
    push dword ptr [edx+20]
    call __dbase_cls_api_LocalFree
    pop edx
    pop eax
__dbase_cls_tstring___del___skip_free_1:
    mov dword ptr [edx+20], eax
    mov dword ptr [edx+24], 1
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_cls_tobject___del__
    add esp, 4
    cmp dword ptr [__dbase_exception_id], 0
    jne __dbase_cls_tstring___del___source_end
%line 1703
__dbase_cls_tstring___del___exception_clear_2:
%line 1705
__dbase_cls_tstring___del___source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tstring_fields_init:
    push ebp
    mov ebp, esp
    push dword ptr [ebp+8]
    call __dbase_cls_tobject_fields_init
    add esp, 4
    mov eax, dword ptr [ebp+8]
    mov edx, __dbase_cls_tstring_default_string
    mov dword ptr [eax+20], edx
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tstring_fields_done:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    cmp dword ptr [eax+24], 0
    je __dbase_cls_tstring_fields_done_string_skip
    push dword ptr [eax+20]
    call __dbase_cls_api_LocalFree
__dbase_cls_tstring_fields_done_string_skip:
    push dword ptr [ebp+8]
    call __dbase_cls_tobject_fields_done
    add esp, 4
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tstring_get_length:
    mov eax, dword ptr [esp+4]
    mov eax, dword ptr [eax+12]
    ret
__dbase_cls_tstring_set_length:
    mov eax, dword ptr [esp+4]
    mov edx, dword ptr [esp+8]
    mov dword ptr [eax+12], edx
    ret
__dbase_cls_tstring_get_string:
    mov eax, dword ptr [esp+4]
    mov eax, dword ptr [eax+20]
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
    cmp dword ptr [eax+24], 0
    je __dbase_cls_tstring_set_string_store
    push dword ptr [eax+20]
    call __dbase_cls_api_LocalFree
__dbase_cls_tstring_set_string_store:
    mov eax, dword ptr [ebp+8]
    mov dword ptr [eax+20], ebx
    mov dword ptr [eax+24], 1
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
__dbase_cls_tpersistent___ini__:
    push ebp
    mov ebp, esp
    sub esp, 28
    mov eax, dword ptr [ebp+8]
    push eax
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_cls_tobject___ini__
    add esp, 8
    cmp dword ptr [__dbase_exception_id], 0
    jne __dbase_cls_tpersistent___ini___source_end
%line 1807
__dbase_cls_tpersistent___ini___exception_clear_1:
%line 1809
__dbase_cls_tpersistent___ini___source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tpersistent___del__:
    push ebp
    mov ebp, esp
    sub esp, 28
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_cls_tobject___del__
    add esp, 4
    cmp dword ptr [__dbase_exception_id], 0
    jne __dbase_cls_tpersistent___del___source_end
%line 1824
__dbase_cls_tpersistent___del___exception_clear_1:
%line 1826
__dbase_cls_tpersistent___del___source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tpersistent_fields_init:
    push ebp
    mov ebp, esp
    push dword ptr [ebp+8]
    call __dbase_cls_tobject_fields_init
    add esp, 4
    mov eax, dword ptr [ebp+8]
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tpersistent_fields_done:
    push ebp
    mov ebp, esp
    push dword ptr [ebp+8]
    call __dbase_cls_tobject_fields_done
    add esp, 4
    mov esp, ebp
    pop ebp
    ret
global __dbase_cls_tpersistent_create
__dbase_cls_tpersistent_create:
    push ebp
    mov ebp, esp
    push ebx
    push __dbase_vmt_tpersistent
    call __dbase_obj_jit_object_instance_new
    add esp, 4
    mov ebx, eax
    test eax, eax
    jz __dbase_cls_tpersistent_create_done
    push dword ptr [ebp+8]
    push ebx
    call __dbase_cls_tpersistent___ini__
    add esp, 8
__dbase_cls_tpersistent_create_done:
    mov eax, ebx
    pop ebx
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tcomponent___ini__:
    push ebp
    mov ebp, esp
    sub esp, 28
    mov eax, dword ptr [ebp+8]
    push eax
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_cls_tpersistent___ini__
    add esp, 8
    cmp dword ptr [__dbase_exception_id], 0
    jne __dbase_cls_tcomponent___ini___source_end
%line 1883
__dbase_cls_tcomponent___ini___exception_clear_1:
%line 1885
__dbase_cls_tcomponent___ini___source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tcomponent___del__:
    push ebp
    mov ebp, esp
    sub esp, 28
    mov eax, dword ptr [ebp+8]
    push eax
    call __dbase_cls_tpersistent___del__
    add esp, 4
    cmp dword ptr [__dbase_exception_id], 0
    jne __dbase_cls_tcomponent___del___source_end
%line 1900
__dbase_cls_tcomponent___del___exception_clear_1:
%line 1902
__dbase_cls_tcomponent___del___source_end:
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tcomponent_fields_init:
    push ebp
    mov ebp, esp
    push dword ptr [ebp+8]
    call __dbase_cls_tpersistent_fields_init
    add esp, 4
    mov eax, dword ptr [ebp+8]
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_tcomponent_fields_done:
    push ebp
    mov ebp, esp
    push dword ptr [ebp+8]
    call __dbase_cls_tpersistent_fields_done
    add esp, 4
    mov esp, ebp
    pop ebp
    ret
global __dbase_cls_tcomponent_create
__dbase_cls_tcomponent_create:
    push ebp
    mov ebp, esp
    push ebx
    push __dbase_vmt_tcomponent
    call __dbase_obj_jit_object_instance_new
    add esp, 4
    mov ebx, eax
    test eax, eax
    jz __dbase_cls_tcomponent_create_done
    push dword ptr [ebp+8]
    push ebx
    call __dbase_cls_tcomponent___ini__
    add esp, 8
__dbase_cls_tcomponent_create_done:
    mov eax, ebx
    pop ebx
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_exception_fields_init:
    push ebp
    mov ebp, esp
    push dword ptr [ebp+8]
    call __dbase_cls_tobject_fields_init
    add esp, 4
    mov eax, dword ptr [ebp+8]
    mov edx, __dbase_cls_exception_default_message
    mov dword ptr [eax+12], edx
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_exception_fields_done:
    push ebp
    mov ebp, esp
    mov eax, dword ptr [ebp+8]
    cmp dword ptr [eax+16], 0
    je __dbase_cls_exception_fields_done_message_skip
    push dword ptr [eax+12]
    call __dbase_cls_api_LocalFree
__dbase_cls_exception_fields_done_message_skip:
    push dword ptr [ebp+8]
    call __dbase_cls_tobject_fields_done
    add esp, 4
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_exception_get_message:
    mov eax, dword ptr [esp+4]
    mov eax, dword ptr [eax+12]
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
    cmp dword ptr [eax+16], 0
    je __dbase_cls_exception_set_message_store
    push dword ptr [eax+12]
    call __dbase_cls_api_LocalFree
__dbase_cls_exception_set_message_store:
    mov eax, dword ptr [ebp+8]
    mov dword ptr [eax+12], ebx
    mov dword ptr [eax+16], 1
    pop ebx
    mov esp, ebp
    pop ebp
    ret
__dbase_cls_exception_get_code:
    mov eax, dword ptr [esp+4]
    mov eax, dword ptr [eax+20]
    ret
__dbase_cls_exception_set_code:
    mov eax, dword ptr [esp+4]
    mov edx, dword ptr [esp+8]
    mov dword ptr [eax+20], edx
    ret
global __dbase_cls_exception_create
__dbase_cls_exception_create:
    push ebp
    mov ebp, esp
    push ebx
    push __dbase_vmt_exception
    call __dbase_obj_jit_object_instance_new
    add esp, 4
    mov ebx, eax
    test eax, eax
    jz __dbase_cls_exception_create_done
    push dword ptr [ebp+8]
    push ebx
    call __dbase_cls_tobject___ini__
    add esp, 8
__dbase_cls_exception_create_done:
    mov eax, ebx
    pop ebx
    mov esp, ebp
    pop ebp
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
    push ebp
    mov ebp, esp
    push ebx
    push __dbase_vmt_dbexception
    call __dbase_obj_jit_object_instance_new
    add esp, 4
    mov ebx, eax
    test eax, eax
    jz __dbase_cls_dbexception_create_done
    push dword ptr [ebp+8]
    push ebx
    call __dbase_cls_tobject___ini__
    add esp, 8
__dbase_cls_dbexception_create_done:
    mov eax, ebx
    pop ebx
    mov esp, ebp
    pop ebp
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
    push ebp
    mov ebp, esp
    push ebx
    push __dbase_vmt_win32exception
    call __dbase_obj_jit_object_instance_new
    add esp, 4
    mov ebx, eax
    test eax, eax
    jz __dbase_cls_win32exception_create_done
    push dword ptr [ebp+8]
    push ebx
    call __dbase_cls_tobject___ini__
    add esp, 8
__dbase_cls_win32exception_create_done:
    mov eax, ebx
    pop ebx
    mov esp, ebp
    pop ebp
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
    push ebp
    mov ebp, esp
    push ebx
    push __dbase_vmt_win32fileexception
    call __dbase_obj_jit_object_instance_new
    add esp, 4
    mov ebx, eax
    test eax, eax
    jz __dbase_cls_win32fileexception_create_done
    push dword ptr [ebp+8]
    push ebx
    call __dbase_cls_tobject___ini__
    add esp, 8
__dbase_cls_win32fileexception_create_done:
    mov eax, ebx
    pop ebx
    mov esp, ebp
    pop ebp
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
%line 2246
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

; Stage 679: O3 runtime ABI import guard
__dbase_o3_abi_guard:
    call __dbase_o3_default_vmt_abi
    ret
%line 2283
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
%line 2311
global __dbase_vmt_tobject
__dbase_vmt_tobject:
    dd 0
    dd __dbase_vmt_tobject_name
    dd 0x8000000C
    dd __dbase_cls_tobject_fields_init
    dd __dbase_cls_tobject_fields_done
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
    dd 0x8000001C
    dd __dbase_cls_tstring_fields_init
    dd __dbase_cls_tstring_fields_done
    dd __dbase_class_methods_1
__dbase_vmt_tstring_name:
    db 84, 83, 116, 114, 105, 110, 103, 0
__dbase_class_methods_2:
    dd __dbase_cls_tpersistent___del__
    dd __dbase_cls_tobject_free
    dd __dbase_cls_tobject_freeinstance
    dd __dbase_cls_tobject_classtype
    dd __dbase_cls_tobject_classparent
    dd __dbase_cls_tobject_classnameaddress
    dd __dbase_cls_tobject_classname
    dd __dbase_cls_tobject_instancesize
    dd __dbase_cls_tobject_inheritsfrom
global __dbase_vmt_tpersistent
__dbase_vmt_tpersistent:
    dd __dbase_vmt_tobject
    dd __dbase_vmt_tpersistent_name
    dd 0x8000000C
    dd __dbase_cls_tpersistent_fields_init
    dd __dbase_cls_tpersistent_fields_done
    dd __dbase_class_methods_2
__dbase_vmt_tpersistent_name:
    db 84, 80, 101, 114, 115, 105, 115, 116, 101, 110, 116, 0
__dbase_class_methods_3:
    dd __dbase_cls_tcomponent___del__
    dd __dbase_cls_tobject_free
    dd __dbase_cls_tobject_freeinstance
    dd __dbase_cls_tobject_classtype
    dd __dbase_cls_tobject_classparent
    dd __dbase_cls_tobject_classnameaddress
    dd __dbase_cls_tobject_classname
    dd __dbase_cls_tobject_instancesize
    dd __dbase_cls_tobject_inheritsfrom
global __dbase_vmt_tcomponent
__dbase_vmt_tcomponent:
    dd __dbase_vmt_tpersistent
    dd __dbase_vmt_tcomponent_name
    dd 0x8000000C
    dd __dbase_cls_tcomponent_fields_init
    dd __dbase_cls_tcomponent_fields_done
    dd __dbase_class_methods_3
__dbase_vmt_tcomponent_name:
    db 84, 67, 111, 109, 112, 111, 110, 101, 110, 116, 0
global __dbase_vmt_exception
__dbase_vmt_exception:
    dd __dbase_vmt_tobject
    dd __dbase_vmt_exception_name
    dd 0x8000001C
    dd __dbase_cls_exception_fields_init
    dd __dbase_cls_exception_fields_done
    dd 0
__dbase_vmt_exception_name:
    db 69, 120, 99, 101, 112, 116, 105, 111, 110, 0
global __dbase_vmt_dbexception
__dbase_vmt_dbexception:
    dd __dbase_vmt_exception
    dd __dbase_vmt_dbexception_name
    dd 0x8000001C
    dd __dbase_cls_dbexception_fields_init
    dd __dbase_cls_dbexception_fields_done
    dd 0
__dbase_vmt_dbexception_name:
    db 68, 98, 69, 120, 99, 101, 112, 116, 105, 111, 110, 0
global __dbase_vmt_win32exception
__dbase_vmt_win32exception:
    dd __dbase_vmt_exception
    dd __dbase_vmt_win32exception_name
    dd 0x8000001C
    dd __dbase_cls_win32exception_fields_init
    dd __dbase_cls_win32exception_fields_done
    dd 0
__dbase_vmt_win32exception_name:
    db 87, 105, 110, 51, 50, 69, 120, 99, 101, 112, 116, 105, 111, 110, 0
global __dbase_vmt_win32fileexception
__dbase_vmt_win32fileexception:
    dd __dbase_vmt_win32exception
    dd __dbase_vmt_win32fileexception_name
    dd 0x8000001C
    dd __dbase_cls_win32fileexception_fields_init
    dd __dbase_cls_win32fileexception_fields_done
    dd 0
__dbase_vmt_win32fileexception_name:
    db 87, 105, 110, 51, 50, 70, 105, 108, 101, 69, 120, 99, 101, 112, 116, 105, 111, 110, 0
__dbase_native_throw_class_exception:
    db 69, 120, 99, 101, 112, 116, 105, 111, 110, 0
%line 2429

__dbase_num_0:
    dd 0, 1072693248
__dbase_num_1:
    dd 0, 1076625408
__dbase_num_2:
    dd 0, 1080426496
__dbase_text_0:
    db 100, 66, 97, 115, 101, 32, 81, 116, 53, 32, 67, 111, 110, 115, 111, 108, 101, 32, 47, 32, 68, 69, 66, 85
    db 71, 0
__dbase_text_1:
    db 69, 105, 110, 101, 32, 84, 101, 120, 116, 122, 101, 105, 108, 101
__dbase_text_2:
    db 32, 60, 45, 45
__dbase_text_3:
    db 13, 10
__dbase_text_5:
    db 104, 105, 104, 105
__dbase_text_6:
    db 104, 97, 108, 246, 111
__dbase_text_7:
    db 69, 105, 110, 32, 70, 101, 104, 108, 101, 114
__dbase_text_8:
    db 69, 120, 99, 101, 112, 116, 105, 111, 110
__dbase_text_9:
    db 68, 97, 115, 32, 69, 110, 100, 101
__dbase_text_10:
    db 85, 110, 98, 101, 104, 97, 110, 100, 101, 108, 116, 101, 32, 69, 120, 99, 101, 112, 116, 105, 111, 110, 58, 32
__dbase_text_11:
    db 58, 32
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
__dbase_text_4:
    resb 1
__dbase_caught_190_5_message_type:
    resd 1
__dbase_caught_190_5_message_num:
    resq 1
__dbase_caught_190_5_message_ptr:
    resd 1
__dbase_caught_190_5_message_len:
    resd 1
__dbase_caught_190_5_class_type:
    resd 1
__dbase_caught_190_5_class_num:
    resq 1
__dbase_caught_190_5_class_ptr:
    resd 1
__dbase_caught_190_5_class_len:
    resd 1
__dbase_caught_190_5_id_type:
    resd 1
__dbase_caught_190_5_id_num:
    resq 1
__dbase_caught_190_5_id_ptr:
    resd 1
__dbase_caught_190_5_id_len:
    resd 1
__dbase_caught_190_5_object_type:
    resd 1
__dbase_caught_190_5_object_num:
    resq 1
__dbase_caught_190_5_object_ptr:
    resd 1
__dbase_caught_190_5_object_len:
    resd 1
__dbase_caught_190_5_code_type:
    resd 1
__dbase_caught_190_5_code_num:
    resq 1
__dbase_caught_190_5_code_ptr:
    resd 1
__dbase_caught_190_5_code_len:
    resd 1
__dbase_background_arg_11_type:
    resd 1
__dbase_background_arg_11_num:
    resq 1
__dbase_background_arg_11_ptr:
    resd 1
__dbase_background_arg_11_len:
    resd 1
__dbase_background_arg_12_type:
    resd 1
__dbase_background_arg_12_num:
    resq 1
__dbase_background_arg_12_ptr:
    resd 1
__dbase_background_arg_12_len:
    resd 1
__dbase_background_arg_13_type:
    resd 1
__dbase_background_arg_13_num:
    resq 1
__dbase_background_arg_13_ptr:
    resd 1
__dbase_background_arg_13_len:
    resd 1
__dbase_typed_ctor_arg_14_type:
    resd 1
__dbase_typed_ctor_arg_14_num:
    resq 1
__dbase_typed_ctor_arg_14_ptr:
    resd 1
__dbase_typed_ctor_arg_14_len:
    resd 1
__dbase_native_cstr_15_type:
    resd 1
__dbase_native_cstr_15_num:
    resq 1
__dbase_native_cstr_15_ptr:
    resd 1
__dbase_native_cstr_15_len:
    resd 1
__dbase_native_field_print_19_type:
    resd 1
__dbase_native_field_print_19_num:
    resq 1
__dbase_native_field_print_19_ptr:
    resd 1
__dbase_native_field_print_19_len:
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
__dbase_object_ostring:
    resd 1
; Stage 673 / O1: Ausgabe-Verteilung in libd64_qt5.dll
; O2: ersetzt durch DBaseQtRuntimeWriteText
; Stage 674 / O2: linked static text descriptors
section .data
    align 4
__dbase_o2_dbase_text_2:
    dd 4
    dd __dbase_text_2
    align 4
__dbase_o2_dbase_text_3:
    dd 2
    dd __dbase_text_3
    align 4
__dbase_o2_dbase_text_5:
    dd 4
    dd __dbase_text_5
    align 4
__dbase_o2_dbase_text_6:
    dd 5
    dd __dbase_text_6
    align 4
__dbase_o2_dbase_text_9:
    dd 8
    dd __dbase_text_9
    align 4
__dbase_o2_dbase_text_10:
    dd 24
    dd __dbase_text_10
    align 4
__dbase_o2_dbase_text_11:
    dd 2
    dd __dbase_text_11
    align 4
__dbase_o2_output_state:
    dd __dbase_output_debug_override
    dd __dbase_output_format_screen
    dd __dbase_output_debug_visible
