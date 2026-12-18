"""Native helper elimination: real assembler, COFF and linked image checks."""
from pathlib import Path
import subprocess
import sys
import pytest
from dbase_native_size_optimizer import compact_native_helpers
from dbase_size_optimizer import optimize_dbase_size_assembly
from dbase_module_coff import namespace_module_object, strip_program_entry_assembly
from d64dbase import compile_dbase_to_assembly
from test_stage704 import linker, mock_dll, LOADER
from test_stage707 import CHECKED_CTOR
from windows_asm_line_directives import strip_line_directives

ROOT = Path(__file__).parent
EXAMPLE = ROOT / 'examples/dbase/stage713'
SOURCE = CHECKED_CTOR.split('SET DEBUG ON')[0]


def _read_example(which):
    p = EXAMPLE / which / 'String.generated.pe32.asm'
    return p, p.read_text()


def test_original_attachment(linker):
    main = linker['assemble_pe32_object_source'](compile_dbase_to_assembly('? "OK"', target='pe32').assembly)
    write = linker['write_coff32_object']
    link = linker['link_coff32_objects']
    metrics = []
    for which in ('before', 'after'):
        p, source = _read_example(which)
        obj = linker['assemble_pe32_object_source'](source, filename=str(p), include_dirs=(str(p.parent),))
        data = write(namespace_module_object(obj, ROOT/'String.prg'))
        exe = link((write(main), data), entry_symbol='_start', gui=True).executable
        metrics.append((len(obj.code), len(obj.data), len(obj.relocations), len(obj.imports), len(data), len(exe)))
        assert '__dbase_cls_tstring_create' in obj.symbols
        assert '__dbase_vmt_tstring' in obj.symbols
        assert '__dbase_raise_exception' in obj.symbols
        assert '__dbase_o3_abi_guard' in obj.symbols
        assert exe[:2] == b'MZ'
    assert all(a > b for a,b in zip(*metrics)), metrics


@pytest.mark.parametrize('target', ['pe32','pe64'])
def test_programme_and_public_symbols(linker, target):
    raw = strip_program_entry_assembly(compile_dbase_to_assembly(SOURCE,target=target).assembly)
    before = optimize_dbase_size_assembly(raw,level='O2').assembly
    out = optimize_dbase_size_assembly(raw,level='O3').assembly
    assert '__dbase_raise_exception:' in out
    for name in ('dbexception','win32exception','win32fileexception'):
        assert '__dbase_raise_'+name+':' not in out
        assert '__dbase_vmt_'+name+':' in out
        assert '__dbase_cls_'+name+'_create:' in out
    assert '__dbase_cls_u32toa:' not in out
    assert 'import DBaseQtDatabaseOpen,' not in out
    assert optimize_dbase_size_assembly(out,level='O3').assembly == out
    assert optimize_dbase_size_assembly(raw,level='O0').assembly == raw
    a = linker['assemble_'+target+'_object_source']
    w = linker['write_coff'+target[-2:]+'_object']
    old,new = a(before),a(out)
    assert len(new.code) < len(old.code)
    assert len(w(new)) < len(w(old))
    assert set(old.exports) == set(new.exports)


@pytest.mark.parametrize('target', ['pe32','pe64'])
def test_two_referenced_exception_helpers(linker,target):
    source = SOURCE.replace('  Text = AString', '''  IF AString == "bad"
   THROW NEW DbException("bad")
  ENDIF
  Text = AString''')
    raw = compile_dbase_to_assembly(source+'\n? "OK"\n',target=target).assembly
    out = optimize_dbase_size_assembly(raw,level='O3').assembly
    assert '__dbase_raise_exception:' in out
    assert '__dbase_raise_dbexception:' in out
    assert '__dbase_raise_win32exception:' not in out
    obj=linker['assemble_'+target+'_object_source'](out)
    data=linker['write_coff'+target[-2:]+'_object'](obj)
    assert linker['link_coff'+target[-2:]+'_objects']((data,),entry_symbol='_start',gui=True).executable[:2]==b'MZ'


def test_reference_from_global_or_inner_label():
    raw = '''bits 32
section .text
__dbase_raise_exception:
    jmp __dbase_exception_oom_1
__dbase_exception_oom_1:
    ret
section .data
__dbase_vmt_tobject:
    dd 0
'''
    assert '__dbase_raise_exception:' not in compact_native_helpers(raw)[0]
    for reference in ('global __dbase_raise_exception\n', 'global __dbase_exception_oom_1\n'):
        assert '__dbase_raise_exception:' in compact_native_helpers(reference+raw)[0]
    assert '__dbase_raise_exception:' in compact_native_helpers(raw+'    dd __dbase_exception_oom_1\n')[0]
    assert compact_native_helpers('%include "unknown.inc"\n'+raw)[0].endswith(raw)


@pytest.mark.parametrize('newline',['\n','\r\n'])
def test_line_map(newline):
    raw = newline.join(('bits 32','section .text','%line 100','__dbase_raise_exception:', '    ret','global test','test:', '    ret','section .data','__dbase_vmt_tobject:', '    dd 0',''))
    out,_=compact_native_helpers(raw)
    _,oldmap=strip_line_directives(raw,'a.asm'); _,newmap=strip_line_directives(out,'a.asm')
    pos=lambda s: next(i for i,row in enumerate(s.splitlines(),1) if row=='test:')
    assert newmap[pos(out)] == oldmap[pos(raw)]
    assert out.count(newline+newline) <= raw.count(newline+newline)


def test_pe64_constructor_runtime(linker,mock_dll,tmp_path):
    raw=compile_dbase_to_assembly(CHECKED_CTOR,target='pe64').assembly
    outputs=[]
    for level in ('O0','O3'):
        asm=optimize_dbase_size_assembly(raw,level=level).assembly
        obj=linker['assemble_pe64_object_source'](asm)
        data=linker['write_coff64_object'](obj)
        exe=linker['link_coff64_objects']((data,),entry_symbol='_start',gui=True).executable
        p=tmp_path/(level+'.exe'); p.write_bytes(exe)
        r=subprocess.run([sys.executable,'-c',LOADER,str(p),str(mock_dll)],capture_output=True,timeout=10)
        assert r.returncode==0,(r.returncode,r.stdout,r.stderr)
        outputs.append(r.stdout)
    assert outputs[0]==outputs[1]==b'ok\r\nString erwartet\r\n'
