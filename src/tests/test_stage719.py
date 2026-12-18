"""Stage 719: exact supplied ASM, inherited VMT ABI and CATCH membership."""
from pathlib import Path
import ctypes
import re
import shutil
import subprocess
import sys
import pytest
from dbase_inheritance_optimizer import compact_inherited_dispatch, EXPORT, GUARD
from dbase_size_optimizer import optimize_dbase_size_assembly
from d64dbase import compile_dbase_to_assembly
from test_stage704 import linker, mock_dll, LOADER
from windows_asm_line_directives import strip_line_directives

ROOT=Path(__file__).parent
SAMPLE=ROOT/'examples/dbase/stage719'


def test_exact_uploaded_assembly(linker):
    metrics=[]
    for variant in ('before','after'):
        p=SAMPLE/variant/'App001.generated.pe32.asm'
        asm=p.read_text()
        obj=linker['assemble_pe32_object_source'](asm, filename=str(p), include_dirs=(str(p.parent),))
        coff=linker['write_coff32_object'](obj)
        exe=linker['link_coff32_objects']((coff,),entry_symbol='_start',gui=True).executable
        metrics.append((len(obj.code),len(obj.data),len(coff),len(exe),len(obj.relocations),len(obj.symbols)))
        assert exe[:2]==b'MZ'
        assert '__dbase_vmt_tstring' in obj.symbols
        if variant=='after':
            assert '__dbase_class_methods_1:' not in asm
            assert '__dbase_class_methods_2:' not in asm
            assert '__dbase_class_methods_3:' not in asm
            assert obj.imports[GUARD]==('libd64_qt5.dll',EXPORT)
            assert 'cmp dword ptr [__dbase_exception_id], 1\n    jb __dbase_catch_next_91\n    cmp dword ptr [__dbase_exception_id], 15\n    ja __dbase_catch_next_91' in asm
    assert metrics[0][1]-metrics[1][1]==108
    assert all(a>b for a,b in zip(*metrics)),metrics


# Source-based CATCH cases include a proper subclass and an unrelated sibling
# interleaved in alphabetical ID order. All matching must remain exact.
CLASSES='''CLASS Exception OF TObject
    PUBLIC Message = "Error."
    PUBLIC Code = 0
ENDCLASS
CLASS AAA OF Exception
ENDCLASS
CLASS AAB OF AAA
ENDCLASS
CLASS AAC OF Exception
ENDCLASS
CLASS AAD OF AAA
ENDCLASS
CLASS AAE OF AAA
ENDCLASS
CLASS AAF OF AAA
ENDCLASS
'''
SOURCE=CLASSES+'''SET DEBUG ON
SET FORMAT TO SCREEN
TRY
    THROW NEW AAB("one")
CATCH (AAA e)
    ? e.Message
CATCH (Exception e)
    ? "wrong"
ENDTRY
TRY
    THROW NEW AAC("two")
CATCH (AAA e)
    ? "wrong"
CATCH (Exception e)
    ? e.Message
ENDTRY
TRY
    THROW NEW AAF("three")
CATCH (AAA e)
    ? e.Message
ENDTRY
'''

@pytest.mark.parametrize('bits',[32,64])
def test_compiler_and_sparse_dispatch(linker,bits):
    target='pe'+str(bits)
    raw=compile_dbase_to_assembly(SOURCE,target=target).assembly
    out=optimize_dbase_size_assembly(raw,level='O3').assembly
    assert '    jb __dbase_catch_next_' in out
    assert '    ja __dbase_catch_next_' in out
    assert optimize_dbase_size_assembly(out,level='O3').assembly==out
    a=linker['assemble_'+target+'_object_source']; w=linker['write_coff'+str(bits)+'_object']; l=linker['link_coff'+str(bits)+'_objects']
    assert l((w(a(out)),),entry_symbol='_start',gui=True).executable[:2]==b'MZ'
    assert optimize_dbase_size_assembly(raw,level='O0').assembly==raw


def test_sparse_dispatch_execution(linker,mock_dll,tmp_path):
    raw=compile_dbase_to_assembly(SOURCE,target='pe64').assembly
    for level in ('O0','O3'):
        asm=optimize_dbase_size_assembly(raw,level=level).assembly
        obj=linker['assemble_pe64_object_source'](asm)
        p=tmp_path/(level+'.exe');p.write_bytes(linker['link_coff64_objects']((linker['write_coff64_object'](obj),),entry_symbol='_start',gui=True).executable)
        proc=subprocess.run([sys.executable,'-c',LOADER,str(p),str(mock_dll)],capture_output=True,timeout=10)
        assert proc.returncode==0,(proc.stdout,proc.stderr)
        assert proc.stdout==b'one\r\ntwo\r\nthree\r\n'


def synthetic(ids, method=False, final_inverse=True):
    prefix='__dbase_cls_tsample_run_' if method else '__dbase_'
    yes=prefix+('catch_match_1' if method else 'catch_handler_1')
    no=prefix+'catch_next_2'
    rows=['bits 32','section .text','__dbase_test:','    jmp __dbase_dispatch','%line 42','__dbase_dispatch:']
    for i,ident in enumerate(ids):
        rows += [f'    cmp dword ptr [__dbase_exception_id], {ident}',f'    {"jne "+no if i==len(ids)-1 and final_inverse else "je "+yes}']
    if not final_inverse: rows += ['    jmp '+no]
    return '\n'.join(rows+[yes+':','    mov eax, 1','    ret',no+':','    xor eax, eax','    ret',''])

