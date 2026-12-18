"""Stage 718: real multi-COFF linking and project-wide exception ABI."""
from pathlib import Path
import re, subprocess, sys
import pytest
from dbase_project_exceptions import (build_project_registry, project_exception_scope,
    current_project_exceptions, drop_member_cleanup, finalize_project_assembly,
    validate_project_objects, NAMES, MARKER)
from dbase_module_coff import strip_program_entry_assembly, namespace_module_object, module_namespace
from dbase_size_optimizer import optimize_dbase_size_assembly
from d64dbase import compile_dbase_to_assembly
from test_stage704 import linker, mock_dll, LOADER

MAIN='''SET DEBUG ON
SET FORMAT TO SCREEN
TRY
    THROW NEW Exception("main")
CATCH (Exception e)
    ? e.Message
ENDTRY
'''
MEMBER='''CLASS Exception OF TObject
    PUBLIC Message = "Error."
    PUBLIC Code = 0
ENDCLASS
CLASS AAAException OF Exception ENDCLASS
CLASS ZTest OF TObject
    PROCEDURE __ini__()
        THROW NEW AAAException("from module")
    RETURN
ENDCLASS
'''


def compile_unit(source, registry, *, owner, level='O3'):
    with project_exception_scope(registry, owner=owner):
        a=compile_dbase_to_assembly(source,target=registry.target).assembly
    if not owner:
        a=drop_member_cleanup(strip_program_entry_assembly(a))
    a=optimize_dbase_size_assembly(a,level=level).assembly
    return finalize_project_assembly(a,registry,owner=owner,level=level)


@pytest.mark.parametrize('bits',[32,64])
@pytest.mark.parametrize('level',['O0','O3'])
def test_shared_storage_and_registry(linker,tmp_path,bits,level):
    target='pe'+str(bits)
    sources=[('main.prg',MAIN),('member.prg',MEMBER)]
    registry=build_project_registry(sources,target=target)
    assert registry.types['aaaexception'][2]==1
    assert registry.types['exception'][2]==3
    assert build_project_registry(list(reversed(sources)),target=target).fingerprint==registry.fingerprint
    owner,member=[compile_unit(src,registry,owner=i==0,level=level) for i,(_,src) in enumerate(sources)]
    assert all(f'{n}:' in owner and f'{n}:' not in member for n in NAMES)
    assert owner.count('__dbase_exception_cleanup_all:')==1
    assert '__dbase_exception_cleanup_all:' not in member
    assert 'extern __dbase_exception_id' in member
    assert re.search(r'cmp dword ptr \[__dbase_exception_id\], 1\b',owner)
    assert re.search(r'mov dword ptr \[__dbase_exception_id\], 1\b',member)
    assemble=linker['assemble_'+target+'_object_source']; write=linker['write_coff'+str(bits)+'_object']; parse=linker['parse_coff'+str(bits)+'_object']
    objs=[assemble(owner),namespace_module_object(assemble(member),tmp_path/'member.prg',hide_tobject_exports=True)]
    assert all(n in objs[0].symbols for n in NAMES)
    assert not any(n in objs[1].symbols for n in NAMES)
    assert any(r.symbol=='__dbase_exception_id' for r in objs[1].relocations)
    payload=[write(o) for o in objs]
    validate_project_objects([parse(p) for p in payload])
    exe=linker['link_coff'+str(bits)+'_objects'](payload,entry_symbol='_start',gui=True).executable
    assert exe[:2]==b'MZ'
    # Check relative offsets required by packed CATCH memcpy.
    offsets=objs[0].symbols
    assert offsets[NAMES[-1]]-offsets[NAMES[0]]==(104 if bits==64 else 88)
    assert offsets['__dbase_exception_class_type']-offsets['__dbase_exception_message_type']==(24 if bits==64 else 20)
    with pytest.raises(ValueError,match='Projektregister'):
        validate_project_objects([parse(payload[1]),parse(payload[0])])


@pytest.mark.parametrize('target',['pe32','pe64'])
def test_member_needs_context_even_when_main_does_not(linker,tmp_path,target):
    r=build_project_registry([('main.prg','? "hello"'),('member.prg',MEMBER)],target=target)
    main=compile_unit('? "hello"',r,owner=True)
    member=compile_unit(MEMBER,r,owner=False)
    assert 'call __dbase_exception_cleanup_all' in main
    assert all(n+':' in main for n in NAMES)
    assert 'extern __dbase_exception_id' in member
    a=linker['assemble_'+target+'_object_source'];w=linker['write_coff'+target[2:]+'_object']
    assert linker['link_coff'+target[2:]+'_objects']([w(a(main)),w(namespace_module_object(a(member),tmp_path/'lib.prg',hide_tobject_exports=True))],entry_symbol='_start',gui=True).executable[:2]==b'MZ'


