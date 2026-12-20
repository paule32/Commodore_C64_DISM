"""Exact generated comment blocks; comments must not change PRG bytes."""
import c64_assembler_hardware as hw
from test_stage726 import assembler


def test_exact_comments():
    for color in range(16):
        assert hw.border_color_source(color).splitlines()[:3] == [
            '; --------', '; C64-Rahmenfarbe setzen.', '; --------']
    for body in ('', '* = $0900\n'):
        assert hw.program_prolog_source(body).splitlines()[:3] == [
            '; --------', '; BASIC-SYS-Stub (automatisch durch den C64-Assembler).', '; --------']
    for code in (None, *range(128)):
        description = '<any key>' if code is None else f'<Screen-Code ${code:02x}>'
        assert hw.keyboard_wait_source(code).splitlines()[:3] == [
            '; --------', f'; warten auf Taste {description}', '; --------']


def test_comments_preserve_prg(assembler):
    def without_header(source):
        return source.split('\n', 3)[3]
    prefix = '.nostub\n* = $c000\n'
    for source in [*(hw.border_color_source(c) for c in range(16)),
                   *(hw.keyboard_wait_source(c) for c in (None, 0, 1, 0x40, 0x5e, 0x7f))]:
        assert assembler(prefix + source + 'rts\n').prg == assembler(prefix + without_header(source) + 'rts\n').prg
    for body in ('start: rts\n', '* = $0900\nstart: rts\n'):
        source = hw.program_prolog_source(body)
        assert assembler(source + body).prg == assembler(without_header(source) + body).prg


def test_other_comments_unchanged():
    assert hw.background_color_source(0).startswith('; C64-Bildschirmhintergrundfarbe setzen.\n')
    assert hw.keyboard_send_source(1).startswith(hw.KEYBOARD_SEND_COMMENT)
