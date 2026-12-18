# -*- coding: utf-8 -*-
"""Stage 713: conservative O3 native helper and import elimination.

Only compiler-owned private helper bodies are candidates. Public declarations,
VMT references, data address references and external references to internal
labels are roots. Do not remove packed value slots, user routines or VMTs.
Run on expanded compiler output before writing import sidecars.
"""
from __future__ import annotations

from collections import Counter
import re
from windows_asm_line_directives import strip_line_directives, _LINE

_LABEL = re.compile(r'^([A-Za-z_.$?@][\w.$?@]*):$')
_WORD = re.compile(r'[A-Za-z_.$?@][\w.$?@]*')
_RAISE = re.compile(r'__dbase_raise_[a-z_]\w*$')
_HELPERS = frozenset(('__dbase_cls_u32toa', '__dbase_cls_strlen',
                      '__dbase_cls_strcmp', '__dbase_cls_substring',
                      '__dbase_cls_concat3', '__dbase_exception_cleanup_all'))
_PRIVATE_TEXT = re.compile(r'(?:__dbase_native_throw_class_[a-z_]\w*|__dbase_text_\d+)$')
_DB = re.compile(r'db\s+\d+(?:\s*,\s*\d+)*$')
_IMPORT = re.compile(r'^import\s+([\w.$?@]+)\s*,', re.I)
# The fixed compiler prelude imports these even for standalone Programme .o
# files. Other (user-declared FFI) import declarations are kept.
_RUNTIME_IMPORTS = frozenset('''DBaseQtSetWorkstationMode DBaseQtSetDebugTheme
DBaseQtRuntimeStartup DBaseQtRuntimeShutdown DBaseQtShowWindow DBaseQtProcessEvents
DBaseQtSetDebugVisible DBaseQtAppendConsole DBaseQtAppendDebug DBaseQtSetOutputColor
DBaseQtFillBackground DBaseQtClearScreen DBaseQtClearScreenChar DBaseQtClearScreenColor
DBaseQtSetBorderColor DBaseQtMarkProgramFinished DBaseQtExec DBaseQtShutdownRequested
DBaseQtShutdown DBaseQtMenuCreate DBaseQtMenuSetText DBaseQtMenuSetSeparator
DBaseQtMenuSetShortcut DBaseQtMenuSetOnClick DBaseQtEnsureDefaultMenu DBaseQtSetColorNormal
DBaseQtSessionCreate DBaseQtGetLoginSession DBaseQtSessionLogin DBaseQtDatabaseCreate
DBaseQtDatabaseSetPath DBaseQtDatabaseSetDatabaseName DBaseQtDatabaseSetUserName
DBaseQtDatabaseSetPassword DBaseQtDatabaseSetAlias DBaseQtDatabaseSetSession
DBaseQtDatabaseSetActive DBaseQtDatabaseOpen DBaseQtDatabaseClose DBaseQtDatabaseCommit
DBaseConsoleEnsure DBaseConsoleWrite DBaseConsoleShutdown DBaseConsoleSetTitle
DBaseCharIsLowerCP1252 DBaseCharIsUpperCP1252 DBaseCharIsLowerUtf8 DBaseCharIsUpperUtf8
DBaseStringLengthN DBaseWfmClassifyType DBaseWfmFormatValue ExitProcess'''.casefold().split())
_RUNTIME_IMPORTS |= frozenset('''__dbase_gcvt __dbase_malloc __dbase_memcpy __dbase_memcmp
__dbase_exc_free __dbase_exc_strlenA __dbase_exc_object_free __dbase_ffi_lstrlenA
__dbase_native_cstr_free __dbase_upper_buffer
__dbase_obj_jit_object_instance_new __dbase_obj_jit_object_instance_free
__dbase_obj_jit_object_free __dbase_obj_jit_object_class_type __dbase_obj_jit_class_parent
__dbase_obj_jit_class_name __dbase_obj_jit_class_instance_size
__dbase_obj_jit_inherits_from_object __dbase_obj_jit_get_virtual_object
__dbase_cls_api_lstrlenA __dbase_cls_api_lstrcpyA __dbase_cls_api_lstrcatA
__dbase_cls_api_LocalAlloc __dbase_cls_api_LocalFree'''.casefold().split())
_RUNTIME_DLLS = frozenset(('libd64_qt5.dll', 'kernel32.dll', 'msvcrt.dll'))