@pytest.mark.parametrize('target',['pe32','pe64'])
def test_no_exception_context_at_o3(target):
    r=build_project_registry([('main.prg','? "hello"'),('member.prg','? "unused"')],target=target)
    assert not r.needed
    for owner in (True,False):
        a=compile_unit('? "hello"',r,owner=owner)
        assert not any(n+':' in a or 'extern '+n in a for n in NAMES)
        assert MARKER in a


def test_registry_include_and_conflict(tmp_path):
    inc=tmp_path/'errors.prg';inc.write_text('CLASS Exception OF TObject ENDCLASS\nCLASS AAAException OF Exception ENDCLASS\n')
    r=build_project_registry([(tmp_path/'main.prg','#include "errors.prg"\n? "ok"')])
    assert 'aaaexception' in r.types and not r.needed
    with pytest.raises(ValueError,match='Basisklasse'):
        build_project_registry([(tmp_path/'main.prg','#include "errors.prg"'),('other.prg','CLASS AAAException OF TObject ENDCLASS')])
    with pytest.raises(RuntimeError):
        with project_exception_scope(r):
            raise RuntimeError()
    assert current_project_exceptions() is None


def test_registry_staleness(linker,tmp_path):
    a=linker['assemble_pe32_object_source'];w=linker['write_coff32_object'];p=linker['parse_coff32_object']
    r=build_project_registry([('main.prg',MAIN),('member.prg',MEMBER)])
    r2=build_project_registry([('main.prg',MAIN)])
    main=p(w(a(compile_unit(MAIN,r2,owner=True))))
    member=p(w(namespace_module_object(a(compile_unit(MEMBER,r,owner=False)),tmp_path/'member.prg')))
    with pytest.raises(ValueError,match='Projektregister'):
        validate_project_objects([main,member])
    owner=p(w(a(compile_unit(MAIN,r,owner=True))))
    with pytest.raises(ValueError,match='veraltet'):
        validate_project_objects([owner,member],expected=r2)
    legacy=p(w(a(compile_dbase_to_assembly(MAIN).assembly)))
    with pytest.raises(ValueError,match='neu kompilieren'):
        validate_project_objects([legacy,member])


def test_cross_module_exception_pe64(linker,mock_dll,tmp_path):
    """Use a native ABI call at an actual compiled TRY call site.

    Cross-unit PRG function calls are not implemented by the frontend yet.
    The test bridges that single call via an external COFF relocation.
    """
    r=build_project_registry([('main.prg',MAIN),('member.prg',MEMBER)],target='pe64')
    member=compile_unit(MEMBER,r,owner=False,level='O3')
    main=compile_unit(MAIN,r,owner=True,level='O3')
    # Replace the top-level THROW materialization with a call to the actual
    # generated member exception helper.  Keep the original catch-dispatch branch or its O3 fallthrough label.
    # Identify the block from the first exception message assignment to catch dispatch.
    pat=r'(?ms)^    mov (?:rax|rcx), __dbase_text_\d+\n(?=    mov qword ptr \[__dbase_exception_message_ptr\])'
    m=re.search(pat,main)
    assert m,main[:5000]
    j=re.search(r'(?m)^(?:    jmp __dbase_catch_dispatch_\d+|__dbase_catch_dispatch_\d+:)\s*$',main[m.start():]); assert j
    end=m.start()+j.start()
    path=tmp_path/'member.prg'
    name=module_namespace(path)+'__dbase_raise_aaaexception'
    main=('extern '+name+'\n'+main[:m.start()]+'    mov rcx, stage718_test_message\n    sub rsp, 40\n    call '+name+'\n    add rsp, 40\n'+main[end:]+'\nsection .data\nstage718_test_message:\n    db 102,114,111,109,32,109,111,100,117,108,101,0\n')
    a=linker['assemble_pe64_object_source'];w=linker['write_coff64_object'];p=linker['parse_coff64_object']
    obj1=a(main);obj2=namespace_module_object(a(member),path,hide_tobject_exports=True)
    objects=[w(obj1),w(obj2)];validate_project_objects([p(x) for x in objects])
    exe=tmp_path/'test.exe';exe.write_bytes(linker['link_coff64_objects'](objects,entry_symbol='_start',gui=True).executable)
    run=subprocess.run([sys.executable,'-c',LOADER,str(exe),str(mock_dll)],capture_output=True,timeout=10)
    assert run.returncode==0,(run.stdout,run.stderr,run.returncode)
    assert run.stdout==b'from module\r\n'


