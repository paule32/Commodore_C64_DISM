"""Stage 720: VMT capability import resolution and actual PE export checking."""
from pathlib import Path
import pytest
from test_stage704 import linker
from dbase_inheritance_optimizer import GUARD, EXPORT
from d64dbase.native_runtime_deploy import REQUIRED_EXPORTS, deploy_runtime
from d64qt5.verify_runtime_exports import main as verify
from pascal_console_dependencies import inspect_pe

@pytest.mark.parametrize('bits',[32,64])
@pytest.mark.parametrize('symbol',[EXPORT, '_'+EXPORT, GUARD, '__dbase_o3_default_vmt_abi'])
def test_plain_external_probe(linker,tmp_path,bits,symbol):
    expected = 'jit_default_tobject_vmt_abi' if symbol.endswith('default_vmt_abi') else EXPORT
    asm=f'bits {bits}\nsection .text\nglobal _start\nextern {symbol}\n_start:\n    call {symbol}\n    ret\n'
    a=linker[f'assemble_pe{bits}_object_source']; w=linker[f'write_coff{bits}_object']; l=linker[f'link_coff{bits}_objects']
    obj=a(asm)
    exe=tmp_path/'app.exe'; exe.write_bytes(l((w(obj),),entry_symbol='_start').executable)
    assert expected in inspect_pe(exe)[1]['libd64_qt5.dll']


def test_probes_always_by_name(linker):
    spec={GUARD:('libd64_qt5.dll',EXPORT)}
    assert linker['_pe_import_specs_with_local_ordinals'](spec,machine=0x14c,enabled=True,require_all=True)==spec


def test_actual_pe_export_validation(linker,tmp_path,capsys):
    a=linker['assemble_pe32_object_source']; w=linker['write_coff32_object']; l=linker['link_coff32_objects']
    obj=w(a('bits 32\nsection .text\n__d64_dll_entry:\n mov eax, 1\n ret 12\n'))
    dll=tmp_path/'libd64_qt5.dll'
    for names in (REQUIRED_EXPORTS-{EXPORT}, REQUIRED_EXPORTS):
        dll.write_bytes(l((obj,), entry_symbol='__d64_dll_entry',dll=True,dll_name=dll.name,exports={name:'__d64_dll_entry' for name in names},pack_dll=False).executable)
        assert verify([str(dll)]) == (0 if EXPORT in names else 1)
        if EXPORT not in names:
            assert EXPORT in capsys.readouterr().err
            with pytest.raises(FileNotFoundError,match=EXPORT):
                deploy_runtime(tmp_path/'app.exe','pe32',get_exports=lambda p,m:inspect_pe(p)[2],package_root=tmp_path/'pkg')


def test_build_scripts():
    root=Path(__file__).parent
    for name in ('build.sh','build_d64qt5_mingw32.bat'):
        text=(root/'d64qt5'/name).read_text()
        assert text.index('prepare_native_runtime.py --rebuild') < text.index('qmake d64qt5_bridge.pro')
        assert text.index('qmake d64qt5_bridge.pro') < text.index('verify_runtime_exports.py')
    assert 'jit_vmt_inherit_abi                 @70' in (root/'d64qt5/d64qt5_bridge.def').read_text()


def test_real_win32_coff_symbol(tmp_path):
    import shutil
    import subprocess
    clang=shutil.which('clang++'); nm=shutil.which('nm')
    if not clang or not nm:
        pytest.skip('Clang cross compiler / nm not available')
    root=Path(__file__).parent
    obj=tmp_path/'jitObject.o'
    subprocess.run([clang,'--target=i686-w64-windows-gnu','-O1','-m32','-std=c++20',
                    '-DDLL_BUILD','-DD64_QT5_EMBEDDED','-nostdinc','-fno-exceptions',
                    '-fno-rtti','-fno-threadsafe-statics','-fno-stack-protector',
                    '-I'+str(root/'runtime'),'-c',str(root/'runtime/jitObject.cc'),'-o',str(obj)],check=True)
    symbols=subprocess.check_output([nm,'-g','--defined-only',str(obj)],text=True)
    assert ' T _d64_native_vmt_inherit_abi' in symbols
    assert ' T _jit_vmt_inherit_abi' not in symbols
    assert ' T _jit_default_tobject_vmt_abi' in symbols
