"""Stage 714: real attachment size and shared routine ABI regressions."""
from pathlib import Path
import subprocess, sys
import pytest
from dbase_compact_codegen import compact_generated_code, _output_block
from dbase_size_optimizer import optimize_dbase_size_assembly
from d64dbase import compile_dbase_to_assembly
from test_stage704 import linker, mock_dll, LOADER, STUBS, USER
from test_stage707 import CHECKED_CTOR
from windows_asm_line_directives import strip_line_directives

ROOT=Path(__file__).parent/'examples/dbase/stage714'


def test_attachment(linker):
    metrics=[]
    for name in ('before','after'):
        p=ROOT/name/'App001.generated.pe32.asm'
        obj=linker['assemble_pe32_object_source'](p.read_text(),filename=str(p),include_dirs=(str(p.parent),))
        data=linker['write_coff32_object'](obj)
        exe=linker['link_coff32_objects']((data,),entry_symbol='_start',gui=True).executable
        metrics.append((len(obj.code),len(data),len(exe),len(obj.relocations),len(obj.symbols)))
        assert exe[:2]==b'MZ'
        assert '__dbase_cls_tstring_create' in obj.symbols
        assert '__dbase_vmt_tobject' in obj.symbols
    assert all(a>b for a,b in zip(*metrics)),metrics
    p=ROOT/'before/App001.generated.pe32.asm'; original=p.with_suffix('.extern.inc').read_text()+p.read_text().split('\n',1)[1]
    result,_=compact_generated_code(original)
    assert result.count('call __dbase_o3_write_indirect')==5
    assert result.count('call __dbase_o3_exception_materialize_1')==2
    assert compact_generated_code(result)[0]==result
    assert '; O1: zentraler Ausgabeaufruf' not in result
    assert '; O2: statische Ausgabe' not in result
    assert not any(a.startswith('%line ') and b.startswith('%line ') for a,b in zip(result.splitlines(),result.splitlines()[1:]))


# Dynamic output from the same object, then two throws of the same type.
SOURCE=CHECKED_CTOR.split('SET DEBUG ON')[0]+'''SET DEBUG ON
s=NEW TString("ok")
? s.Text
? s.Text
? s.Text
TRY
    THROW NEW Exception("first")
CATCH (Exception e)
    ? e.Message
ENDTRY
TRY
    THROW NEW Exception("second")
CATCH (Exception e)
    ? e.Message
ENDTRY
'''

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_compiler_shared_routines(target,linker):
    raw=compile_dbase_to_assembly(SOURCE,target=target).assembly
    out=optimize_dbase_size_assembly(raw,level='O3').assembly
    assert 'call DBaseQtWriteIndirect' in out
    assert out.count('call DBaseQtMakeException')>=2
    a=linker['assemble_'+target+'_object_source']; w=linker['write_coff'+target[-2:]+'_object']; l=linker['link_coff'+target[-2:]+'_objects']
    old,new=a(raw),a(out)
    assert len(new.code)<len(old.code)
    assert set(new.exports)==set(old.exports)
    assert l((w(new),),entry_symbol='_start',gui=True).executable[:2]==b'MZ'
    assert optimize_dbase_size_assembly(raw,level='O0').assembly==raw


def test_actual_pe64_shared_exception_and_output(linker,mock_dll,tmp_path):
    raw=compile_dbase_to_assembly(SOURCE,target='pe64').assembly
    outputs=[]
    for level in ('O0','O3'):
        asm=optimize_dbase_size_assembly(raw,level=level).assembly
        if level=='O3':
            assert 'call DBaseQtMakeException' in asm
            assert 'call DBaseQtWriteIndirect' in asm
        obj=linker['assemble_pe64_object_source'](asm)
        coff=linker['write_coff64_object'](obj)
        exe=linker['link_coff64_objects']((coff,),entry_symbol='_start',gui=True).executable
        p=tmp_path/(level+'.exe'); p.write_bytes(exe)
        proc=subprocess.run([sys.executable,'-c',LOADER,str(p),str(mock_dll)],capture_output=True,timeout=10)
        assert proc.returncode==0,(proc.returncode,proc.stdout,proc.stderr)
        outputs.append(proc.stdout)
    assert outputs[0]==outputs[1]==b'ok\r\nok\r\nok\r\nfirst\r\nsecond\r\n'