@pytest.mark.parametrize('ids',[(1,2,3,4,5),(1,3,4,5,8,10,11,12),(1,3,5)])
@pytest.mark.parametrize('method',[False,True])
@pytest.mark.parametrize('final_inverse',[False,True])
def test_membership_and_maps(ids,method,final_inverse):
    raw=synthetic(ids,method,final_inverse)
    out,_=compact_inherited_dispatch(raw)
    # Interpret only the emitted comparison/branch language, including the
    # original chain, over the complete range and out-of-range unsigned IDs.
    def run(asm,ident):
        rows=[s.strip() for s in asm.splitlines() if s.strip() and not s.startswith('%')]
        labels={s[:-1]:i for i,s in enumerate(rows) if s.endswith(':')}
        pos=labels['__dbase_dispatch']; a=0
        for _ in range(100):
            s=rows[pos];pos+=1
            if s.startswith('cmp '): a=ident-int(s.rsplit(', ',1)[1])
            elif s.split()[0] in ('je','jne','jb','ja','jbe','jmp'):
                op,dest=s.split();take={'je':a==0,'jne':a!=0,'jb':a<0,'ja':a>0,'jbe':a<=0,'jmp':True}[op]
                if take:pos=labels[dest]
            elif s=='mov eax, 1': return True
            elif s=='xor eax, eax':return False
        raise AssertionError('dispatch failed to terminate')
    for ident in [*range(20),0x80000000,0xffffffff]:
        assert run(raw,ident)==run(out,ident)==(ident in ids)
    assert compact_inherited_dispatch(out)==(out,0)
    def loc(asm):
        _,mapping=strip_line_directives(asm,'example.asm')
        return mapping[next(i for i,s in enumerate(asm.splitlines(),1) if s.strip()=='mov eax, 1')]
    assert loc(raw)==loc(out)


VMT_SOURCE='''CLASS TParent OF TObject
    PUBLIC value = 0
    PROCEDURE Free()
        value = 7
        RETURN
ENDCLASS
CLASS TChild OF TParent
    PROCEDURE __del__()
        value = 11
        super().__del__()
        RETURN
ENDCLASS
CLASS TGrand OF TChild
    PROCEDURE __del__()
        value = 12
        super().__del__()
        RETURN
ENDCLASS
x = NEW TGrand()
x.Free()
? x.value
'''

@pytest.mark.parametrize('bits',[32,64])
def test_virtual_override_and_inheritance(linker,bits):
    # TParent defines an actual virtual override, so its full table must stay.
    raw=compile_dbase_to_assembly(VMT_SOURCE,target='pe'+str(bits)).assembly
    out=optimize_dbase_size_assembly(raw,level='O3').assembly
    word='dd' if bits==32 else 'dq'
    assert f'{word} __dbase_cls_tparent_free' in out
    for name in ('tchild','tgrand'):
        vmt=out.split('__dbase_vmt_'+name+':',1)[1].split('__dbase_vmt_'+name+'_name:',1)[0]
        assert f'{word} 0xC00000' in vmt and f'{word} __dbase_cls_{name}___del__' in vmt
    assert out.count('call '+GUARD)==1
    assert optimize_dbase_size_assembly(out,level='O3').assembly==out
    a=linker['assemble_pe'+str(bits)+'_object_source']; w=linker['write_coff'+str(bits)+'_object']; l=linker['link_coff'+str(bits)+'_objects']
    assert l((w(a(out)),),entry_symbol='_start',gui=True).executable[:2]==b'MZ'


def test_external_table_reference_prevents_removal():
    raw=compile_dbase_to_assembly(VMT_SOURCE,target='pe32').assembly
    raw+='\nsection .data\n    dd __dbase_class_methods_2\n'
    out,_=compact_inherited_dispatch(raw)
    assert '__dbase_class_methods_2:' in out


