"""Stage 703: public native fields in normal dBASE expressions."""
import re
import pytest
from d64dbase import compile_dbase_to_assembly
from d64dbase.compiler import DBaseCompilerError, dbase_uses_debug_output
from dbase_size_optimizer import optimize_dbase_size_assembly
from test_stage702 import SOURCE, entry

PRINTS = '? oString.string + "\\n"\n? oString.length + "\\n"\n'

@pytest.mark.parametrize('target', ['pe32', 'pe64'])
@pytest.mark.parametrize('operator,fragments', [('?',6),('??',4)])
def test_user_case(target, operator, fragments):
    source = SOURCE + PRINTS.replace('?',operator)
    result = compile_dbase_to_assembly(source,target=target)
    main = entry(result.assembly)
    assert result.uses_debug_output and dbase_uses_debug_output(source,target=target)
    assert result.debug_transcript == result.transcript == ''
    assert main.count('call __dbase_cls_tstring_get_string') == 1
    assert main.count('call __dbase_cls_tstring_get_length') == 1
    assert 'call __dbase_ffi_lstrlenA' in main
    assert 'fild dword ptr [__dbase_temp_number]' in main
    assert 'call __dbase_gcvt' in main
    assert re.search(r'__dbase_text_\d+:\n    db 10\n',result.assembly)
    blocks = re.findall(r'cmp dword ptr \[__dbase_output_debug_override\], -1\n(.*?)\n(__dbase_output_done_\d+):',main,re.S)
    assert len(blocks) == fragments
    for block, done in blocks:
        debug, console = re.split(r'\n__dbase_output_console_\d+:\n',block)
        assert 'call DBaseQtAppendDebug' in debug and 'call DBaseConsoleWrite' not in debug
        assert 'call DBaseConsoleWrite' in console
        assert 'jmp '+done in debug

@pytest.mark.parametrize('settings,expected',[('SET FORMAT TO CONSOLE\n',False),('SET DEBUG OFF\n',False),('SET FORMAT TO CONSOLE\nSET DEBUG ON\n',True)])
def test_output_settings(settings,expected):
    src = SOURCE + settings + PRINTS
    assert compile_dbase_to_assembly(src).uses_debug_output == expected
    assert dbase_uses_debug_output(src) == expected

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_field_expressions_and_snapshot(target):
    src = SOURCE + '''copy = oSTRING.STRING
n = oString.length + 1
s = copy + "!"
? LEN(oString.string)
? $(oString.string, 1, 4)
oString.string = oString.string + "!"
oString.length = oString.length + 1
IF oString.string == s
    ? n
ENDIF
oString.Free()
? copy
'''
    result=compile_dbase_to_assembly(src,target=target)
    main=entry(result.assembly)
    assert main.count('call __dbase_cls_tstring_get_string') == 5
    assert main.count('call __dbase_cls_tstring_get_length') == 2
    assert 'call __dbase_cls_tstring_set_string' in main
    assert 'call __dbase_cls_tstring_set_length' in main
    assert 'call __dbase_malloc' in main and 'call __dbase_memcpy' in main
    assert 'call __dbase_obj_jit_get_virtual_object' in main
    assert 'native_field_null' in main

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_inherited_field(target):
    src='''CLASS Parent OF TObject
PUBLIC Text = "abc"
ENDCLASS
CLASS Child OF Parent
ENDCLASS
obj = NEW Child()
? OBJ.TEXT + "!"
'''
    main=entry(compile_dbase_to_assembly(src,target=target).assembly)
    assert 'call __dbase_cls_parent_get_text' in main

@pytest.mark.parametrize('text,match',[
    ('? oString.secret + "!"','PRIVATE PROPERTY'),
    ('? oString.missing + "!"','Unbekannte Klassen-Property'),
    ('? missing.string + "!"','vor seiner Verwendung nicht zugewiesen'),
])
def test_invalid_fields(text,match):
    src=SOURCE.replace('PUBLIC string = ""','PUBLIC string = ""\n    PRIVATE secret = "x"')
    with pytest.raises(DBaseCompilerError,match=match):
        compile_dbase_to_assembly(src+text+'\n')

@pytest.fixture(scope='module')
def linker():
    from test_stage605_link import _load_pe_linker
    return _load_pe_linker()

@pytest.mark.parametrize('target',['pe32','pe64'])
@pytest.mark.parametrize('level',['O0','O1','O2','O3'])
def test_real_coff_pe(target,level,linker):
    source = SOURCE + PRINTS + 'copy = oString.string + "!"\nn = oString.length + 1\n? copy\n? n\noString.Free()\n'
    asm = optimize_dbase_size_assembly(compile_dbase_to_assembly(source,target=target).assembly,level=level).assembly
    main = entry(asm)
    assert 'call __dbase_cls_tstring_get_string' in main
    assert 'call __dbase_cls_tstring_get_length' in main
    if level in ('O2','O3'):
        assert 'call DBaseQtRuntimeWriteText' in main
    obj=linker['assemble_'+target+'_object_source'](asm)
    bits=target[-2:]
    data=linker['write_coff'+bits+'_object'](obj)
    result=linker['link_coff'+bits+'_objects']((data,),entry_symbol='_start',gui=True)
    assert result.executable[:2]==b'MZ'
