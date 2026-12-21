# -*- coding: utf-8 -*-
"""Agent 0002: kategorisierte Textanalyse, Prolog-Training und Formzeichnung.

Agent 0003 verwendet weiterhin den bisherigen Dreispaltenmodus.
"""
from __future__ import annotations

from PyQt5.QtCore import Qt, QPointF, QRectF, QSize
from html import escape
from PyQt5.QtGui import QColor, QFont, QPainter, QPen, QPolygonF, QBrush, QPalette
from PyQt5.QtWidgets import (
    QAbstractItemView, QComboBox, QGroupBox, QHeaderView, QHBoxLayout,
    QLabel, QPlainTextEdit, QPushButton, QSizePolicy, QSplitter, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget, QScrollArea, QDoubleSpinBox,
    QMessageBox, QTextBrowser,
)

from agent_0001_core import check_sentence, _category
from agent_0002_core import DEFAULT_EXAMPLES, recognize_association, AssociationResult
from agent_0002_logic import adjective_lemma
from agent_0002_training import (CATEGORIES, TrainingStore, TrainingError,
    tokens as training_tokens, example_key, default_weight, weight_units,
    format_weight, WEIGHT_DECIMALS, WEIGHT_SCALE, MIN_WEIGHT,
    normalize_text as normalize_training_text, MAX_TOKENS, MAX_QUESTION_LENGTH, MAX_ANSWER_LENGTH)
from d64prolog import PrologCompilerError


