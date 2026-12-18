"""Stage 721: real i686 COFF archive + bridge export + GNU PE DLL link."""
from pathlib import Path
import shutil
import subprocess
import pytest
from pascal_console_dependencies import inspect_pe

ROOT = Path(__file__).resolve().parent


def run(*args, **kwargs):
    return subprocess.run(args, check=True, text=True, capture_output=True, **kwargs)


@pytest.mark.parametrize('core', ['runtime', 'runtime/compiler'])
def test_bridge_export_and_native_archive(tmp_path, core):
    if not all(shutil.which(x) for x in ('clang++', 'ar', 'nm', 'ld', 'objdump')):
        pytest.skip('Windows COFF cross tools unavailable')
    if 'i386pe' not in run('ld', '-V').stdout:
        pytest.skip('GNU PE32 linker unavailable')
    common = ['clang++', '--target=i686-w64-windows-gnu', '-O1', '-std=c++20',
              '-nostdinc', '-fno-exceptions', '-fno-rtti', '-fno-stack-protector']
    native = tmp_path / 'jitObject.o'
    run(*common, '-DDLL_BUILD', '-DD64_QT5_EMBEDDED', '-I'+str(ROOT/core),
        '-c', str(ROOT/core/'jitObject.cc'), '-o', str(native))
    bridge = tmp_path/'bridge.cc'
    bridge.write_text('#define D64QT5_BRIDGE_EXPORTS 1\n#include "d64qt5_bridge.h"\n'
                      '#include "d64_vmt_abi_export_impl.h"\n')
    # The complete bridge header contains no Qt dependencies. Some later
    # declarations include standard headers; allow the normal target headers
    # if present, but use the exact export implementation in either case.
    bridge_obj = tmp_path/'bridge.o'
    resource = run('clang++', '-print-resource-dir').stdout.strip()
    run(*common, '-ffreestanding', '-isystem', str(Path(resource)/'include'),
        '-I'+str(ROOT/'d64qt5'), '-c', str(bridge), '-o', str(bridge_obj))
    n = run('nm', '-g', str(native)).stdout
    b = run('nm', '-g', str(bridge_obj)).stdout
    assert ' T _d64_native_vmt_inherit_abi' in n
    assert ' T _jit_vmt_inherit_abi' not in n
    assert ' T _jit_vmt_inherit_abi' in b
    assert ' U _d64_native_vmt_inherit_abi' in b
    # Stub only unrelated heap/printf dependencies; the native VMT core
    # and bridge export are the real sources, not mocks.
    stub = tmp_path/'stub.cc'
    stub.write_text('extern "C" void *_jit_calloc(unsigned,unsigned){return nullptr;}\n'
                    'extern "C" void _jit_free(void*){}\n'
                    'extern "C" int _jit_printf(const char*,...){return 0;}\n')
    so = tmp_path/'stub.o'
    run(*common, '-c', str(stub), '-o', str(so))
    archive = tmp_path/'native.a'
    run('ar', 'rcs', str(archive), str(native), str(so))
    defs = tmp_path/'export.def'
    defs.write_text('LIBRARY test\nEXPORTS\n jit_vmt_inherit_abi @70\n jit_default_tobject_vmt_abi @71\n')
    dll = tmp_path/'test.dll'
    run('ld', '-mi386pe', '--dll', '-e', '_jit_vmt_inherit_abi', str(bridge_obj),
        '--whole-archive', str(archive), '--no-whole-archive', str(defs), '-o', str(dll))
    names = inspect_pe(dll)[2]
    assert {'jit_vmt_inherit_abi','jit_default_tobject_vmt_abi'} <= names
    assert 'd64_native_vmt_inherit_abi' not in names
    # Negative link: old archive cannot satisfy the new bridge reference.
    bad = tmp_path/'old.a'
    old = tmp_path/'old.cc'
    old.write_text('extern "C" unsigned jit_default_tobject_vmt_abi(){return 1;}\n')
    old_obj=tmp_path/'old.o'
    run(*common,'-c',str(old),'-o',str(old_obj))
    run('ar','rcs',str(bad),str(old_obj))
    fail=subprocess.run(['ld','-mi386pe','--dll',str(bridge_obj),'--whole-archive',str(bad),
                         '--no-whole-archive',str(defs),'-o',str(tmp_path/'bad.dll')],capture_output=True,text=True)
    assert fail.returncode != 0 and 'd64_native_vmt_inherit_abi' in fail.stderr


def test_build_integration():
    bridge=(ROOT/'d64qt5/d64qt5_bridge.cpp').read_text()
    pro=(ROOT/'d64qt5/d64qt5_bridge.pro').read_text()
    script=(ROOT/'runtime/build.qt5_embedded.win32.sh').read_text()
    assert bridge.count('#include "d64_vmt_abi_export_impl.h"')==1
    assert 'd64_vmt_abi_export_impl.h' in pro
    assert script.index('ar rcs') < script.index('symbols=$(nm -g --defined-only "$archive")')
    assert '-fno-ipa-icf' in script