@pytest.mark.parametrize('newline',['\n','\r\n'])
def test_line_map_and_peepholes(newline):
    raw=newline.join(('bits 32','section .text','__dbase_example:', '%line 100+2 "sample.asm"','    push eax','    mov eax, dword ptr [ebp+8]','    mov edx, eax','    pop eax','    ; O2: statische Ausgabe','    mov esp, ebp','    pop ebp','    ret',''))
    out,_=compact_generated_code(raw)
    assert 'mov edx, dword ptr [ebp+8]' in out and 'leave' in out
    _,a=strip_line_directives(raw,'a.asm'); _,b=strip_line_directives(out,'a.asm')
    pos=lambda t: next(i for i,s in enumerate(t.splitlines(),1) if s.strip()=='ret')
    assert a[pos(raw)]==b[pos(out)]
    assert compact_generated_code(out)[0]==out


def test_foreign_entry_keeps_output_labels():
    raw=compile_dbase_to_assembly(SOURCE,target='pe32').assembly
    import re
    label=re.search(r'^(__dbase_output_override_ready_\d+):$',raw,re.M).group(1)
    raw+='\nsection .data\n    dd '+label+'\n'
    out,_=compact_generated_code(raw)
    assert label+':' in out
    assert 'dd '+label in out
    assert compact_generated_code('%include "foreign.inc"\n'+raw)[0].endswith(raw)


def test_pe64_console_and_debug_routing(linker,mock_dll,tmp_path):
    # The base test harness deliberately aborts on console writes. Replace
    # its two writers by visibly distinct byte sinks, and exercise both paths.
    code=STUBS.replace('if(n) fwrite(s,1,n,stdout);','fputc(\'D\',stdout); if(n) fwrite(s,1,n,stdout);',1)
    code=code.replace('MS void DBaseConsoleWrite(const char *s,int n){abort();}', 'MS void DBaseConsoleWrite(const char *s,int n){fputc(\'C\',stdout); if(n) fwrite(s,1,n,stdout);}')
    code=code.replace('assert(over==1||(over==-1&&fmt==1));DBaseQtAppendDebug(s,n);','if(over==1||(over==-1&&fmt==1)) DBaseQtAppendDebug(s,n); else DBaseConsoleWrite(s,n);')
    c=tmp_path/'mock.c'; so=tmp_path/'mock.so'; c.write_text(code)
    subprocess.run(['gcc','-shared','-fPIC','-O0',str(c),'-o',str(so)],check=True,capture_output=True,timeout=20)
    source=CHECKED_CTOR.split('SET DEBUG ON')[0]+'''s=NEW TString("ok")
SET FORMAT TO CONSOLE
? s.Text
SET DEBUG ON
? s.Text
SET DEBUG OFF
? s.Text
SET FORMAT TO SCREEN
? s.Text
'''
    raw=compile_dbase_to_assembly(source,target='pe64').assembly
    out=[]
    for level in ('O0','O3'):
        asm=optimize_dbase_size_assembly(raw,level=level).assembly
        if level=='O3':
            assert 'call DBaseQtWriteIndirect' in asm
        obj=linker['assemble_pe64_object_source'](asm)
        coff=linker['write_coff64_object'](obj)
        p=tmp_path/(level+'.exe'); p.write_bytes(linker['link_coff64_objects']((coff,),entry_symbol='_start',gui=True).executable)
        r=subprocess.run([sys.executable,'-c',LOADER,str(p),str(so)],capture_output=True,timeout=10)
        assert r.returncode==0,(r.returncode,r.stdout,r.stderr)
        out.append(r.stdout)
    assert out[0]==out[1]==b'CokC\r\nDokD\r\nCokC\r\nCokC\r\n'
