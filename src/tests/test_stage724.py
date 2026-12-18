"""Stage 724: qmake recipes must work with native Python in an in-source build."""
from pathlib import Path, PureWindowsPath
import re
import shutil
import subprocess
import sys
import pytest
from test_stage722 import archives

ROOT = Path(__file__).resolve().parent


def recipe(mode):
    pro = (ROOT / 'd64qt5/d64qt5_bridge.pro').read_text()
    name = re.search(r'^\s*QT5_NATIVE_PREPARE\s*=\s*(\S+)\s*$', pro, re.M).group(1)
    assert name == 'prepare_native_runtime.py'
    key = ('qt5_native_runtime.commands' if mode == 'rebuild' else 'QMAKE_PRE_LINK')
    match = re.search(r'^\s*' + re.escape(key) + r'\s*\+?=\s*(.+)$', pro, re.M)
    return match.group(1).replace('$$QT5_NATIVE_PREPARE', name)


def test_windows_path_regression():
    cwd = PureWindowsPath('T:/GitHub/dBase2Many/d64qt5')
    wrong = '/T/GitHub/dBase2Many/d64qt5/prepare_native_runtime.py'
    assert str(cwd / wrong).startswith('T:\\T\\')
    name = recipe('ensure').split()[2]
    assert cwd / name == PureWindowsPath('T:/GitHub/dBase2Many/d64qt5/prepare_native_runtime.py')


@pytest.mark.parametrize('mode', ['rebuild', 'ensure'])
def test_make_recipes_from_directory_with_spaces(tmp_path, mode):
    make = shutil.which('make')
    if not make:
        pytest.skip('GNU make unavailable')
    cwd = tmp_path / 'project with spaces' / 'd64qt5'
    cwd.mkdir(parents=True)
    (cwd / 'prepare_native_runtime.py').write_text(
        'import sys\nfrom pathlib import Path\n'
        'assert Path.cwd() == Path(__file__).resolve().parent\n'
        'print("recipe:" + sys.argv[1])\n')
    cmd = recipe(mode).replace('python ', f'"{sys.executable}" ', 1)
    (cwd / 'Makefile').write_text('all:\n\t' + cmd + '\n')
    result = subprocess.run([make], cwd=cwd, capture_output=True, text=True, check=True)
    assert 'recipe:--' + mode in result.stdout


def test_real_prelink_verifies_archive(tmp_path, archives):
    good, _ = archives
    cwd = tmp_path / 'project with spaces' / 'd64qt5'
    cwd.mkdir(parents=True)
    for name in ('prepare_native_runtime.py', 'build_native_runtime.py'):
        shutil.copyfile(ROOT / 'd64qt5' / name, cwd / name)
    archive = cwd.parent / 'runtime/win32/libd64_qt5_native.a'
    archive.parent.mkdir(parents=True)
    shutil.copyfile(good, archive)
    before = archive.read_bytes()
    result = subprocess.run([sys.executable, *recipe('ensure').split()[1:]], cwd=cwd,
                            capture_output=True, text=True, check=True)
    assert 'Native VMT-Symbole OK.' in result.stdout
    assert 'Direkter Build' not in result.stdout
    assert archive.read_bytes() == before
