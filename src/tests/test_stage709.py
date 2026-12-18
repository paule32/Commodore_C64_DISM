"""Stage 709: explicit owner parameters are not ANSI strings."""
from pathlib import Path
import pytest
from d64dbase import compile_dbase_to_assembly, DBaseCompilerError
from dbase_size_optimizer import optimize_dbase_size_assembly
from test_stage704 import linker, compile_pe
from test_stage706 import ROOT

UPLOADED = Path(__file__).parent / 'examples/dbase/stage709/System.Classes.prg'
STOCK = Path(__file__).parent / 'runtime/dbase/src/System.Objects.prg'
MAIN = '''#include "System.Classes"
parent = NEW TObject()
p = NEW TPersistent(parent)
c = NEW TComponent(p)
d = NEW TComponent()
d.Free()
c.Free()
p.Free()
parent.Free()
'''

@pytest.mark.parametrize('target', ['pe32', 'pe64'])
@pytest.mark.parametrize('root', [ROOT, STOCK.read_text(encoding='utf-8')], ids=['owner-root','stock-root'])
@pytest.mark.parametrize('level', ['O0','O3'])
def test_uploaded_classes(linker, tmp_path, target, root, level):
    # The uploaded include is byte-for-byte preserved; unavailable local
    # dependencies are isolated because neither is used by the two classes.
    (tmp_path/'System.Classes.prg').write_bytes(UPLOADED.read_bytes())
    (tmp_path/'System.Objects.prg').write_text(root, encoding='utf-8')
    for name in ('String','RuntimeDB'):
        (tmp_path/(name+'.prg')).write_text('// isolated dependency\n')
    raw = compile_dbase_to_assembly(MAIN, target=target, filename=str(tmp_path/'Main.prg'), include_paths=[str(tmp_path)]).assembly
    assert 'call __dbase_cls_tpersistent___ini__' in raw
    assert 'call __dbase_cls_tcomponent_create' in raw
    assert 'call __dbase_native_cstr_free' not in raw
    asm = optimize_dbase_size_assembly(raw,level=level).assembly
    bits=target[-2:]
    obj=linker['assemble_'+target+'_object_source'](asm)
    data=linker['write_coff'+bits+'_object'](obj)
    assert linker['link_coff'+bits+'_objects']((data,),entry_symbol='_start',gui=True).executable[:2]==b'MZ'

CLASSES='\n'.join(line for line in UPLOADED.read_text(encoding='utf-8').splitlines() if not line.startswith('#'))
@pytest.mark.parametrize('target',['pe32','pe64'])
def test_owner_rejects_string(target):
    with pytest.raises(DBaseCompilerError, match='Owner-Konstruktor'):
        compile_dbase_to_assembly(ROOT+CLASSES+'\nc=NEW TComponent("bad")\n',target=target)

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_string_constructor_unchanged(linker,target):
    source=ROOT+CLASSES+'''\nCLASS TString OF TObject
 PUBLIC Text = ""
 PROCEDURE __ini__(AString)
  super().__ini__(self)
  Text = AString
  RETURN
ENDCLASS
s = NEW TString("text")
? s.Text
s.Free()
'''
    raw,exe=compile_pe(linker,source,target,'O0')
    assert exe[:2]==b'MZ'
    assert 'call __dbase_native_cstr_free' in raw

@pytest.mark.parametrize('target',['pe32','pe64'])
def test_forwarded_owner_still_supported(linker,target):
    source=ROOT+CLASSES.replace('super().__ini__(self)','super().__ini__(AOwner)')+ '\np=NEW TObject(NULL)\nc=NEW TComponent(p)\nc.Free()\np.Free()\n'
    raw,exe=compile_pe(linker,source,target,'O0')
    assert exe[:2]==b'MZ'
    assert 'call __dbase_native_cstr_free' not in raw
