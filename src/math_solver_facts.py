"""Stage 864: hierarchical solver navigation and inline docks beside Facts."""
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QMainWindow, QStackedWidget, QStyle, QTreeWidgetItem
from math_solver_dock import TITLES, solver_workspace, EmbeddedSolverWorkspace

# Paths describe navigation, independent of the mathematical mode identifiers.
NAVIGATION = (
    ('Gleichung', (('Nullstelle','zero'), ('Lösen','equation'), ('Polynom','polynomial'))),
    ('Gleichungssysteme','system'),
    ('Ungleichung','inequality'),
    ('Ungleichungssysteme','inequality_system'),
    ('Bruch', (
        ('Dezimal', (('Bruch → Dezimalzahl','fraction_decimal'), ('Dezimalzahl → Bruch','periodic'))),
        ('Rechnung','fractions'), ('Terme vereinfachen','rational'),
        ('Partial-Zerlegung','partial'), ('Gleichung','rational_equation'),
        ('Ungleichung','rational_inequality'), ('Gleichungssystem','rational_equation_system'),
        ('Ungleichungssystem', (
            ('Allgemein','rational_inequality_system'), ('Gekoppelt','coupled_rational_system'),
            ('Höhergradig','higher_rational_system'),
            ('Polynomformen', (
                ('Unabhängige','independent_rational_system'), ('Überlappend','overlapping_rational_system'),
                ('Nichtlinear gekoppelt', (
                    ('Allgemein','nonlinear_rational_system'),
                    ('Überlappend höheren Grades','higher_overlapping_rational_system'),
                    ('Mehrstufige Koordinatentransformationen','multistage_overlapping_rational_system'),
                    ('Adaptive mehrstufige Koordinatentransformationen','adaptive_overlapping_rational_system'),
                )),
            )),
        )),
    )),
    ('Analysis', (('Ableitung','derivative'), ('Integral','integral'), ('Differentialgleichung','ode'))),
)


def install_solver_facts(tree, fact_items):
    for index in reversed(range(tree.topLevelItemCount())):
        if tree.topLevelItem(index).data(0, Qt.UserRole + 1) == 'solver_group':
            tree.takeTopLevelItem(index)
    for key in list(fact_items):
        if key.startswith('solver:'):
            del fact_items[key]
    folder = tree.style().standardIcon(QStyle.SP_DirClosedIcon)
    leaf = tree.style().standardIcon(QStyle.SP_FileIcon)
    def group(title, parent=None):
        item = QTreeWidgetItem([title])
        (parent.addChild(item) if parent else tree.addTopLevelItem(item))
        item.setData(0, Qt.UserRole + 1, 'solver_group')
        item.setIcon(0, folder)
        font=item.font(0); font.setBold(True); item.setFont(0,font)
        item.setToolTip(0, 'Solver-Gruppe auf- oder zuklappen')
        return item
    root=group('Solver')
    root.setToolTip(0, 'Solver auswählen; die Ausgabe erscheint rechts neben dem Fakten-Baum.')
    registered=set()
    def add(entries, parent):
        for title, target in entries:
            if isinstance(target, str):
                if target not in TITLES:
                    continue
                item=QTreeWidgetItem(parent,[title])
                key='solver:'+target
                item.setData(0,Qt.UserRole,key)
                item.setFlags(item.flags() | Qt.ItemNeverHasChildren)
                item.setIcon(0,leaf); item.setToolTip(0,TITLES[target]+' rechts öffnen')
                fact_items[key]=item; registered.add(target)
            else:
                add(target,group(title,parent))
    add(NAVIGATION,root)
    # New mathematical modes always remain discoverable without a main menu.
    remaining=[(title,mode) for mode,title in TITLES.items() if mode not in registered]
    if remaining:
        add(remaining,group('Weitere',root))
    return root


def open_solver_from_facts(widget, mode):
    if mode not in TITLES:
        return False
    stack=getattr(widget,'content_stack',None)
    if isinstance(stack,QStackedWidget):
        for name in ('interest_focus_changed','matrix_multiplication_focus_changed'):
            signal=getattr(widget,name,None)
            if signal is not None:
                signal.emit(False)
        workspace=getattr(widget,'_embedded_math_solvers',None)
        if workspace is None:
            workspace=EmbeddedSolverWorkspace(widget)
            widget._embedded_math_solvers=workspace
        tabs=getattr(widget,'left_tabs',None)
        if tabs is not None:
            tabs.setCurrentIndex(0)
        item=getattr(widget,'_fact_items',{}).get('solver:'+mode)
        if item is not None:
            ancestor=item.parent()
            while ancestor is not None:
                ancestor.setExpanded(True); ancestor=ancestor.parent()
            widget.facts_tree.setCurrentItem(item)
            widget.facts_tree.scrollToItem(item)
        workspace.show(mode)
        return True
    # Retain the standalone API for clients without a mathematics content stack.
    owner=widget
    while owner is not None and not isinstance(owner,QMainWindow):
        owner=owner.parentWidget()
    if owner is None:
        return False
    solver_workspace(owner).show(mode)
    return True
