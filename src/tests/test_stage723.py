"""Stage 723 direct build; real COFF VMT object, real ar/nm, fake other tools."""
from pathlib import Path
import shutil
import subprocess
import pytest
from d64qt5 import build_native_runtime as direct
from d64qt5 import prepare_native_runtime as pre

ROOT = Path(__file__).resolve().parent

@pytest.fixture
def project(tmp_path):
    runtime = tmp_path / 'project with spaces' / 'runtime'
    shutil.copytree(ROOT/'runtime', runtime)
    (runtime/'build.qt5_embedded.win32.sh').write_text('exit 99\n')
    archive = runtime/'win32/libd64_qt5_native.a'
    archive.parent.mkdir(parents=True, exist_ok=True)
    return runtime, archive


def install_cross_tools(monkeypatch, *, missing=False, fail_asm=False):
    if not all(shutil.which(x) for x in ('clang++','ar','nm')):
        pytest.skip('COFF cross tools unavailable')
    calls=[]
    real=direct.run
    def run(args,cwd,capture=False):
        args=list(map(str,args)); calls.append(args)
        if args[0]=='test-g++':
            if args[1]=='-dumpmachine':
                return subprocess.CompletedProcess(args,0,'i686-w64-mingw32\n','')
            out=Path(args[args.index('-o')+1]); src=Path(args[args.index('-c')+1]);
            if src.name=='jitObject.cc' and not missing:
                assert '-DD64_QT5_EMBEDDED' in args and '-fno-ipa-icf' in args
                # Clang does not accept all GCC PE flags. Build the actual VMT
                # source with the cross-compatible subset of the same flags.
                return real(['clang++','--target=i686-w64-windows-gnu','-O1','-std=c++20',
                             '-DDLL_BUILD','-DD64_QT5_EMBEDDED','-nostdinc','-fno-exceptions',
                             '-fno-rtti','-I.','-c',src,'-o',out],cwd,capture)
            if src.name=='jitObject.cc':
                code='extern "C" unsigned jit_default_tobject_vmt_abi(){return 1;}\nextern "C" unsigned jit_get_virtual_vmt(){return 0;}\n'
            else:
                code=''
        elif args[0]=='test-nasm':
            if fail_asm:
                raise subprocess.CalledProcessError(1,args)
            assert args[args.index('-f')+1]=='win32'
            out=Path(args[args.index('-o')+1]); code=''
        else:
            return real(args,cwd,capture)
        # Unrelated C++/NASM members are empty COFF test objects, not production code.
        return subprocess.run(['clang++','--target=i686-w64-windows-gnu','-x','c++','-c','-','-o',str(out)],
                              cwd=cwd,input=code,text=True,check=True,capture_output=True)
    monkeypatch.setattr(direct,'run',run)
    monkeypatch.setattr(pre,'tool',lambda name, compiler=None: {'ar':'ar','nasm':'test-nasm'}[name])
    return calls


def test_direct_build_ignores_shell_and_old_objects(project,monkeypatch):
    runtime,archive=project
    archive.write_bytes(b'old archive')
    old=runtime/'win32/qt5_embedded'; old.mkdir(exist_ok=True)
    (old/'jitObject.o').write_bytes(b'old object')
    calls=install_cross_tools(monkeypatch)
    pre.prepare(runtime.parent,'rebuild','test-g++','nm')
    pre.check_archive(archive,'nm')
    members=subprocess.check_output(['ar','t',str(archive)],text=True).splitlines()
    assert members==[x+'.o' for x in direct.MODULES]+[x[1] for x in direct.ASM_MODULES]
    assert all('bash' not in a[0] for a in calls)
    assert (old/'jitObject.o').read_bytes()==b'old object'
    assert not list(archive.parent.glob('qt5_stage723_*'))
    before=len(calls)
    pre.prepare(runtime.parent,'ensure','test-g++','nm')
    assert len(calls)==before

@pytest.mark.parametrize('which',['jitObject.cc','jitObject.h'])
def test_stale_source_diagnosed_before_compiler(project,monkeypatch,which):
    runtime,archive=project
    p=runtime/which
    p.write_bytes(p.read_bytes().replace(b'd64_native_vmt_inherit_abi',b'old_probe'))
    calls=install_cross_tools(monkeypatch)
    with pytest.raises(RuntimeError,match='Veraltete Runtime-Quelle'):
        pre.prepare(runtime.parent,'rebuild','test-g++','nm')
    assert len(calls)==1 and not archive.exists()


def test_missing_symbol_stops_before_other_compilation(project,monkeypatch):
    runtime,archive=project
    calls=install_cross_tools(monkeypatch,missing=True)
    with pytest.raises(RuntimeError,match='_d64_native_vmt_inherit_abi'):
        pre.prepare(runtime.parent,'rebuild','test-g++','nm')
    assert len(calls)==2 and not archive.exists()
    assert not list(archive.parent.glob('qt5_stage723_*'))


def test_nasm_failure_cleans_fresh_build(project,monkeypatch):
    runtime,archive=project
    install_cross_tools(monkeypatch,fail_asm=True)
    with pytest.raises(subprocess.CalledProcessError):
        pre.prepare(runtime.parent,'rebuild','test-g++','nm')
    assert not archive.exists()
    assert not list(archive.parent.glob('qt5_stage723_*'))


def test_qmake_tracks_direct_builder():
    pro=(ROOT/'d64qt5/d64qt5_bridge.pro').read_text()
    assert 'prepare_native_runtime.py build_native_runtime.py' in pro
    assert 'QMAKE_PRE_LINK += python -u $$QT5_NATIVE_PREPARE --ensure' in pro
