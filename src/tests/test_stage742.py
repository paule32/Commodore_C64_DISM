"""Verify the shared C64 color radio layout without importing Qt."""
import ast
from pathlib import Path
from types import SimpleNamespace
import pytest
import c64_assembler_hardware as hw

PANEL = next(n for n in ast.parse(Path(hw.__file__).read_text(encoding='utf-8')).body
             if isinstance(n, ast.FunctionDef) and n.name == 'create_hardware_panel')
RADIO = next(n for n in PANEL.body if isinstance(n, ast.ClassDef) and n.name == 'ColorRadioButton')

class Rect:
    def __init__(self, x, y, w, h): self.values = (x, y, w, h)
    def x(self): return self.values[0]
    def y(self): return self.values[1]
    def width(self): return self.values[2]
    def height(self): return self.values[3]
    def right(self): return self.x() + self.width() - 1

@pytest.mark.parametrize('content', [(20, 0, 130, 24), (25, 4, 150, 30), (18, 2, 95, 16)])
def test_swatch_before_text(content):
    method = next(n for n in RADIO.body if isinstance(n, ast.FunctionDef) and n.name == 'color_content_rects')
    ns = dict(QRect=Rect, QStyle=SimpleNamespace(SE_RadioButtonContents=1))
    exec(compile(ast.Module(body=[method], type_ignores=[]), '<color geometry>', 'exec'), ns)
    obj = SimpleNamespace(SWATCH_GAP=4, iconSize=lambda: Rect(0,0,22,16),
                          style=lambda: SimpleNamespace(subElementRect=lambda *a: Rect(*content)))
    swatch, text = ns['color_content_rects'](obj, None)
    assert swatch.values == (content[0], content[1]+(content[3]-16)//2, 22, 16)
    assert text.values == (content[0]+26, content[1], content[2]-26, content[3])
    assert text.x() - swatch.right() - 1 == 4


def test_all_palettes_use_same_radio_and_four_by_four_grid():
    page = next(n for n in PANEL.body if isinstance(n, ast.FunctionDef) and n.name == 'create_color_page')
    source = ast.unparse(page)
    assert 'ColorRadioButton(f' in source
    assert 'index}: {name}' in source
    assert 'grid.addWidget(radio, index // 4, index % 4)' in source
    assert 'radio.setIconSize(QSize(22, 16))' in source
    assert 'buttons.addButton(radio, index)' in source
    assert 'buttons.setExclusive(True)' in source
    calls = [n for n in ast.walk(PANEL) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'create_color_page']
    assert [n.args[0].value for n in calls if isinstance(n.args[0], ast.Constant)] == ['Vordergrundfarbe', 'Hintergrundfarbe', 'Rahmenfarbe']
    assert len(calls) == 4
    assert any('Hintergrund-Farbe {index} für Zeichen' in ast.unparse(n) for n in calls)


def test_paint_native_indicator_swatch_then_label():
    method = next(n for n in RADIO.body if isinstance(n, ast.FunctionDef) and n.name == 'paintEvent')
    source = ast.unparse(method)
    assert source.index('painter.drawControl(QStyle.CE_RadioButton, chrome)') < source.index('self.icon().paint(painter, swatch_rect') < source.index('painter.drawItemText(text_rect')
    assert "chrome.text = ''" in source
    assert 'chrome.icon = QIcon()' in source
    assert 'self.foregroundRole()' in source
    assert 'QStyle.PE_FrameFocusRect' in source