@pytest.mark.parametrize('target',['pe32','pe64'])
def test_unused_exception_class_does_not_keep_context(target):
    lib='CLASS Exception OF TObject\n PUBLIC Message = "Error."\n PUBLIC Code = 0\nENDCLASS\n'
    r=build_project_registry([('main.prg','? "hello"\n'),('lib.prg',lib)],target=target)
    assert not r.needed
    for src,owner in [('? "hello"\n',True),(lib,False),(lib+'? "hello"\n',True)]:
        out=compile_unit(src,r,owner=owner)
        assert not any(n+':' in out or 'extern '+n in out for n in NAMES)
        assert '__dbase_exception_cleanup_all:' not in out


def test_project_registry_gui_assignments(tmp_path):
    from test_stage667 import body
    from textwrap import dedent
    from types import SimpleNamespace
    env={'Path':Path,'Qt':SimpleNamespace(UserRole=1000)}
    exec(dedent(body('_dbase_project_exception_registry')),env)
    def leaf(path, assignment):
        return SimpleNamespace(data=lambda *a:str(path), assignment=assignment)
    def group(*children):
        return SimpleNamespace(childCount=lambda:len(children),child=lambda i:children[i])
    main=tmp_path/'App.prg'; main.write_text(MAIN)
    member=tmp_path/'String.prg'; member.write_text(MEMBER)
    ignored=tmp_path/'Ignored.prg'; ignored.write_text('CLASS Exception OF Wrong ENDCLASS')
    start=leaf(main,'dbase|program')
    selected=SimpleNamespace(path=main,build_target='pe32')
    caller=SimpleNamespace(path=member,build_target='pe32')
    gui=SimpleNamespace(_project_named_current_scope=lambda:('dbase','program'),
                        _dbase_project_document_role=lambda doc:'modules' if doc.path==main else 'programs',
                        project_dbase_group_nodes={'modules':group(start),'programs':group(leaf(member,'dbase|program'),leaf(ignored,'dbase|library'))},
                        _dbase_module_start_item=lambda:start,
                        _project_named_effective_assignment=lambda item:item.assignment,
                        _project_windows_asm_include_paths=lambda *args:())
    fn=env['_dbase_project_exception_registry']
    a,owner=fn(gui,selected,MAIN); b,member_owner=fn(gui,caller,MEMBER)
    assert owner and not member_owner and a==b
    gui._project_named_current_scope=lambda:('dbase','library')
    assert fn(gui,selected,MAIN) is None


@pytest.mark.parametrize('target',['pe32','pe64'])
def test_two_member_private_slots_and_size(linker,tmp_path,target):
    # The ordinary oString handle is private even when names are identical.
    src=MEMBER+'\noString = NEW ZTest()\n'
    sources=[('main.prg',MAIN),('a.prg',src),('b.prg',src.replace('ZTest','ZOther'))]
    r=build_project_registry(sources,target=target)
    a=linker['assemble_'+target+'_object_source'];w=linker['write_coff'+target[2:]+'_object'];p=linker['parse_coff'+target[2:]+'_object']
    results=[]
    for shared in (False,True):
        objs=[]
        asm_bytes=0
        for i,(name,code) in enumerate(sources):
            if shared:
                assembly=compile_unit(code,r,owner=i==0)
            else:
                assembly=compile_dbase_to_assembly(code,target=target).assembly
                if i: assembly=strip_program_entry_assembly(assembly)
                assembly=optimize_dbase_size_assembly(assembly,level='O3').assembly
            asm_bytes+=len(assembly.encode())
            obj=a(assembly)
            if i:
                obj=namespace_module_object(obj,tmp_path/name,hide_tobject_exports=True)
                assert module_namespace(tmp_path/name)+'__dbase_object_ostring' in obj.symbols
            objs.append(obj)
        blobs=[w(obj) for obj in objs]
        if shared:
            validate_project_objects([p(x) for x in blobs])
            assert all(not any(n in obj.symbols for n in NAMES) for obj in objs[1:])
        exe=linker['link_coff'+target[2:]+'_objects'](blobs,entry_symbol='_start',gui=True).executable
        results.append((sum(x.bss_size for x in objs),asm_bytes,sum(map(len,blobs)),len(exe)))
    print(target,'before / after BSS, ASM, COFF, EXE:',results)
    assert results[0][0]-results[1][0]==(184 if target=='pe32' else 224)
    assert results[1][2]<results[0][2]


