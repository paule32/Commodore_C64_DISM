"""Stage 734: hardware helpers for the existing C64 assembler source editor."""
import re
import sys
from pathlib import Path


def foreground_color_source(color, existing_source=""):
    """Inline MOS6510 code; standard text-mode color RAM only, no RTS."""
    if not isinstance(color, int) or not 0 <= color <= 15:
        raise ValueError("C64 color must be 0..15")
    # The assembler is case-insensitive. Avoid duplicate labels, including
    # references to labels which have not yet been defined in the document.
    used = set(re.findall(r"[A-Za-z_.$][A-Za-z0-9_.$]*", existing_source.casefold()))
    base = "init_foreground_color"
    label = base
    suffix = 2
    while label in used:
        label = f"{base}_{suffix}"
        suffix += 1
    return "\n".join((
        "; C64 foreground color: $%02X" % color,
        f"    lda #${color:02x}",
        "    ldx #$00",
        f"{label}:",
        "    sta $d800,x",
        "    sta $d900,x",
        "    sta $da00,x",
        "    sta $dae8,x",
        "    inx",
        f"    bne {label}",
    )) + "\n"


def insert_foreground_color(editor, color):
    """Insert on a line boundary as one undo operation, never replace selection."""
    return insert_inline_source(editor, foreground_color_source(color, editor.toPlainText()))


def border_color_source(color):
    """Set only the VIC-II border color, not the screen background ($D021)."""
    if not isinstance(color, int) or not 0 <= color <= 15:
        raise ValueError("C64 color must be 0..15")
    return (
        "; --------\n"
        "; C64-Rahmenfarbe setzen.\n"
        "; --------\n"
        f"    lda #${color:02x}    ; Farbe: {C64_COLOR_NAMES[color]}\n"
        "    sta $d020   ; VIC-II: Rahmenfarbe\n"
    )


def insert_border_color(editor, color):
    return insert_inline_source(editor, border_color_source(color))


def background_color_source(color):
    """Set only the VIC-II background color in standard text mode ($D021)."""
    if not isinstance(color, int) or not 0 <= color <= 15:
        raise ValueError("C64 color must be 0..15")
    return (
        "; C64-Bildschirmhintergrundfarbe setzen.\n"
        f"    lda #${color:02x}    ; Farbe: {C64_COLOR_NAMES[color]}\n"
        "    sta $d021   ; VIC-II: Bildschirmhintergrundfarbe\n"
    )


def insert_background_color(editor, color):
    return insert_inline_source(editor, background_color_source(color))


# VIC-II mode bits: ECM/BMM in $D011, MCM in $D016.
SCREEN_MODES = (
    ("Standard Character", 0x00, 0x00, "Normaler Textmodus mit 256 Screen-Codes und einer Hintergrundfarbe."),
    ("Extended Background Color", 0x40, 0x00, "64 Glyphen; Screen-Code-Bits 6/7 waehlen Hintergrund 0 bis 3."),
    ("Multicolor Character", 0x00, 0x10, "Textmodus mit Multicolor-Zeichen; Farbspeicher-Bit 3 waehlt pro Zeichen den Modus."),
    ("Standard Bitmap", 0x20, 0x00, "Hires-Bitmap (320 x 200); zwei Farben pro 8x8-Zelle."),
    ("Multicolor Bitmap", 0x20, 0x10, "Multicolor-Bitmap (160 x 200); vier Farben pro 4x8-Pixel-Zelle."),
)


def screen_mode_source(mode):
    """Set only the three VIC-II mode bits, not memory pointers or colors."""
    if type(mode) is not int or not 0 <= mode < len(SCREEN_MODES):
        raise ValueError("C64 screen mode must be 0..4")
    name, d011_bits, d016_bits, description = SCREEN_MODES[mode]
    lines = ["; --------", f"; C64-Bildschirmmodus: {name}.", f"; {description}",
             "; Speicheradressen, Grafikdaten und Farben werden nicht eingerichtet.",
             "; Hinweis: Bei Raster-IRQ $D011 Bit 7 (Rastervergleich) separat verwalten.",
             "; --------", "    lda $d011", "    and #$9f    ; ECM/BMM loeschen"]
    if d011_bits:
        lines.append(f"    ora #${d011_bits:02x}    ; ECM/BMM setzen")
    lines += ["    sta $d011", "    lda $d016", "    and #$ef    ; MCM loeschen"]
    if d016_bits:
        lines.append(f"    ora #${d016_bits:02x}    ; MCM setzen")
    lines.append("    sta $d016")
    return "\n".join(lines) + "\n"


def insert_screen_mode(editor, mode):
    return insert_inline_source(editor, screen_mode_source(mode))


def character_background_color_source(index, color):
    """Set one shared ECM background register, without selecting a glyph or mode."""
    if type(index) is not int or not 0 <= index <= 3:
        raise ValueError("C64 background index must be 0..3")
    if type(color) is not int or not 0 <= color <= 15:
        raise ValueError("C64 color must be 0..15")
    address = 0xd021 + index
    return (
        "; --------\n"
        f"; C64-Hintergrundfarbe {index} fuer Zeichen setzen.\n"
        f"; Im ECM waehlen Screen-Code-Bits 6/7 den Index {index} ({index:02b}).\n"
        "; Alle Zeichen mit diesem Index verwenden diese gemeinsame Farbe.\n"
        "; Der Bildschirmmodus und die Screen-Codes bleiben unveraendert.\n"
        "; --------\n"
        f"    lda #${color:02x}    ; Farbe: {C64_COLOR_NAMES[color]}\n"
        f"    sta ${address:04x}   ; VIC-II: Hintergrundfarbe {index}\n"
    )


def insert_character_background_color(editor, index, color):
    return insert_inline_source(editor, character_background_color_source(index, color))


def next_fill_screen_number(existing_source="", minimum=1):
    """Use a shared sequence for character and color fills, avoiding existing labels."""
    numbers = re.findall(r"(?i)\bfill_(?:screen|color)_(\d+)\b", existing_source)
    return max([minimum] + [int(n) + 1 for n in numbers])


def fill_screen_source(code=None, color=None, existing_source="", minimum=1):
    """Fill only the 1000 visible text cells and/or their color RAM."""
    if code is not None and (not isinstance(code, int) or not 0 <= code <= 255):
        raise ValueError("C64 screen code must be 0..255")
    if color is not None and (not isinstance(color, int) or not 0 <= color <= 15):
        raise ValueError("C64 color must be 0..15")
    if code is None and color is None:
        return ""
    number = next_fill_screen_number(existing_source, minimum)
    lines = ["; --------", "; C64-Textbildschirm fuellen (40 x 25 Zeichen)."]
    if code is not None:
        lines.append(f"; Screen-Code ${code:02x} in $0400-$07e7 schreiben.")
    if color is not None:
        lines.append(f"; Vordergrundfarbe {C64_COLOR_NAMES[color]} (${color:02x}) in $d800-$dbe7 schreiben.")
    lines += ["; Nur sichtbare Zellen; Sprite-Zeiger bleiben unveraendert.",
              "; Cursorposition und Hintergrund-/Rahmenfarbe bleiben unveraendert.",
              "; A, X und Statusflags werden veraendert.", "; --------"]
    for value, base, label in ((code, 0x0400, f"fill_screen_{number}"),
                               (color, 0xd800, f"fill_color_{number}")):
        if value is None:
            continue
        lines += [f"    lda #${value:02x}", "    ldx #$00", f"{label}:"]
        lines += [f"    sta ${base + offset:04x},x" for offset in (0, 0x100, 0x200, 0x2e8)]
        lines += ["    inx", f"    bne {label}", ""]
    return "\n".join(lines).rstrip() + "\n"


def insert_fill_screen(editor, code=None, color=None, minimum=1):
    source = fill_screen_source(code, color, editor.toPlainText(), minimum)
    return bool(source) and insert_inline_source(editor, source)


