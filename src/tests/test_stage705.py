"""Stage 705: lexical parent destructor call; no recursive VMT dispatch."""
import platform
import shutil
import subprocess
import sys
from pathlib import Path
import pytest
from d64dbase.compiler import compile_dbase_to_assembly, DBaseCompilerError
from test_stage704 import compile_pe, STUBS, LOADER, linker

DIRECT = '''CLASS TString OF TObject
    PUBLIC value = 0
    PROCEDURE __del__()
        value = 21
        super().__del__()
        RETURN
ENDCLASS
s = NEW TString()
s.Free()
'''
CHAIN = '''CLASS TParent OF TObject
    PUBLIC value = 0
    PROCEDURE __del__()
        value = value * 10 + 1
        super().__del__()
        RETURN
ENDCLASS
CLASS TIntermediate OF TParent
ENDCLASS
CLASS TString OF TIntermediate
    PROCEDURE __del__()
        value = 2
        SUPER ( ) . __DEL__ ( )
        RETURN
ENDCLASS
s = NEW TString()
s.Free()
'''
# A TRY in a native method selects the managed backend for the entire class unit.
MANAGED = CHAIN.replace('        SUPER ( ) . __DEL__ ( )', '''        TRY
            SUPER ( ) . __DEL__ ( )
        FINALLY
            value = value + 0
        ENDTRY''')

@pytest.mark.parametrize('target', ['pe32', 'pe64'])
@pytest.mark.parametrize('source,owner', [(DIRECT,'tobject'),(CHAIN,'tparent'),(MANAGED,'tparent')])
def test_direct_parent_call_and_link(linker,target,source,owner):
    for level in ('O0','O3'):
        asm, exe = compile_pe(linker,source,target,level)
        body=asm.split('__dbase_cls_tstring___del__:',1)[1].split('__dbase_cls_tstring___del___source_end:',1)[0]
        assert body.count('call __dbase_cls_'+owner+'___del__')==1
        assert 'call __dbase_cls_tstring___del__' not in body
        assert 'jit_get_virtual_object' not in body
        assert 'jit_object_free' not in body
        assert 'jit_object_instance_free' not in body
        if target=='pe32':
            assert 'push eax\n    call __dbase_cls_'+owner+'___del__\n    add esp, 4' in body
        else:
            assert 'mov rcx, rax\n    sub rsp, 32\n    call __dbase_cls_'+owner+'___del__\n    add rsp, 32' in body
        if source==MANAGED:
            assert 'cmp dword ptr [__dbase_exception_id], 0' in body
        assert exe[:2]==b'MZ'

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_no_explicit_parameters(target):
    with pytest.raises(DBaseCompilerError,match='erwartet keine Parameter'):
        compile_dbase_to_assembly(DIRECT.replace('super().__del__()','super().__del__(Self)'),target=target)

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_shipped_root_definition(target):
    path=Path(__file__).parent/'runtime/dbase/src/System.Objects.prg'
    source='#include "System.Objects"\n'+DIRECT
    asm=compile_dbase_to_assembly(source,target=target,filename=str(path.parent/'stage705.prg'),include_paths=[str(path.parent)]).assembly
    assert 'call __dbase_cls_tobject___del__' in asm
    assert '__dbase_cls_tobject___del__:' in asm

@pytest.fixture(scope='module')
def destructor_mock(tmp_path_factory):
    if sys.platform!='linux' or platform.machine()!='x86_64' or not shutil.which('gcc'):
        pytest.skip('Linux x86-64/GCC test harness required')
    old='MS void jit_object_free(void **p){if(p){struct Vmt*v=*p;if(v->done)v->done(p);free(p);}}'
    new='''static int frees;
MS void jit_object_free(void **p){
    assert(p && ++frees==1);
    struct Vmt*v=*p; method *table=v->table;
    method destroy = (v->size&0xc0000000)==0xc0000000 ? (method)v->table : table[0];
    assert(destroy);
    destroy(p);
    assert((uintptr_t)p[1]==21);
    if(v->done)v->done(p);
    free(p);
    fputs("destroyed once\\n",stdout);
}
MS void *jit_get_virtual_object(void **p,int index){
    assert(p && index==0);
    struct Vmt*v=*p;
    while((v->size&0xc0000000)==0xc0000000) v=v->parent;
    method *table=v->table;
    return table ? (void*)table[1] : (void*)jit_object_free;
}
MS int jit_default_tobject_vmt_abi(void){return 1;}
'''
    assert old in STUBS
    tmp=tmp_path_factory.mktemp('stage705_native')
    cfile=tmp/'mock.c';cfile.write_text(STUBS.replace(old,new));so=tmp/'mock.so'
    subprocess.run(['gcc','-shared','-fPIC','-O0',str(cfile),'-o',str(so)],check=True,capture_output=True,timeout=20)
    return so

@pytest.mark.parametrize('source',[DIRECT,CHAIN,MANAGED])
@pytest.mark.parametrize('level',['O0','O3'])
def test_linked_pe64_destructor_execution(linker,destructor_mock,tmp_path,source,level):
    _,exe=compile_pe(linker,source,'pe64',level)
    file=tmp_path/'sample.exe';file.write_bytes(exe)
    result=subprocess.run([sys.executable,'-c',LOADER,str(file),str(destructor_mock)],capture_output=True,timeout=10)
    assert result.returncode==0,(result.returncode,result.stdout,result.stderr)
    assert result.stdout==b'destroyed once\n'
