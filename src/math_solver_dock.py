"""Stage 846: independent solver docks and an asynchronous Qt5 process client."""
import json
from pathlib import Path
import sys
import tempfile
from PyQt5.QtCore import Qt, QProcess, QTimer, QUrl, pyqtSignal, QObject
from PyQt5.QtGui import QColor,QKeySequence
from PyQt5.QtWidgets import (QApplication,QComboBox,QDockWidget,QHBoxLayout,QLabel,
                             QMainWindow,QSizePolicy,QCheckBox,QSpinBox,QLineEdit,QPlainTextEdit,QPushButton,QShortcut,QTextBrowser,QVBoxLayout,QWidget)
from agent_0002_mathjax import MATHJAX_DIR
from math_solver_html import message_report, report_html
from math_solver_clipboard import SolverFormulaClipboard,install_copy_page

TITLES={'zero':'Nullstelle','equation':'Gleichung','polynomial':'Polynom','system':'Gleichungssystem','inequality':'Ungleichung','inequality_system':'Ungleichungssystem','derivative':'Ableitung','integral':'Integral','ode':'Differentialgleichung','periodic':'Periodische Dezimalzahl','fraction_decimal':'Bruch → Dezimalzahl','fractions':'Bruchrechnung','rational':'Bruchterme vereinfachen','partial':'Partialbruchzerlegung','rational_equation':'Bruchgleichung','rational_inequality':'Bruchungleichung','rational_inequality_system':'Bruchungleichungssystem','coupled_rational_system':'Gekoppelte Bruchungleichungssysteme','nonlinear_rational_system':'Nichtlineare Bruchungleichungssysteme','higher_rational_system':'Höhergradige Bruchungleichungssysteme','independent_rational_system':'Unabhängige Polynomformen – Bruchungleichungssysteme','overlapping_rational_system':'Überlappende Polynomformen – Bruchungleichungssysteme','higher_overlapping_rational_system':'Nichtlinear gekoppelt – Überlappend höheren Grades','rational_equation_system':'Bruchgleichungssystem','multistage_overlapping_rational_system':'Mehrstufige Koordinatentransformationen','adaptive_overlapping_rational_system':'Adaptive mehrstufige Koordinatentransformationen'}
EXAMPLES={'zero':'x^2 - 4','equation':'x^2 + 3ab + 12b = 0','polynomial':'x^3 - 6x^2 + 11x - 6 = 0',
          'system':'x + y = 5\nx - y = 1',
          'inequality':'(x-1)/(x+2) >= 0','inequality_system':'x + y <= 4\nx >= 0\ny >= 1',
          'derivative':'x^2*sin(3x)','integral':'x*exp(x)','ode':"y' + 2y = 4",'periodic':'1,2(34)','fraction_decimal':'611/495','fractions':'1/2 + 3/4','rational':'(x^2-1)/(x-1)','partial':'(3x+5)/((x+1)*(x+2))','rational_equation':'1/(x-1)=2','rational_inequality':'(x-1)/(x+2)>=0','rational_inequality_system':'(x-1)/(x+2)>=0\n1/(x-3)<0','coupled_rational_system':'x/y>0\nx+y<=3','nonlinear_rational_system':'(x^2+y^2-1)/(x^2+y^2-4)>=0','higher_rational_system':'(x^4+y^4-1)/(x^4+y^4-16)>=0','independent_rational_system':'(x^4+y^4)/(u^4+v^4)>1\nx^4+y^4+u^4+v^4<=5','overlapping_rational_system':'(x^2+y^2-1)/(x*y-1)>0\nx^2+y^2<4','higher_overlapping_rational_system':'((x+y)^4+(x-y-(x+y)^2)^4)/((x+y)^4-(x-y-(x+y)^2)^4)>1\n(x+y)^4+(x-y-(x+y)^2)^4<16','rational_equation_system':'1/x+1/y=3/2\nx+y=3','multistage_overlapping_rational_system':'((x-(y-x^2)^2)^2+(y-x^2-(x-(y-x^2)^2)^2)^2)/((x-(y-x^2)^2)^2-(y-x^2-(x-(y-x^2)^2)^2)^2)>1\n(x-(y-x^2)^2)^2+(y-x^2-(x-(y-x^2)^2)^2)^2<16','adaptive_overlapping_rational_system':'((x+2y)^4+(x+3y-(x+2y)^2)^4)/((x+2y)^4-(x+3y-(x+2y)^2)^4)>1\n(x+2y)^4+(x+3y-(x+2y)^2)^4<16'}
DEADLINE_MS=15000


