"""Independent archive preflight: stale, missing, and failed native builds."""
from pathlib import Path
import shutil
import subprocess
import pytest
from d64qt5 import prepare_native_runtime as pre

ROOT = Path(__file__).parent

@pytest.fixture
def archives(tmp_path):
    if not all(shutil.which(x) for x in ('clang++', 'ar', 'nm', 'bash')):
        pytest.skip('COFF cross tools unavailable')
    obj = tmp_path / 'jitObject.o'
    subprocess.run(['clang++', '--target=i686-w64-windows-gnu', '-O1', '-std=c++20',
                    '-DDLL_BUILD', '-DD64_QT5_EMBEDDED', '-nostdinc', '-fno-exceptions',
                    '-fno-rtti', '-I'+str(ROOT/'runtime'), '-c',
                    str(ROOT/'runtime/jitObject.cc'), '-o', str(obj)], check=True)
    good = tmp_path/'good.a'
    subprocess.run(['ar', 'rcs', str(good), str(obj)], check=True)
    stale_source = tmp_path/'old.cc'
    stale_source.write_text('extern "C" unsigned jit_default_tobject_vmt_abi(){return 1;}\n'
                            'extern "C" unsigned jit_get_virtual_vmt(){return 0;}\n')
    old_obj = tmp_path/'old.o'
    subprocess.run(['clang++','--target=i686-w64-windows-gnu','-c',str(stale_source),'-o',str(old_obj)],check=True)
    stale = tmp_path/'stale.a'
    subprocess.run(['ar','rcs',str(stale),str(old_obj)],check=True)
    return good, stale


def test_real_archive_symbols(archives):
    good, stale = archives
    pre.check_archive(good, 'nm')
    with pytest.raises(RuntimeError, match='_d64_native_vmt_inherit_abi'):
        pre.check_archive(stale, 'nm')


def fake_builder(runtime, archive, compiler, nm):
    subprocess.run(["bash", "./build.qt5_embedded.win32.sh"], cwd=runtime, check=True)


def setup(root, body, original=None):
    runtime = root/'runtime'
    archive = runtime/'win32/libd64_qt5_native.a'
    archive.parent.mkdir(parents=True)
    (runtime/'build.qt5_embedded.win32.sh').write_text(body)
    if original:
        shutil.copyfile(original, archive)
    return archive


@pytest.mark.parametrize('initial', ['missing','stale','valid'])
def test_ensure_rebuilds_only_when_needed(tmp_path, archives, initial):
    good, stale = archives
    archive = setup(tmp_path/'project with spaces',
                    'set -e\ntest ! -e win32/libd64_qt5_native.a\n'
                    f'cp "{good}" win32/libd64_qt5_native.a\ntouch built\n',
                    {'missing':None,'stale':stale,'valid':good}[initial])
    pre.prepare(archive.parents[2], 'ensure', '/usr/bin/g++', 'nm', builder=fake_builder)
    assert archive.read_bytes() == good.read_bytes()
    assert (archive.parents[1]/'built').exists() == (initial != 'valid')


@pytest.mark.parametrize('failure', ['exit','silent_stale','silent_missing'])
def test_failed_rebuild_cannot_leave_archive(tmp_path, archives, failure):
    good, stale = archives
    body = {'exit':f'cp "{good}" win32/libd64_qt5_native.a\nexit 7\n',
            'silent_stale':f'cp "{stale}" win32/libd64_qt5_native.a\n',
            'silent_missing':'exit 0\n'}[failure]
    archive = setup(tmp_path/'project', body, stale)
    with pytest.raises((RuntimeError, subprocess.CalledProcessError)):
        pre.prepare(archive.parents[2], 'rebuild', '/usr/bin/g++', 'nm', builder=fake_builder)
    assert not archive.exists()


def test_check_only_does_not_change_archive(tmp_path, archives):
    _, stale = archives
    archive = setup(tmp_path/'project','exit 9\n',stale)
    with pytest.raises(RuntimeError,match='_d64_native_vmt_inherit_abi'):
        pre.prepare(archive.parents[2], 'check', '/usr/bin/g++', 'nm', builder=fake_builder)
    assert archive.read_bytes()==stale.read_bytes()


def test_build_paths():
    pro=(ROOT/'d64qt5/d64qt5_bridge.pro').read_text()
    assert 'QMAKE_PRE_LINK += python -u $$QT5_NATIVE_PREPARE --ensure' in pro
    assert 'qt5_native_runtime.commands = python -u $$QT5_NATIVE_PREPARE --rebuild' in pro
    bat=(ROOT/'d64qt5/build_d64qt5_mingw32.bat').read_text()
    assert 'python -u prepare_native_runtime.py --rebuild\nif errorlevel 1 exit /b 1' in bat
    assert bat.index('python generate_runtime_abi.py') < bat.index('prepare_native_runtime.py --rebuild') < bat.index('qmake d64qt5_bridge.pro')
