# -*- coding: utf-8 -*-
"""Agent 0002 only: supervised training and symbolic fact editor."""
from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtWidgets import (QDialog,QVBoxLayout,QHBoxLayout,QFormLayout,QPlainTextEdit,
    QLineEdit,QComboBox,QPushButton,QLabel,QSpinBox,QMessageBox,QTabWidget,QWidget,
    QTableWidget,QTableWidgetItem,QAbstractItemView)
from agent_0002_hybrid import Hybrid
from agent_0002_dictionary import BASES
from agent_0002_prolog import Facts

class TrainWorker(QThread):
    result=pyqtSignal(object);error=pyqtSignal(str)
    def __init__(self,store,category,epochs,parent):
        super().__init__(parent);self.store=store;self.category=category;self.epochs=epochs
    def run(self):
        try:self.result.emit(Hybrid(self.store).train(self.category,self.epochs))
        except Exception as e:self.error.emit(str(e))

class NeuralDialog(QDialog):
    def __init__(self,store,category,text,reference='',parent=None):
        super().__init__(parent);self.store=store;self.category=category;self.engine=Hybrid(store);self.worker=None
        self.setWindowTitle('Agent 0002 – Neuro-Prolog-Training');self.resize(720,650)
        root=QVBoxLayout(self);root.addWidget(QLabel('Kategorie: '+category,self))
        self.tabs=QTabWidget(self);root.addWidget(self.tabs)
        pair=QWidget();layout=QVBoxLayout(pair)
        layout.addWidget(QLabel('Benutzerfrage'));self.question=QPlainTextEdit(text);layout.addWidget(self.question)
        layout.addWidget(QLabel('Referenzfrage (bereits trainierte Frage oder Sprachbeispiel)'))
        self.reference=QPlainTextEdit(reference);layout.addWidget(self.reference)
        self.label=QComboBox();self.label.addItem('Positiv – gleiche Bedeutung',1);self.label.addItem('Negativ – unterschiedliche Bedeutung',0);layout.addWidget(self.label)
        buttons=QHBoxLayout();layout.addLayout(buttons)
        for name,fn in [('Analysieren',self.preview),('Satzpaar speichern',self.save_pair),('Modell trainieren',self.train)]:
            b=QPushButton(name);b.clicked.connect(fn);buttons.addWidget(b)
        self.epochs=QSpinBox();self.epochs.setRange(1,2000);self.epochs.setValue(400);self.epochs.setPrefix('Epochen: ');layout.addWidget(self.epochs)
        self.token_table=QTableWidget(0,7);self.token_table.setHorizontalHeaderLabels(['Satz','Token','ID','Lemma','Wortart','Konzept','Morphologie']);self.token_table.setEditTriggers(QAbstractItemView.NoEditTriggers);layout.addWidget(self.token_table)
        self.tabs.addTab(pair,'Neuronales Training')
        fact=QWidget();form=QFormLayout(fact);self.kind=QComboBox();self.kind.addItems(['definition','eigenschaft']);form.addRow('Faktenart',self.kind)
        self.entity=QLineEdit();self.prop=QLineEdit();self.value=QPlainTextEdit();form.addRow('Konzept-ID',self.entity);form.addRow('Eigenschaft-ID (bei Definition leer)',self.prop);form.addRow('Sachwissen / Wert',self.value)
        b=QPushButton('Prolog-Fakt hinzufügen');b.clicked.connect(self.save_fact);form.addRow(b);self.tabs.addTab(fact,'Sachwissen')
        dic=QWidget();form=QFormLayout(dic);self.word=QLineEdit();self.lemma=QLineEdit();self.pos=QComboBox();self.pos.addItems(list(BASES));self.concept=QLineEdit();self.genus=QLineEdit();self.number=QLineEdit();self.case=QLineEdit();self.tense=QLineEdit()
        for name,w in [('Wort',self.word),('Grundform',self.lemma),('Wortart',self.pos),('Konzept',self.concept),('Genus',self.genus),('Numerus',self.number),('Kasus',self.case),('Tempus',self.tense)]:form.addRow(name,w)
        b=QPushButton('Wort mit stabiler ID hinzufügen');b.clicked.connect(self.save_word);form.addRow(b);self.tabs.addTab(dic,'Wörterbuch')
        self.output=QPlainTextEdit();self.output.setReadOnly(True);root.addWidget(self.output,1)
        b=QPushButton('Schließen');b.clicked.connect(self.accept);root.addWidget(b)
    def report(self,fn):
        try:fn()
        except Exception as exc:self.output.appendPlainText('Fehler: '+str(exc))
    def preview(self):
        def go():
            from agent_0002_inference import features,determine,FEATURES,compatible
            a,b=(self.engine.analyze(x.toPlainText()) for x in (self.question,self.reference))
            net,emb=self.engine.model(self.category,self.engine.pairs(self.category));f=features(a,b,self.engine.ontology,emb)
            self.token_table.setRowCount(len(a.tokens)+len(b.tokens));row=0
            for name,sentence in [('Eingabe',a),('Referenz',b)]:
                for t in sentence.tokens:
                    for col,value in enumerate((name,t.word,str(t.id),t.lemma,t.pos,t.concept,' / '.join(v for v in (t.genus,t.number,t.case,t.tense) if v))):self.token_table.setItem(row,col,QTableWidgetItem(value))
                    row+=1
            self.output.setPlainText('\n'.join([f'{x.text}: {x.intent}; Objekte={x.entities}; Eigenschaften={x.properties}; vollständig={x.complete}\nAST: {x.tree}' for x in (a,b)]+[f'{k}: {v:.5f}' for k,v in zip(FEATURES,f)]+[f'Merkmalswert: {determine(f):.5f}',f'Kompatibel: {compatible(a,b,self.engine.ontology)}',f'MLP-Score: {net.predict(f)[0]:.5f}' if net else 'Kein aktuelles trainiertes Modell.']))
        self.report(go)
    def save_pair(self):
        def go():
            self.engine.feedback(self.category,self.question.toPlainText(),self.reference.toPlainText(),self.label.currentData());self.output.appendPlainText(f'Satzpaar gespeichert. Gesamt: {len(self.engine.pairs(self.category))}. Modell bei Änderungen neu trainieren.')
        self.report(go)
    def save_fact(self):
        def go():
            Facts(self.store,self.category).add(self.kind.currentText(),self.entity.text(),self.prop.text(),self.value.toPlainText());self.output.appendPlainText('Prolog-Fakt gespeichert.')
        self.report(go)
    def save_word(self):
        def go():
            e=self.engine.dictionary.add(self.word.text(),self.lemma.text(),self.pos.currentText(),self.concept.text(),self.genus.text(),self.number.text(),self.case.text(),self.tense.text());self.output.appendPlainText(f'Wort gespeichert: {e.word}, ID {e.id}. Modell neu trainieren.')
        self.report(go)
    def train(self):
        if self.worker and self.worker.isRunning():return
        self.tabs.setEnabled(False);self.output.appendPlainText('Training gestartet …')
        self.worker=TrainWorker(self.store,self.category,self.epochs.value(),self)
        self.worker.result.connect(lambda r:self.output.appendPlainText(f"Satzpaare: {r['pairs']} | Loss: {r['loss_before']:.5f} → {r['loss_after']:.5f} | Trainingsgenauigkeit: {r['accuracy']:.1%} (kein unabhängiger Test)."))
        self.worker.error.connect(lambda s:self.output.appendPlainText('Fehler: '+s))
        self.worker.finished.connect(lambda:self.tabs.setEnabled(True));self.worker.start()
    def done(self,result):
        if self.worker and self.worker.isRunning():
            QMessageBox.information(self,'Training','Bitte das laufende Training abschließen lassen.');return
        super().done(result)
    def closeEvent(self,event):
        if self.worker and self.worker.isRunning():event.ignore();return
        super().closeEvent(event)