class SolverPanel(QWidget):
    def __init__(self, mode, parent=None):
        super().__init__(parent)
        self.mode,self._dark=mode,True
        self._process=self._temporary=None
        self._cancel_reason=None
        self._formula_copy=SolverFormulaClipboard(self)
        self.setObjectName('math_solver_panel_'+mode)
        layout=QVBoxLayout(self)
        if mode in ('system','inequality_system','rational_inequality_system','coupled_rational_system','nonlinear_rational_system','higher_rational_system','independent_rational_system','overlapping_rational_system','higher_overlapping_rational_system','rational_equation_system','multistage_overlapping_rational_system','adaptive_overlapping_rational_system'):
            self.input=QPlainTextEdit(self)
            self.input.setMaximumHeight(160)
            self.input.setMinimumHeight(85)
            self.input.setPlainText(EXAMPLES[mode])
            self.input.setAccessibleName('Gleichungssystem: eine Gleichung pro Zeile')
        else:
            self.input=QLineEdit(self)
            self.input.setMaxLength(512)
            self.input.setText(EXAMPLES[mode])
            self.input.setAccessibleName('Term oder Gleichung')
        self.input.setObjectName('math_solver_input_'+mode)
        self.input.setPlaceholderText(EXAMPLES[mode])
        layout.addWidget(self.input)
        options=QHBoxLayout()
        options.addWidget(QLabel('Variable:' if mode in ('derivative','integral','ode') else 'Unbekannte:',self))
        self.variable=QLineEdit('x,y' if mode in ('system','inequality_system','rational_inequality_system','coupled_rational_system','nonlinear_rational_system','higher_rational_system','independent_rational_system','overlapping_rational_system','higher_overlapping_rational_system','rational_equation_system','multistage_overlapping_rational_system','adaptive_overlapping_rational_system') else 'x',self)
        self.variable.setMaxLength(32 if mode in ('system','inequality_system','rational_inequality_system','coupled_rational_system','nonlinear_rational_system','higher_rational_system','independent_rational_system','overlapping_rational_system','higher_overlapping_rational_system','rational_equation_system','multistage_overlapping_rational_system','adaptive_overlapping_rational_system') else 1)
        self.variable.setMaximumWidth(170 if mode in ('system','inequality_system','rational_inequality_system','coupled_rational_system','nonlinear_rational_system','higher_rational_system','independent_rational_system','overlapping_rational_system','higher_overlapping_rational_system','rational_equation_system','multistage_overlapping_rational_system','adaptive_overlapping_rational_system') else 55)
        self.variable.setAccessibleName('Unbekannte')
        options.addWidget(self.variable)
        options.addWidget(QLabel('Zahlenbereich:',self))
        self.domain=QComboBox(self)
        self.domain.addItem('Reell','real')
        self.domain.addItem('Komplex','complex')
        self.domain.setAccessibleName('Zahlenbereich')
        if mode in ('inequality','inequality_system','derivative','integral','ode'):
            self.domain.removeItem(1)
        options.addWidget(self.domain)
        if mode not in ('system','inequality','inequality_system','derivative','integral','ode','periodic','fraction_decimal','fractions','rational','partial','rational_equation','rational_inequality','rational_inequality_system','coupled_rational_system','nonlinear_rational_system','higher_rational_system','independent_rational_system','overlapping_rational_system','higher_overlapping_rational_system','rational_equation_system','multistage_overlapping_rational_system','adaptive_overlapping_rational_system'):
            options.addWidget(QLabel('Aufgabe:',self))
        self.operation=QComboBox(self)
        self.operation.addItem('Gleichung lösen','solve')
        self.operation.addItem('Division / Polynomdivision','divide')
        self.operation.setAccessibleName('Aufgabenart')
        if mode in ('system','inequality','inequality_system','derivative','integral','ode','periodic','fraction_decimal','fractions','rational','partial','rational_equation','rational_inequality','rational_inequality_system','coupled_rational_system','nonlinear_rational_system','higher_rational_system','independent_rational_system','overlapping_rational_system','higher_overlapping_rational_system','rational_equation_system','multistage_overlapping_rational_system','adaptive_overlapping_rational_system'):
            self.operation.hide()
        else:
            options.addWidget(self.operation)
        options.addStretch()
        layout.addLayout(options)
        if mode in ('periodic','fraction_decimal','fractions','rational','partial','rational_equation','rational_inequality','rational_inequality_system','coupled_rational_system','nonlinear_rational_system','higher_rational_system','independent_rational_system','overlapping_rational_system','higher_overlapping_rational_system','rational_equation_system','multistage_overlapping_rational_system','adaptive_overlapping_rational_system'):
            self.input.setAccessibleName('Adaptives überlappendes Polynomformsystem' if mode=='adaptive_overlapping_rational_system' else 'Überlappendes Polynomformsystem mit mehrstufigen Koordinaten' if mode=='multistage_overlapping_rational_system' else 'Höhergradiges überlappendes Bruchungleichungssystem' if mode=='higher_overlapping_rational_system' else 'Bruchgleichungssystem' if mode=='rational_equation_system' else 'Bruchungleichungssystem mit überlappenden Polynomformen' if mode=='overlapping_rational_system' else 'Bruchungleichungssystem mit unabhängigen Polynomformen' if mode=='independent_rational_system' else 'Höhergradiges Bruchungleichungssystem' if mode=='higher_rational_system' else 'Nichtlineares Bruchungleichungssystem' if mode=='nonlinear_rational_system' else 'Gekoppeltes Bruchungleichungssystem' if mode=='coupled_rational_system' else 'Bruchungleichungssystem' if mode=='rational_inequality_system' else 'Bruchungleichung' if mode=='rational_inequality' else 'Bruchgleichung' if mode=='rational_equation' else 'Bruchterm für Partialbruchzerlegung' if mode=='partial' else 'Bruchterm mit Variablen' if mode=='rational' else 'Bruchaufgabe' if mode=='fractions' else 'Bruch mit ganzzahligem Zähler und Nenner' if mode=='fraction_decimal' else 'Periodische oder endliche Dezimalzahl')
            for i in range(options.count()):
                widget=options.itemAt(i).widget()
                if widget is not None:
                    widget.hide()
        self.calculus_controls=[]
        if mode in ('multistage_overlapping_rational_system','adaptive_overlapping_rational_system'):
            row=QHBoxLayout()
            row.addWidget(QLabel('Max. Koordinatenstufen:',self))
            self.coordinate_depth=QSpinBox(self)
            self.coordinate_depth.setObjectName('math_solver_coordinate_depth')
            self.coordinate_depth.setRange(1,6)
            self.coordinate_depth.setValue(4)
            self.coordinate_depth.setAccessibleName('Maximale Koordinatenstufen')
            row.addWidget(self.coordinate_depth);row.addStretch()
            layout.addLayout(row)
            self.calculus_controls.append(self.coordinate_depth)
        if mode=='adaptive_overlapping_rational_system':
            row=QHBoxLayout()
            row.addWidget(QLabel('Transformationsbudget:',self))
            self.coordinate_budget=QSpinBox(self)
            self.coordinate_budget.setObjectName('math_solver_coordinate_budget')
            self.coordinate_budget.setRange(16,256)
            self.coordinate_budget.setValue(96)
            self.coordinate_budget.setSingleStep(16)
            self.coordinate_budget.setAccessibleName('Maximale Transformationsprüfungen')
            row.addWidget(self.coordinate_budget);row.addStretch()
            layout.addLayout(row)
            self.calculus_controls.append(self.coordinate_budget)


        if mode=='derivative':
            row=QHBoxLayout()
            row.addWidget(QLabel('Ableitungsordnung:',self))
            self.order=QSpinBox(self)
            self.order.setRange(1,8)
            self.order.setAccessibleName('Ableitungsordnung')
            row.addWidget(self.order);row.addStretch()
            layout.addLayout(row)
            self.calculus_controls.append(self.order)
        elif mode=='integral':
            row=QHBoxLayout()
            self.definite=QCheckBox('Bestimmtes Integral',self)
            self.lower=QLineEdit('0',self);self.upper=QLineEdit('1',self)
            self.lower.setAccessibleName('Untere Integralgrenze');self.upper.setAccessibleName('Obere Integralgrenze')
            for field in (self.lower,self.upper):
                field.setMaxLength(100);field.setMaximumWidth(160);field.setEnabled(False)
            self.definite.toggled.connect(self.lower.setEnabled)
            self.definite.toggled.connect(self.upper.setEnabled)
            row.addWidget(self.definite)
            row.addWidget(QLabel('Von:',self));row.addWidget(self.lower)
            row.addWidget(QLabel('Bis:',self));row.addWidget(self.upper)
            row.addStretch();layout.addLayout(row)
            self.calculus_controls.extend((self.definite,self.lower,self.upper))
        if mode=='ode':
            row=QHBoxLayout()
            row.addWidget(QLabel('Gesuchte Funktion:',self))
            self.dependent=QLineEdit('y',self)
            self.dependent.setMaxLength(1);self.dependent.setMaximumWidth(55)
            self.dependent.setAccessibleName('Gesuchte Funktion')
            row.addWidget(self.dependent)
            row.addWidget(QLabel('Anfangsbedingungen (optional):',self))
            self.initial=QLineEdit(self)
            self.initial.setMaxLength(512)
            self.initial.setPlaceholderText("y(0)=1; y'(0)=0")
            self.initial.setAccessibleName('Anfangsbedingungen')
            row.addWidget(self.initial,1);layout.addLayout(row)
            self.calculus_controls.extend((self.dependent,self.initial))
        buttons=QHBoxLayout()
        self.solve_button=QPushButton('Lösen',self)
        self.solve_button.setObjectName('math_solver_solve_'+mode)
        self.cancel_button=QPushButton('Abbrechen',self)
        self.cancel_button.setEnabled(False)
        buttons.addWidget(self.solve_button)
        buttons.addWidget(self.cancel_button)
        buttons.addStretch()
        layout.addLayout(buttons)
        help_text=('Eine Gleichung pro Zeile oder durch ; trennen. Unbekannte durch Komma trennen: x,y,z.\n'
                   'Alle gesuchten Unbekannten angeben; weitere Buchstaben bleiben Parameter. Bis zu 8 Gleichungen und 6 Unbekannte. Strg+Enter löst das System.'
                   if mode in ('system','inequality_system','rational_inequality_system','coupled_rational_system','nonlinear_rational_system','higher_rational_system','independent_rational_system','overlapping_rational_system','higher_overlapping_rational_system','rational_equation_system','multistage_overlapping_rational_system','adaptive_overlapping_rational_system') else
                   '^ Potenz · / Division · Klammern ( ) · 3ab = 3*a*b · '
                   'sqrt, sin, cos, tan, exp, log, abs · pi, e, i sind Konstanten.\n'
                   'Ohne = gilt Term = 0. Im Modus Gleichung werden reine Zahlenaufgaben ausgewertet.')
        if mode in ('inequality','inequality_system','derivative','integral','ode'):
            help_text='Vergleiche: <, <=, >, >=, =, != (auch ≤, ≥, ≠). Ketten: 0 < x <= 3. Systeme: eine Zeile je Bedingung oder ;. Alle Bedingungen gelten gleichzeitig. Unbekannte durch Komma trennen. Nur reelle Zahlen.'
        if mode in ('derivative','integral','ode'):
            help_text='Nur den Funktionsterm eingeben, ohne =. Andere Buchstaben bleiben konstante Parameter. Reelle Funktionen; sin/cos/tan verwenden Bogenmaß. Bei bestimmten Integralen sind reelle Zahlengrenzen und oo/-oo möglich.'
        if mode=='ode':
            help_text="Gewöhnliche DGL einer Funktion, Ordnung 1–4: y' = y, y'' + y = 0 oder y'(x) = 2x. Andere Funktionsargumente und zusätzliche Parameter sind nicht unterstützt. Anfangsbedingungen durch ; trennen, alle an derselben Stelle."
        if mode=='periodic':
            help_text='Format: 1,2(34) = 1,2343434… · -0,(003) · 12.34(56). Klammern markieren die Periode; Komma oder Punkt als Dezimaltrennzeichen. Führende Nullen bleiben erhalten. Endliche Dezimalzahlen und ganze Zahlen sind ebenfalls möglich; keine Auslassungspunkte oder Tausendertrennzeichen eingeben.'
        if mode=='fraction_decimal':
            help_text='Bruch eingeben: 611/495, -22/7, 1/8 oder 1/-3. Nur ganzzahlige Zähler und Nenner; Nenner ungleich 0. Der Solver zeigt schriftliche Division, Vorperiode und minimale Periode. Höchstens 2000 Nachkommastellen werden berechnet; lange Rechenwege werden gekennzeichnet zusammengefasst.'
        if mode=='fractions':
            help_text='Brüche mit +, -, *, / und Klammern: 1/2 + 3/4 oder (1/2)/(3/4). Auch ×, ·, ÷ und : sind möglich. Punktrechnung vor Strichrechnung; gleichrangig von links nach rechts. Nur ganze Zahlen als Bausteine. Gemischte Zahlen ausdrücklich als (1+1/2) schreiben.'
        if mode=='rational':
            help_text='Rationale Bruchterme: (x^2-1)/(x-1), 1/x+1/y oder (a/b)/(c/d). Reelle Buchstabenvariablen; +, -, *, /, ganzzahlige Potenzen und Klammern. Ohne Gleichheitszeichen. Ursprüngliche Nennerausschlüsse bleiben auch nach dem Kürzen erhalten. e, i und pi sind reserviert und hier nicht unterstützt.'
        if mode=='partial':
            help_text='Rationaler Term in einer Variablen, z. B. (3x+5)/((x+1)*(x+2)). Polynomdivision, Ansatz und Koeffizientenvergleich. Zerlegung über Q, auch mehrfache und höhergradige irreduzible Faktoren. Keine symbolischen Parameter. Gekürzter Nenner bis Grad 12. Ursprüngliche Nennerausschlüsse bleiben erhalten.'
        if mode=='rational_equation':
            help_text='Bruchgleichung in einer reellen Variablen: 1/(x-1)=2 oder (x^2-1)/(x-1)=2. Rationale Zahlenkoeffizienten, Klammern und ganzzahlige Potenzen. Keine symbolischen Parameter oder Funktionen. Ursprüngliche Nennerwerte ausschließen, Hauptnenner beseitigen und jeden Kandidaten prüfen. Polynome bis Grad 32.'
        if mode=='rational_inequality':
            help_text='Bruchungleichung in einer reellen Variablen: (x-1)/(x+2)>=0. Vergleiche <, <=, >, >= oder ≤, ≥. Bis zu vier verkettete Vergleiche: 0 < 1/x <= 2. Rationale Zahlenkoeffizienten und ganzzahlige Potenzen; keine Funktionen oder Parameter. Ursprüngliche Nennerausschlüsse bleiben erhalten.'
        if mode=='rational_inequality_system':
            help_text='Eine bis acht Bedingungen, je Zeile oder mit ; getrennt. Vergleiche <, <=, >, >=; auch Ketten. Strg+Enter löst das System. Bis zu sechs reelle Variablen; getrennte Bedingungen werden geschnitten. Gekoppelte Terme werden bei geeigneten linearen Faktoren durch Vorzeichenfälle und lineare Elimination behandelt. Alle Bedingungen gelten gleichzeitig.'
        if mode=='coupled_rational_system':
            help_text='Gekoppelte rationale Bedingungen je Zeile oder mit ;: x/y>0 und x+y<=3. Strg+Enter löst das System. Exakte Vorzeichenfälle linearer Faktoren und Fourier-Motzkin-Elimination. Bis sechs Variablen und sechs verschiedene lineare Faktoren; höchstens 64 zulässige Fälle. Geeignete nichtlineare Fälle werden zusätzlich über gemeinsame Polynomformen oder polynomiale Substitutionen behandelt; andere Formen werden gemeldet.'
        if mode=='nonlinear_rational_system':
            help_text='Gemeinsame quadratische bzw. zertifizierbare höhergradige Polynomformen bis Grad 16 oder geeignete polynomiale Scherungen bis Grad 16. Eine Bedingung je Zeile oder ;, Strg+Enter löst das System. Exakte Substitution, Wertebereich und Rückübertragung mit ursprünglichen Nennerausschlüssen. Keine allgemeine nichtlineare mehrdimensionale Zerlegung.'
        if mode=='higher_rational_system':
            help_text='Gemeinsame Polynomformen bis Grad 16, z. B. x^4+y^4, mit exakt zertifizierbarem Wertebereich. Auch geeignete bijektive polynomiale Scherungen bis Grad 16. Eine Bedingung pro Zeile oder ;, Strg+Enter löst das System. Rationale Koeffizienten; ursprüngliche Nennerausschlüsse bleiben erhalten. Keine allgemeine polynomiale Zerlegung.'
        if mode=='independent_rational_system':
            help_text='Mehrere Polynomformen über getrennten Variablengruppen, z. B. (x^4+y^4)/(u^4+v^4)>1; x^4+y^4+u^4+v^4<=5. Eine Bedingung pro Zeile oder ;, Strg+Enter löst das System. Exakte Wertebereiche, gemeinsame Vorzeichenfälle und Rücksubstitution mit ursprünglichen Nennerausschlüssen. Bis sechs reelle Variablen, Formen bis Grad 16; nicht zertifizierbare Fälle werden gemeldet.'
        if mode=='overlapping_rational_system':
            help_text='Überlappende Polynomformen teilen Variablen, z. B. (x^2+y^2-1)/(x*y-1)>0; x^2+y^2<4. Eine Bedingung je Zeile oder ;, Strg+Enter löst das System. Geeignete invertierbare rationale Basiswechsel oder polynomiale Scherungen erhalten die gemeinsamen Abhängigkeiten. Exakte gemeinsame Lösung mit ursprünglichen Nennerausschlüssen; nicht unterstützte Fälle werden gemeldet.'
        if mode=='higher_overlapping_rational_system':
            help_text='Höhergradige überlappende Formen: gemeinsame rationale Basiswechsel und bis zu zwei geprüfte Koordinatenstufen, auch mit polynomialen Scherungen. Eine Bedingung pro Zeile oder ;, Strg+Enter löst das System. Gemeinsame Abhängigkeiten, ursprüngliche Nennerausschlüsse und beide Umkehrproben bleiben erhalten. Nicht unterstützte Fälle werden gemeldet.'
        if mode=='rational_equation_system':
            help_text='Eine Bruchgleichung je Zeile oder ;. Alle reellen Unbekannten werden aus den Gleichungen ermittelt. Ursprüngliche Nenner bleiben ausgeschlossen; Kandidaten werden im Originalsystem geprüft. Strg+Enter löst das System. Nicht unterstützte Fälle werden gemeldet.'
        if mode=='multistage_overlapping_rational_system':
            help_text='Mehrstufige gemeinsame Koordinatentransformationen für überlappende höhergradige Formen. Maximal 1–6 Stufen, Standard 4. Jede Stufe und die gesamte Umkehrung werden exakt geprüft; ursprüngliche Nennerausschlüsse bleiben erhalten. Eine Bedingung pro Zeile oder ;, Strg+Enter löst das System. Begrenzte automatische Suche; nicht unterstützte Fälle werden gemeldet.'
        if mode=='adaptive_overlapping_rational_system':
            help_text='Adaptive Suche mit maximal 1–6 äußeren Koordinatenstufen und 16–256 Transformationsprüfungen. Standard: 4 Stufen, Budget 96. Automatische Pfadbewertung und lokale Zusammenfassung geeigneter Stufen; Verbreiterung bei ausbleibendem Abschluss. Umkehrabbildungen und ursprüngliche Nenner werden exakt geprüft. MathJax zeigt Suchentscheidungen, alle Umkehrproben und die vollständige Rückübertragung. Eine Bedingung pro Zeile oder ;, Strg+Enter löst das System.'
        help_label=QLabel(help_text,self)
        help_label.setWordWrap(True)
        layout.addWidget(help_label)
        self.web=True
        try:
            from PyQt5.QtWebEngineWidgets import QWebEngineView,QWebEngineSettings
            self.view=QWebEngineView(self)
            self.page=install_copy_page(self.view,self._formula_copy)
            settings=self.page.settings()
            settings.setAttribute(QWebEngineSettings.LocalContentCanAccessFileUrls,True)
            settings.setAttribute(QWebEngineSettings.LocalContentCanAccessRemoteUrls,False)
            settings.setAttribute(QWebEngineSettings.JavascriptEnabled,True)
        except (ImportError,RuntimeError):
            self.web=False
            self.view=QTextBrowser(self)
            self.view.setOpenLinks(False)
            self.view.anchorClicked.connect(self._formula_copy.activate_url)
            self.page=None
        self.view.setObjectName('math_solver_result_'+mode)
        layout.addWidget(self.view,1)
        self.copy_status=QLabel('',self)
        self.copy_status.setObjectName('math_solver_copy_status')
        self.copy_status.setWordWrap(True)
        layout.addWidget(self.copy_status)

        self.timer=QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(lambda:self.cancel('Zeitlimit von 15 Sekunden erreicht. Die Aufgabe konnte nicht vollständig gelöst werden.'))
        self.solve_button.clicked.connect(self.solve)
        if mode in ('system','inequality_system','rational_inequality_system','coupled_rational_system','nonlinear_rational_system','higher_rational_system','independent_rational_system','overlapping_rational_system','higher_overlapping_rational_system','rational_equation_system','multistage_overlapping_rational_system','adaptive_overlapping_rational_system'):
            self.solve_shortcut=QShortcut(QKeySequence('Ctrl+Return'),self)
            self.solve_shortcut.setContext(Qt.WidgetWithChildrenShortcut)
            self.solve_shortcut.activated.connect(self.solve)
        else:
            self.input.returnPressed.connect(self.solve)
        if mode=='ode':
            self.initial.returnPressed.connect(self.solve)
        self.cancel_button.clicked.connect(lambda:self.cancel())
        self._last_report=message_report('Solver · '+TITLES[mode],
            'Term oder Gleichung eingeben und „Lösen“ wählen. Weitere Buchstaben bleiben Parameter. '
            'Für Divisionsaufgaben „Division / Polynomdivision“ wählen, z. B. (x^3-1)/(x-1). '
            'Bruchgleichungen behalten ihre Definitionsbedingungen. Polynome mit Zahlenkoeffizienten: '
            'bis Grad 32; Parameterfälle: bis Grad 2. Nicht unterstützte Aufgaben werden ausdrücklich gemeldet.')
        if mode in ('system','inequality_system','rational_inequality_system','coupled_rational_system','nonlinear_rational_system','higher_rational_system','independent_rational_system','overlapping_rational_system','higher_overlapping_rational_system','rational_equation_system','multistage_overlapping_rational_system','adaptive_overlapping_rational_system'):
            self._last_report=message_report('Solver · Gleichungssystem',
                'Mehrere Gleichungen und die gesuchten Unbekannten eingeben. Lineare Systeme werden mit '
                'einzelnen Gauß-Zeilenumformungen gelöst. Bei geeigneten nichtlinearen Systemen werden '
                'Einsetzen und polynomiale Elimination gezeigt. Eindeutige Lösungen, Lösungsfamilien und '
                'Widersprüche werden unterschieden. Nicht unterstützte Fälle werden ausdrücklich gemeldet.')
        if mode in ('inequality','inequality_system','derivative','integral','ode'):
            self._last_report=message_report('Solver · '+TITLES[mode],
                'Vergleiche <, <=, >, >=, = oder != verwenden. Ketten wie 0 < x <= 3 sind möglich. '
                'Systembedingungen durch Zeilenumbruch oder Semikolon trennen. Alle Bedingungen gelten gemeinsam. '
                'Einvariable und separierbare Systeme sowie gekoppelte lineare Systeme mit Zahlenkoeffizienten werden reell gelöst. '
                'Nicht unterstützte Fälle werden ausdrücklich gemeldet.')
        if mode in ('derivative','integral','ode'):
            self._last_report=message_report('Solver · '+TITLES[mode],
                'Funktionsterm eingeben und Lösen wählen. Die verwendeten Regeln und Teilergebnisse erscheinen als MathJax-Formeln. '
                'Unbestimmte Integrale enthalten eine Integrationskonstante. Bestimmte Integrale werden mit Grenzen und gegebenenfalls einseitigen Grenzwerten ausgewertet. Nicht vollständig berechenbare Fälle werden gemeldet.')
        if mode=='ode':
            self._last_report=message_report('Solver · Differentialgleichung',
                "DGL mit y', y'', … eingeben und Lösen wählen. Lineare DGL erster Ordnung, lineare DGL mit konstanten Koeffizienten bis Ordnung 4 und geeignete trennbare Fälle werden erklärt. Anfangsbedingungen sind optional. Jede explizite ausgegebene Lösung wird durch Einsetzen geprüft; nicht vollständig behandelte Fälle werden gekennzeichnet.")
        if mode=='periodic':
            self._last_report=message_report('Solver · Periodische Dezimalzahl',
                'Dezimalzahl eingeben, z. B. 1,2(34), und Lösen wählen. Die Ziffern in Klammern bilden die unendliche Periode. Die geometrische Reihe, der gemeinsame Nenner, das Kürzen mit dem größten gemeinsamen Teiler und eine exakte Probe werden als MathJax-Schritte gezeigt. Es wird ohne Gleitkomma-Rundung gerechnet.')
        if mode=='fraction_decimal':
            self._last_report=message_report('Solver · Bruch → Dezimalzahl',
                'Bruch eingeben und Lösen wählen. Die schriftliche Division erzeugt jede Nachkommaziffer aus dem bisherigen Rest. Ein wiederkehrender Rest bestimmt den Beginn und die Länge der Periode; Rest 0 kennzeichnet eine endliche Dezimalzahl. Vorzeichen, Kürzen und die exakte Rückprobe werden mit MathJax dargestellt. Bei einer Berechnungsgrenze wird kein vollständiges Ergebnis behauptet.')
        if mode=='fractions':
            self._last_report=message_report('Solver · Bruchrechnung',
                'Bruchaufgabe eingeben und Lösen wählen. Gemeinsame Nenner, Erweitern, Addition/Subtraktion der Zähler, Multiplikation, Kehrwertbildung bei Division und vollständiges Kürzen erscheinen Schritt für Schritt mit MathJax. Klammern bestimmen die gewünschte Gruppierung; Division durch 0 wird abgewiesen.')
        if mode=='rational':
            self._last_report=message_report('Solver · Bruchterme vereinfachen',
                'Bruchterm eingeben und Lösen wählen. Definitionsbedingungen, gemeinsame Nenner, Erweitern, Faktorisieren, Kürzen und die algebraische Probe werden mit MathJax dargestellt. Ausgeschlossene Nennerwerte werden auch bei einem gekürzten Ergebnis beibehalten.')
        if mode=='partial':
            self._last_report=message_report('Solver · Partialbruchzerlegung',
                'Term eingeben und Lösen wählen. Polynomdivision, Nennerfaktoren über Q, vollständiger Ansatz, Koeffizientenvergleich, Gauß-Schritte und die Probe werden mit MathJax dargestellt. Alle ursprünglichen Definitionsbedingungen gelten weiter.')
        if mode=='rational_equation':
            self._last_report=message_report('Solver · Bruchgleichung',
                'Gleichung mit = eingeben und Lösen wählen. Definitionsbereich, Hauptnenner, Multiplikation beider Seiten, Polynomgleichung, Kandidaten und Probe in der ursprünglichen Gleichung werden mit MathJax dargestellt. Ausgeschlossene Nennerstellen werden verworfen. Auch Identitäten und Widersprüche werden erkannt.')
        if mode=='rational_inequality':
            self._last_report=message_report('Solver · Bruchungleichung',
                'Ungleichung eingeben und Lösen wählen. Definitionsbereich, Null- und Polstellen, ursprüngliche Definitionslücken, exakte Testwerte und die Randpunktprüfung werden mit MathJax dargestellt. Kein Multiplizieren mit einem Nenner unbekannten Vorzeichens. Vergleichsketten werden durch Schnittmengen gelöst.')
        if mode=='rational_inequality_system':
            self._last_report=message_report('Solver · Bruchungleichungssystem',
                'System eingeben und Lösen oder Strg+Enter wählen. Jede Bedingung erhält ihren vollständigen MathJax-Rechenweg mit Definitionsbereich, Vorzeichen und Randpunkten. Danach werden die Teilbereiche geschnitten. Getrennte Variablen ergeben ein kartesisches Produkt; ursprüngliche Nennerausschlüsse bleiben erhalten.')
        if mode=='coupled_rational_system':
            self._last_report=message_report('Solver · Gekoppelte Bruchungleichungssysteme',
                'System eingeben und Lösen oder Strg+Enter wählen. Ursprüngliche Nenner ausschließen, lineare Faktoren nach ihrem Vorzeichen aufteilen und gemeinsame lineare Teilbereiche bestimmen. MathJax zeigt Vorzeichenfälle, abhängige Grenzen, Elimination und die Vereinigung der zulässigen Bereiche.')
        if mode=='nonlinear_rational_system':
            self._last_report=message_report('Solver · Nichtlineare Bruchungleichungssysteme',
                'System eingeben und Lösen oder Strg+Enter wählen. Gemeinsame quadratische Formen werden auf einen erreichbaren einvariablen Bereich reduziert. Geeignete bijektive polynomiale Scherungen führen auf lineare Vorzeichenfälle. MathJax zeigt Identitäten, Wertebereich, reduzierten Rechenweg und die Rückübertragung. Andere Formen werden als nicht vollständig unterstützt gemeldet.')
        if mode=='higher_rational_system':
            self._last_report=message_report('Solver · Höhergradige Bruchungleichungssysteme',
                'System eingeben und Lösen oder Strg+Enter wählen. Exakte gemeinsame Polynomform, Wertebereichs-Nachweis, reduzierte Vorzeichenanalyse und Rückübertragung erscheinen mit MathJax. Unterstützt sind unter anderem unabhängige Polynomanteile, zertifizierbare homogene Formen, gerade Monome gleichen Vorzeichens und geeignete Scherungen. Andere Formen werden gemeldet.')
        if mode=='independent_rational_system':
            self._last_report=message_report('Solver · '+TITLES[mode],
                'System eingeben und Lösen oder Strg+Enter wählen. Getrennte Variablengruppen liefern unabhängig erreichbare Polynomformen. MathJax zeigt Substitutionen, exakte Wertebereiche, den Nachweis der gemeinsamen Erreichbarkeit, gekoppelte Vorzeichenfälle und die Rückübertragung. Alle ursprünglichen Nennerausschlüsse bleiben erhalten; nicht unterstützte Fälle werden ausdrücklich gemeldet.')
        if mode=='overlapping_rational_system':
            self._last_report=message_report('Solver · '+TITLES[mode],
                'System eingeben und Lösen oder Strg+Enter wählen. Überlappende Formen werden gemeinsam transformiert. MathJax zeigt Basiswechsel bzw. Scherung, beide Umkehrproben, die gemeinsame Bildparametrisierung, den vollständigen reduzierten Rechenweg und die Rückübertragung mit allen ursprünglichen Definitionsbedingungen. Nicht unterstützte Fälle werden ausdrücklich gemeldet.')
        if mode in ('higher_overlapping_rational_system','rational_equation_system','multistage_overlapping_rational_system','adaptive_overlapping_rational_system'):
            self._last_report=message_report('Solver · '+TITLES[mode],help_text)
        if mode=='multistage_overlapping_rational_system':
            self._last_report=message_report('Solver · '+TITLES[mode],help_text)
        if mode=='adaptive_overlapping_rational_system':
            self._last_report=message_report('Solver · '+TITLES[mode],help_text)
        self.render(self._last_report)
        app=QApplication.instance()
        if app:
            app.aboutToQuit.connect(self.shutdown)

    def set_dark_mode(self,dark):
        self._dark=bool(dark)
        self.render(self._last_report)

    def render(self,report):
        self._last_report=report
        copy_token=self._formula_copy.set_report(report)
        self.copy_status.clear()
        html=report_html(report,self._dark,self.web,copy_token=copy_token)
        if self.web:
            self.page.setBackgroundColor(QColor('#151e2b' if self._dark else '#f8f6f1'))
            self.view.setHtml(html,QUrl.fromLocalFile(str(MATHJAX_DIR)+'/'))
        else:
            self.view.setHtml(html)

    def _busy(self,value):
        for widget in (self.input,self.variable,self.domain,self.operation,self.solve_button):
            widget.setEnabled(not value)
        for widget in self.calculus_controls:
            widget.setEnabled(not value)
        if self.mode=='integral' and not value:
            self.lower.setEnabled(self.definite.isChecked());self.upper.setEnabled(self.definite.isChecked())
        self.cancel_button.setEnabled(value)

    def solve(self):
        if self._process is not None:
            return
        self._cancel_reason=None
        try:
            self._temporary=tempfile.TemporaryDirectory(prefix='d64_math_solver_')
            root=Path(self._temporary.name)
            request={'text':self.input.toPlainText() if self.mode in ('system','inequality_system','rational_inequality_system','coupled_rational_system','nonlinear_rational_system','higher_rational_system','independent_rational_system','overlapping_rational_system','higher_overlapping_rational_system','rational_equation_system','multistage_overlapping_rational_system','adaptive_overlapping_rational_system') else self.input.text(),
                     'mode':'division' if self.mode not in ('system','inequality','inequality_system','derivative','integral','ode','periodic','fraction_decimal','fractions','rational','partial','rational_equation','rational_inequality','rational_inequality_system','coupled_rational_system','nonlinear_rational_system','higher_rational_system','independent_rational_system','overlapping_rational_system','higher_overlapping_rational_system','rational_equation_system','multistage_overlapping_rational_system','adaptive_overlapping_rational_system') and self.operation.currentData()=='divide' else self.mode,
                     'variable':self.variable.text().strip(),'domain':self.domain.currentData()}
            if self.mode in ('multistage_overlapping_rational_system','adaptive_overlapping_rational_system'):
                request['coordinate_depth']=self.coordinate_depth.value()
            if self.mode=='adaptive_overlapping_rational_system':
                request['coordinate_budget']=self.coordinate_budget.value()
            if self.mode=='derivative':
                request['order']=self.order.value()
            elif self.mode=='integral' and self.definite.isChecked():
                request.update(lower=self.lower.text(),upper=self.upper.text())
            if self.mode=='ode':
                request.update(dependent=self.dependent.text().strip(),initial=self.initial.text().strip())
            (root/'request.json').write_text(json.dumps(request,ensure_ascii=True),encoding='utf-8')
        except OSError:
            if self._temporary is not None:
                self._temporary.cleanup()
                self._temporary=None
            self.render(message_report('Berechnung nicht gestartet','Die temporäre Berechnungsdatei konnte nicht angelegt werden.','error'))
            return
        process=QProcess(self)
        self._process=process
        process.setProgram(sys.executable)
        if getattr(sys,'frozen',False):
            args=['--d64-math-solver-worker']
        else:
            args=[str(Path(__file__).with_name('math_solver_worker.py'))]
        process.setArguments(args+[str(root/'request.json'),str(root/'result.json')])
        process.finished.connect(self._finished)
        process.errorOccurred.connect(self._process_error)
        self._busy(True)
        self.render(message_report('Berechnung läuft','Der Solver berechnet die Lösung. Abbrechen ist jederzeit möglich.'))
        process.start()
        self.timer.start(DEADLINE_MS)

    def cancel(self,reason='Berechnung abgebrochen.'):
        if self._process is None:
            return
        self._cancel_reason=reason
        self._process.kill()

    def _process_error(self,error):
        if error==QProcess.FailedToStart:
            self._cancel_reason='Der Berechnungsprozess konnte nicht gestartet werden. Bitte die Python-Installation prüfen.'
            self._finished()

    def _finished(self,*args):
        process=self._process
        if process is None:
            return
        self.timer.stop()
        try:
            if self._cancel_reason:
                report=message_report('Berechnung beendet',self._cancel_reason,'unsolved')
            else:
                path=Path(self._temporary.name)/'result.json'
                if path.stat().st_size>600000:
                    raise ValueError('result too large')
                report=json.loads(path.read_text(encoding='utf-8'))
                if not isinstance(report,dict) or not isinstance(report.get('steps'),list):
                    raise ValueError('invalid report')
            self.render(report)
        except (OSError,ValueError,TypeError):
            self.render(message_report('Nicht gelöst','Der Berechnungsprozess hat kein gültiges Ergebnis geliefert. Bitte die Aufgabe vereinfachen.','error'))
        finally:
            self._process=None
            process.deleteLater()
            self._temporary.cleanup()
            self._temporary=None
            self._busy(False)

    def shutdown(self):
        self._formula_copy.invalidate()
        if self._process:
            process=self._process
            process.blockSignals(True)
            process.kill()
            process.waitForFinished(1000)
            self._process=None
        if self._temporary:
            self._temporary.cleanup()
            self._temporary=None


