# -*- coding: utf-8 -*-
"""Stage 719 O3: inherited VMT slots and exact typed CATCH membership.

Only compiler-owned layouts are accepted. The new VMT ABI keeps each
class's destructor in the existing header word and resolves the eight
inherited method slots through its parent. A loader guard requires the
matching runtime. CATCH comparisons use unsigned, closed integer ranges.
"""
from collections import Counter
import re
from dbase_compact_codegen import _compact_rows, _WORD
from windows_asm_line_directives import _LINE
from dbase_vmt_optimizer import _EXPECTED, _BUILTIN_MARKER

FLAG = 0xc0000000
GUARD = '__dbase_o3_inherited_vmt_abi'
EXPORT = 'jit_vmt_inherit_abi'
TABLE = re.compile(r'(__dbase_class_(?:object|methods_\d+)):')
VMT = re.compile(r'(__dbase_vmt_\w+):')
CMP = re.compile(r'cmp dword ptr \[__dbase_exception_id\], (\d+)')
HANDLER = re.compile(r'(__dbase_(?:catch_handler|cls_\w+_catch_match)_\d+)')
NEXT = re.compile(r'(__dbase_(?:catch_next|cls_\w+_catch_next)_\d+)')


def compact_inherited_dispatch(assembly: str) -> tuple[str, int]:
    rows = assembly.splitlines(keepends=True)
    code = [x.split(';', 1)[0].strip().casefold() for x in rows]
    arch = [x for x in code if x in ('bits 32', 'bits 64')]
    if len(arch) != 1 or any(x.startswith('%') and not _LINE.fullmatch(rows[i].rstrip('\r\n'))
                            for i,x in enumerate(code)):
        return assembly, 0
    ptr = 'dd' if arch[0] == 'bits 32' else 'dq'
    newline = '\r\n' if '\r\n' in assembly else '\n'
    active = [i for i,x in enumerate(code) if x and not x.startswith('%line ')]
    replacements, deleted = {}, set()
    count = 0
    refs = Counter(w for x in code for w in _WORD.findall(x))
    sections, section = {}, ''
    for i in active:
        if code[i].startswith('section '):
            section = code[i].split()[1]
        sections[i] = section

    def operand(i):
        match = re.fullmatch(ptr + r'\s+([a-z_][\w]*|0x[0-9a-f]+|\d+)', code[i])
        return match.group(1) if match else None

    tables, vmts = {}, {}
    for p,i in enumerate(active):
        if sections[i] != '.data':
            continue
        t = TABLE.fullmatch(code[i])
        v = VMT.fullmatch(code[i])
        length = 9 if t else 6 if v else 0
        if not length or p + length >= len(active):
            continue
        slots = active[p+1:p+1+length]
        values = tuple(operand(j) for j in slots)
        if None in values or any(sections[j] != '.data' for j in slots):
            continue
        if t and all(x.startswith('__dbase_cls_') for x in values):
            tables[t.group(1)] = (values, [i]+slots)
        elif v and values[1] == v.group(1)+'_name':
            try:
                size = int(values[2], 0)
            except ValueError:
                continue
            if size & 0x80000000:
                vmts[v.group(1)] = (values, slots, size)

    default_tail = tuple('__dbase_cls_tobject_'+name for name in _EXPECTED[1:])
    def tail(name, seen=frozenset()):
        if name in seen or name not in vmts:
            return None
        values, _, size = vmts[name]
        if size & 0x40000000:
            return tail(values[0], seen | {name})
        if values[-1] in tables:
            return tables[values[-1]][0][1:]
        if values[-1] == '0' and _BUILTIN_MARKER in assembly:
            return default_tail
        return None

    # Only switch a table when ALL of its references are replaceable. This
    # avoids paying for a new ABI without eliminating any table bytes.
    candidates = {}
    for name,(values,slots,size) in vmts.items():
        table = values[-1]
        if size & 0x40000000 or table not in tables or values[0] not in vmts:
            continue
        signature = tables[table][0]
        if signature[1:] == tail(values[0]):
            candidates.setdefault(table, []).append((slots,size))
    changed_tables = set()
    for table,users in candidates.items():
        if refs[table] != len(users)+1:
            continue
        signature, indices = tables[table]
        for slots,size in users:
            # Keep each class's exact destructor, not its parent's destructor.
            replacements[slots[2]] = f'    {ptr} 0x{size | FLAG:08X}'+newline
            replacements[slots[5]] = f'    {ptr} {signature[0]}'+newline
        deleted.update(indices)
        changed_tables.add(table)
        count += 9

    if changed_tables and not refs[GUARD]:
        # Reuse the Stage-679 guard stub/import if present; the new export
        # guarantees the previous ABI as well. Otherwise add a dead guard.
        old = '__dbase_o3_default_vmt_abi'
        old_import = next((i for i in active if code[i].startswith('import '+old+',')), None)
        old_call = next((i for i in active if code[i] == 'call '+old), None)
        imp = f'import {GUARD}, "libd64_qt5.dll", "{EXPORT}"'+newline
        if old_import is not None and old_call is not None and refs[old] == 2:
            replacements[old_import] = imp
            replacements[old_call] = f'    call {GUARD}'+newline
        else:
            # Place the guard in its own text section at the end, not on
            # an existing fall-through path. Caller can never reach it.
            # The compiler always terminates text before data/bss.
            pass

    # CATCH dispatch: exact chain followed by its own handler label.
    # No new register is clobbered, and nonmembers (including 0/negative IDs)
    # still branch to the next CATCH. Gaps are never accepted as matches.
    p = 0
    while p < len(active):
        i = active[p]
        if sections[i] != '.text' or not CMP.fullmatch(code[i]):
            p += 1
            continue
        start = p
        ids, handler, miss = [], None, None
        while p+1 < len(active):
            c = CMP.fullmatch(code[active[p]])
            branch = code[active[p+1]].split()
            if not c or len(branch) != 2 or not (0 < int(c.group(1)) < 0x80000000):
                break
            op, dest = branch
            if op == 'je' and HANDLER.fullmatch(dest) and (handler is None or handler == dest):
                handler = dest
                ids.append(int(c.group(1))); p += 2
                continue
            if op == 'jne' and NEXT.fullmatch(dest) and handler is not None:
                ids.append(int(c.group(1))); miss = dest; p += 2
            break
        if handler and miss is None and p < len(active):
            j = re.fullmatch(r'jmp (\S+)', code[active[p]])
            if j and NEXT.fullmatch(j.group(1)):
                miss = j.group(1); p += 1
        if not (handler and miss and p < len(active) and code[active[p]] == handler+':' and
                len(ids) >= 3 and len(set(ids)) == len(ids)):
            p = start+1
            continue
        sorted_ids = sorted(ids)
        runs = []
        for value in sorted_ids:
            if runs and value == runs[-1][-1]+1:
                runs[-1].append(value)
            else:
                runs.append([value])
        # Compress only runs of >=3. A pair uses the two original comparisons.
        groups = [r for run in runs for r in ([run] if len(run)>=3 else [[v] for v in run])]
        new = []
        for k,run in enumerate(groups):
            last = k == len(groups)-1
            new.append(f'cmp dword ptr [__dbase_exception_id], {run[0]}')
            if len(run)>1:
                new += [f'jb {miss}', f'cmp dword ptr [__dbase_exception_id], {run[-1]}',
                        f'ja {miss}' if last else f'jbe {handler}']
            else:
                new.append(f'jne {miss}' if last else f'je {handler}')
        indices = active[start:p]
        if len(new) < len(indices):
            for k,s in enumerate(new):
                replacements[indices[k]] = '    '+s+newline
            deleted.update(indices[len(new):])
            count += len(indices)-len(new)

    # Jump to a physically adjacent target, including across %line markers.
    for p,i in enumerate(active[:-1]):
        if sections[i] != '.text' or i in deleted or i in replacements:
            continue
        m = re.fullmatch(r'jmp (__dbase_\w+)', code[i])
        if m and code[active[p+1]] == m.group(1)+':':
            deleted.add(i); count += 1
    # Removing inherited tables can make the explicitly emitted canonical
    # TObject wrappers unreachable. Only remove known standard methods, only
    # for the compiler's default-method marker, and only after checking every
    # body label against all remaining code, data, imports and exports.
    if changed_tables and _BUILTIN_MARKER in assembly:
        names = set(default_tail)
        bodies = []
        for p,i in enumerate(active):
            name = code[i].removesuffix(':')
            if sections[i] != '.text' or code[i] != name+':' or name not in names:
                continue
            indices = [i]
            for j in active[p+1:]:
                x = code[j]
                if sections[j] != '.text' or x.startswith(('section ', 'global ', 'entry ', 'export ', 'import ')):
                    break
                if x.endswith(':') and not x.startswith(name+'_'):
                    break
                indices.append(j)
                if x == 'ret':
                    bodies.append(indices)
                    break
        def current_tokens(i):
            return Counter(_WORD.findall(replacements.get(i, rows[i]).split(';',1)[0].casefold()))
        live = Counter()
        for i in active:
            if i not in deleted:
                live.update(current_tokens(i))
        changed = True
        while changed:
            changed = False
            for indices in bodies:
                if indices[0] in deleted:
                    continue
                local = Counter()
                for i in indices:
                    if i not in deleted:
                        local.update(current_tokens(i))
                labels = [code[i][:-1] for i in indices if code[i].endswith(':')]
                prev = next((code[j] for j in reversed(active) if j < indices[0] and j not in deleted), '')
                if not (prev == 'ret' or prev.startswith(('ret ', 'jmp ', 'section '))):
                    continue
                if any(live[label] != local[label] for label in labels):
                    continue
                deleted.update(indices)
                live.subtract(local)
                count += sum(not code[i].endswith(':') for i in indices)
                changed = True
        ffi = {'__dbase_ffi_'+name for name in (
            'jit_object_free', 'jit_object_instance_free', 'jit_object_class_type',
            'jit_class_parent', 'jit_class_name', 'jit_class_instance_size', 'jit_inherits_from_object')}
        for i in active:
            m = re.fullmatch(r'import (\w+),\s*"libd64_qt5.dll",\s*"\w+"', code[i])
            if m and m.group(1) in ffi and live[m.group(1)] == 1:
                deleted.add(i)
    if not replacements and not deleted:
        return assembly, 0
    result = _compact_rows(rows,replacements,deleted,newline)
    if changed_tables and not refs[GUARD] and ('import '+GUARD+',') not in result:
        result += newline.join(('', 'section .text', imp.rstrip(), '__dbase_o3_inherited_vmt_guard:',
                                '    call '+GUARD, '    ret', ''))
    return result, count
