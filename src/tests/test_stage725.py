from pathlib import Path
import subprocess, sys
import pytest
from dbase_project_units import (build_project_units,project_unit_scope,validate_project_units,
    MARKER,shared_symbol)
from dbase_project_exceptions import (build_project_registry,project_exception_scope,
    drop_member_cleanup,finalize_project_assembly,validate_project_objects)
from dbase_module_coff import (strip_program_entry_assembly,strip_dbase_library_entry_assembly,
    namespace_module_object)
from dbase_size_optimizer import optimize_dbase_size_assembly
from d64dbase import compile_dbase_to_assembly
from test_stage704 import linker, mock_dll, LOADER
from contextlib import nullcontext

ROOT='''#ifndef ROOT_GUARD
#define ROOT_GUARD
CLASS TObject OF CUSTOM
    PUBLIC Parent = NULL
    PROCEDURE __ini__(AOwner)
        Parent = AOwner
    RETURN
ENDCLASS
#endif
'''
BASE='''#ifndef BASE_GUARD
#define BASE_GUARD
#include "root.prg"
CLASS TBase OF TObject
    PUBLIC Number = 42
    PROCEDURE Change(n)
        Number = n
    RETURN
ENDCLASS
#endif
'''
CHILD='''#ifndef CHILD_GUARD
#define CHILD_GUARD
#include "base.prg"
CLASS TChild OF TBase
    PUBLIC String = "hello"
    PROCEDURE SetText(s)
        String = s
    RETURN
ENDCLASS
#endif
'''
MAIN='''#include "child.prg"
SET DEBUG ON
SET FORMAT TO SCREEN
o = NEW TChild()
? o.Number
o.Change(17)
? o.Number
o.SetText("world")
? o.String
'''

def files(tmp, main=MAIN):
    out=[]
    for name,src in [('main.prg',main),('root.prg',ROOT),('base.prg',BASE),('child.prg',CHILD)]:
        p=tmp/name;p.write_text(src);out.append((p,src))
    return out


def build(linker,sources,target,level,library=False,split=True):
    plan=build_project_units(sources,target=target,level=level,library=library) if split else None
    registry=None if library else build_project_registry(sources,target=target)
    asm,objs,coff=[],[],[]
    for i,(p,src) in enumerate(sources):
        with (project_unit_scope(plan,p) if split else nullcontext()), (project_exception_scope(registry,owner=i==0) if registry else nullcontext()):
            a=compile_dbase_to_assembly(src,filename=str(p),target=target,source_kind='library' if library else 'program').assembly
        if i:
            a=strip_dbase_library_entry_assembly(a) if library else drop_member_cleanup(strip_program_entry_assembly(a))
        a=optimize_dbase_size_assembly(a,level=level).assembly
        if registry:a=finalize_project_assembly(a,registry,owner=i==0,level=level)
        asm.append(a)
        obj=linker['assemble_'+target+'_object_source'](a)
        if i:obj=namespace_module_object(obj,p,hide_tobject_exports=True)
        objs.append(obj)
        coff.append(linker['write_coff'+target[2:]+'_object'](obj))
    parsed=[linker['parse_coff'+target[2:]+'_object'](c) for c in coff]
    if split:validate_project_units(parsed,plan)
    if registry:validate_project_objects(parsed,expected=registry)
    exe=linker['link_coff'+target[2:]+'_objects'](coff,entry_symbol='__d64_dll_entry' if library else '_start',gui=True,dll=library,dll_name='test.dll' if library else None).executable
    return asm,objs,coff,exe,plan

@pytest.mark.parametrize('target',['pe32','pe64'])
@pytest.mark.parametrize('level',['O0','O3'])
def test_separate_native_classes(linker,tmp_path,target,level):
    sources=files(tmp_path)
    asm,objs,coff,exe,plan=build(linker,sources,target,level)
    assert exe[:2]==b'MZ'
    for i,name in enumerate(('tobject','tbase','tchild'),1):
        label='__dbase_vmt_'+name
        assert label+':' in asm[i]
        assert sum(label+':' in a for a in asm)==1
        assert sum(('__dbase_cls_'+name+'_create:') in a for a in asm)==1
        assert label in objs[i].symbols
    assert 'call __dbase_cls_tchild_create' in asm[0]
    assert '__dbase_cls_tchild_create:' not in asm[0]
    assert sum('__dbase_cls_concat3:' in a for a in asm)==1
    assert '__dbase_cls_tbase_fields_init' in objs[3].externals or any(r.symbol=='__dbase_cls_tbase_fields_init' for r in objs[3].relocations)
    if level=='O3':assert not any('__dbase_exception_id:' in a for a in asm)
    print(target,level,'split',sum(len(a.encode()) for a in asm),sum(map(len,coff)),len(exe))

@pytest.mark.parametrize('level',['O0','O3'])
def test_real_execution(linker,mock_dll,tmp_path,level):
    sources=files(tmp_path)
    _,_,_,exe,_=build(linker,sources,'pe64',level)
    path=tmp_path/'app.exe';path.write_bytes(exe)
    result=subprocess.run([sys.executable,'-c',LOADER,str(path),str(mock_dll)],capture_output=True,timeout=10)
    assert result.returncode==0,(result.stdout,result.stderr)
    assert result.stdout==b'42\r\n17\r\nworld\r\n'

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_dll_split(linker,tmp_path,target):
    sources=files(tmp_path,main='#include "child.prg"\n')
    asm,objs,coff,exe,_=build(linker,sources,target,'O3',library=True)
    assert exe[:2]==b'MZ'
    assert '__dbase_cls_tobject_classtype' in objs[1].exports
    assert '__dbase_cls_tchild_create' in objs[3].exports
    assert not objs[0].exports
    assert sum('__dbase_vmt_tchild:' in a for a in asm)==1


