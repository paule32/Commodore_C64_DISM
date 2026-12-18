"""Stage 707: tagged value type predicates and native VMT ancestry."""
import subprocess,sys
import pytest
from d64dbase import compile_dbase_to_assembly, DBaseCompilerError
from test_stage704 import compile_pe, linker, mock_dll, LOADER
from test_stage706 import ROOT

SCALARS = '''SET DEBUG ON
? VARTYPE("abc")
? ISSTRING("abc")
? ISNUMERIC(0)
? ISLOGICAL(.F.)
? ISDATE({^2026-11-26})
? ISARRAY("abc")
? ISOBJECT(123)
? ISNULL(0)
? ISNULL(NULL)
? VARTYPE(NULL)
? TYPE("undefined")
x = NULL
copy = x
? TYPE("copy")
? ISNULL(copy)
x = 0
? TYPE("x")
? ISNULL(x)
? ISINSTANCE(x,"TObject")
? Check("abc")
? Check(NULL)
? Check(0)
? Check(.T.)
? Check({^2026-11-26})
FUNCTION Check(v)
 RETURN VARTYPE(v)
'''
SCALAR_EXPECT = b'C\r\n.T.\r\n.T.\r\n.T.\r\n.T.\r\n.F.\r\n.F.\r\n.F.\r\n.T.\r\nX\r\nU\r\nX\r\n.T.\r\nN\r\n.F.\r\n.F.\r\nC\r\nX\r\nN\r\nL\r\nD\r\n'
OBJECTS = ROOT.replace('Parent = AOwner','''IF ISNULL(AOwner)
            Parent = NULL
        ELSE
            IF ISINSTANCE(AOwner,"TObject")
                Parent = AOwner
            ENDIF
        ENDIF''') + '''CLASS Child OF TObject
 PUBLIC Value = ""
 PUBLIC Match = 0
 PROCEDURE Check(x)
  Value = VARTYPE(x)
  IF ISINSTANCE(x,"TObject")
   Match = 1
  ELSE
   Match = 0
  ENDIF
  RETURN
ENDCLASS
CLASS Grandchild OF Child
ENDCLASS
CLASS Other OF TObject
ENDCLASS
SET DEBUG ON
p = NEW TObject(NULL)
c = NEW Grandchild(p)
? VARTYPE(c)
? TYPE("c")
? ISOBJECT(c)
? ISINSTANCE(c,"Child")
? ISINSTANCE(c,"TObject")
? ISINSTANCE(c,"Other")
c.Check("abc")
? c.Value
c.Check(1)
? c.Value
c.Check(.T.)
? c.Value
c.Check(NULL)
? c.Value
c.Check(p)
? c.Value
? c.Match
? Check(c)
FUNCTION Check(v)
 RETURN VARTYPE(v)
'''
OBJECT_EXPECT = b'O\r\nO\r\n.T.\r\n.T.\r\n.T.\r\n.F.\r\nC\r\nN\r\nL\r\nX\r\nO\r\n1\r\nO\r\n'
@pytest.mark.parametrize('source',[SCALARS,OBJECTS])
@pytest.mark.parametrize('target',['pe32','pe64'])
@pytest.mark.parametrize('level',['O0','O3'])
def test_link(linker,source,target,level):
    _,exe=compile_pe(linker,source,target,level)
    assert exe[:2]==b'MZ'

@pytest.mark.parametrize('source,expected',[(SCALARS,SCALAR_EXPECT),(OBJECTS,OBJECT_EXPECT)])
def test_execution(linker,mock_dll,tmp_path,source,expected):
    _,exe=compile_pe(linker,source,'pe64','O0')
    f=tmp_path/'type.exe';f.write_bytes(exe)
    r=subprocess.run([sys.executable,'-c',LOADER,str(f),str(mock_dll)],capture_output=True,timeout=15)
    assert r.returncode==0,(r.returncode,r.stdout,r.stderr)
    assert r.stdout==expected

@pytest.mark.parametrize('source',['? ISNULL()','? ISINSTANCE(1)','? ISINSTANCE(1,"NoClass")','? TYPE(123)'])
def test_invalid(source):
    with pytest.raises(DBaseCompilerError):
        compile_dbase_to_assembly(source+'\n')

