"""Stage 708: native method print without a local TRY/THROW."""
import subprocess
import sys
import pytest
from test_stage704 import compile_pe, linker, mock_dll, LOADER
from test_stage706 import ROOT

EXCEPTION = '''CLASS Exception OF TObject
    PUBLIC Message = "Error: "
    PUBLIC Code = 0
    PROCEDURE __ini__(AString)
        IF NOT ISSTRING(AString)
            ? "String erwartet"
            RETURN
        ENDIF
        super().__ini__(self)
        Message = Message + ": " + AString
    RETURN Message
    PROCEDURE __del__()
        super().__del__()
    RETURN
ENDCLASS
'''
CALLS = '''SET DEBUG ON
SET FORMAT TO SCREEN
ok = NEW Exception("Test")
? ok.Message
bad = NEW Exception(123)
? bad.Message
TRY
 THROW NEW Exception("Catch")
CATCH (Exception e)
 ? e.Message
ENDTRY
'''
MANAGED = '''CLASS TGuard OF TObject
 PROCEDURE Check()
  TRY
   ?? "A" + "B"
   ? "C"
   ?
  FINALLY
   ? "Ende"
  ENDTRY
  RETURN
ENDCLASS
'''
PLAIN = '''CLASS TGuard OF TObject
 PROCEDURE Check()
   ?? "A" + "B"
   ? "C"
   ?
   ? "Ende"
   RETURN
ENDCLASS
'''
GUARD_CALL = '''g = NEW TGuard()
g.Check()
'''
@pytest.mark.parametrize('target',['pe32','pe64'])
@pytest.mark.parametrize('level',['O0','O3'])
@pytest.mark.parametrize('source',[EXCEPTION+CALLS,ROOT+EXCEPTION+CALLS,EXCEPTION+PLAIN+CALLS+GUARD_CALL,EXCEPTION+MANAGED+CALLS+GUARD_CALL])
def test_link(linker,target,level,source):
    raw,exe=compile_pe(linker,source,target,level)
    assert exe[:2]==b'MZ'
    assert 'call DBaseQtAppendDebug' in raw
    if target=='pe32':
        assert 'call __dbase_ffi_lstrlenA\n    push eax\n    push dword ptr [esp+4]' in raw

EXPECTED = b'Error: : Test\r\nString erwartet\r\nError: \r\nError: : Catch\r\n'
@pytest.mark.parametrize('source,expected',[(EXCEPTION+CALLS,EXPECTED),(ROOT+EXCEPTION+CALLS,EXPECTED),(EXCEPTION+PLAIN+CALLS+GUARD_CALL,EXPECTED+b'ABC\r\n\r\nEnde\r\n'),(EXCEPTION+MANAGED+CALLS.split('TRY\n',1)[0]+GUARD_CALL,b'Error: : Test\r\nString erwartet\r\nError: \r\nABC\r\n\r\nEnde\r\n'),pytest.param(EXCEPTION+MANAGED+CALLS+GUARD_CALL,EXPECTED+b'ABC\r\n\r\nEnde\r\n',marks=pytest.mark.xfail(strict=True, reason='Stage 707 baseline: pending THROW ID aborts super init in managed methods'))])
def test_execution(linker,mock_dll,tmp_path,source,expected):
    _,exe=compile_pe(linker,source,'pe64','O0')
    p=tmp_path/'stage708.exe';p.write_bytes(exe)
    r=subprocess.run([sys.executable,'-c',LOADER,str(p),str(mock_dll)],capture_output=True,timeout=15)
    assert r.returncode==0,(r.returncode,r.stdout,r.stderr)
    assert r.stdout==expected
