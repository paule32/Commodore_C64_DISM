"""Stage 700: emit TObject O3 diagnostic comments only once per output."""
import pytest
from d64dbase import compile_dbase_to_assembly
from dbase_size_optimizer import optimize_dbase_size_assembly
from dbase_vmt_optimizer import compact_dbase_tobject_method_tables

NOTES = ('; O3: unreferenzierte TObject Standardmethode',
         '; O3: TObject Standardtabelle liegt in libd64_qt5.dll')
SOURCE = 'CLASS TChild OF TObject ENDCLASS\nobj = new TChild()\nobj.Free()\n? "OK"\n'

@pytest.mark.parametrize('target', ['pe32', 'pe64'])
def test_each_note_once_and_independent_compilations(target):
    raw = compile_dbase_to_assembly(SOURCE, target=target).assembly
    for level in ('O0', 'O1', 'O2'):
        assert all(note not in optimize_dbase_size_assembly(raw, level=level).assembly for note in NOTES)
    for _ in range(2):
        output = optimize_dbase_size_assembly(raw, level='O3').assembly
        assert all(output.count(note) == 1 for note in NOTES)
        assert '__dbase_class_object:' not in output
        assert 'call __dbase_o3_default_vmt_abi' in output
        assert optimize_dbase_size_assembly(output, level='O3').assembly == output

@pytest.mark.parametrize('target', ['pe32', 'pe64'])
def test_custom_tobject_does_not_emit_fallback_notes(target):
    raw = compile_dbase_to_assembly('CLASS TObject OF CUSTOM\nprocedure Free\nif Self == 0\nreturn\nendif\nreturn\nENDCLASS\n', target=target).assembly
    output = optimize_dbase_size_assembly(raw, level='O3').assembly
    assert all(note not in output for note in NOTES)
    assert '__dbase_class_object:' in output

@pytest.mark.parametrize('newline', ['\n', '\r\n'])
def test_direct_pass_preserves_removed_table_line_positions(newline):
    raw = compile_dbase_to_assembly(SOURCE, target='pe32').assembly
    raw = newline.join(raw.splitlines()) + newline
    out, removed = compact_dbase_tobject_method_tables(raw)
    assert removed > 0
    assert all(out.count(note) == 1 for note in NOTES)
    from windows_asm_line_directives import strip_line_directives
    lines = out.splitlines(keepends=True)
    original = raw.splitlines(keepends=True)
    _, locations = strip_line_directives(out, 'test.asm')
    pos = next(i for i, line in enumerate(lines) if NOTES[1] in line)
    original_pos = next(i for i, line in enumerate(original) if line.strip() == '__dbase_class_object:')
    assert lines[pos+1] == f'%line {original_pos+11}' + newline
    assert lines[pos+2] == original[original_pos+10]
    assert sum(not line.strip() for line in lines) <= sum(not line.strip() for line in original)
    for physical, line in enumerate(lines, 1):
        if line.startswith('%line ') or line.strip().startswith('; O3:'):
            continue
        if line.strip().startswith(('import __dbase_o3_default_vmt_abi', '; Stage 679: O3 runtime ABI', '__dbase_o3_abi_guard:', 'call __dbase_o3_default_vmt_abi')):
            continue
        if physical in locations:
            logical = locations[physical][1]
            if logical <= len(original) and line != original[logical-1]:
                # The inserted guard ret and rewritten VMT pointer are new.
                assert line.strip() in ('ret', 'dd 0', 'dq 0')

@pytest.mark.parametrize('target', ['pe32', 'pe64'])
def test_compaction_shrinks_source_without_new_blanks(target):
    raw = compile_dbase_to_assembly(SOURCE, target=target).assembly
    out, _ = compact_dbase_tobject_method_tables(raw)
    assert len(out.splitlines()) < len(raw.splitlines())
    assert sum(not x.strip() for x in out.splitlines()) <= sum(not x.strip() for x in raw.splitlines())
    assert '%line ' in out
    for note in NOTES:
        assert out.count(note) == 1