CHECKED_CTOR = '''CLASS TString OF TObject
 PUBLIC Text = ""
 PROCEDURE __ini__(AString)
  IF NOT ISSTRING(AString)
   THROW NEW Exception("String erwartet")
  ENDIF
  Text = AString
  RETURN
ENDCLASS
SET DEBUG ON
TRY
 good = NEW TString("ok")
 ? good.Text
 bad = NEW TString(123)
 ? "nicht erreicht"
CATCH (Exception e)
 ? e.Message
ENDTRY
'''
LOCAL_TYPES = '''CLASS Test OF TObject
 PUBLIC Value = ""
 PROCEDURE Check(x)
  LOCAL a
  Value = VARTYPE(a)
  a = .T.
  Value = Value + VARTYPE(a)
  a = NULL
  Value = Value + VARTYPE(a)
  a = 0
  Value = Value + VARTYPE(a)
  RETURN
ENDCLASS
SET DEBUG ON
obj = NEW Test()
obj.Check(1)
? obj.Value
'''
@pytest.mark.parametrize('target',['pe32','pe64'])
@pytest.mark.parametrize('source',[CHECKED_CTOR,LOCAL_TYPES])
def test_checked_and_local_link(linker,target,source):
    _,exe=compile_pe(linker,source,target,'O0')
    assert exe[:2]==b'MZ'

@pytest.mark.parametrize('source,expected',[(CHECKED_CTOR,b'ok\r\nString erwartet\r\n'),(LOCAL_TYPES,b'ULXN\r\n')])
def test_checked_and_local_execution(linker,mock_dll,tmp_path,source,expected):
    _,exe=compile_pe(linker,source,'pe64','O0')
    f=tmp_path/'checked.exe';f.write_bytes(exe)
    r=subprocess.run([sys.executable,'-c',LOADER,str(f),str(mock_dll)],capture_output=True,timeout=15)
    assert r.returncode==0,(r.returncode,r.stdout,r.stderr)
    assert r.stdout==expected

CATCH_TYPES = '''SET DEBUG ON
TRY
 THROW NEW Exception("test")
CATCH (Exception e)
 ? VARTYPE(e)
 ? ISOBJECT(e)
 ? ISINSTANCE(e,"Exception")
 ? ISINSTANCE(e,"TObject")
 ? ISSTRING(e.Message)
ENDTRY
'''
@pytest.mark.parametrize('target',['pe32','pe64'])
def test_catch_types(linker,target):
    _,exe=compile_pe(linker,CATCH_TYPES,target,'O0')
    assert exe[:2]==b'MZ'

def test_catch_execution(linker,mock_dll,tmp_path):
    _,exe=compile_pe(linker,CATCH_TYPES,'pe64','O0')
    f=tmp_path/'catch.exe';f.write_bytes(exe)
    r=subprocess.run([sys.executable,'-c',LOADER,str(f),str(mock_dll)],capture_output=True,timeout=15)
    assert r.returncode==0,(r.returncode,r.stdout,r.stderr)
    assert r.stdout==b'O\r\n.T.\r\n.T.\r\n.T.\r\n.T.\r\n'

OWNER_CHECK = ROOT.replace('Parent = AOwner', '''IF ISNULL(AOwner)
            Parent = NULL
            RETURN
        ENDIF
        IF NOT ISINSTANCE(AOwner,"TObject")
            THROW NEW Exception("Ungueltiger Owner")
        ENDIF
        Parent = AOwner''') + '''CLASS Child OF TObject
ENDCLASS
SET DEBUG ON
TRY
 p = NEW TObject(NULL)
 c = NEW Child(p)
 ? ISNULL(p.Parent)
 ? ISOBJECT(c.Parent)
 ? ISINSTANCE(c.Parent,"TObject")
 bad = NEW TObject("falsch")
 ? "nicht erreicht"
CATCH (Exception e)
 ? e.Message
ENDTRY
'''
@pytest.mark.parametrize('target',['pe32','pe64'])
@pytest.mark.parametrize('level',['O0','O3'])
def test_owner_guard_link(linker,target,level):
    _,exe=compile_pe(linker,OWNER_CHECK,target,level)
    assert exe[:2]==b'MZ'

def test_owner_guard_execution(linker,mock_dll,tmp_path):
    _,exe=compile_pe(linker,OWNER_CHECK,'pe64','O0')
    f=tmp_path/'owner.exe';f.write_bytes(exe)
    r=subprocess.run([sys.executable,'-c',LOADER,str(f),str(mock_dll)],capture_output=True,timeout=15)
    assert r.returncode==0,(r.returncode,r.stdout,r.stderr)
    assert r.stdout==b'.T.\r\n.T.\r\n.T.\r\nUngueltiger Owner\r\n'