def test_nested_cross_module_rethrow_and_cleanup(linker,tmp_path):
    import shutil
    from test_stage704 import STUBS
    if sys.platform!='linux' or not shutil.which('gcc'):
        pytest.skip('GCC native harness required')
    main_src='''SET DEBUG ON
SET FORMAT TO SCREEN
TRY
    TRY
        THROW NEW Exception("placeholder")
    CATCH (AAAException e)
        ? e.Message
        ? VARTYPE(e.Message)
        THROW e
    ENDTRY
CATCH (Exception outer)
    ? outer.Message
ENDTRY
'''
    r=build_project_registry([('main.prg',main_src),('member.prg',MEMBER)],target='pe64')
    main=compile_unit(main_src,r,owner=True,level='O3')
    member=compile_unit(MEMBER,r,owner=False,level='O3')
    m=re.search(r'(?m)^    mov (?:rax|rcx), __dbase_text_\d+\n(?=    mov qword ptr \[__dbase_exception_message_ptr\])',main)
    assert m
    j=re.search(r'(?m)^(?:    jmp __dbase_catch_dispatch_\d+|__dbase_catch_dispatch_\d+:)\s*$',main[m.start():]); assert j
    path=tmp_path/'member.prg';name=module_namespace(path)+'__dbase_raise_aaaexception'
    main=('extern '+name+'\n'+main[:m.start()]+'    mov rcx, stage718_test_message\n    sub rsp, 40\n    call '+name+'\n    add rsp, 40\n'+main[m.start()+j.start():]+'\nsection .data\nstage718_test_message:\n    db 102,114,111,109,32,109,111,100,117,108,101,0\n')
    a=linker['assemble_pe64_object_source'];w=linker['write_coff64_object'];p=linker['parse_coff64_object']
    blobs=[w(a(main)),w(namespace_module_object(a(member),path,hide_tobject_exports=True))]
    validate_project_objects([p(x) for x in blobs])
    exe=tmp_path/'nested.exe';exe.write_bytes(linker['link_coff64_objects'](blobs,entry_symbol='_start',gui=True).executable)
    # The real PE code must free the original module object exactly once,
    # even after the inner CATCH rethrows to the outer CATCH.
    src=STUBS.replace('MS void jit_object_free(void **p){if(p){','static int freed=0;\nMS void jit_object_free(void **p){if(p){++freed;').replace('MS void ExitProcess(int status){fflush(stdout);','MS void ExitProcess(int status){assert(freed==1);fflush(stdout);')
    c=tmp_path/'mock.c';c.write_text(src);so=tmp_path/'mock.so'
    subprocess.run(['gcc','-shared','-fPIC','-O0',str(c),'-o',str(so)],check=True,capture_output=True,timeout=20)
    run=subprocess.run([sys.executable,'-c',LOADER,str(exe),str(so)],capture_output=True,timeout=10)
    assert run.returncode==0,(run.stdout,run.stderr,run.returncode)
    assert run.stdout==b'from module\r\nC\r\nfrom module\r\n'


@pytest.mark.parametrize('target',['pe32','pe64'])
def test_gui_import_sidecar_and_att_roundtrip(linker,tmp_path,target):
    from windows_asm_att import intel_to_att
    from windows_asm_macros import externalize_windows_imports
    r=build_project_registry([('main.prg',MAIN),('member.prg',MEMBER)],target=target)
    a=linker['assemble_'+target+'_object_source']; w=linker['write_coff'+target[2:]+'_object'];p=linker['parse_coff'+target[2:]+'_object']
    blobs=[]
    for i,source in enumerate((MAIN,MEMBER)):
        raw=compile_unit(source,r,owner=i==0)
        asm_path=tmp_path/f'{i}.generated.{target}.asm'
        small,inc_path,inc_text=externalize_windows_imports(raw,asm_path)
        if inc_path is not None: inc_path.write_text(inc_text,encoding='utf-8')
        small=intel_to_att(small,target=target)
        obj=a(small,filename=str(asm_path),include_dirs=(str(tmp_path),))
        if i: obj=namespace_module_object(obj,tmp_path/'lib.prg',hide_tobject_exports=True)
        blobs.append(w(obj,compress_metadata=True))
    validate_project_objects([p(x) for x in blobs],expected=r)
    assert linker['link_coff'+target[2:]+'_objects'](blobs,entry_symbol='_start',gui=True).executable[:2]==b'MZ'
