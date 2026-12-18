"""Stage 715: real PE sizes, per-unit ABI and native DLL-body semantics."""
from pathlib import Path
import re, struct, subprocess, sys, shutil
import pytest
from dbase_runtime_outliner import externalize_runtime_helpers, WRITE, MATERIALIZE
from dbase_compact_codegen import _helper
from dbase_size_optimizer import optimize_dbase_size_assembly
from d64dbase import compile_dbase_to_assembly
from test_stage714 import SOURCE
from test_stage706 import ROOT as OWNER_ROOT
from test_stage704 import linker, mock_dll, LOADER
from windows_asm_line_directives import strip_line_directives

ROOT=Path(__file__).parent
EXAMPLES=ROOT/'examples/dbase/stage715'


def expanded(which):
    p=EXAMPLES/which/'App001.generated.pe32.asm'
    return p.with_suffix('.extern.inc').read_text()+p.read_text().split('\n',1)[1]


def test_exact_attachment_and_linker_metrics(linker):
    metrics=[]
    for which in ('before','after'):
        p=EXAMPLES/which/'App001.generated.pe32.asm'
        obj=linker['assemble_pe32_object_source'](p.read_text(),filename=str(p),include_dirs=(str(p.parent),))
        coff=linker['write_coff32_object'](obj)
        exe=linker['link_coff32_objects']((coff,),entry_symbol='_start',gui=True).executable
        metrics.append((len(p.read_bytes()),len(obj.code),len(coff),len(exe),len(obj.relocations),len(obj.symbols)))
        assert exe[:2]==b'MZ'
        if which=='after':
            assert obj.imports[WRITE.casefold()]==('libd64_qt5.dll',WRITE)
            assert obj.imports[MATERIALIZE.casefold()]==('libd64_qt5.dll',MATERIALIZE)
            assert 'dbaseqtappenddebug' not in obj.imports
            assert '__dbase_o3_write_indirect' not in obj.symbols
            assert '__dbase_o3_exception_materialize_1' not in obj.symbols
            assert '__dbase_o3_exception_materialize_1_bindings' in obj.symbols
    assert all(x>y for x,y in zip(*metrics)),metrics
    out,count=externalize_runtime_helpers(expanded('before'))
    assert count>0 and out.count('call '+WRITE)==5 and out.count('call '+MATERIALIZE)==2
    assert externalize_runtime_helpers(out)==(out,0)


@pytest.mark.parametrize('bits',[32,64])
@pytest.mark.parametrize('owner',[False,True])
def test_both_abis_and_owner_factory(linker,bits,owner):
    target='pe'+str(bits)
    source=(OWNER_ROOT if owner else '')+SOURCE
    raw=compile_dbase_to_assembly(source,target=target).assembly
    out=optimize_dbase_size_assembly(raw,level='O3').assembly
    assert optimize_dbase_size_assembly(out,level='O3').assembly==out
    assert 'call '+WRITE in out and 'call '+MATERIALIZE in out
    assert '\n__dbase_o3_write_indirect:' not in out and '\n__dbase_o3_exception_materialize_1:' not in out
    word='dd' if bits==32 else 'dq'
    assert (f'{word} 0\n    {word} __dbase_cls_exception_create' if owner else f'{word} __dbase_cls_exception_create\n    {word} 0') in out
    a=linker['assemble_'+target+'_object_source']; w=linker['write_coff'+str(bits)+'_object']; l=linker['link_coff'+str(bits)+'_objects']
    obj=a(out); assert l((w(obj),),entry_symbol='_start',gui=True).executable[:2]==b'MZ'
    assert a(raw).exports==obj.exports


def test_owner_factory_pe64_execution(linker,mock_dll,tmp_path):
    outputs=[]
    for level in ('O0','O3'):
        raw=compile_dbase_to_assembly(OWNER_ROOT+SOURCE,target='pe64').assembly
        asm=optimize_dbase_size_assembly(raw,level=level).assembly
        obj=linker['assemble_pe64_object_source'](asm)
        path=tmp_path/(level+'.exe');path.write_bytes(linker['link_coff64_objects']((linker['write_coff64_object'](obj),),entry_symbol='_start',gui=True).executable)
        run=subprocess.run([sys.executable,'-c',LOADER,str(path),str(mock_dll)],capture_output=True,timeout=10)
        assert run.returncode==0,(run.stdout,run.stderr,run.returncode)
        outputs.append(run.stdout)
    assert outputs[0]==outputs[1]==b'ok\r\nok\r\nok\r\nfirst\r\nsecond\r\n'