def test_baseline_duplicate_sizes(linker,tmp_path):
    sources=files(tmp_path)
    # The old Stage 724 path may duplicate native classes in the main and
    # each member; private namespace hides the duplicated definitions.
    old=build(linker,sources,'pe32','O3',split=False)
    new=build(linker,sources,'pe32','O3')
    assert sum('__dbase_vmt_tobject:' in a for a in old[0])==4
    assert sum('__dbase_vmt_tobject:' in a for a in new[0])==1
    print('PE32 before/after ASM COFF EXE',*[ (sum(len(a.encode()) for a in r[0]),sum(map(len,r[2])),len(r[3])) for r in (old,new)])
    assert sum(map(len,new[2]))<sum(map(len,old[2]))
    assert len(new[3])<len(old[3])


def test_conflicts_and_top_level(tmp_path):
    src=files(tmp_path)
    with pytest.raises(ValueError,match='Top-Level'):
        build_project_units(src[:-1]+[(src[-1][0],CHILD+'? "side effect"\n')])
    with pytest.raises(ValueError,match='mehrfach|unterschiedlich'):
        build_project_units(src[:-1]+[(src[-1][0],CHILD.replace('hello','other'))])

@pytest.mark.parametrize('level',['O0','O3'])
def test_separate_procedure_function(linker,mock_dll,tmp_path,level):
    main='''#include "func.prg"
#include "proc.prg"
SET DEBUG ON
SET FORMAT TO SCREEN
? Twice(4)
Show("World")
? Twice(5)
'''
    func='''#ifndef F_GUARD
#define F_GUARD
FUNCTION Twice(x)
RETURN x + x
#endif
'''
    proc='''#include "func.prg"
PROCEDURE Show(t)
    ? "hello " + t
    ? Twice(6)
RETURN
'''
    sources=[]
    for n,s in [('main.prg',main),('func.prg',func),('proc.prg',proc)]:
        p=tmp_path/n;p.write_text(s);sources.append((p,s))
    # The same macro guard avoids redeclaring Twice through proc.prg.
    asm,objs,coff,exe,_=build(linker,sources,'pe64',level)
    assert '__dbase_function_twice__number:' in asm[1]
    assert '__dbase_function_twice__number:' not in asm[0]+asm[2]
    assert '__dbase_procedure_show__string:' in asm[2]
    assert '__dbase_procedure_show__string:' not in asm[0]+asm[1]
    assert not objs[1].bss_size and not objs[2].bss_size
    path=tmp_path/'app.exe';path.write_bytes(exe)
    result=subprocess.run([sys.executable,'-c',LOADER,str(path),str(mock_dll)],capture_output=True,timeout=10)
    assert result.returncode==0,(result.stdout,result.stderr)
    assert result.stdout==b'8\r\nhello World\r\n12\r\n10\r\n'

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_member_exception_and_stale(linker,mock_dll,tmp_path,target):
    member='''CLASS TThrower OF TObject
    PROCEDURE Fail()
        THROW NEW Exception("oops")
    RETURN
ENDCLASS
'''
    main='''#include "member.prg"
SET DEBUG ON
SET FORMAT TO SCREEN
o = NEW TThrower()
TRY
    o.Fail()
CATCH (Exception e)
    ? e.Message
ENDTRY
'''
    sources=[]
    for name,src in [('main.prg',main),('member.prg',member)]:
        p=tmp_path/name;p.write_text(src);sources.append((p,src))
    asm,objs,coff,exe,plan=build(linker,sources,target,'O3')
    assert sum('__dbase_raise_exception:' in a for a in asm)==1
    assert '__dbase_exception_id:' in asm[0] and '__dbase_exception_id:' not in asm[1]
    parse=linker['parse_coff'+target[2:]+'_object']
    parsed=[parse(c) for c in coff]
    with pytest.raises(ValueError,match='veraltetes'):
        validate_project_units(parsed[::-1],plan)
    new=build_project_units([(sources[0][0],main+'// changed\n'),sources[1]],target=target,level='O3')
    with pytest.raises(ValueError,match='veraltetes'):
        validate_project_units(parsed,new)
    if target=='pe64':
        path=tmp_path/'app.exe';path.write_bytes(exe)
        result=subprocess.run([sys.executable,'-c',LOADER,str(path),str(mock_dll)],capture_output=True,timeout=10)
        assert result.returncode==0,(result.stdout,result.stderr)
        assert result.stdout==b'oops\r\n'

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_include_only_owner_and_compressed_coff(linker,tmp_path,target):
    p=tmp_path/'common.prg';p.write_text(ROOT)
    sources=[]
    for name,src in [('main.prg','#include "base.prg"\n#include "child.prg"\n? "ok"\n'),
                    ('base.prg',BASE.replace('root.prg','common.prg')),('child.prg',CHILD)]:
        p=tmp_path/name;p.write_text(src);sources.append((p,src))
    asm,objs,coff,exe,plan=build(linker,sources,target,'O3')
    assert sum('__dbase_vmt_tobject:' in a for a in asm)==1
    assert '__dbase_vmt_tobject:' in asm[0]
    write=linker['write_coff'+target[2:]+'_object'];parse=linker['parse_coff'+target[2:]+'_object']
    compact=[write(o,compress_metadata=True) for o in objs]
    validate_project_units([parse(c) for c in compact],plan)
    assert linker['link_coff'+target[2:]+'_objects'](compact,entry_symbol='_start',gui=True).executable[:2]==b'MZ'
