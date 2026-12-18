"""Stage 702: native object output uses the regular runtime channel."""
import re
import pytest
from d64dbase import compile_dbase_to_assembly
from d64dbase.compiler import dbase_uses_debug_output
from dbase_size_optimizer import optimize_dbase_size_assembly

SOURCE = '''CLASS TString OF TObject
    PUBLIC string = ""
    PUBLIC length = 0
    PROCEDURE __ini__(AString)
        string = AString
        length = LEN(AString)
        RETURN
ENDCLASS

oString = NEW TString("Eine Textzeile")
'''
PROPERTIES = '? oString.string\n? oString.length\n'
METHODS = '? oString.ClassName()\n? oString.InstanceSize()\n'


def entry(asm):
    return asm.split('_start:', 1)[1].split('__dbase_exception_unhandled_', 1)[0]


@pytest.mark.parametrize('target', ['pe32', 'pe64'])
@pytest.mark.parametrize('prints', [PROPERTIES, METHODS])
def test_native_output_uses_runtime_dispatch(target, prints):
    result = compile_dbase_to_assembly(SOURCE + prints, target=target)
    main = entry(result.assembly)
    assert result.uses_debug_output
    assert result.transcript == result.debug_transcript == ''  # dynamic values
    assert '__dbase_output_format_screen:\n    dd 1' in result.assembly
    assert '__dbase_output_debug_override:\n    dd -1' in result.assembly
    # Two output fragments per print: value and CR/LF. The console call
    # must occur only in its labeled alternate branch, not on the debug path.
    blocks = re.findall(r'cmp dword ptr \[__dbase_output_debug_override\], -1\n(.*?)\n(__dbase_output_done_\d+):', main, re.S)
    assert len(blocks) == 4
    for block, done in blocks:
        assert 'cmp dword ptr [__dbase_output_format_screen], 0' in block
        assert 'cmp dword ptr [__dbase_output_debug_override], 0' in block
        debug, console = re.split(r'\n__dbase_output_console_\d+:\n', block)
        assert 'call DBaseQtSetDebugVisible' in debug
        assert 'call DBaseQtAppendDebug' in debug
        assert 'call DBaseConsoleWrite' not in debug
        assert 'jmp ' + done in debug
        assert 'call DBaseConsoleWrite' in console
        assert 'call DBaseQtAppendDebug' not in console
    assert main.count('call DBaseQtProcessEvents') == 3  # startup and both prints


@pytest.mark.parametrize('settings,expected', [('', True), ('SET FORMAT TO CONSOLE\n', False), ('SET DEBUG OFF\n', False), ('SET FORMAT TO CONSOLE\nSET DEBUG ON\n', True), ('SET DEBUG OFF\nSET FORMAT TO SCREEN\n', False), ('SET FORMAT TO CONSOLE\nSET FORMAT TO SCREEN\n', True)])
@pytest.mark.parametrize('prints',[PROPERTIES,METHODS])
def test_preview_reports_dynamic_debug_channel(settings, expected, prints):
    source = SOURCE + settings + prints
    assert compile_dbase_to_assembly(source).uses_debug_output == expected
    assert dbase_uses_debug_output(source) == expected


@pytest.fixture(scope='module')
def linker():
    from test_stage605_link import _load_pe_linker
    return _load_pe_linker()


@pytest.mark.parametrize('target', ['pe32', 'pe64'])
@pytest.mark.parametrize('level',['O0','O1','O2','O3'])
def test_real_coff_pe_output(target, level, linker):
    source = SOURCE + PROPERTIES + METHODS + 'SET FORMAT TO CONSOLE\n? oString.string\nSET DEBUG ON\n? oString.length\noString.Free()\n'
    asm = optimize_dbase_size_assembly(compile_dbase_to_assembly(source,target=target).assembly,level=level).assembly
    main = entry(asm)
    assert 'call DBaseQtAppendDebug' in main
    assert 'call DBaseConsoleWrite' in main
    assert 'mov dword ptr [__dbase_output_format_screen], 0' in main
    assert 'mov dword ptr [__dbase_output_debug_override], 1' in main
    if level in ('O2','O3'):
        assert 'call DBaseQtBindOutputState' in main
        assert 'call DBaseQtRuntimeWriteText' in main
    bits=target[-2:]
    obj=linker['assemble_'+target+'_object_source'](asm)
    data=linker['write_coff'+bits+'_object'](obj)
    result=linker['link_coff'+bits+'_objects']((data,),entry_symbol='_start',gui=True)
    assert result.executable[:2]==b'MZ'