def compact_native_helpers(assembly: str) -> tuple[str, int]:
    rows = assembly.splitlines(keepends=True)
    code = [x.split(';', 1)[0].strip().casefold() for x in rows]
    # Do not infer liveness across unresolved macro includes, inline macros,
    # or other syntax not emitted by the Intel PE compiler.
    if not any(x in ('bits 32', 'bits 64') for x in code):
        return assembly, 0
    if any(x.startswith('%') and not _LINE.fullmatch(rows[i].rstrip('\r\n'))
           for i, x in enumerate(code)):
        return assembly, 0
    if not any(x.startswith('__dbase_vmt_') and x.endswith(':') for x in code):
        return assembly, 0
    newline = '\r\n' if '\r\n' in assembly else '\n'
    deleted: set[int] = set()
    count = 0
    section = ''
    candidates = []
    for i, x in enumerate(code):
        if x.startswith('section '):
            section = x.split()[1]
        label = _LABEL.fullmatch(x)
        if not label:
            continue
        name = label.group(1)
        if section == '.text' and (_RAISE.fullmatch(name) or name in _HELPERS):
            # The known helpers have one terminal RET. Do not cross a public
            # declaration, section, source directive or a foreign routine.
            end = i + 1
            while end < len(code):
                instr = code[end]
                if instr == 'ret':
                    end += 1
                    candidates.append((i, end, True))
                    break
                if instr.startswith(('section ', 'global ', 'export ', 'entry ', 'import ', '%')):
                    break
                inner = _LABEL.fullmatch(instr)
                if inner:
                    n = inner.group(1)
                    valid = (n.startswith(name + '_') or
                             (name == '__dbase_cls_u32toa' and n.startswith((name + '32_', name + '64_'))) or
                             (_RAISE.fullmatch(name) and n.startswith((
                                 '__dbase_method_throw_text_', '__dbase_exception_')))
                             or (name == '__dbase_exception_cleanup_all' and n.startswith('__dbase_exception_cleanup_')))
                    if not valid:
                        break
                end += 1
        elif section == '.data' and _PRIVATE_TEXT.fullmatch(name):
            end = i + 1
            while end < len(code) and _DB.fullmatch(code[end]):
                end += 1
            if end > i + 1:
                candidates.append((i, end, False))

    tokens = [Counter(_WORD.findall(x)) for x in code]
    refs = Counter()
    for t in tokens:
        refs.update(t)
    # Iterative removal: dead helpers may be the only users of other helpers.
    # Do not remove a body if *any* of its labels is referenced outside it.
    changed = True
    while changed:
        changed = False
        for start, end, is_code in candidates:
            if start in deleted:
                continue
            labels = [m.group(1) for x in code[start:end] if (m := _LABEL.fullmatch(x))]
            local = Counter()
            for t in tokens[start:end]:
                local.update(t)
            if any(refs[name] != local[name] for name in labels):
                continue
            # A private routine starts after a terminal RET, an unconditional
            # JMP, or a section boundary (no fallthrough into its body).
            if is_code:
                prev = next((code[j] for j in range(start-1, -1, -1)
                             if j not in deleted and code[j] and not code[j].startswith('%line ')), '')
                if not (prev == 'ret' or prev.startswith(('ret ', 'jmp ', 'section '))):
                    continue
            deleted.update(range(start, end))
            refs.subtract(local)
            count += sum(bool(x and not _LABEL.fullmatch(x)) for x in code[start:end]) if is_code else 0
            changed = True

    for i, x in enumerate(code):
        m = _IMPORT.match(x)
        if not m:
            continue
        name = m.group(1).casefold()
        dll = re.search(r',\s*"([^"]+)"', x)
        if (dll and dll.group(1) in _RUNTIME_DLLS and
                name in _RUNTIME_IMPORTS and
                refs[name] == tokens[i][name]):
            deleted.add(i)

    # Remove placeholders from the previous O1 pass; keep source positions,
    # not blank rows. No change to public symbols, stack or flags.
    for i, row in enumerate(rows):
        if row.strip() == '; O1: entfallene Instruktion':
            deleted.add(i)
    if not deleted:
        return assembly, 0
    _, locations = strip_line_directives(assembly, '<generated>')
    out = []
    restore = False
    increment = 1
    for i, row in enumerate(rows):
        if i in deleted:
            restore = True
            continue
        directive = _LINE.fullmatch(row.rstrip('\r\n'))
        if directive:
            increment = int(directive.group(2) or 1)
            restore = False
        elif restore:
            logical = locations.get(i+1, ('', i+1))[1]
            step = f'+{increment}' if increment != 1 else ''
            out.append(f'%line {logical}{step}' + newline)
            restore = False
        out.append(row)
    return ''.join(out), count