def program_prolog_source(existing_source="", with_standard_stub=True):
    """Explicitly request the assembler's own BASIC SYS stub, only once.

    Do not change user-defined origins or entry points.  Reject an explicit
    no-stub request rather than silently overriding it (last directive wins).
    """
    if not with_standard_stub:
        return ""
    directives = []
    for line in existing_source.splitlines():
        # The assembler accepts optional labels and . / ! / bare directives.
        text = line.split(";", 1)[0].strip()
        text = re.sub(r"^[A-Za-z_.$][A-Za-z0-9_.$]*\s*:\s*", "", text)
        directives.append(text)
    if any(re.match(r"^[.!]*nostub(?:\s|$)", line, re.I) for line in directives):
        raise ValueError(".nostub ist bereits vorhanden. Entferne diese Direktive, "
                         "wenn ein BASIC-SYS-Stub erzeugt werden soll.")
    if any(re.match(r"^[.!]*basic(?:\s|$)", line, re.I) for line in directives):
        return ""
    origins = [line for line in directives
               if re.match(r"^(?:\*\s*=|[.!]*org(?:\s|$))", line, re.I)]
    for line in origins:
        operand = re.sub(r"^(?:\*\s*=|[.!]*org\s+)", "", line, flags=re.I).strip()
        # Common literal origins which would place code in the BASIC stub.
        if re.fullmatch(r"\$[0-9a-f]+", operand, re.I):
            address = int(operand[1:], 16)
        elif re.fullmatch(r"0x[0-9a-f]+", operand, re.I):
            address = int(operand, 16)
        elif re.fullmatch(r"[0-9]+", operand):
            address = int(operand)
        else:
            continue  # The assembler validates expressions and all overlaps.
        if 0x0801 <= address < 0x080d:
            raise ValueError("Die vorhandene Startadresse liegt im BASIC-SYS-Stub "
                             "($0801-$080C). Bitte eine freie Adresse verwenden.")
    return ("; --------\n"
            "; BASIC-SYS-Stub (automatisch durch den C64-Assembler).\n"
            "; --------\n"
            ".basic\n" + ("" if origins else "* = $080d\n") + "\n")


def insert_program_prolog(editor, with_standard_stub=True):
    """Prepend the prolog in a single undo operation; retain existing source."""
    if editor.isReadOnly():
        return False
    source = program_prolog_source(editor.toPlainText(), with_standard_stub)
    if not source:
        return False
    from PyQt5.QtGui import QTextCursor
    cursor = editor.textCursor()
    cursor.clearSelection()
    cursor.movePosition(QTextCursor.Start)
    cursor.beginEditBlock()
    try:
        cursor.insertText(source)
    finally:
        cursor.endEditBlock()
    editor.setTextCursor(cursor)
    editor.ensureCursorVisible()
    editor.setFocus()
    return True


def program_epilog_source(return_to_basic=True):
    return "    rts\n" if return_to_basic else ""


def insert_program_epilog(editor, return_to_basic=True):
    source = program_epilog_source(return_to_basic)
    return bool(source) and insert_inline_source(editor, source)


def insert_inline_source(editor, source):
    """Keep the existing editor insertion and undo semantics for hardware snippets."""
    from PyQt5.QtGui import QTextCursor
    if editor.isReadOnly():
        return False
    cursor = editor.textCursor()
    cursor.clearSelection()
    line = cursor.block().text()
    cursor.beginEditBlock()
    try:
        if line.strip() and (cursor.atBlockEnd()
                             or re.match(r"\s*(?:\*\s*=|\.org\b|\.entry\b|\.basic\b|\.nostub\b)", line, re.I)):
            cursor.movePosition(QTextCursor.EndOfBlock)
            cursor.insertText("\n" + source.rstrip("\n"))
        else:
            cursor.movePosition(QTextCursor.StartOfBlock)
            cursor.insertText(source)
    finally:
        cursor.endEditBlock()
    editor.setTextCursor(cursor)
    editor.ensureCursorVisible()
    editor.setFocus()
    return True



CHARACTER_ROM = Path("data/chargen-01.bin")


def character_rom_path():
    """Use the project data directory, or the external/frozen data directory."""
    candidates = []
    if getattr(sys, "frozen", False):
        candidates.append(Path(sys.executable).resolve().parent / CHARACTER_ROM)
        bundle = getattr(sys, "_MEIPASS", None)
        if bundle:
            candidates.append(Path(bundle) / CHARACTER_ROM)
    candidates.append(Path(__file__).resolve().parent / CHARACTER_ROM)
    alternatives = [path.with_name("chargen-1.bin") for path in candidates]
    return next((path for path in candidates + alternatives if path.is_file()), candidates[0])


def load_character_rom(path=None):
    """Read 256 consecutive 8-byte glyphs; first bank for a 4 KiB ROM."""
    path = Path(path) if path is not None else character_rom_path()
    rom = path.read_bytes()
    if len(rom) not in (2048, 4096):
        raise ValueError(f"{path}: {len(rom)} Bytes; erwartet 2048 oder 4096 Bytes")
    return tuple(rom[offset:offset+8] for offset in range(0, 2048, 8))


def character_pixels_scaled(glyph, scale):
    """Expand MSB-first ROM pixels into exact integer-sized squares."""
    if len(glyph) != 8:
        raise ValueError("C64 glyph must contain 8 bytes")
    if scale not in (2, 3):
        raise ValueError("C64 glyph scale must be 2 or 3")
    result = []
    for value in glyph:
        row = tuple((value >> (7-x)) & 1 for x in range(8) for _ in range(scale))
        result.extend([row] * scale)
    return tuple(result)


def character_pixels_16(glyph):
    return character_pixels_scaled(glyph, 2)


def character_pixels_24(glyph):
    return character_pixels_scaled(glyph, 3)


SCREEN_BASE = 0x0400
SCREEN_END = 0x07E7
COLOR_RAM_BASE = 0xD800
C64_COLOR_NAMES = (
    "schwarz", "weiß", "rot", "cyan", "violett", "grün", "blau", "gelb",
    "orange", "braun", "hellrot", "dunkelgrau", "grau", "hellgrün",
    "hellblau", "hellgrau",
)


def screen_offset(x, y):
    if not isinstance(x, int) or not isinstance(y, int) or not (0 <= x < 40 and 0 <= y < 25):
        raise ValueError("C64 position must be X=0..39, Y=0..24")
    return SCREEN_BASE + 40*y + x


def screen_position(offset):
    if not isinstance(offset, int) or not SCREEN_BASE <= offset <= SCREEN_END:
        raise ValueError("C64 screen address must be $0400..$07E7")
    y, x = divmod(offset - SCREEN_BASE, 40)
    return x, y


FOREGROUND_ADD_COLOR_COMMENT = """; --------
; Add Color: Zeichen und Vordergrundfarbe setzen.
;
; Der Screen-Code wird in den Bildschirmspeicher ab $0400 geschrieben.
; Die Vordergrundfarbe wird in den Farbspeicher ab $D800 geschrieben.
; Beide Adressen verwenden denselben Offset: Y * 40 + X (0 bis 999).
;
; Es wird nur die ausgewählte Bildschirmposition verändert.
; Die Cursorposition und das Reverse-Flag $C7 bleiben unverändert.
; --------
"""


def foreground_character_source(code, offset, color=None, background_index=None, background_color=None):
    if not isinstance(code, int) or not 0 <= code <= 255:
        raise ValueError("C64 screen code must be 0..255")
    x, y = screen_position(offset)
    prefix = ""
    screen_code = code
    if background_index is not None or background_color is not None:
        prefix = character_background_color_source(background_index, background_color) + "\n"
        if code >= 64:
            raise ValueError("ECM requires a glyph code from 0..63")
        screen_code = code | (background_index << 6)
    if color is None:
        # Preserve the existing character-only output when ECM is not requested.
        return prefix + f"    lda #${screen_code:02x}    ; Screen-Code\n    sta ${offset:04x}   ; Position: X:Y = {x}:{y}\n"
    if not isinstance(color, int) or not 0 <= color <= 15:
        raise ValueError("C64 color must be 0..15")
    position = offset - SCREEN_BASE
    color_address = COLOR_RAM_BASE + position
    description = f"Buchstabe: {chr(64 + code)}" if 1 <= code <= 26 else f"Screen-Code: ${screen_code:02x}"
    return (
        prefix + FOREGROUND_ADD_COLOR_COMMENT
        + f"    lda #${screen_code:02x}    ; {description}\n"
        f"    sta ${offset:04x}   ; Position:  {position}\n\n"
        f"    lda #${color:02x}    ; Farbe:     {C64_COLOR_NAMES[color]}\n"
        f"    sta ${color_address:04x}   ; Position:  {position}\n"
    )