@pytest.mark.skipif(sys.platform!='linux' or not shutil.which('g++'),reason='native C++ test requires Linux/G++')
def test_real_runtime_inherited_vmt(tmp_path):
    stub=tmp_path/'stub.cpp';stub.write_text('#include <cstdlib>\nextern "C" void* _jit_calloc(unsigned n,unsigned s){return std::calloc(n,s);}\nextern "C" void _jit_free(void *p){std::free(p);}\nextern "C" int _jit_printf(const char*,...){return 0;}\n')
    so=tmp_path/'runtime.so'
    a=tmp_path/'jit.o'; b=tmp_path/'stub.o'
    for cmd in (['g++','-std=c++20','-fPIC','-fpermissive','-DDLL_BUILD','-D__declspec(x)=','-I'+str(ROOT/'runtime'),'-c',str(ROOT/'runtime/jitObject.cc'),'-o',str(a)],
                ['g++','-std=c++20','-fPIC','-c',str(stub),'-o',str(b)],
                ['g++','-shared',str(a),str(b),'-o',str(so)]):
        proc=subprocess.run(cmd,capture_output=True,text=True,timeout=20)
        assert proc.returncode==0,proc.stderr
    lib=ctypes.CDLL(str(so));vp=ctypes.c_void_p
    class Header(ctypes.Structure):
        _fields_=[('parent',vp),('name',vp),('size',ctypes.c_uint32),('init',vp),('done',vp),('destroy',vp)]
    for name,args,result in [('jit_get_virtual_vmt',[vp,ctypes.c_uint32],vp),('jit_class_instance_size',[vp],ctypes.c_uint32),('jit_object_instance_new',[vp],vp),('jit_object_free',[vp],None),('jit_get_virtual_object',[vp,ctypes.c_uint32],vp),('jit_vmt_inherit_abi',[],ctypes.c_uint32)]:
        f=getattr(lib,name);f.argtypes=args;f.restype=result
    assert lib.jit_vmt_inherit_abi()==1
    callback=ctypes.CFUNCTYPE(None,vp);calls=[]
    @callback
    def parent_destroy(p):calls.append('parent')
    @callback
    def child_destroy(p):calls.append('child')
    @callback
    def grand_destroy(p):calls.append('grand')
    @callback
    def custom(p):calls.append('custom')
    addr=lambda f:ctypes.cast(f,vp).value
    n=ctypes.sizeof(vp)
    table=(vp*9)(addr(parent_destroy),*([addr(custom)]*8))
    parent=Header(size=0x80000000|n,destroy=ctypes.addressof(table))
    child=Header(parent=ctypes.addressof(parent),size=0xc0000000|n,destroy=addr(child_destroy))
    grand=Header(parent=ctypes.addressof(child),size=0xc0000000|n,destroy=addr(grand_destroy))
    for h,destructor in [(parent,'parent'),(child,'child'),(grand,'grand')]:
        assert lib.jit_class_instance_size(ctypes.byref(h))==n
        for i in range(8):assert lib.jit_get_virtual_vmt(ctypes.byref(h),i)==addr(custom)
        p=lib.jit_object_instance_new(ctypes.byref(h));assert p
        callback(lib.jit_get_virtual_object(p,0))(p)
        lib.jit_object_free(p)
        assert calls[-2:]==['custom',destructor]
    # Runtime-provided root table, and a malformed inherited parent chain.
    root=Header(size=0x80000000|n)
    leaf=Header(parent=ctypes.addressof(root),size=0xc0000000|n,destroy=addr(child_destroy))
    for i in range(8):assert lib.jit_get_virtual_vmt(ctypes.byref(leaf),i)==lib.jit_get_virtual_vmt(ctypes.byref(root),i)
    assert not lib.jit_get_virtual_vmt(ctypes.byref(leaf),8)
    leaf.parent=ctypes.addressof(leaf)
    assert not lib.jit_get_virtual_vmt(ctypes.byref(leaf),0)


def test_runtime_deployment_requires_new_export(tmp_path):
    from d64dbase.native_runtime_deploy import deploy_runtime, REQUIRED_EXPORTS
    assert EXPORT in REQUIRED_EXPORTS
    out=tmp_path/'App.exe';dll=tmp_path/'libd64_qt5.dll';dll.write_bytes(b'old')
    def exports(p,machine):
        assert machine==0x14c
        return REQUIRED_EXPORTS if p.read_bytes()==b'new' else REQUIRED_EXPORTS-{EXPORT}
    with pytest.raises(FileNotFoundError,match='Stage 719'):
        deploy_runtime(out,'pe32',get_exports=exports,package_root=tmp_path/'pkg')
    dll.write_bytes(b'new')
    assert deploy_runtime(out,'pe32',get_exports=exports,package_root=tmp_path/'pkg')==dll


@pytest.mark.parametrize('bits',[32,64])
def test_multiple_coff_inherited_vmt(linker,tmp_path,bits):
    from dbase_module_coff import strip_program_entry_assembly, namespace_module_object
    target='pe'+str(bits)
    sources=[VMT_SOURCE,VMT_SOURCE.replace('TParent','TOtherParent').replace('TChild','TOtherChild').replace('TGrand','TOtherGrand')]
    a=linker['assemble_'+target+'_object_source']; w=linker['write_coff'+str(bits)+'_object']; l=linker['link_coff'+str(bits)+'_objects']
    blobs=[]
    for i,src in enumerate(sources):
        raw=compile_dbase_to_assembly(src,target=target).assembly
        if i:raw=strip_program_entry_assembly(raw)
        asm=optimize_dbase_size_assembly(raw,level='O3').assembly
        assert 'call '+GUARD in asm
        obj=a(asm)
        if i:
            # Keep all symbols private here: the runtime classes from both
            # translation units intentionally have their own VMT identities.
            from dataclasses import replace
            obj=namespace_module_object(replace(obj,exports={}),tmp_path/'member.prg')
        blobs.append(w(obj))
    assert l(blobs,entry_symbol='_start',gui=True).executable[:2]==b'MZ'