def test_foreign_reference_and_changed_constructor_are_not_rewritten():
    raw=expanded('before')
    changed=raw.replace('    push 0\n    call __dbase_cls_exception_create\n    add esp, 4\n    mov dword ptr [__dbase_exception_object_ptr], eax',
                        '    push 9\n    call __dbase_cls_exception_create\n    add esp, 4\n    mov dword ptr [__dbase_exception_object_ptr], eax')
    out,_=externalize_runtime_helpers(changed)
    assert '__dbase_o3_exception_materialize_1:' in out
    assert 'call '+MATERIALIZE not in out
    out,_=externalize_runtime_helpers(raw+'\nsection .data\n    dd __dbase_o3_write_indirect_visible\n')
    assert '__dbase_o3_write_indirect:' in out
    assert 'call '+WRITE not in out


def test_module_local_output_binding_and_source_map():
    raw='''bits 32
section .text
__dbase_local_method:
%line 42+2 "module.asm"
    push __dbase_len
    push __dbase_ptr
    call __dbase_o3_write_indirect
    add esp, 8
    ret
section .data
__dbase_len:
    dd 0
__dbase_ptr:
    dd 0
__dbase_output_debug_override:
    dd -1
__dbase_output_format_screen:
    dd 1
__dbase_output_debug_visible:
    dd 0
'''+ '\n'.join(_helper(32))+'\n'
    out,_=externalize_runtime_helpers(raw)
    assert 'push __dbase_o3_indirect_state' in out and '__dbase_o3_indirect_state:' in out
    assert 'call '+WRITE in out
    def ret_location(asm):
        flat,loc=strip_line_directives(asm,'a.asm')
        return loc[next(i for i,s in enumerate(flat.splitlines(),1) if s.strip()=='ret')]
    assert ret_location(raw)==ret_location(out)


