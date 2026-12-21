# -*- coding: utf-8 -*-
from pathlib import Path
import shutil
import numpy as np
import pytest
from agent_0002_training import TrainingStore, tokens, TrainingError
from agent_0002_dictionary import Dictionary, SEED, unknown_id
from agent_0002_hybrid import Hybrid
from agent_0002_prolog import Facts
from agent_0002_inference import compatible,features,determine
from agent_0002_embeddings import train_embeddings,Embeddings
from agent_0002_neural import Network

CAT='technik'; REF='Wie tief liegt das Auto?'; A='Tiefe hängt vom Bezugspunkt ab.'

@pytest.fixture
def engine(tmp_path):
    s=TrainingStore(tmp_path);s.train(CAT,REF,A,[1]*len(tokens(REF)))
    return Hybrid(s)

def train(engine):
    for q,label in [('Wie tief Auto',1),('Wie tief ist der PKW?',1),('Wie hoch ist das Auto?',0),('Wie tief Wasser',0)]:engine.feedback(CAT,q,REF,label)
    return engine.train(CAT)

def test_ids_and_dictionary(engine):
    d=engine.dictionary
    assert d.get('Apfel').id==10000001 and d.get('Auto').id==10000002
    assert d.get('Wie').id==100000002 and d.get('tief').id==20000002
    e=d.add('Testauto','Testauto','nomen','testauto','neutrum','singular')
    assert Dictionary(engine.root).get('TESTAUTO')==e
    assert unknown_id('Testwort','nomen')==unknown_id('testwort','unbekannt')
    with pytest.raises(TrainingError):d.add('auto','auto','nomen')

def test_morphology_and_ast(engine):
    q=engine.analyze('Wie tief Auto');r=engine.analyze(REF)
    assert not q.complete and r.complete and q.entities==r.entities==('auto',)
    assert q.properties==r.properties==('tiefe',)
    assert r.tokens[2].lemma=='liegen'
    assert any(n.role=='Nominalgruppe' for n in r.tree.children)
    tree=engine.analyze('Der Hund beißt den Mann.').tree
    assert tree.children[0].role.startswith('Subjektkandidat') and tree.children[2].role.startswith('Akkusativobjekt')
    assert not compatible(engine.analyze('Der Hund beißt den Mann.'),engine.analyze('Der Mann beißt den Hund.'),engine.ontology)

def test_ontology(engine):
    assert engine.ontology.equivalent('auto','pkw') and not engine.ontology.equivalent('auto','apfel')
    assert engine.ontology.parents('auto')==('fahrzeug',)

def test_heuristic_and_guards(engine):
    assert engine.decide(CAT,'Wie tief Auto').mode=='merkmale'
    assert engine.decide(CAT,'Wie tief Auto').answers==(A,)
    for text in ['Wie hoch ist das Auto?','Wie tief Wasser','Wie tief liegt das Auto unter Wasser?','Wie tief liegt kein Auto?','Wie tief liegt das Auto 5?']:
        assert not engine.decide(CAT,text).answers
    assert not engine.decide('natur',REF).answers

def test_embeddings():
    v,m=train_embeddings(['auto fährt straße','pkw fährt straße','apfel wächst baum'])
    e=Embeddings(v,m);assert m.shape==(len(v),48)
    assert e.similarity(('auto',),('pkw',))>e.similarity(('auto',),('apfel',))
    assert e.rank(('auto',),[('apfel',('apfel',)),('pkw',('pkw',))])[0][0]=='pkw'
    assert e.similarity(('unbekannt',),('auto',))==0

def test_backprop():
    net=Network();x=np.array([[1]*8,[.9]*8,[0]*8,[.1]*8]);y=[1,1,0,0]
    first,last=net.train(x,y);assert last<first and net.predict(x)[0]>.9 and net.predict(x)[2]<.1