def insert_foreground_character(editor, code, offset, color=None, background_index=None, background_color=None):
    return insert_inline_source(editor, foreground_character_source(
        code, offset, color, background_index, background_color))


GLYPH_BUTTON_STYLE = """
    QToolButton { margin: 0px; padding: 0px; border: 2px solid #202020; }
    QToolButton:checked { background: palette(highlight); }
    QToolButton[glyphActive="true"] { border: 2px solid #ffff00; }
"""


class GlyphBorderState:
    """One active glyph at a time; the checked glyph is independent of focus."""
    def __init__(self):
        self.hover = self.focus = self.pressed = None

    @property
    def active(self):
        if self.pressed is not None:
            return self.pressed
        if self.hover is not None:
            return self.hover
        return self.focus

    def update(self, action, code, keyboard=False):
        if action == "hover":
            self.hover = code
        elif action == "leave" and self.hover == code:
            self.hover = None
        elif action == "focus":
            self.focus = code
            if keyboard:
                self.hover = None
        elif action == "blur" and self.focus == code:
            self.focus = None
        elif action == "press":
            self.pressed = code
        elif action == "release" and self.pressed == code:
            self.pressed = None
        elif action == "clear":
            for name in ("hover", "focus", "pressed"):
                if getattr(self, name) == code:
                    setattr(self, name, None)
        return self.active


