"""Stage 735: explanatory source comments for keyboard output."""
import c64_assembler_hardware as hw
from test_stage726 import assembler


def test_send_comment_all_codes():
    for code in range(256):
        source = hw.keyboard_send_source(code)
        header, instructions = source.split("    lda $c7", 1)
        assert header == hw.KEYBOARD_SEND_COMMENT
        assert header.startswith("; --------\n")
        assert header.endswith("; --------\n")
        assert all(line.startswith(";") for line in header.splitlines())
        assert "; Hinweis:" in header and "Tastatureingabepuffer." in header
        assert "**" not in header and "`" not in header
        assert "jsr $ffd2" in instructions


def test_comment_does_not_change_machine_code(assembler):
    for code in (0, 1, 0x7f, 0x81, 0xff):
        source = hw.keyboard_send_source(code)
        prefix = '.nostub\n* = $c000\n'
        assert assembler(prefix + source + 'rts\n').prg == assembler(prefix + source.removeprefix(hw.KEYBOARD_SEND_COMMENT) + 'rts\n').prg


def test_wait_has_no_send_comment():
    assert hw.keyboard_wait_source() == '; --------\n; warten auf Taste <any key>\n; --------\nwait_key_1:\n    jsr $ffe4\n    beq wait_key_1\n'
