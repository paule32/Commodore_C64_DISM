from pathlib import Path
import ast
import io
from test_stage692 import FakeProc
import splash_animation_bridge as bridge

ROOT = Path(__file__).parent

def test_frozen_overlay_first_waits_for_handshake(monkeypatch, tmp_path):
    gif = tmp_path / 'loader.gif'; gif.write_bytes(b'GIF89a')
    monkeypatch.setattr(bridge.sys, 'frozen', True, raising=False)
    monkeypatch.setattr(bridge, '_process', None)
    proc = FakeProc([]); proc.stdout = io.BytesIO(b'INVALID\r\n')
    monkeypatch.setattr(bridge.subprocess, 'Popen', lambda *a, **k: proc)
    assert not bridge.show_preloader_overlay(gif, 0, 0)
    assert not proc.stdin.lines and proc.waited

def test_packaging_and_dispatch():
    spec = (ROOT/'d64_dism.spec').read_text()
    launcher = (ROOT/'examples/__main__.py').read_text()
    assert 'datas.append((str(loader_gif), "data"))' in spec
    assert '"examples.splash_animation_worker"' in spec
    assert launcher.index("if sys.argv[1:2] == ['--d64-splash-worker']:") < launcher.index('app = QApplication(sys.argv)')
    assert 'from examples.__main__ import main' in (ROOT/'__main__.py').read_text()
    for name in ['d64_dism.spec','__main__.py','examples/__main__.py','examples/splash_animation_worker.py','splash_animation_bridge.py']:
        ast.parse((ROOT/name).read_text())