class SolverDock(QDockWidget):
    closed=pyqtSignal(object)

    def closeEvent(self,event):
        was_visible=self.isVisible()
        self.widget().cancel()
        super().closeEvent(event)
        if was_visible and event.isAccepted():
            self.closed.emit(self)


class EmbeddedSolverWorkspace(QObject):
    """One visible solver dock in the mathematics stack, beside the Facts tree."""
    def __init__(self, mathematics):
        super().__init__(mathematics)
        self.mathematics=mathematics
        self.stack=mathematics.content_stack
        # QMainWindow otherwise retains Qt.Window even with a parent, which
        # would create a separate top-level window instead of an inline host.
        self.host=QMainWindow(self.stack,Qt.Widget)
        self.host.setWindowFlags(Qt.Widget)
        self.host.setObjectName('math_solver_inline_host')
        self.host.setMinimumSize(0,0)
        self.host.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Ignored)
        self.stack.addWidget(self.host)
        self.docks={}
        self.current=None
        self.stack.currentChanged.connect(self._page_changed)

    def show(self,mode):
        if self.current is not None and self.current is not self.docks.get(mode):
            self.current.widget().cancel()
            self.current.hide()
        if mode not in self.docks:
            dock=SolverDock('Solver · '+TITLES[mode],self.host)
            dock.setObjectName('math_solver_inline_dock_'+mode)
            dock.setAllowedAreas(Qt.RightDockWidgetArea)
            dock.setFeatures(QDockWidget.DockWidgetClosable)
            dock.setMinimumSize(0,0)
            dock.setWidget(SolverPanel(mode,dock))
            dock.hide()
            self.host.addDockWidget(Qt.RightDockWidgetArea,dock)
            dock.closed.connect(self._closed)
            dock.visibilityChanged.connect(lambda visible,d=dock: d.widget().cancel() if not visible else None)
            self.docks[mode]=dock
        target=self.docks[mode]
        self.current=target
        for dock in self.docks.values():
            if dock is not target:
                dock.hide()
        target.widget().set_dark_mode(bool(getattr(self.mathematics,'_dark_mode',True)))
        self.stack.setCurrentWidget(self.host)
        target.show()
        target.raise_()
        target.widget().input.setFocus(Qt.OtherFocusReason)

    def _page_changed(self,index):
        if self.stack.widget(index) is not self.host and self.current is not None:
            self.current.widget().cancel()
            self.current.hide()
            self.current=None

    def _closed(self,dock):
        if dock is self.current:
            self.current=None
            placeholder=getattr(self.mathematics,'placeholder',None)
            if placeholder is not None:
                self.stack.setCurrentWidget(placeholder)

    def set_dark_mode(self,dark):
        for dock in self.docks.values():
            dock.widget().set_dark_mode(dark)


