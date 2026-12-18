"""Stage 726: hardware helpers for the existing C64 assembler source editor."""
import re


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
    from PyQt5.QtGui import QTextCursor
    if editor.isReadOnly():
        return False
    source = foreground_color_source(color, editor.toPlainText())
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


def create_hardware_panel(editor, palette, parent=None):
    """Build the scrollable lower pane; palette is the application's C64 palette."""
    from PyQt5.QtCore import Qt, QSize
    from PyQt5.QtGui import QColor, QIcon, QPainter, QPen, QPixmap
    from PyQt5.QtWidgets import (QButtonGroup, QFrame, QGridLayout, QGroupBox,
        QHBoxLayout, QLabel, QPushButton, QRadioButton, QScrollArea, QSizePolicy,
        QSplitter, QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget)

    scroll = QScrollArea(parent)
    scroll.setObjectName("c64_assembler_hardware_scroll")
    scroll.setFrameShape(QFrame.NoFrame)
    scroll.setWidgetResizable(True)
    scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
    scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
    scroll.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
    scroll.setMinimumSize(0, 0)

    split = QSplitter(Qt.Horizontal)
    split.setObjectName("c64_assembler_hardware_splitter")
    split.setChildrenCollapsible(False)
    tree = QTreeWidget(split)
    tree.setObjectName("c64_assembler_hardware_tree")
    tree.setHeaderHidden(True)
    tree.setMinimumWidth(140)
    screen = QTreeWidgetItem(tree, ["Bildschirm"])
    foreground = QTreeWidgetItem(screen, ["Vordergrund"])
    QTreeWidgetItem(screen, ["Hintergrund"])
    color_item = QTreeWidgetItem(foreground, ["Farbe"])
    QTreeWidgetItem(foreground, ["Zeichen"])
    for title in ("Tastatur", "Maus", "Diskette", "Kasette", "Speicher"):
        QTreeWidgetItem(tree, [title])
    screen.setExpanded(True)
    foreground.setExpanded(True)
    split.addWidget(tree)

    right = QWidget(split)
    right.setObjectName("c64_assembler_hardware_properties")
    layout = QVBoxLayout(right)
    layout.setContentsMargins(8, 6, 8, 6)
    layout.setSpacing(6)
    placeholder = QLabel("F\u00fcr diesen Eintrag sind noch keine Einstellungen vorhanden.", right)
    placeholder.setWordWrap(True)
    layout.addWidget(placeholder)

    group = QGroupBox("Vordergrundfarbe", right)
    group.setObjectName("c64_assembler_foreground_colors")
    grid = QGridLayout(group)
    buttons = QButtonGroup(group)
    buttons.setExclusive(True)
    for index, (name, rgb) in enumerate(palette):
        radio = QRadioButton(f"{index}: {name}", group)
        radio.setObjectName(f"c64_assembler_color_{index}")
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
    layout.addWidget(group)
    button_row = QHBoxLayout()
    button_row.addStretch(1)
    apply = QPushButton("Setzen", right)
    apply.setObjectName("c64_assembler_foreground_set")
    apply.setToolTip("Assemblercode f\u00fcr alle 1000 sichtbaren Farbspeicherzellen einf\u00fcgen")
    button_row.addWidget(apply)
    layout.addLayout(button_row)
    layout.addStretch(1)
    split.addWidget(right)
    split.setStretchFactor(0, 0)
    split.setStretchFactor(1, 1)
    # Explicit content minimum lets the outer scroll area scroll at narrow sizes.
    right.setMinimumWidth(right.minimumSizeHint().width())
    split.setMinimumSize(split.minimumSizeHint().expandedTo(QSize(0, 220)))
    scroll.setWidget(split)
    split.setSizes([175, 530])

    def selection_changed(current, previous):
        selected = current == color_item
        group.setVisible(selected)
        apply.setVisible(selected)
        placeholder.setVisible(not selected)

    def apply_color(checked=False):
        if tree.currentItem() == color_item:
            insert_foreground_color(editor, buttons.checkedId())

    tree.currentItemChanged.connect(selection_changed)
    apply.clicked.connect(apply_color)
    tree.setCurrentItem(color_item)
    selection_changed(color_item, None)
    return scroll