def test_train_persist_predict(engine):
    report=train(engine);assert report['pairs']==4 and report['loss_after']<report['loss_before']
    fresh=Hybrid(engine.store);match=fresh.decide(CAT,'Wie tief ist das Auto?')
    assert match.answers==(A,) and match.mode=='neuronal' and match.score>=.8
    assert fresh.decide(CAT,'Wie tief Auto').mode=='bestaetigt'
    assert fresh.decide(CAT,REF).mode=='exakt'
    assert not fresh.decide(CAT,'Wie hoch ist das Auto?').answers
    assert fresh.model('natur',[])[0] is None

def test_feedback_correction_stale_model(engine):
    train(engine);engine.feedback(CAT,REF,'Wie tief Auto',0)
    assert engine.model(CAT,engine.pairs(CAT))[0] is None
    assert not engine.decide(CAT,'Wie tief Auto').answers
    assert len(engine.pairs(CAT))==4
    assert engine.decide(CAT,REF).answers==(A,)
    with pytest.raises(TrainingError):engine.feedback(CAT,'Wie hoch ist das Auto?',REF,1)

def test_require_two_classes(engine):
    engine.feedback(CAT,'Wie tief Auto',REF,1)
    with pytest.raises(TrainingError):engine.train(CAT)

def test_structured_facts_and_category(engine):
    f=Facts(engine.store,CAT);f.add('definition','auto','','Kraftfahrzeug.');f.add('eigenschaft','auto','breite','Die Breite hängt vom Modell ab.')
    assert engine.decide(CAT,'Was ist ein Auto?').answers==('Kraftfahrzeug.',)
    assert engine.decide(CAT,'Wie breit ist das Auto?').mode=='logisch'
    assert not engine.decide('natur','Was ist ein Auto?').answers
    f.add('eigenschaft','auto','breite','Andere Angabe.')
    assert engine.decide(CAT,'Wie breit ist das Auto?').mode=='mehrdeutig'
    with pytest.raises(TrainingError):f.add('definition','auto).halt.','','x')

def test_prolog_rule_not_template(tmp_path):
    s=TrainingStore(tmp_path);p=s.category_dir('mathe_grund');p.mkdir(parents=True)
    shutil.copyfile(SEED/'mathe_grund'/'fakten.pl',p/'fakten.pl')
    h=Hybrid(s);m=h.decide('mathe_grund','Welche Winkel hat ein Rechteck?')
    assert m.mode=='logisch' and '90 Grad' in m.answers[0]
    assert h.decide('mathe_grund','Wie viele Seiten hat ein Rechteck?').answers==('Ein Rechteck hat vier Seiten.',)

def test_legacy_and_limits(tmp_path):
    s=TrainingStore(tmp_path);q='x '*2047+'xx';s.train(CAT,q,'ä'*64000,[1]*2048)
    h=Hybrid(s);assert h.decide(CAT,q).answers==('ä'*64000,)
    with pytest.raises(TrainingError):h.analyze(q+'x')

def test_seed_models_and_answers():
    h=Hybrid(TrainingStore(Path(__file__).parent/'data'))
    assert h.model(CAT,h.pairs(CAT))[0] is not None
    assert h.decide(CAT,'Wie tief ist das Auto?').mode=='neuronal'
    assert h.decide('mathe_grund','Was ist ein Rechteck?').mode=='exakt'

def test_qt_dialog(monkeypatch,tmp_path):
    pytest.importorskip('PyQt5.QtWidgets')
    monkeypatch.setenv('QT_QPA_PLATFORM','offscreen')
    from PyQt5.QtWidgets import QApplication
    from agent_0002_neural_gui import NeuralDialog
    app=QApplication.instance() or QApplication([])
    d=NeuralDialog(TrainingStore(tmp_path),CAT,'Wie tief Auto',REF)
    d.preview();assert d.token_table.rowCount()==len(tokens('Wie tief Auto'))+len(tokens(REF))
    d.save_pair();assert len(d.engine.pairs(CAT))==1;d.close()