class SolverWorkspace(QObject):
    """Hide without running other workspaces' visibility restore handlers."""
    def __init__(self,window):
        super().__init__(window)
        self.window=window
        self.docks={}
        self.saved=[]
        self.central_was_visible=False
        self.current=None

    @staticmethod
    def _show_hide(dock,show):
        old=dock.blockSignals(True)
        try:
            dock.show() if show else dock.hide()
        finally:
            dock.blockSignals(old)

    def show(self,mode):
        window=self.window
        if mode not in self.docks:
            dock=SolverDock('Solver · '+TITLES[mode],window)
            dock.setObjectName('math_solver_dock_'+mode)
            dock.setAllowedAreas(Qt.LeftDockWidgetArea|Qt.RightDockWidgetArea)
            dock.setWidget(SolverPanel(mode,dock))
            dock.hide()
            window.addDockWidget(Qt.LeftDockWidgetArea,dock)
            dock.closed.connect(self.restore)
            dock.visibilityChanged.connect(lambda visible,d=dock: d.widget().cancel() if not visible else None)
            self.docks[mode]=dock
            if hasattr(window,'_assign_widget_property_ids'):
                window._assign_widget_property_ids(dock)
        target=self.docks[mode]
        if not any(d.isVisible() for d in self.docks.values()):
            self.saved=[d for d in window.findChildren(QDockWidget) if d.isVisible() and d not in self.docks.values()]
            central=window.centralWidget()
            self.central_was_visible=central is not None and central.isVisible()
        self.current=target
        self.ensure_exclusive()
        central=window.centralWidget()
        if central is not None:
            central.hide()
        target.widget().set_dark_mode(bool(getattr(window,'dark_mode_enabled',True)))
        target.show()
        target.raise_()
        target.widget().input.setFocus(Qt.OtherFocusReason)
        QTimer.singleShot(0,self.ensure_exclusive)
        window.statusBar().showMessage('Solver · '+TITLES[mode]+' geöffnet')

    def ensure_exclusive(self):
        if self.current is None:
            return
        for candidate in self.window.findChildren(QDockWidget):
            if candidate is self.current or not candidate.isVisible():
                continue
            if candidate in self.docks.values():
                candidate.widget().cancel()
            self._show_hide(candidate,False)

    def restore(self,dock):
        if dock is not self.current:
            return
        self.current=None
        for candidate in self.saved:
            try:
                self._show_hide(candidate,True)
            except RuntimeError:
                pass
        self.saved=[]
        central=self.window.centralWidget()
        if central is not None and self.central_was_visible:
            central.show()
        self.central_was_visible=False

    def set_dark_mode(self,dark):
        for dock in self.docks.values():
            dock.widget().set_dark_mode(dark)


def solver_workspace(window):
    """One lazy workspace shared by all Facts solver leaves."""
    workspace=getattr(window,'_math_solver_workspace',None)
    if workspace is None:
        workspace=SolverWorkspace(window)
        window._math_solver_workspace=workspace
    return workspace
