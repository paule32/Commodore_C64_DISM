"""Stage 706: owner constructors and VMT initialization."""
import platform, shutil, subprocess, sys
import pytest
from d64dbase import compile_dbase_to_assembly, DBaseCompilerError
from test_stage704 import compile_pe, linker, STUBS, LOADER
ROOT = '''CLASS TObject OF CUSTOM
    PUBLIC Parent = NULL
    PROCEDURE __ini__(AOwner)
        Parent = AOwner
        RETURN
ENDCLASS
'''
SOURCE = ROOT + '''CLASS TChild OF TObject
ENDCLASS
CLASS TForward OF TChild
    PROCEDURE __ini__(AOwner)
        super().__ini__(AOwner)
        RETURN
ENDCLASS
CLASS TString OF TObject
    PUBLIC string = ""
    PUBLIC length = 0
    PROCEDURE __ini__(AString)
        super().__ini__()
        string = AString
        length = LEN(AString)
        RETURN
ENDCLASS
owner = NEW TObject()
child = NEW TChild(owner)
forward = NEW TForward(owner)
s = NEW TString("abc")
? s.length
s.Free()
forward.Free()
child.Free()
owner.Free()
'''
@pytest.mark.parametrize('target',['pe32','pe64'])
@pytest.mark.parametrize('level',['O0','O3'])
def test_owner_link(linker,target,level):
    asm,exe=compile_pe(linker,SOURCE,target,level)
    assert exe[:2]==b'MZ'
    root=asm.split('__dbase_vmt_tobject:',1)[1].split('__dbase_vmt_tobject_name:',1)[0]
    assert '__dbase_cls_tobject_fields_init' in root and '__dbase_cls_tobject___ini__' not in root
    assert ('0x80000018' if target=='pe64' else '0x8000000C') in root
    assert 'call __dbase_cls_tobject___ini__' in asm
    assert asm.count('call __dbase_native_cstr_free')==1
@pytest.mark.parametrize('target',['pe32','pe64'])
@pytest.mark.parametrize('arg',['"bad"','123','unknown'])
def test_bad_owner(target,arg):
    with pytest.raises(DBaseCompilerError,match='Owner-Konstruktor'):
        compile_dbase_to_assembly(ROOT+'o = NEW TObject('+arg+')\n',target=target)
@pytest.mark.parametrize('target',['pe32','pe64'])
def test_explicit_null(target):
    asm=compile_dbase_to_assembly(ROOT.replace('PUBLIC Parent = NULL','PUBLIC Parent')+'a = NEW TObject(NULL)\n',target=target).assembly
    assert 'call __dbase_cls_tobject_create' in asm
@pytest.mark.parametrize('target',['pe32','pe64'])
def test_exception_fallback(linker,target):
    _,exe=compile_pe(linker,ROOT+'''TRY
    THROW NEW Exception("error")
CATCH (Exception e)
    ? e.Message
ENDTRY
''',target,'O0')
    assert exe[:2]==b'MZ'
@pytest.fixture(scope='module')
def owner_mock(tmp_path_factory):
    if sys.platform!='linux' or platform.machine()!='x86_64' or not shutil.which('gcc'):
        pytest.skip('Linux x86-64/GCC required')
    old='MS void jit_object_free(void **p){if(p){struct Vmt*v=*p;if(v->done)v->done(p);free(p);}}'
    new='''static int freed;
MS void jit_object_free(void **p){
    assert(p); struct Vmt*v=*p;
    if(!strcmp(v->name,"TObject")){assert(!p[1] && freed==3);}
    else if(!strcmp(v->name,"TString")){assert(!p[1]);}
    else {assert(p[1]); void **owner=p[1]; struct Vmt *ov=*owner;
          assert(!strcmp(ov->name,"TObject") && !owner[1]);}
    ++freed; if(v->done)v->done(p); free(p);
}
MS void *jit_get_virtual_object(void **p,int index){
    assert(p && index==0); struct Vmt*v=*p;
    while((v->size&0xc0000000)==0xc0000000) v=v->parent;
    method *table=v->table;
    return table ? (void*)table[1] : (void*)jit_object_free;
}
MS int jit_default_tobject_vmt_abi(void){return 1;}
'''
    assert old in STUBS
    tmp=tmp_path_factory.mktemp('stage706_native'); cfile=tmp/'mock.c'; so=tmp/'mock.so'
    cfile.write_text(STUBS.replace(old,new))
    subprocess.run(['gcc','-shared','-fPIC','-O0',str(cfile),'-o',str(so)],check=True,capture_output=True,timeout=20)
    return so
@pytest.mark.parametrize('level',['O0','O3'])
def test_linked_owner_execution(linker,owner_mock,tmp_path,level):
    _,exe=compile_pe(linker,SOURCE,'pe64',level)
    f=tmp_path/'owner.exe';f.write_bytes(exe)
    r=subprocess.run([sys.executable,'-c',LOADER,str(f),str(owner_mock)],capture_output=True,timeout=10)
    assert r.returncode==0,(r.stdout,r.stderr,r.returncode)
    assert r.stdout==b'3\r\n'

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_shipped_root_with_owner(linker,target):
    from pathlib import Path
    source=(Path(__file__).parent/'runtime/dbase/src/System.Objects.prg').read_text(encoding='utf-8')
    source=source.replace('    procedure __ini__\n        return',
        '    PUBLIC Parent = NULL\n    procedure __ini__(AOwner)\n        Parent = AOwner\n        return')
    source+='\nCLASS TChild OF TObject\nENDCLASS\np = NEW TObject(NULL)\nc = NEW TChild(p)\nc.Free()\np.Free()\n'
    asm,exe=compile_pe(linker,source,target,'O3')
    assert exe[:2]==b'MZ'
    assert 'call __dbase_ffi_jit_object_free' in asm
    assert 'call __dbase_cls_tobject___ini__' in asm