def create_character_panel(parent=None, editor=None, selected_color=None, selected_background_color=None):
    """A 16x16 screen-code palette with preview and synchronized address fields."""
    from PyQt5.QtCore import QEvent, QObject, QSize, Qt, QSignalBlocker
    from PyQt5.QtGui import QIcon, QImage, QPixmap
    from PyQt5.QtWidgets import (QButtonGroup, QCheckBox, QComboBox, QGridLayout, QHBoxLayout, QLabel,
        QPushButton, QSpinBox, QToolButton, QVBoxLayout, QWidget)

    page = QWidget(parent)
    page.setObjectName("c64_assembler_character_panel")
    layout = QVBoxLayout(page)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(4)
    heading = QLabel("Vordergrundzeichen (Screen-Codes $00-$FF)", page)
    layout.addWidget(heading)
    status = QLabel(page)
    status.setObjectName("c64_assembler_character_status")
    status.setWordWrap(True)
    layout.addWidget(status)

    grid_widget = QWidget(page)
    grid_widget.setObjectName("c64_assembler_character_grid")
    grid = QGridLayout(grid_widget)
    grid.setContentsMargins(0, 0, 0, 0)
    grid.setHorizontalSpacing(1)
    grid.setVerticalSpacing(1)
    body = QHBoxLayout()
    body.setContentsMargins(0, 0, 0, 0)
    body.setSpacing(0)
    body.addWidget(grid_widget, 0, Qt.AlignLeft | Qt.AlignTop)
    body.addSpacing(16)
    controls = QWidget(page)
    controls.setObjectName("c64_assembler_character_controls")
    control_layout = QVBoxLayout(controls)
    control_layout.setContentsMargins(0, 0, 0, 0)
    control_layout.setSpacing(6)
    top = QHBoxLayout()
    top.setSpacing(0)
    preview = QLabel(controls)
    preview.setObjectName("c64_assembler_character_preview")
    preview.setFixedSize(24, 24)
    preview.setAlignment(Qt.AlignCenter)
    preview.setToolTip("Ausgewähltes Zeichen (24 x 24 Pixel)")
    top.addWidget(preview, 0, Qt.AlignTop)
    top.addSpacing(24)
    apply = QPushButton("Setzen", controls)
    apply.setObjectName("c64_assembler_character_set")
    apply.setEnabled(False)
    top.addWidget(apply, 0, Qt.AlignTop)
    top.addStretch(1)
    control_layout.addLayout(top)
    fields = QGridLayout()
    fields.setContentsMargins(0, 0, 0, 0)
    fields.setHorizontalSpacing(8)
    fields.setVerticalSpacing(4)
    class ScreenOffsetSpinBox(QSpinBox):
        def textFromValue(self, value):
            # QSpinBox adds the dollar prefix itself. Keep four hex digits.
            return f"{value:04x}"

    offset = ScreenOffsetSpinBox(controls)
    offset.setObjectName("c64_assembler_character_offset")
    offset.setRange(SCREEN_BASE, SCREEN_END)
    offset.setDisplayIntegerBase(16)
    offset.setPrefix("$")
    offset.setValue(SCREEN_BASE)
    x_pos = QSpinBox(controls)
    x_pos.setObjectName("c64_assembler_character_x")
    x_pos.setRange(0, 39)
    y_pos = QSpinBox(controls)
    y_pos.setObjectName("c64_assembler_character_y")
    y_pos.setRange(0, 24)
    for row, (title, field) in enumerate((("Offset", offset), ("X-Pos:", x_pos), ("Y-Pos:", y_pos))):
        label = QLabel(title, controls)
        label.setBuddy(field)
        fields.addWidget(label, row, 0)
        fields.addWidget(field, row, 1)
    control_layout.addLayout(fields)
    add_color = QCheckBox("Add Color", controls)
    add_color.setObjectName("c64_assembler_character_add_color")
    add_color.setChecked(False)
    add_color.setEnabled(selected_color is not None)
    add_color.setToolTip("Die ausgewählte Vordergrundfarbe für dieses Zeichen mit einfügen.")
    control_layout.addWidget(add_color)
    add_background = QCheckBox("Background (0 - 3)", controls)
    add_background.setObjectName("c64_assembler_character_add_background")
    add_background.setChecked(False)
    add_background.setEnabled(selected_background_color is not None)
    add_background.setToolTip("ECM: Hintergrundregister setzen und Screen-Code anpassen. ECM zuvor unter Bildschirm / Modus aktivieren.")
    control_layout.addWidget(add_background)
    background_index = QComboBox(controls)
    background_index.setObjectName("c64_assembler_character_background_index")
    background_index.addItems([f"Farbe {i}{':' if i == 0 else ''} (${0xd021+i:04X})" for i in range(4)])
    background_index.setCurrentIndex(0)
    background_index.setEnabled(False)
    control_layout.addWidget(background_index)
    control_layout.addStretch(1)
    body.addWidget(controls, 0, Qt.AlignLeft | Qt.AlignTop)
    body.addStretch(1)
    layout.addLayout(body)
    layout.addStretch(1)

    def offset_changed(value):
        x, y = screen_position(value)
        blockers = (QSignalBlocker(x_pos), QSignalBlocker(y_pos))
        x_pos.setValue(x)
        y_pos.setValue(y)
        del blockers

    def position_changed(value):
        blocker = QSignalBlocker(offset)
        offset.setValue(screen_offset(x_pos.value(), y_pos.value()))
        del blocker

    offset.valueChanged[int].connect(offset_changed)
    x_pos.valueChanged[int].connect(position_changed)
    y_pos.valueChanged[int].connect(position_changed)
    group = QButtonGroup(page)
    group.setExclusive(True)
    class GlyphBorderFilter(QObject):
        def __init__(self, parent):
            super().__init__(parent)
            self.state = GlyphBorderState()
            self.highlighted = None

        def refresh(self):
            active = self.state.active
            button = group.button(active) if active is not None else None
            if button is not None and not button.isEnabled():
                button = None
            if button is self.highlighted:
                return
            old, self.highlighted = self.highlighted, button
            for widget, enabled in ((old, False), (button, True)):
                if widget is not None:
                    widget.setProperty("glyphActive", enabled)
                    widget.style().unpolish(widget)
                    widget.style().polish(widget)
                    widget.update()

        def eventFilter(self, button, event):
            code = button.property("screenCode")
            if code is None:
                return False
            kind = event.type()
            if kind in (QEvent.Enter, QEvent.MouseMove) and button.isEnabled():
                self.state.update("hover", code)
            elif kind == QEvent.Leave:
                self.state.update("leave", code)
            elif kind == QEvent.FocusIn and button.isEnabled():
                keyboard = event.reason() in (Qt.TabFocusReason, Qt.BacktabFocusReason,
                                              Qt.ShortcutFocusReason)
                self.state.update("focus", code, keyboard=keyboard)
            elif kind == QEvent.FocusOut:
                self.state.update("blur", code)
            elif kind in (QEvent.MouseButtonPress, QEvent.MouseButtonDblClick):
                if button.isEnabled() and event.button() == Qt.LeftButton:
                    self.state.update("press", code)
            elif kind == QEvent.MouseButtonRelease and event.button() == Qt.LeftButton:
                self.state.update("release", code)
                self.state.update("hover" if button.rect().contains(event.pos()) else "leave", code)
            elif kind == QEvent.UngrabMouse:
                self.state.update("release", code)
            elif kind == QEvent.Hide or (kind == QEvent.EnabledChange and not button.isEnabled()):
                self.state.update("clear", code)
            else:
                return False
            self.refresh()
            return False  # Preserve normal Qt click, focus and keyboard handling.

    border_filter = GlyphBorderFilter(grid_widget)
    grid_widget._glyph_border_filter = border_filter
    for code in range(256):
        button = QToolButton(grid_widget)
        button.setObjectName(f"c64_assembler_character_{code:02x}")
        button.setProperty("screenCode", code)
        button.setToolButtonStyle(Qt.ToolButtonIconOnly)
        button.setFixedSize(20, 20)
        button.setIconSize(QSize(16, 16))
        button.setCheckable(True)
        button.setEnabled(False)
        button.setToolTip(f"Screen-Code ${code:02X} / {code}")
        button.setAccessibleName(f"C64 Screen-Code ${code:02X}")
        # A two-pixel border on each side requires 20x20 for a full 16x16 icon.
        button.setProperty("glyphActive", False)
        button.setFocusPolicy(Qt.StrongFocus)
        button.setMouseTracking(True)
        button.setStyleSheet(GLYPH_BUTTON_STYLE)
        group.addButton(button, code)
        button.installEventFilter(border_filter)
        grid.addWidget(button, code // 16, code % 16)

    glyphs = ()
    loaded = False

    def select_character(code):
        # An exclusive button group can adjust focus policies on selection.
        # Every glyph remains keyboard reachable, not just the checked one.
        for button in group.buttons():
            button.setFocusPolicy(Qt.StrongFocus)
        status.setText(f"Ausgewählter Screen-Code: ${code:02X} / {code}")
        if not loaded:
            return
        # Scale the original 8x8 bitmap by 3, not the already enlarged icon by 1.5.
        image = QImage(24, 24, QImage.Format_RGB32)
        for y, row in enumerate(character_pixels_24(glyphs[code])):
            for x, pixel in enumerate(row):
                image.setPixel(x, y, 0xFFFFFFFF if pixel else 0xFF000000)
        preview.setPixmap(QPixmap.fromImage(image))
        valid = not add_background.isChecked() or code < 64
        if not valid:
            status.setText("ECM: Bitte ein Zeichen mit Screen-Code $00-$3F auswählen.")
        elif add_background.isChecked():
            encoded = code | (background_index.currentIndex() << 6)
            status.setText(f"Ausgewählter Screen-Code: ${code:02X} / ECM: ${encoded:02X}")
        apply.setEnabled(valid and editor is not None and not editor.isReadOnly())

    def refresh_background(checked=False):
        active = add_background.isChecked()
        background_index.setEnabled(active)
        for code in range(256):
            group.button(code).setEnabled(loaded and (not active or code < 64))
        code = group.checkedId()
        if loaded and code >= 0:
            select_character(code)
        else:
            apply.setEnabled(False)
            if loaded:
                status.setText("ECM: Zeichen $00-$3F auswählen." if active else
                               "Zeichen auswählen – Screen-Code wird angezeigt.")

    def apply_character(checked=False):
        code = group.checkedId()
        if loaded and code >= 0 and editor is not None:
            color = selected_color() if add_color.isChecked() and selected_color is not None else None
            if add_background.isChecked():
                if code >= 64 or selected_background_color is None:
                    return
                index = background_index.currentIndex()
                insert_foreground_character(editor, code, offset.value(), color,
                                            index, selected_background_color(index))
            else:
                insert_foreground_character(editor, code, offset.value(), color)

    add_background.toggled.connect(refresh_background)
    background_index.currentIndexChanged[int].connect(refresh_background)
    apply.clicked.connect(apply_character)
    group.buttonClicked[int].connect(select_character)

    def ensure_loaded():
        nonlocal loaded, glyphs
        if loaded:
            return
        path = character_rom_path()
        try:
            glyphs = load_character_rom(path)
        except (OSError, ValueError) as error:
            status.setText(f"Zeichen-ROM nicht verfügbar: {path}\n{error}\n"
                           "Datei bereitstellen und den TreeList-Eintrag erneut auswählen.")
            return
        for code, glyph in enumerate(glyphs):
            image = QImage(16, 16, QImage.Format_RGB32)
            for y, row in enumerate(character_pixels_16(glyph)):
                for x, pixel in enumerate(row):
                    image.setPixel(x, y, 0xFFFFFFFF if pixel else 0xFF000000)
            button = group.button(code)
            button.setIcon(QIcon(QPixmap.fromImage(image)))
            button.setEnabled(True)
        loaded = True
        refresh_background()

    # No selected glyph yet: use the screen-code for a blank space.
    page.selected_screen_code = lambda: group.checkedId() if group.checkedId() >= 0 else 0x20
    return page, ensure_loaded

KEYBOARD_ANY_TEXT = "Alle Tasten <any key>"
KEYBOARD_GLYPH_STYLE = """
    QToolButton, QPushButton {
        margin: 0px; padding: 0px; border: 2px solid #000000;
        border-radius: 0px;
    }
    QToolButton:hover, QPushButton:hover {
        border: 2px solid #ffff00;
    }
    QToolButton:pressed, QPushButton:pressed { background: palette(highlight); }
"""


def screen_code_key_values(code):
    """Printable PETSCII bytes for a glyph in the uppercase/graphics bank."""
    if not isinstance(code, int) or not 0 <= code <= 127:
        raise ValueError("C64 keyboard screen code must be 0..127")
    if code < 32:
        return (code + 64,)
    if code < 64:
        return (code,)
    if code < 96:
        values = (code + 128, code + 32)
        return values + (255,) if code == 94 else values
    return (code + 64, code + 128) if code < 127 else (191,)


def next_wait_key_number(existing_source="", minimum=1):
    """Never reuse labels already present, including case-insensitive references."""
    numbers = re.findall(r"(?i)\bwait_key_(\d+)\b|\bwait_key_(\d+)_done\b", existing_source)
    return max([minimum] + [int(a or b) + 1 for a, b in numbers])


def keyboard_wait_source(code=None, existing_source="", minimum=1):
    number = next_wait_key_number(existing_source, minimum)
    label = f"wait_key_{number}"
    values = () if code is None else screen_code_key_values(code)
    key_description = "<any key>" if code is None else f"<Screen-Code ${code:02x}>"
    lines = ["; --------", f"; warten auf Taste {key_description}", "; --------",
             f"{label}:", "    jsr $ffe4"]
    if code is None:
        lines.append(f"    beq {label}")
    else:
        for value in values[:-1]:
            lines.extend((f"    cmp #${value:02x}", f"    beq {label}_done"))
        lines.extend((f"    cmp #${values[-1]:02x}", f"    bne {label}"))
        if len(values) > 1:
            lines.append(f"{label}_done:")
    return "\n".join(lines) + "\n"


KEYBOARD_SEND_COMMENT = """; --------
; Für ein inverses A wird stattdessen der Wert #$12 im Reverse-Flag $C7 gesetzt.
;
; Dadurch bleiben auch inverse Grafikzeichen darstellbar, ohne dass versehentlich
; PETSCII-Steuerbefehle ausgeführt werden.
; Der vorherige Reverse-Zustand wird anschließend wiederhergestellt.
;
; Die Ausgabe erfolgt an der aktuellen Cursorposition des C64. Der Cursor wird dabei
; durch die KERNAL-Routine weiterbewegt.
;
; Hinweis: Diese Implementierung gibt Zeichen unmittelbar auf dem Bildschirm aus, sofern
; der normale Bildschirmausgabekanal aktiv ist. Sie schreibt nicht in den Tastatureingabepuffer.
; --------
"""


def keyboard_send_source(code):
    """Print the selected ROM screen-code at the C64 screen-editor cursor.

    CHROUT accepts PETSCII, not screen codes. Save the screen-editor reverse
    flag, set it for the selected glyph, then restore it after output. This
    avoids emitting PETSCII control codes as though they were glyphs, including
    when the screen editor is in quote or insert mode.
    """
    if not isinstance(code, int) or not 0 <= code <= 255:
        raise ValueError("C64 send screen code must be 0..255")
    petscii = screen_code_key_values(code & 0x7f)[0]
    reverse = 0x12 if code & 0x80 else 0
    return KEYBOARD_SEND_COMMENT + (
        "    lda $c7     ; Reverse-Flag sichern\n"
        "    pha\n"
        f"    lda #${reverse:02x}    ; Normal/Reverse\n"
        "    sta $c7\n"
        f"    lda #${petscii:02x}    ; PETSCII, Screen-Code ${code:02x}\n"
        "    jsr $ffd2   ; CHROUT: Zeichen ausgeben\n"
        "    pla\n"
        "    sta $c7     ; Reverse-Flag wiederherstellen\n"
    )


def next_buffer_key_number(existing_source="", minimum=1):
    """Avoid collisions with existing buffer insertion labels and references."""
    numbers = re.findall(r"(?i)\bbuffer_key_(\d+)_done\b", existing_source)
    return max([minimum] + [int(number) + 1 for number in numbers])


def keyboard_buffer_source(code, existing_source="", minimum=1):
    """Append one printable PETSCII byte to the KERNAL FIFO if space permits.

    Preserve A, X, Y and processor status. Mask IRQ while changing the queue;
    respect both the configured limit and the ten physical buffer bytes.
    A full queue is left unchanged, rather than blocking the running program.
    """
    petscii = screen_code_key_values(code)[0]
    label = f"buffer_key_{next_buffer_key_number(existing_source, minimum)}_done"
    return (
        f"; Tastaturpuffer: Screen-Code ${code:02x}, PETSCII ${petscii:02x}\n"
        "    php          ; Prozessorstatus sichern\n"
        "    sei          ; IRQ waehrend Pufferaenderung sperren\n"
        "    pha\n"
        "    txa\n"
        "    pha\n"
        "    ldx $c6      ; Anzahl wartender Zeichen\n"
        "    cpx #$0a     ; Physische Kapazitaet: 10 Bytes\n"
        f"    bcs {label}\n"
        "    cpx $0289    ; Eingestelltes Pufferlimit\n"
        f"    bcs {label}\n"
        f"    lda #${petscii:02x}    ; PETSCII-Zeichen\n"
        "    sta $0277,x  ; Zeichen hinten anhaengen\n"
        "    inc $c6      ; Anzahl erhoehen\n"
        f"{label}:\n"
        "    pla\n"
        "    tax\n"
        "    pla\n"
        "    plp          ; Urspruenglichen IRQ-Status wiederherstellen\n"
    )


def create_keyboard_panel(parent=None, editor=None):
    """Independent wait/send/buffer split buttons using the same ROM glyph renderer."""
    from PyQt5.QtCore import Qt, QRect, QSize
    from PyQt5.QtGui import QFont, QFontMetrics, QIcon, QImage, QPalette, QPixmap
    from PyQt5.QtWidgets import (QGridLayout, QLabel, QMenu, QPushButton,
        QStyle, QStyleOptionButton, QStylePainter, QToolButton, QVBoxLayout,
        QWidget, QWidgetAction)

    class KeyboardActionButton(QPushButton):
        """Use native themed button chrome, but exact glyph/text geometry."""
        GLYPH_SIZE = 16
        GLYPH_GAP = 16

        def sizeHint(self):
            hint = super().sizeHint()
            if not self.icon().isNull():
                option = QStyleOptionButton()
                self.initStyleOption(option)
                content = QSize(self.GLYPH_SIZE + self.GLYPH_GAP
                                + self.fontMetrics().horizontalAdvance(self.text()),
                                max(self.GLYPH_SIZE, self.fontMetrics().height()))
                hint = hint.expandedTo(self.style().sizeFromContents(
                    QStyle.CT_PushButton, option, content, self))
            return hint

        def glyph_content_rects(self, option):
            content = self.style().subElementRect(QStyle.SE_PushButtonContents,
                                                 option, self)
            glyph = QRect(content.x(), content.y() + (content.height() - self.GLYPH_SIZE) // 2,
                          self.GLYPH_SIZE, self.GLYPH_SIZE)
            text_x = glyph.x() + glyph.width() + self.GLYPH_GAP
            text = QRect(text_x, content.y(), max(0, content.right() - text_x + 1),
                         content.height())
            return glyph, text

        def paintEvent(self, event):
            if self.icon().isNull():
                super().paintEvent(event)
                return
            option = QStyleOptionButton()
            self.initStyleOption(option)
            glyph_rect, text_rect = self.glyph_content_rects(option)
            option.text = ""
            option.icon = QIcon()
            painter = QStylePainter(self)
            painter.drawControl(QStyle.CE_PushButton, option)
            mode = QIcon.Normal if self.isEnabled() else QIcon.Disabled
            self.icon().paint(painter, glyph_rect, Qt.AlignCenter, mode)
            painter.drawItemText(text_rect, Qt.AlignLeft | Qt.AlignVCenter,
                                 option.palette, self.isEnabled(), self.text(),
                                 QPalette.ButtonText)
            painter.end()

    page = QWidget(parent)
    page.setObjectName("c64_assembler_keyboard_panel")
    layout = QVBoxLayout(page)
    layout.setContentsMargins(0, 0, 0, 0)
    rows = QGridLayout()
    rows.setContentsMargins(0, 0, 0, 0)
    rows.setHorizontalSpacing(0)
    rows.setVerticalSpacing(4)
    rows.setColumnMinimumWidth(1, 8)
    rows.setColumnStretch(4, 1)
    layout.addLayout(rows)
    next_number = 1
    next_buffer_number = 1
    icons = {}

    def create_row(send=False, buffer=False):
        nonlocal next_number, next_buffer_number
        columns, count = (32, 256) if send else (16, 128)
        prefix = "c64_assembler_keyboard_" + ("buffer_" if buffer else "send_" if send else "")
        initial = "Zeichen auswählen" if send or buffer else KEYBOARD_ANY_TEXT
        row_index = 2 if buffer else int(send)
        label = QLabel("Puffer:" if buffer else "Senden:" if send else "Warten:", page)
        rows.addWidget(label, row_index, 0)
        action = KeyboardActionButton(initial, page)
        action.setObjectName("c64_assembler_keyboard_buffer" if buffer else "c64_assembler_keyboard_send" if send else prefix + "wait")
        action.setIconSize(QSize(16, 16))
        action.setEnabled(not (send or buffer) and editor is not None and not editor.isReadOnly())
        action.setMinimumWidth(action.sizeHint().width())
        arrow = QToolButton(page)
        arrow.setObjectName(prefix + "dropdown")
        # A real font character, never a native arrow primitive or icon.
        # Prefer Windows' symbol font, with portable fallbacks.
        arrow.setProperty("c64KeyboardDropdown", True)
        arrow.setArrowType(Qt.NoArrow)
        arrow.setToolButtonStyle(Qt.ToolButtonTextOnly)
        arrow.setText("\u25bc")
        for family in ("Segoe UI Symbol", "DejaVu Sans", "Arial", arrow.font().family()):
            font = QFont(arrow.font())
            font.setFamily(family)
            if QFontMetrics(font).inFont("\u25bc"):
                arrow.setFont(font)
                break
        arrow.setToolTip("Taste für den Tastaturpuffer auswählen" if buffer else "Zeichen zum Senden auswählen" if send else "Taste auswählen")
        arrow.setFixedWidth(max(26, arrow.sizeHint().width()))
        arrow.setMinimumHeight(action.sizeHint().height())
        # A shared grid column gives all three action buttons identical widths,
        # independent of the current glyph/text; arrows align in the next column.
        rows.addWidget(action, row_index, 2)
        rows.addWidget(arrow, row_index, 3)

        menu = QMenu(page)
        menu.setObjectName(prefix + "popup")
        content = QWidget(menu)
        grid = QGridLayout(content)
        grid.setContentsMargins(2, 2, 2, 2)
        grid.setHorizontalSpacing(2)
        grid.setVerticalSpacing(2)
        glyph_buttons = []
        selected = None
        loaded = False

        def select_key(code):
            nonlocal selected
            selected = code
            action.setText(initial if code is None else f"${code:02X}")
            action.setIcon(QIcon() if code is None else icons[code])
            action.updateGeometry()
            action.update()
            if buffer:
                action.setToolTip(f"Screen-Code ${code:02X}; PETSCII ${screen_code_key_values(code)[0]:02X}; Tastaturpuffer")
            elif send:
                action.setToolTip(f"Screen-Code ${code:02X}; PETSCII ${screen_code_key_values(code & 0x7f)[0]:02X}; "
                                  + ("Reverse" if code & 0x80 else "Normal"))
            else:
                action.setToolTip("Auf beliebiges Tastaturzeichen warten" if code is None else
                                  f"Screen-Code ${code:02X}; PETSCII " +
                                  ", ".join(f"${v:02X}" for v in screen_code_key_values(code)))
            action.setEnabled(editor is not None and not editor.isReadOnly() and (not (send or buffer) or code is not None))
            menu.close()

        if send or buffer:
            header = QLabel("Taste für Puffer (Screen-Codes $00-$7F)" if buffer else "Zeichen senden (Screen-Codes $00-$FF)", content)
            header.setMinimumHeight(24)
            grid.addWidget(header, 0, 0, 1, columns)
        else:
            any_key = QPushButton(KEYBOARD_ANY_TEXT, content)
            any_key.setObjectName(prefix + "any")
            any_key.setStyleSheet(KEYBOARD_GLYPH_STYLE)
            any_key.setMinimumHeight(24)
            grid.addWidget(any_key, 0, 0, 1, columns)
            any_key.clicked.connect(lambda checked=False: select_key(None))
        for code in range(count):
            button = QToolButton(content)
            button.setObjectName(f"{prefix}key_{code:02x}")
            button.setFixedSize(20, 20)
            button.setIconSize(QSize(16, 16))
            button.setToolButtonStyle(Qt.ToolButtonIconOnly)
            button.setStyleSheet(KEYBOARD_GLYPH_STYLE)
            button.setEnabled(False)
            values = screen_code_key_values(code & 0x7f)
            if buffer:
                button.setToolTip(f"Screen-Code ${code:02X}; PETSCII ${values[0]:02X}; Tastaturpuffer")
            elif send:
                button.setToolTip(f"Screen-Code ${code:02X}; PETSCII ${values[0]:02X}; "
                                  + ("Reverse" if code & 0x80 else "Normal"))
            else:
                button.setToolTip(f"Screen-Code ${code:02X}; PETSCII " +
                                  ", ".join(f"${v:02X}" for v in values))
            button.clicked.connect(lambda checked=False, c=code: select_key(c))
            grid.addWidget(button, 1 + code // columns, code % columns)
            glyph_buttons.append(button)
        status = QLabel(content)
        status.setWordWrap(True)
        status.hide()
        grid.addWidget(status, 9, 0, 1, columns)
        widget_action = QWidgetAction(menu)
        widget_action.setDefaultWidget(content)
        menu.addAction(widget_action)

        def open_popup():
            nonlocal loaded
            if menu.isVisible():
                menu.close()
                return
            if not loaded:
                path = character_rom_path()
                try:
                    glyphs = load_character_rom(path)
                except (OSError, ValueError) as error:
                    status.setText(f"Zeichen-ROM nicht verfügbar: {path}\n{error}")
                    status.show()
                else:
                    for code, button in enumerate(glyph_buttons):
                        if code not in icons:
                            image = QImage(16, 16, QImage.Format_RGB32)
                            for y, pixels in enumerate(character_pixels_16(glyphs[code])):
                                for x, pixel in enumerate(pixels):
                                    image.setPixel(x, y, 0xFFFFFFFF if pixel else 0xFF000000)
                            icons[code] = QIcon(QPixmap.fromImage(image))
                        button.setIcon(icons[code])
                        button.setEnabled(True)
                    status.hide()
                    loaded = True
            menu.popup(arrow.mapToGlobal(arrow.rect().bottomLeft()))

        def insert_code(checked=False):
            nonlocal next_number, next_buffer_number
            if editor is None or editor.isReadOnly():
                return
            if buffer:
                if selected is not None:
                    source = editor.toPlainText()
                    number = next_buffer_key_number(source, next_buffer_number)
                    if insert_inline_source(editor, keyboard_buffer_source(selected, source, number)):
                        next_buffer_number = number + 1
            elif send:
                if selected is not None:
                    insert_inline_source(editor, keyboard_send_source(selected))
            else:
                source = editor.toPlainText()
                number = next_wait_key_number(source, next_number)
                if insert_inline_source(editor, keyboard_wait_source(selected, source, number)):
                    next_number = number + 1

        arrow.clicked.connect(open_popup)
        action.clicked.connect(insert_code)

    create_row()
    create_row(send=True)
    create_row(buffer=True)
    layout.addStretch(1)
    return page


def create_hardware_panel(editor, palette, parent=None):
    """Build a height-bounded lower pane with independently scrolling columns."""
    from PyQt5.QtCore import Qt, QRect, QSize
    from PyQt5.QtGui import QColor, QIcon, QPainter, QPen, QPixmap
    from PyQt5.QtWidgets import (QButtonGroup, QCheckBox, QFrame, QGridLayout, QGroupBox,
        QHBoxLayout, QLabel, QMessageBox, QPushButton, QRadioButton, QScrollArea, QSizePolicy,
        QSplitter, QStyle, QStyleOptionButton, QStyleOptionFocusRect,
        QStylePainter, QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget)

    class ColorRadioButton(QRadioButton):
        """Native radio indicator, then swatch, then 'number: color name'."""
        SWATCH_GAP = 4

        def color_content_rects(self, option):
            content = self.style().subElementRect(QStyle.SE_RadioButtonContents,
                                                 option, self)
            size = self.iconSize()
            swatch = QRect(content.x(), content.y() + (content.height() - size.height()) // 2,
                           size.width(), size.height())
            text_x = swatch.x() + swatch.width() + self.SWATCH_GAP
            text = QRect(text_x, content.y(), max(0, content.right() - text_x + 1),
                         content.height())
            return swatch, text

        def sizeHint(self):
            hint = super().sizeHint()
            option = QStyleOptionButton()
            self.initStyleOption(option)
            size = self.iconSize()
            content = QSize(size.width() + self.SWATCH_GAP
                            + self.fontMetrics().horizontalAdvance(self.text()),
                            max(size.height(), self.fontMetrics().height()))
            return hint.expandedTo(self.style().sizeFromContents(
                QStyle.CT_RadioButton, option, content, self))

        def minimumSizeHint(self):
            return self.sizeHint()

        def hitButton(self, pos):
            return self.rect().contains(pos)

        def paintEvent(self, event):
            option = QStyleOptionButton()
            self.initStyleOption(option)
            swatch_rect, text_rect = self.color_content_rects(option)
            chrome = QStyleOptionButton(option)
            chrome.text = ""
            chrome.icon = QIcon()
            chrome.state &= ~QStyle.State_HasFocus
            painter = QStylePainter(self)
            painter.drawControl(QStyle.CE_RadioButton, chrome)
            mode = QIcon.Normal if self.isEnabled() else QIcon.Disabled
            self.icon().paint(painter, swatch_rect, Qt.AlignCenter, mode)
            painter.drawItemText(text_rect, Qt.AlignLeft | Qt.AlignVCenter,
                                 option.palette, self.isEnabled(), self.text(),
                                 self.foregroundRole())
            if option.state & QStyle.State_HasFocus:
                focus = QStyleOptionFocusRect()
                focus.initFrom(self)
                focus.rect = swatch_rect.united(text_rect)
                focus.backgroundColor = option.palette.color(self.backgroundRole())
                painter.drawPrimitive(QStyle.PE_FrameFocusRect, focus)
            painter.end()

    # The tree must follow the available editor height, not the height of
    # the active properties page. Only the right column scrolls externally.
    panel = QWidget(parent)
    panel.setObjectName("c64_assembler_hardware_panel")
    panel.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
    panel.setMinimumSize(0, 0)
    panel_layout = QVBoxLayout(panel)
    panel_layout.setContentsMargins(0, 0, 0, 0)
    panel_layout.setSpacing(0)

    split = QSplitter(Qt.Horizontal, panel)
    split.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Ignored)
    split.setMinimumSize(0, 0)
    panel_layout.addWidget(split, 1)
    split.setObjectName("c64_assembler_hardware_splitter")
    split.setChildrenCollapsible(False)
    tree = QTreeWidget(split)
    tree.setObjectName("c64_assembler_hardware_tree")
    tree.setHeaderHidden(True)
    tree.setMinimumWidth(140)
    tree.setMinimumHeight(0)
    tree.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Ignored)
    tree.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
    tree.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
    # Keep selection colors even when focus moves to the right-hand controls.
    tree.setStyleSheet("""
        QTreeWidget#c64_assembler_hardware_tree {
            selection-background-color: #000080;
            selection-color: #ffff00;
        }
        QTreeWidget#c64_assembler_hardware_tree::item:selected {
            background-color: #000080;
            color: #ffff00;
        }
    """)
    program = QTreeWidgetItem(tree, ["Programm"])
    for title in ("Ausdruck", "Bedingung", "Schleife"):
        QTreeWidgetItem(program, [title])
    program_start_item = QTreeWidgetItem(program, ["Start"])
    program_end_item = QTreeWidgetItem(program, ["Ende"])
    program.setExpanded(True)
    screen = QTreeWidgetItem(tree, ["Bildschirm"])
    mode_item = QTreeWidgetItem(screen, ["Modus"])
    foreground = QTreeWidgetItem(screen, ["Vordergrund"])
    background_item = QTreeWidgetItem(screen, ["Hintergrund"])
    background_items = [QTreeWidgetItem(background_item, [f"Farbe {index}"]) for index in range(4)]
    border_item = QTreeWidgetItem(screen, ["Rahmen"])
    clear_item = QTreeWidgetItem(screen, ["Löschen"])
    color_item = QTreeWidgetItem(foreground, ["Farbe"])
    character_item = QTreeWidgetItem(foreground, ["Zeichen"])
    keyboard_item = QTreeWidgetItem(tree, ["Tastatur"])
    for title in ("Maus", "Diskette", "Kasette", "Speicher"):
        QTreeWidgetItem(tree, [title])
    screen.setExpanded(True)
    foreground.setExpanded(True)
    background_item.setExpanded(True)
    split.addWidget(tree)

    scroll = QScrollArea(split)
    scroll.setObjectName("c64_assembler_hardware_scroll")
    scroll.setFrameShape(QFrame.NoFrame)
    scroll.setWidgetResizable(True)
    scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
    scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
    scroll.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Ignored)
    scroll.setMinimumSize(0, 0)
    right = QWidget()
    right.setObjectName("c64_assembler_hardware_properties")
    layout = QVBoxLayout(right)
    layout.setContentsMargins(8, 6, 8, 6)
    layout.setSpacing(6)
    placeholder = QLabel("F\u00fcr diesen Eintrag sind noch keine Einstellungen vorhanden.", right)
    placeholder.setWordWrap(True)
    layout.addWidget(placeholder)

    def create_program_page(title, option, prefix):
        page = QWidget(right)
        page.setObjectName(prefix + "_page")
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(0, 0, 0, 0)
        page_layout.setSpacing(layout.spacing())
        group = QGroupBox(title, page)
        group.setObjectName(prefix + "_group")
        fields = QVBoxLayout(group)
        check = QCheckBox(option, group)
        check.setObjectName(prefix + "_check")
        check.setChecked(True)
        fields.addWidget(check)
        page_layout.addWidget(group)
        row = QHBoxLayout()
        row.addStretch(1)
        button = QPushButton("Setzen", page)
        button.setObjectName(prefix + "_set")
        row.addWidget(button)
        page_layout.addLayout(row)
        check.toggled.connect(button.setEnabled)
        layout.addWidget(page)
        page.hide()
        return page, check, button

    program_start_page, standard_stub, apply_start = create_program_page(
        "Prolog: ", "Mit Standard Stub", "c64_assembler_program_start")
    program_end_page, return_to_basic, apply_end = create_program_page(
        "Epilog: ", "Zur\u00fcck zu BASIC / Prompt", "c64_assembler_program_end")

    mode_page = QWidget(right)
    mode_page.setObjectName("c64_assembler_mode_page")
    mode_layout = QVBoxLayout(mode_page)
    mode_layout.setContentsMargins(0, 0, 0, 0)
    mode_layout.setSpacing(layout.spacing())
    mode_group = QGroupBox("Mode: ", mode_page)
    mode_group.setObjectName("c64_assembler_mode_group")
    mode_fields = QVBoxLayout(mode_group)
    mode_buttons = QButtonGroup(mode_group)
    mode_buttons.setExclusive(True)
    for index, (name, _, _, description) in enumerate(SCREEN_MODES):
        radio = QRadioButton(name, mode_group)
        radio.setObjectName(f"c64_assembler_mode_{index}")
        radio.setToolTip(description)
        mode_buttons.addButton(radio, index)
        mode_fields.addWidget(radio)
    mode_buttons.button(0).setChecked(True)
    mode_layout.addWidget(mode_group)
    mode_row = QHBoxLayout()
    mode_row.addStretch(1)
    apply_mode = QPushButton("Setzen", mode_page)
    apply_mode.setObjectName("c64_assembler_mode_set")
    mode_row.addWidget(apply_mode)
    mode_layout.addLayout(mode_row)
    layout.addWidget(mode_page)
    mode_page.hide()

    def create_color_page(title, prefix, radio_prefix, tooltip):
        page = QWidget(right)
        page.setObjectName(prefix + "_page")
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(0, 0, 0, 0)
        page_layout.setSpacing(layout.spacing())
        group = QGroupBox(title, page)
        group.setObjectName(prefix + "_colors")
        grid = QGridLayout(group)
        buttons = QButtonGroup(group)
        buttons.setExclusive(True)
        for index, (name, rgb) in enumerate(palette):
            radio = ColorRadioButton(f"{index}: {name}", group)
            radio.setObjectName(f"{radio_prefix}_{index}")
            swatch = QPixmap(22, 16)
            swatch.fill(QColor(rgb))
            painter = QPainter(swatch)
            painter.setPen(QPen(QColor("#808080")))
            painter.drawRect(0, 0, swatch.width()-1, swatch.height()-1)
            painter.end()
            radio.setIcon(QIcon(swatch))
            radio.setIconSize(QSize(22, 16))
            radio.setToolTip(f"C64-Farbcode ${index:02X} / {index} / {rgb}")
            buttons.addButton(radio, index)
            grid.addWidget(radio, index // 4, index % 4)
        buttons.button(1).setChecked(True)
        page_layout.addWidget(group)
        button_row = QHBoxLayout()
        button_row.addStretch(1)
        apply = QPushButton("Setzen", page)
        apply.setObjectName(prefix + "_set")
        apply.setToolTip(tooltip)
        button_row.addWidget(apply)
        page_layout.addLayout(button_row)
        layout.addWidget(page)
        return page, buttons, apply

    foreground_page, buttons, apply = create_color_page(
        "Vordergrundfarbe", "c64_assembler_foreground", "c64_assembler_color",
        "Assemblercode für alle 1000 sichtbaren Farbspeicherzellen einfügen",
    )
    background_page, background_buttons, apply_background = create_color_page(
        "Hintergrundfarbe", "c64_assembler_background", "c64_assembler_background_color",
        "Assemblercode für die VIC-II-Bildschirmhintergrundfarbe ($D021) einfügen",
    )
    background_page.hide()
    character_background_pages = []
    for index in range(4):
        prefix = f"c64_assembler_background_{index}"
        page, group_buttons, button = create_color_page(
            f"Hintergrund-Farbe {index} für Zeichen", prefix, prefix + "_color",
            f"Assemblercode für VIC-II-Hintergrundfarbe {index} (${0xd021 + index:04X}) einfügen",
        )
        page.hide()
        character_background_pages.append((page, group_buttons, button))
    # The parent and Farbe 0 refer to the same hardware register ($D021).
    # Synchronize selection only; inserting code still requires Setzen.
    background_zero_buttons = character_background_pages[0][1]
    for index in range(16):
        main_radio = background_buttons.button(index)
        zero_radio = background_zero_buttons.button(index)
        main_radio.toggled.connect(lambda checked, target=zero_radio: target.setChecked(True) if checked else None)
        zero_radio.toggled.connect(lambda checked, target=main_radio: target.setChecked(True) if checked else None)
    border_page, border_buttons, apply_border = create_color_page(
        "Rahmenfarbe", "c64_assembler_border", "c64_assembler_border_color",
        "Assemblercode für die VIC-II-Rahmenfarbe ($D020) einfügen",
    )
    border_page.hide()
    character_page, load_characters = create_character_panel(
        right, editor=editor, selected_color=buttons.checkedId,
        selected_background_color=lambda index: character_background_pages[index][1].checkedId(),
    )
    layout.addWidget(character_page)
    character_page.hide()
    clear_page = QWidget(right)
    clear_page.setObjectName("c64_assembler_clear_page")
    clear_layout = QVBoxLayout(clear_page)
    clear_layout.setContentsMargins(0, 0, 0, 0)
    clear_layout.setSpacing(layout.spacing())
    clear_group = QGroupBox("Textbildschirm: ", clear_page)
    clear_group.setObjectName("c64_assembler_clear_group")
    clear_fields = QVBoxLayout(clear_group)
    clear_character = QCheckBox("Mit Zeichen", clear_group)
    clear_character.setObjectName("c64_assembler_clear_character")
    clear_character.setChecked(True)
    clear_character.setToolTip("Zeichen aus Vordergrund / Zeichen; ohne Auswahl Leerzeichen ($20).")
    clear_color = QCheckBox("Mit Farbe", clear_group)
    clear_color.setObjectName("c64_assembler_clear_color")
    clear_color.setToolTip("Farbe aus Vordergrund / Farbe.")
    clear_fields.addWidget(clear_character)
    clear_fields.addWidget(clear_color)
    clear_summary = QLabel(clear_group)
    clear_summary.setWordWrap(True)
    clear_fields.addWidget(clear_summary)
    clear_layout.addWidget(clear_group)
    clear_row = QHBoxLayout()
    clear_row.addStretch(1)
    apply_clear = QPushButton("Setzen", clear_page)
    apply_clear.setObjectName("c64_assembler_clear_set")
    clear_row.addWidget(apply_clear)
    clear_layout.addLayout(clear_row)
    layout.addWidget(clear_page)
    clear_page.hide()
    fill_minimum = 1

    def refresh_clear(checked=False):
        code = character_page.selected_screen_code()
        color = buttons.checkedId()
        clear_summary.setText(f"Zeichen: ${code:02X} | Farbe: {color}: {C64_COLOR_NAMES[color]}")
        apply_clear.setEnabled(clear_character.isChecked() or clear_color.isChecked())

    clear_character.toggled.connect(refresh_clear)
    clear_color.toggled.connect(refresh_clear)
    refresh_clear()

    keyboard_page = create_keyboard_panel(right, editor)
    layout.addWidget(keyboard_page)
    keyboard_page.hide()
    layout.addStretch(1)
    scroll.setWidget(right)
    split.addWidget(scroll)
    split.setStretchFactor(0, 0)
    split.setStretchFactor(1, 1)
    split.setSizes([175, 530])

    def selection_changed(current, previous):
        selected = current == color_item
        foreground_page.setVisible(selected)
        background = current == background_item
        background_page.setVisible(background)
        mode = current == mode_item
        mode_page.setVisible(mode)
        character_background = False
        for item, (page, _, _) in zip(background_items, character_background_pages):
            active = current == item
            page.setVisible(active)
            character_background |= active
        border = current == border_item
        border_page.setVisible(border)
        clearing = current == clear_item
        clear_page.setVisible(clearing)
        characters = current == character_item
        character_page.setVisible(characters)
        keyboard = current == keyboard_item
        keyboard_page.setVisible(keyboard)
        starting = current == program_start_item
        program_start_page.setVisible(starting)
        ending = current == program_end_item
        program_end_page.setVisible(ending)
        placeholder.setVisible(not selected and not background and not border and not clearing
                               and not characters and not keyboard and not starting and not ending
                               and not mode and not character_background)
        if characters:
            load_characters()
        if clearing:
            refresh_clear()
        # Only the scroll area's content gets the active page's minimum.
        # The splitter and the tree remain bounded by the editor layout.
        right.setMinimumSize(0, 0)
        layout.invalidate()
        right.setMinimumSize(layout.minimumSize())
        right.updateGeometry()

    def apply_color(checked=False):
        if tree.currentItem() == color_item:
            insert_foreground_color(editor, buttons.checkedId())

    def apply_background_color(checked=False):
        if tree.currentItem() == background_item:
            insert_background_color(editor, background_buttons.checkedId())

    def apply_screen_mode(checked=False):
        if tree.currentItem() == mode_item:
            insert_screen_mode(editor, mode_buttons.checkedId())

    def apply_character_background(index):
        if tree.currentItem() == background_items[index]:
            insert_character_background_color(editor, index,
                                              character_background_pages[index][1].checkedId())

    def apply_border_color(checked=False):
        if tree.currentItem() == border_item:
            insert_border_color(editor, border_buttons.checkedId())

    def apply_fill_screen(checked=False):
        nonlocal fill_minimum
        if tree.currentItem() != clear_item:
            return
        code = character_page.selected_screen_code() if clear_character.isChecked() else None
        color = buttons.checkedId() if clear_color.isChecked() else None
        number = next_fill_screen_number(editor.toPlainText(), fill_minimum)
        if insert_fill_screen(editor, code, color, number):
            fill_minimum = number + 1

    def apply_program_start(checked=False):
        if tree.currentItem() == program_start_item and standard_stub.isChecked():
            try:
                insert_program_prolog(editor)
            except ValueError as exc:
                QMessageBox.warning(right, "BASIC-SYS-Stub", str(exc))

    def apply_program_end(checked=False):
        if tree.currentItem() == program_end_item and return_to_basic.isChecked():
            insert_program_epilog(editor)

    apply_start.clicked.connect(apply_program_start)
    apply_end.clicked.connect(apply_program_end)
    apply_clear.clicked.connect(apply_fill_screen)
    tree.currentItemChanged.connect(selection_changed)
    apply.clicked.connect(apply_color)
    apply_background.clicked.connect(apply_background_color)
    apply_mode.clicked.connect(apply_screen_mode)
    for index, (_, _, button) in enumerate(character_background_pages):
        button.clicked.connect(lambda checked=False, index=index: apply_character_background(index))
    apply_border.clicked.connect(apply_border_color)
    tree.setCurrentItem(color_item)
    selection_changed(color_item, None)
    return panel
