"""Exclusive glyph hover, focus and press border regressions."""
import os
import pytest
import c64_assembler_hardware as hw


def test_style_has_dark_default_and_one_active_yellow_rule():
    rules = hw.GLYPH_BUTTON_STYLE
    assert 'QToolButton { margin: 0px; padding: 0px; border: 2px solid #202020; }' in rules
    assert 'QToolButton[glyphActive="true"] { border: 2px solid #ffff00; }' in rules
    assert rules.count('#ffff00') == 1
    assert 'QToolButton:checked { background: palette(highlight); }' in rules


def test_focus_and_hover_are_exclusive():
    s = hw.GlyphBorderState()
    assert s.active is None
    assert s.update('focus', 1, keyboard=True) == 1
    assert s.update('hover', 2) == 2
    assert s.update('leave', 2) == 1
    assert s.update('hover', 2) == 2
    assert s.update('focus', 3, keyboard=True) == 3
    assert s.update('blur', 1) == 3
    assert s.update('blur', 3) is None


def test_press_priority_and_release():
    s = hw.GlyphBorderState()
    s.update('focus', 0)
    s.update('hover', 5)
    assert s.update('press', 5) == 5
    assert s.update('hover', 255) == 5
    assert s.update('release', 5) == 255
    assert s.update('leave', 255) == 0
    assert s.update('clear', 0) is None


@pytest.mark.parametrize('code', [0, 1, 127, 128, 255])
def test_hide_or_disable_clears_all_states(code):
    s = hw.GlyphBorderState()
    for event in ('focus', 'hover', 'press'):
        assert s.update(event, code) == code
    assert s.update('clear', code) is None


def test_qt_exclusive_border():
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    pytest.importorskip('PyQt5.QtWidgets')
    from PyQt5.QtCore import QEvent, Qt, QPointF
    from PyQt5.QtGui import QFocusEvent, QMouseEvent
    from PyQt5.QtWidgets import QApplication, QPlainTextEdit, QToolButton, QLabel
    app = QApplication.instance() or QApplication([])
    editor = QPlainTextEdit('start:\n    rts\n')
    page, load = hw.create_character_panel(editor=editor)
    load()
    buttons = {b.property('screenCode'): b for b in page.findChildren(QToolButton)}
    assert len(buttons) == 256
    def active():
        return [code for code, b in buttons.items() if b.property('glyphActive')]
    def send(code, event):
        app.sendEvent(buttons[code], event)
    def move(code):
        send(code, QMouseEvent(QEvent.MouseMove, QPointF(5, 5), Qt.NoButton, Qt.NoButton, Qt.NoModifier))
    assert active() == []
    send(1, QFocusEvent(QEvent.FocusIn, Qt.TabFocusReason))
    assert active() == [1]
    send(2, QEvent(QEvent.Enter))
    move(2)
    assert active() == [2]
    send(2, QEvent(QEvent.Leave))
    assert active() == [1]
    move(2)
    send(1, QFocusEvent(QEvent.FocusOut, Qt.TabFocusReason))
    send(3, QFocusEvent(QEvent.FocusIn, Qt.TabFocusReason))
    assert active() == [3]
    send(5, QMouseEvent(QEvent.MouseButtonPress, QPointF(5, 5), Qt.LeftButton, Qt.LeftButton, Qt.NoModifier))
    assert active() == [5]
    send(5, QMouseEvent(QEvent.MouseButtonRelease, QPointF(5, 5), Qt.LeftButton, Qt.NoButton, Qt.NoModifier))
    assert active() == [5]
    buttons[5].click()
    assert buttons[5].isChecked()
    assert '$05' in page.findChild(QLabel, 'c64_assembler_character_status').text()
    move(6)
    assert active() == [6]
    assert buttons[5].isChecked()  # border does not change the selected glyph
    send(6, QEvent(QEvent.Leave))
    send(3, QFocusEvent(QEvent.FocusOut, Qt.TabFocusReason))
    assert active() == []
    assert all(b.focusPolicy() == Qt.StrongFocus for b in buttons.values())
    page.close()
    editor.close()