class _KnowledgeView(QScrollArea):
    """QtWebEnginePage needs a QWebEngineView as its visual container."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("agent_0002_knowledge_scroll")
        self.setWidgetResizable(True)
        self.setMinimumHeight(100)
        self.setStyleSheet("QScrollArea {background:#000000;color:#ffffff;}")
        self.web_engine_error = None
        self.web_page = None
        try:
            from PyQt5.QtWebEngineWidgets import QWebEngineView, QWebEnginePage, QWebEngineSettings
            self.web_view = QWebEngineView(self)
            self.web_page = QWebEnginePage(self.web_view)
            self.web_view.setPage(self.web_page)
            self.web_page.setBackgroundColor(QColor("#000000"))
            settings = self.web_page.settings()
            settings.setAttribute(QWebEngineSettings.JavascriptEnabled, False)
            settings.setAttribute(QWebEngineSettings.LocalContentCanAccessFileUrls, False)
            settings.setAttribute(QWebEngineSettings.LocalContentCanAccessRemoteUrls, False)
        except (ImportError, RuntimeError) as exc:
            # Text-only fallback when the optional WebEngine is unavailable.
            self.web_engine_error = str(exc)
            self.web_view = QTextBrowser(self)
            self.web_view.setOpenLinks(False)
            self.web_view.setStyleSheet("background:#000000;color:#ffffff;font-size:10pt;")
        self.web_view.setObjectName("agent_0002_knowledge_webview")
        self.setWidget(self.web_view)

    def show_text(self, title, text, detail=""):
        warning = ("<p>QtWebEngine nicht verfügbar; Text-Ersatzanzeige aktiv.</p>"
                   if self.web_engine_error is not None else "")
        html = ("<!doctype html><html><head><meta charset='utf-8'>"
                "<style>html,body{background:#000000;color:#ffffff;font:10pt Arial,sans-serif;}"
                "body{margin:8px;}p{white-space:pre-wrap;overflow-wrap:break-word;}"
                "h1{font-size:10pt;margin:0 0 8px;}</style></head><body>"
                + warning + "<h1>" + escape(title) + "</h1><p>" + escape(text)
                + "</p><p>" + escape(detail) + "</p></body></html>")
        self.web_view.setHtml(html)



class _GrammarHeader(QHeaderView):
    """Eigenständig gezeichneter Header, unabhängig vom nativen Windows-Stil.

    Ein lokales Qt-Stylesheet allein reicht nicht in jeder Kombination aus
    QApplication-Stylesheet, Windows-QStyle und Dark-/Light-Mode-Umschaltung.
    Diese paintSection-Implementierung setzt Hintergrund und Text für jede
    horizontale und vertikale Header-Zelle ausdrücklich.
    """

    def __init__(self, orientation, parent=None):
        super().__init__(orientation, parent)
        self._header_background = QColor('#e1e1e1')
        self._header_foreground = QColor('#171717')
        self._header_border = QColor('#999999')
        self.setHighlightSections(False)
        self.setSectionsClickable(False)

    def set_dark_mode(self, enabled):
        if enabled:
            bg, fg, border = '#303030', '#f5f5f5', '#565656'
        else:
            bg, fg, border = '#e1e1e1', '#171717', '#999999'
        self._header_background = QColor(bg)
        self._header_foreground = QColor(fg)
        self._header_border = QColor(border)
        pal = self.palette()
        for role in (QPalette.Window, QPalette.Base, QPalette.Button):
            pal.setColor(role, QColor(bg))
        for role in (QPalette.WindowText, QPalette.ButtonText, QPalette.Text):
            pal.setColor(role, QColor(fg))
        self.setPalette(pal)
        self.viewport().setPalette(pal)
        self.setAutoFillBackground(True)
        self.viewport().setAutoFillBackground(True)
        # Auch das Stylesheet bleibt für nicht übermalte Header-Flächen aktiv.
        self.setStyleSheet(
            'QHeaderView {background-color:%s;color:%s;}'
            'QHeaderView::section {background-color:%s;color:%s;'
            'border:1px solid %s;padding:5px 8px;}'
            % (bg, fg, bg, fg, border)
        )
        self.viewport().update()
        self.update()

    def paintSection(self, painter, rect, logical_index):
        if not rect.isValid():
            return
        painter.save()
        try:
            painter.fillRect(rect, self._header_background)
            painter.setPen(QPen(self._header_border))
            painter.drawLine(rect.right(), rect.top(), rect.right(), rect.bottom())
            painter.drawLine(rect.left(), rect.bottom(), rect.right(), rect.bottom())
            model = self.model()
            caption = (model.headerData(logical_index, self.orientation(), Qt.DisplayRole)
                       if model is not None else None)
            if caption is not None:
                painter.setPen(QPen(self._header_foreground))
                align = Qt.AlignVCenter | (Qt.AlignHCenter if self.orientation() == Qt.Vertical
                                          else Qt.AlignLeft)
                painter.drawText(rect.adjusted(8, 0, -6, -1), align, str(caption))
        finally:
            painter.restore()


class AssociationCanvas(QWidget):
    """Responsive Qt-Vektorzeichnung, auch nach Größe-/Theme-Wechsel."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("agent_0002_canvas")
        self.shape = None
        self.message = "Gib oben einen Satz mit »Kreis« oder »Dreieck« ein."
        self._dark = False
        self.setMinimumHeight(150)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

    def sizeHint(self):
        return QSize(500, 270)

    def set_association(self, association):
        self.shape = association.shape
        self.message = association.message
        self.update()

    def set_dark_mode(self, enabled):
        self._dark = bool(enabled)
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        try:
            p.setRenderHint(QPainter.Antialiasing, True)
            background = QColor("#1b1f26" if self._dark else "#ffffff")
            foreground = QColor("#e7eef8" if self._dark else "#20252c")
            accent = QColor("#6fb8ff" if self._dark else "#1764ad")
            p.fillRect(self.rect(), background)
            width = max(0, self.width())
            height = max(0, self.height())
            p.setPen(QPen(foreground))
            p.setFont(QFont("Arial", 10))
            if width < 40 or height < 50:
                return
            # Text unten reservieren, damit die Grafik auch bei kleinen Größen
            # nicht von ihrer Beschreibung übermalt wird.
            text_height = 88 if self.shape is None and len(self.message) > 78 else 45
            available_height = max(0, height - text_height - 20)
            diameter = min(max(0, width - 42), max(0, available_height - 14), 230)
            center_x = width / 2.0
            center_y = 12.0 + available_height / 2.0
            p.setPen(QPen(accent, 3.0))
            p.setBrush(QBrush(QColor("#274966" if self._dark else "#dcebfa")))
            if self.shape == "kreis":
                radius = diameter / 2.0
                p.drawEllipse(QRectF(center_x - radius, center_y - radius,
                                     diameter, diameter))
                p.setBrush(accent)
                p.drawEllipse(QRectF(center_x - 3, center_y - 3, 6, 6))
            elif self.shape == "dreieck":
                half = diameter / 2.0
                p.drawPolygon(QPolygonF([
                    QPointF(center_x, center_y - half),
                    QPointF(center_x - half, center_y + half),
                    QPointF(center_x + half, center_y + half),
                ]))
            p.setPen(QPen(foreground))
            label_rect = QRectF(12, max(0, height - text_height - 8),
                                max(0, width - 24), text_height + 3)
            p.drawText(label_rect, Qt.AlignCenter | Qt.TextWordWrap, self.message)
        finally:
            p.end()