def test_exports_and_native_cpp_runtime(tmp_path):
    if not shutil.which('g++'):
        pytest.skip('g++ required')
    d=ROOT/'d64qt5'
    exports=dict(re.findall(r'^\s*(\w+)\s+@(\d+)',(d/'d64qt5_bridge.def').read_text(),re.M))
    assert exports[WRITE]=='1033' and exports[MATERIALIZE]=='1034'
    assert '#include "d64_stage715_runtime_impl.h"' in (d/'d64qt5_bridge.cpp').read_text()
    # Compile the actual bridge header and implementation in C++20 with a
    # minimal output sink. The same file is also executed by the PE64 tests.
    src=r'''
#include "d64qt5_bridge.h"
#include <cassert>
#include <cstdlib>
#include <cstring>
static const char *text="before";
static int length=6, over=-1, screen=1, visible=0, prints=0;
static int failAt=0, allocations=0, releases=0, calls=0;
static bool failFactory=false, clearObject=false;
static char message[64]; static int objectValue;
static void *object=nullptr, *head=nullptr;
static const char *exceptionText="errorX";
static uint32_t exceptionLen=5;
static char *temporary=nullptr;
extern "C" void DBaseQtSetDebugVisible(int v) { assert(v==1 && visible==1); text="after"; length=5; }
extern "C" void DBaseQtAppendDebug(const char *s,int n) { assert(n==5 && !std::memcmp(s,"after",5)); ++prints; }
extern "C" void DBaseQtAppendConsole(const char *s,int n) { assert(n==6 && !std::memcmp(s,"before",6)); ++prints; }
#include "d64_stage715_runtime_impl.h"
static void *allocate(size_t n) { ++allocations; return allocations==failAt ? nullptr : std::malloc(n); }
static void release(void *p) { ++releases; std::free(p); }
static void *create0() { ++calls; return failFactory ? nullptr : &objectValue; }
static void *createOwner(void *p) { assert(!p); return create0(); }
static void setMessage(void *o,const char *s) { assert(o==&objectValue); assert(!s || !std::strcmp(s,"error")); std::strcpy(message,s?s:"oom"); if(clearObject)object=nullptr; }
static const char *getMessage(void *o) { assert(o==&objectValue); return message; }
static int lengthOf(const char *s) { return (int)std::strlen(s); }
static void reset() { allocations=releases=calls=0; failAt=0; failFactory=clearObject=false; exceptionText="errorX"; exceptionLen=5; temporary=nullptr; object=head=nullptr; }
int main() {
    DBaseQtOutputBindings state{&over,&screen,&visible};
    DBaseQtWriteIndirect(&text,&length,&state); assert(prints==1 && visible==1);
    // Explicit module state must take precedence over a different bound state.
    over=0; text="before"; length=6; visible=0;
    DBaseQtWriteIndirect(&text,&length,&state); assert(prints==2 && !visible);
    DBaseQtExceptionBindings s{&exceptionText,&exceptionLen,&temporary,&object,&head,allocate,release,std::memcpy,lengthOf,create0,nullptr,setMessage,getMessage};
    reset(); DBaseQtMakeException(&s); assert(object==&objectValue && head && !temporary && exceptionLen==5 && !std::strcmp(exceptionText,"error") && allocations==2 && releases==1 && calls==1); assert(((void**)head)[0]==object && ((void**)head)[1]==nullptr); std::free(head);
    reset(); s.create0=nullptr; s.createOwner=createOwner; failAt=1; DBaseQtMakeException(&s); assert(head && exceptionLen==3 && !std::strcmp(exceptionText,"oom") && !temporary); std::free(head);
    reset(); failAt=2; DBaseQtMakeException(&s); assert(object && !head && !temporary && releases==1);
    reset(); failFactory=true; DBaseQtMakeException(&s); assert(!object && !head && !temporary && exceptionLen==5 && allocations==1 && releases==1);
    reset(); clearObject=true; DBaseQtMakeException(&s); assert(!object && !head && !temporary && allocations==1);
}
'''
    p=tmp_path/'runtime.cpp';p.write_text(src); exe=tmp_path/'runtime'
    subprocess.run(['g++','-std=c++20','-O2','-Wall','-Wextra','-Werror','-D__cdecl=','-I',str(d),str(p),'-o',str(exe)],check=True,capture_output=True,timeout=20)
    subprocess.run([str(exe)],check=True,capture_output=True,timeout=10)


def test_two_namespaced_coff_modules(linker):
    from dbase_module_coff import namespace_module_object, strip_program_entry_assembly
    # A separately linked Programme keeps its own exception-state descriptor.
    raw=strip_program_entry_assembly(expanded('before'))
    out,_=externalize_runtime_helpers(raw)
    assert 'call '+MATERIALIZE in out
    a=linker['assemble_pe32_object_source']; w=linker['write_coff32_object']
    obj=a(out)
    one=namespace_module_object(obj,ROOT/'one.prg')
    two=namespace_module_object(obj,ROOT/'two.prg')
    name='__dbase_o3_exception_materialize_1_bindings'
    left=next(k for k in one.symbols if k.endswith(name));right=next(k for k in two.symbols if k.endswith(name))
    assert left!=right
    assert any(r.symbol==left for r in one.relocations) and any(r.symbol==right for r in two.relocations)
    main=a('bits 32\nsection .text\nglobal _start\nentry _start\n_start:\n    ret\n')
    assert linker['link_coff32_objects']((w(main),w(one),w(two)),entry_symbol='_start',gui=True).executable[:2]==b'MZ'


def test_runtime_deployment_requires_stage715_exports(tmp_path):
    from d64dbase.native_runtime_deploy import deploy_runtime, REQUIRED_EXPORTS
    assert {WRITE,MATERIALIZE}<=REQUIRED_EXPORTS
    output=tmp_path/'App.exe';dest=tmp_path/'libd64_qt5.dll';dest.write_bytes(b'old')
    def exports(p,machine):
        assert machine==0x14c
        return REQUIRED_EXPORTS if p.read_bytes()==b'new' else REQUIRED_EXPORTS-{WRITE,MATERIALIZE}
    with pytest.raises(FileNotFoundError,match='Stage 719'):
        deploy_runtime(output,'pe32',get_exports=exports,package_root=tmp_path/'pkg')
    dest.write_bytes(b'new')
    assert deploy_runtime(output,'pe32',get_exports=exports,package_root=tmp_path/'pkg')==dest