class GermanAssociationWidget(QWidget):
    """Kompatibles, im d64_dism-Hauptfenster andockbares Agent-0002-Widget."""

    def __init__(self, parent=None, *, training_enabled=True):
        super().__init__(parent)
        self._training_enabled = bool(training_enabled)
        if self._training_enabled:
            self.training_store = TrainingStore()
            self._analyzed_key = None
            self._weight_editors = []
        self.setObjectName("agent_0002_association_widget")
        self._dark = self._find_application_dark_mode()
        self._active_input = "combo"

        root = QVBoxLayout(self)
        root.setContentsMargins(8, 8, 8, 8)
        root.setSpacing(7)
        heading = QLabel("Deutscher Assoziationsparser – Agent 0002", self)
        heading.setObjectName("agent_0002_heading")
        root.addWidget(heading)

        self.main_splitter = QSplitter(Qt.Vertical, self)
        self.main_splitter.setObjectName("agent_0002_vertical_splitter")
        self.main_splitter.setChildrenCollapsible(False)
        root.addWidget(self.main_splitter, 1)

        self.upper_splitter = QSplitter(Qt.Horizontal, self.main_splitter)
        self.upper_splitter.setObjectName("agent_0002_upper_splitter")
        self.upper_splitter.setChildrenCollapsible(False)

        left = QGroupBox("Text / Beispiele", self.upper_splitter)
        left_layout = QVBoxLayout(left)
        if self._training_enabled:
            left_layout.addWidget(QLabel("Kategorie auswählen", left))
            self.category_combo = QComboBox(left)
            self.category_combo.setObjectName("agent_0002_category_combo")
            for label, key in CATEGORIES:
                self.category_combo.addItem(label, key)
            left_layout.addWidget(self.category_combo)
        left_layout.addWidget(QLabel("Text auswählen oder neu eingeben:", left))
        self.example_combo = QComboBox(left)
        self.example_combo.setObjectName("agent_0002_example_combo")
        self.example_combo.setEditable(True)
        self.example_combo.setInsertPolicy(QComboBox.NoInsert)
        if not self._training_enabled:
            self.example_combo.addItems(DEFAULT_EXAMPLES)
        left_layout.addWidget(self.example_combo)
        left_layout.addWidget(QLabel("Satz:", left))
        self.input_edit = QPlainTextEdit(left)
        self.input_edit.setObjectName("agent_0002_sentence_input")
        self.input_edit.setPlaceholderText("Was ist ein Kreis? / Zeige mir ein Dreieck")
        if self._training_enabled:
            self.input_edit.setToolTip(f"Maximal {MAX_QUESTION_LENGTH} Zeichen und {MAX_TOKENS} Tokens.")
            self.example_combo.setToolTip(self.input_edit.toolTip())
        self.input_edit.setMaximumHeight(90)
        left_layout.addWidget(self.input_edit)
        self.analyze_button = QPushButton("Prüfen" if self._training_enabled else "Assoziation erkennen", left)
        self.analyze_button.setObjectName("agent_0002_analyze_button")
        left_layout.addWidget(self.analyze_button)
        if self._training_enabled:
            left_layout.addWidget(QLabel("Training / Erklärung:", left))
            self.training_edit = QPlainTextEdit(left)
            self.training_edit.setObjectName("agent_0002_training_edit")
            self.training_edit.setPlaceholderText(f"Hier die Antwort auf die oben geprüfte Frage eingeben (max. {MAX_ANSWER_LENGTH} Zeichen).")
            left_layout.addWidget(self.training_edit, 1)
            self.add_training_button = QPushButton("Hinzufügen", left)
            self.add_training_button.setObjectName("agent_0002_add_training_button")
            left_layout.addWidget(self.add_training_button)
            self.neural_button = QPushButton("Neuro-Prolog-Training …", left)
            self.neural_button.clicked.connect(self._open_neural_training)
            left_layout.addWidget(self.neural_button)
        else:
            left_layout.addStretch(1)
        self.upper_splitter.addWidget(left)

        # Keep the original three-way splitter for Agent 0003. Agent 0002
        # gets a right-hand vertical splitter spanning the middle and right.
        if self._training_enabled:
            self.knowledge_splitter = QSplitter(Qt.Vertical, self.upper_splitter)
            self.knowledge_splitter.setObjectName("agent_0002_knowledge_splitter")
            self.knowledge_splitter.setChildrenCollapsible(False)
            analysis_parent = QSplitter(Qt.Horizontal, self.knowledge_splitter)
            analysis_parent.setChildrenCollapsible(False)
            self.knowledge_splitter.addWidget(analysis_parent)
            self.upper_splitter.addWidget(self.knowledge_splitter)
        else:
            analysis_parent = self.upper_splitter

        middle = QGroupBox("Wörter / Analyse", analysis_parent)
        mid_layout = QVBoxLayout(middle)
        self.token_table = QTableWidget(0, 4 if self._training_enabled else 3, middle)
        self.token_table.setObjectName("agent_0002_token_table")
        self.token_table.setHorizontalHeader(_GrammarHeader(Qt.Horizontal, self.token_table))
        self.token_table.setVerticalHeader(_GrammarHeader(Qt.Vertical, self.token_table))
        self.token_table.setHorizontalHeaderLabels(["Position", "Wort", "Wortart"]
            + (["Gewichte"] if self._training_enabled else []))
        self.token_table.verticalHeader().show()
        self.token_table.verticalHeader().setMinimumWidth(38)
        self.token_table.setAlternatingRowColors(True)
        self.token_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.token_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.token_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.token_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Interactive)
        self.token_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        mid_layout.addWidget(self.token_table)
        if self._training_enabled:
            self.token_table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeToContents)
            self.weight_label = QLabel("Gewichtssumme: 0.00000 / mindestens 1.00000", middle)
            self.weight_label.setObjectName("agent_0002_weight_sum")
            self.weight_label.setWordWrap(True)
            mid_layout.addWidget(self.weight_label)
        analysis_parent.addWidget(middle)

        right = QGroupBox("Prüfergebnis / Assoziation", analysis_parent)
        right_layout = QVBoxLayout(right)
        self.result_label = QLabel("Noch kein Text geprüft", right)
        self.result_label.setWordWrap(True)
        right_layout.addWidget(self.result_label)
        self.diagnostics = QPlainTextEdit(right)
        self.diagnostics.setReadOnly(True)
        self.diagnostics.setObjectName("agent_0002_diagnostics")
        right_layout.addWidget(self.diagnostics, 1)
        analysis_parent.addWidget(right)
        if self._training_enabled:
            self.knowledge_scroll = _KnowledgeView(self.knowledge_splitter)
            self.knowledge_splitter.addWidget(self.knowledge_scroll)
            self.knowledge_splitter.setSizes([240, 150])
            self.knowledge_splitter.setStretchFactor(0, 3)
            self.knowledge_splitter.setStretchFactor(1, 2)
            analysis_parent.setSizes([390, 290])
            self.upper_splitter.setSizes([260, 680])
        else:
            self.upper_splitter.setSizes([260, 390, 290])

        lower = QGroupBox("Visuelle Assoziation", self.main_splitter)
        lower_layout = QVBoxLayout(lower)
        self.canvas = AssociationCanvas(lower)
        lower_layout.addWidget(self.canvas, 1)
        self.main_splitter.addWidget(lower)
        self.main_splitter.setSizes([420, 200] if self._training_enabled else [330, 290])
        self.main_splitter.setStretchFactor(0, 3)
        self.main_splitter.setStretchFactor(1, 2)

        self.example_combo.activated.connect(self._selected_example)
        self.example_combo.lineEdit().textEdited.connect(self._combo_text_edited)
        self.example_combo.lineEdit().returnPressed.connect(self.analyze)
        self.input_edit.textChanged.connect(self._editor_text_edited)
        self.analyze_button.clicked.connect(self.analyze)

        self.set_dark_mode(self._dark)
        if self._training_enabled:
            self.category_combo.currentIndexChanged.connect(self._category_changed)
            self.add_training_button.clicked.connect(self._add_training)
            self._category_changed(0)
        else:
            self._selected_example(0)

    def _find_application_dark_mode(self):
        current = self.parent()
        while current is not None:
            if hasattr(current, "dark_mode_enabled"):
                return bool(current.dark_mode_enabled)
            current = current.parent()
        return False

    def _set_input_text(self, text):
        old = self.input_edit.blockSignals(True)
        try:
            self.input_edit.setPlainText(text)
        finally:
            self.input_edit.blockSignals(old)

    def _selected_example(self, index):
        if index < 0:
            return
        self._active_input = "combo"
        text = self.example_combo.itemText(index)
        self._set_input_text(text)
        self._run_analysis(text)

    def _combo_text_edited(self, text):
        self._active_input = "combo"
        self._set_input_text(text)
        if self._training_enabled:
            self._update_weight_sum()

    def _editor_text_edited(self):
        self._active_input = "editor"
        if self._training_enabled:
            self._update_weight_sum()

    def _input_text(self):
        return (self.input_edit.toPlainText() if self._active_input == "editor"
                else self.example_combo.currentText())

    def analyze(self):
        text = self._input_text()
        result = self._run_analysis(text)
        if self._training_enabled and text.strip():
            try:
                self.training_store.add_example(self.category_combo.currentData(), text)
                self._refresh_examples(text)
            except (OSError, ValueError, RuntimeError) as exc:
                self.diagnostics.appendPlainText("Beispiele konnten nicht gespeichert werden: " + str(exc))
        return result

    def _refresh_examples(self, keep=None):
        examples = self.training_store.load_examples(self.category_combo.currentData())
        old = self.example_combo.blockSignals(True)
        try:
            self.example_combo.clear()
            self.example_combo.addItems(examples)
            if keep is not None:
                index = next((i for i, example in enumerate(examples)
                              if example_key(example) == example_key(keep)), -1)
                if index >= 0:
                    self.example_combo.setCurrentIndex(index)
                else:
                    self.example_combo.setEditText(keep)
        finally:
            self.example_combo.blockSignals(old)
        return examples

    def _category_changed(self, index):
        if index < 0:
            return
        self._analyzed_key = None
        self._active_input = "combo"
        self.training_edit.clear()
        try:
            examples = self._refresh_examples()
        except (OSError, ValueError, RuntimeError) as exc:
            old = self.example_combo.blockSignals(True)
            try:
                self.example_combo.clear()
            finally:
                self.example_combo.blockSignals(old)
            self._set_input_text("")
            self._run_analysis("")
            self.knowledge_scroll.show_text("JSON-Fehler", str(exc))
            return
        if examples:
            self._selected_example(0)
        else:
            self._set_input_text("")
            self._run_analysis("")

    def _editor_weights(self):
        # Use the configured decimal precision, not the binary representation
        # returned by QDoubleSpinBox.value(). Locale-independent for Decimal.
        return [format(editor.value(), f".{WEIGHT_DECIMALS}f")
                for editor in self._weight_editors]

    def _update_weight_sum(self):
        try:
            total = sum(weight_units(value) for value in self._editor_weights())
        except TrainingError as exc:
            self.weight_label.setText(str(exc))
            return
        stale = example_key(self._input_text()) != self._analyzed_key
        message = "Gewichtssumme: " + format_weight(total) + " / mindestens 1.00000"
        if stale:
            message += " – bitte aktuelle Frage prüfen."
        elif total >= MIN_WEIGHT:
            message += " – Trainingsschwelle erreicht."
        self.weight_label.setText(message)

    def _add_training(self):
        question = self._input_text()
        category = self.category_combo.currentData()
        if example_key(question) != self._analyzed_key:
            QMessageBox.warning(self, "Agent 0002", "Bitte zuerst die aktuelle Frage prüfen und die Gewichte kontrollieren.")
            return
        try:
            answer = self.training_edit.toPlainText()
            weights = self._editor_weights()
            # Validate the example file before updating any knowledge file.
            self.training_store.load_examples(category)
            if sum(weight_units(value) for value in weights) < MIN_WEIGHT:
                raise TrainingError("Die Gewichtssumme muss mindestens 1.00000 betragen.")
            if not answer.strip():
                raise TrainingError("Bitte einen Erklärungstext eingeben.")
            if self.training_store.training_path(category, question).exists():
                choice = QMessageBox.question(self, "Agent 0002 – Training",
                    "Für diese Frage ist bereits eine Erklärung gespeichert. Soll sie ersetzt werden?",
                    QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
                if choice != QMessageBox.Yes:
                    return
            result = self.training_store.train(category, question, answer, weights)
            self.training_store.add_example(category, question)
            self._refresh_examples(question)
            self._run_analysis(question)
            action = "aktualisiert" if result.replaced else "gespeichert"
            self.diagnostics.appendPlainText(f"Training {action}: {result.path.name} | Gewichtssumme: {format_weight(result.total)}")
            self.training_edit.clear()
        except (OSError, ValueError, RuntimeError, PrologCompilerError) as exc:
            QMessageBox.warning(self, "Agent 0002 – Training", str(exc))

    def _run_analysis(self, text):
        if self._training_enabled and text.strip():
            try:
                normalize_training_text(text)
            except TrainingError as exc:
                self._analyzed_key = None
                self._weight_editors = []
                self.token_table.setRowCount(0)
                self._update_weight_sum()
                self.result_label.setText("Ungültige Trainingsfrage")
                self.diagnostics.setPlainText(str(exc))
                self.knowledge_scroll.show_text("Eingabegrenze", str(exc))
                association = AssociationResult("", None, "unbekannt", str(exc), ())
                self.canvas.set_association(association)
                return association
        association = recognize_association(text)
        analysis = check_sentence(text)
        if self._training_enabled and self.category_combo.currentData() not in ("mathe_grund", "mathe"):
            association = AssociationResult(text, None, analysis.intent,
                                            "Textanalyse ohne geometrische Zuordnung.", training_tokens(text))
        if self._training_enabled:
            words = training_tokens(text)
            current_key = example_key(text)
            previous = ([editor.value() for editor in self._weight_editors]
                        if self._analyzed_key == current_key else [])
            self._weight_editors = []
            self._analyzed_key = current_key
            self.token_table.clearContents()
        else:
            words = tuple(token.text for token in analysis.tokens)
            previous = []
        self.token_table.setRowCount(len(words))
        for row, word in enumerate(words):
            category = _category(word) if self._training_enabled else analysis.tokens[row].category
            if (word.casefold() in ("kreis", "dreieck") or
                    (self._training_enabled and word.casefold() == "rechteck")):
                category = "Nomen (Geometrie)"
            elif word.casefold() in ("zeige", "zeig", "zeichne", "sieht"):
                category = "Verb"
            elif adjective_lemma(word):
                category = "Adjektiv (Geometrie)"
            for col, value in enumerate((str(row + 1), word, category)):
                item = QTableWidgetItem(value)
                if col == 0:
                    item.setTextAlignment(Qt.AlignCenter)
                self.token_table.setItem(row, col, item)
            if self._training_enabled:
                weight = QDoubleSpinBox(self.token_table)
                weight.setObjectName(f"agent_0002_weight_{row + 1}")
                weight.setDecimals(WEIGHT_DECIMALS)
                weight.setRange(0.0, 1.0)
                weight.setSingleStep(1 / WEIGHT_SCALE)
                weight.setValue(previous[row] if row < len(previous) else default_weight(category, word))
                weight.valueChanged.connect(self._update_weight_sum)
                self.token_table.setCellWidget(row, 3, weight)
                self._weight_editors.append(weight)
        if self._training_enabled:
            self._update_weight_sum()
        self.canvas.set_association(association)
        self.result_label.setText(
            "Erkannte Form: " + (association.shape.title() if association.shape else "Keine")
            + " | Absicht: " + association.intent
            + " | Prolog: " + association.logic_status
        )
        diagnostics = [association.message, "", "Logische Prüfung (d64prolog): "
                       + association.logic_status, "",
                       "Basisprüfung (Agent 0001):"]
        if analysis.diagnostics:
            diagnostics.extend(analysis.diagnostics)
        else:
            diagnostics.append("Keine Auffälligkeiten der Basisprüfung erkannt.")
        diagnostics.append("Hinweis: Die Prolog-Prüfung beweist nur Regeln der begrenzten "
                           "Geometrie-Wissensbasis; keine allgemeine logische Satzprüfung.")
        self.diagnostics.setPlainText("\n".join(diagnostics))
        if self._training_enabled:
            self._show_knowledge(text)
        return association

    def _open_neural_training(self):
        try:
            from agent_0002_neural_gui import NeuralDialog
            dialog = NeuralDialog(self.training_store, self.category_combo.currentData(),
                self._input_text(), getattr(self, '_last_reference', ''), self)
            dialog.exec_()
            self._run_analysis(self._input_text())
        except (ImportError, OSError, ValueError, RuntimeError, PrologCompilerError) as exc:
            QMessageBox.warning(self, "Neuro-Prolog-Training", str(exc))

    def _show_knowledge(self, text):
        self._last_reference = ''
        if not text.strip():
            self.knowledge_scroll.show_text("Prolog-Wissensbasis", "Bitte eine Frage eingeben und prüfen.")
            return
        try:
            try:
                from agent_0002_hybrid import Hybrid
            except ImportError as exc:
                self.diagnostics.appendPlainText("Neuro-Prolog nicht verfügbar (NumPy installieren): " + str(exc))
                match = self.training_store.find_answer(self.category_combo.currentData(), text)
            else:
                engine = Hybrid(self.training_store)
                parsed = engine.analyze(text)
                self.diagnostics.appendPlainText(f"\nNeuro-Prolog: {parsed.intent} | Objekte: {parsed.entities} | Eigenschaften: {parsed.properties}")
                self.diagnostics.appendPlainText("\n".join(parsed.diagnostics))
                for row, token in enumerate(parsed.tokens):
                    for col in (1, 2):
                        item = self.token_table.item(row, col)
                        if item:
                            if col == 2:
                                item.setText({'nomen':'Nomen','adjektiv':'Adjektiv','verb':'Verb','artikel':'Artikel','pronomen':'Pronomen','praeposition':'Präposition','adverb':'Adverb','konjunktion':'Konjunktion','zahl':'Zahl','fragewort':'Fragewort','zeichen':'Satzzeichen','unbekannt':'Wort'}.get(token.pos,token.pos))
                            item.setToolTip(f"Token-ID: {token.id}\nLemma: {token.lemma}\nWortart: {token.pos}\nKonzept: {token.concept}\nGenus: {token.genus} | Numerus: {token.number} | Kasus: {token.case} | Tempus: {token.tense}")
                self.diagnostics.appendPlainText('AST-Rollen: ' + ', '.join(n.role + (': ' + n.value if n.value else '') for n in parsed.tree.children[:50]) + (' …' if len(parsed.tree.children) > 50 else ''))
                match = engine.decide(self.category_combo.currentData(), text)
            self._last_reference = match.question
        except (OSError, ValueError, RuntimeError, PrologCompilerError) as exc:
            self.knowledge_scroll.show_text("Prolog-Fehler", str(exc))
            self.diagnostics.appendPlainText("Wissensbasis konnte nicht geladen werden: " + str(exc))
            return
        if match.answers:
            mode = {"exakt": "Exakter Treffer", "semantisch": "Semantischer Treffer",
                    "unscharf": "Unscharfer Treffer", "logisch": "Logische Schlussfolgerung",
                    "bestaetigt": "Bestätigtes Satzpaar", "neuronal": "Neuronaler Treffer",
                    "merkmale": "Bestimmungsfunktion"}.get(match.mode, match.mode)
            score_text = (f' | Score: {match.score:.5f} (nicht kalibriert)' if match.mode in ('neuronal', 'merkmale') else f' | Ähnlichkeit: {match.score:.0%} (heuristisch)' if match.mode in ('semantisch', 'unscharf') else '')
            detail = (f"Suchmodus: {mode}{score_text}\n"
                      f"Trainierte Frage: {match.question}\nAktuelle Frage: {text}\n{getattr(match, 'detail', '')}")
            self.knowledge_scroll.show_text("Antwort aus der Prolog-Wissensbasis", "\n\n".join(match.answers), detail)
            self.result_label.setText(f"Prolog-Wissensbasis: {mode} | " + self.result_label.text())
        elif match.mode == "mehrdeutig":
            self.knowledge_scroll.show_text("Prolog-Wissensbasis", "Mehrere ähnlich passende Trainingsfragen gefunden. "
                "Bitte präzisiere die Frage oder trainiere eine eindeutige Antwort.", text + "\n" + getattr(match, "detail", ""))
        else:
            self.knowledge_scroll.show_text("Prolog-Wissensbasis", "Keine trainierte Antwort in dieser Kategorie gefunden. "
                "Du kannst die Frage prüfen, die Gewichte einstellen und unten links eine Erklärung hinzufügen.", text + "\n" + getattr(match, "detail", ""))

    def set_dark_mode(self, enabled):
        self._dark = bool(enabled)
        if self._dark:
            bg, fg, panel, field, border, alternate, selected = (
                "#191919", "#f1f1f1", "#242424", "#272727",
                "#565656", "#303030", "#375c78")
            header_bg, header_fg = "#303030", "#f5f5f5"
        else:
            bg, fg, panel, field, border, alternate, selected = (
                "#f4f4f4", "#1d1d1d", "#fafafa", "#ffffff",
                "#999999", "#f0f0f0", "#add8ff")
            header_bg, header_fg = "#e1e1e1", "#171717"
        self.setStyleSheet(f"""
            QWidget#agent_0002_association_widget {{background:{bg};color:{fg};}}
            QGroupBox {{background:{panel};color:{fg};border:1px solid {border};
                border-radius:4px;margin-top:11px;padding-top:5px;}}
            QGroupBox::title {{subcontrol-origin:margin;left:9px;padding:0 4px;}}
            QLabel {{color:{fg};}}
            QComboBox, QComboBox QAbstractItemView, QPlainTextEdit, QDoubleSpinBox {{
                background:{field};color:{fg};border:1px solid {border};
                selection-background-color:{selected};}}
            QPushButton {{background:{field};color:{fg};border:1px solid {border};
                border-radius:3px;padding:5px 10px;}}
            QPushButton:hover {{background:{alternate};}}
            QTableWidget {{background:{field};color:{fg};
                alternate-background-color:{alternate};gridline-color:{border};
                selection-background-color:{selected};selection-color:{fg};
                border:1px solid {border};}}
            QHeaderView::section {{background:{header_bg};color:{header_fg};
                border:1px solid {border};padding:5px 8px;}}
            QTableCornerButton::section {{background:{header_bg};
                border:1px solid {border};}}
            QSplitter::handle {{background:{border};}}
        """)
        for header in (self.token_table.horizontalHeader(), self.token_table.verticalHeader()):
            header.set_dark_mode(self._dark)
        # Agent 0003 ersetzt den unteren Bereich durch eine QGraphicsScene.
        # In diesem Fall existiert kein AssociationCanvas mehr. Das Theme darf
        # nicht auf einem von Qt bereits geloeschten Canvas gesetzt werden.
        canvas = getattr(self, 'canvas', None)
        if canvas is not None:
            canvas.set_dark_mode(self._dark)
        self.token_table.viewport().update()
