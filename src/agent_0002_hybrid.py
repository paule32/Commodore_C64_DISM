# -*- coding: utf-8 -*-
"""759-762: per-category supervised feedback, model persistence and routing."""
from pathlib import Path
import hashlib,json,os,tempfile
import numpy as np
from agent_0002_training import (_atomic_write,normalize_text,question_key,TrainingError,
    _weight_values,MIN_WEIGHT,AMBIGUITY_MARGIN)
from agent_0002_cache import MemoryCache, version
from agent_0002_dictionary import Dictionary, dictionary_sources
from agent_0002_parser import parse_sentence
from agent_0002_ontology import Ontology
from agent_0002_embeddings import Embeddings,train_embeddings,DIM
from agent_0002_inference import features,determine,compatible,eligible
from agent_0002_neural import Network
from agent_0002_prolog import Facts
from agent_0002_calculation import calculate_geometry
from agent_0002_response import Decision
from agent_0002_units import answer_conversion

class Hybrid:
    def __init__(self,store):
        self.store=store;self.root=store.data_dir/'0002'
        self.dictionary=store.cache.files('dictionary',dictionary_sources(self.root),lambda: Dictionary(self.root))
        self.ontology=Ontology(self.root)
        self.cache=MemoryCache()
    def analyze(self,text):return parse_sentence(text,self.dictionary)
    def path(self,cat,name):return self.root/'neural'/self.store._category(cat)/name
    def pairs(self,cat):
        p=self.path(cat,'training.json')
        pairs=self.cache.files(('pairs',cat),[p],lambda: self._read_pairs(p))
        return [r.copy() for r in pairs]
    @staticmethod
    def _read_pairs(p):
        if not p.exists():return []
        d=json.loads(p.read_text(encoding='utf8'))
        if not isinstance(d,dict):raise TrainingError('Ungültige Trainingsdatei.')
        if d.get('version')!=1 or not isinstance(d.get('pairs'),list):raise TrainingError('Ungültige Trainingsdatei.')
        for r in d['pairs']:
            if not isinstance(r,dict) or not isinstance(r.get('question'),str) or not isinstance(r.get('reference'),str) or r.get('label') not in (0,1):raise TrainingError('Ungültiger Sollwert.')
            normalize_text(r['question']);normalize_text(r['reference'])
        return d['pairs']
    def feedback(self,cat,question,reference,label):
        q,r=normalize_text(question),normalize_text(reference)
        if label not in (0,1):raise TrainingError('Sollwert muss 0 oder 1 sein.')
        if question_key(q)==question_key(r) and not label:raise TrainingError('Identische Fragen können nicht negativ markiert werden.')
        if label and not compatible(self.analyze(q),self.analyze(r),self.ontology):
            raise TrainingError('Widersprüchliche Merkmale. Zuerst Wörterbuch bzw. Ontologie prüfen.')
        pairs=self.pairs(cat);key=frozenset((question_key(q),question_key(r)))
        pairs=[p for p in pairs if frozenset((question_key(p['question']),question_key(p['reference'])))!=key]
        if len(pairs)>=5000:raise TrainingError('Maximal 5000 Satzpaare pro Kategorie.')
        pairs.append(dict(question=q,reference=r,label=int(label)))
        _atomic_write(self.path(cat,'training.json'),json.dumps(dict(version=1,pairs=pairs),ensure_ascii=False,indent=2))
    def digest(self,pairs):
        entries=[vars(e) for e in sorted(self.dictionary.entries.values(),key=lambda e:e.id)]
        return hashlib.sha256(json.dumps([5,pairs,entries,self.dictionary.roles,[(str(c.head),str(c.body)) for c in self.ontology.kb.clauses]],ensure_ascii=False,sort_keys=True).encode()).hexdigest()
    def train(self,cat,epochs=400):
        pairs=self.pairs(cat)
        if {p['label'] for p in pairs}!={0,1}:raise TrainingError('Mindestens ein positives und ein negatives Satzpaar erforderlich.')
        vocab,vectors=train_embeddings([p[k] for p in pairs for k in ('question','reference')]);emb=Embeddings(vocab,vectors)
        x=[features(self.analyze(p['question']),self.analyze(p['reference']),self.ontology,emb) for p in pairs]
        y=[p['label'] for p in pairs];net=Network();before,after=net.train(x,y,epochs)
        path=self.path(cat,'model.npz');path.parent.mkdir(parents=True,exist_ok=True)
        fd,tmp=tempfile.mkstemp(suffix='.npz',dir=path.parent);os.close(fd)
        try:
            np.savez_compressed(tmp,digest=self.digest(pairs),vocab=np.array(vocab,dtype=str),vectors=vectors,**{f'p{i}':p for i,p in enumerate(net.params)})
            os.replace(tmp,path)
        finally:
            if os.path.exists(tmp):os.unlink(tmp)
        accuracy=float(np.mean((net.predict(x)>=.5)==y))
        return dict(pairs=len(y),loss_before=before,loss_after=after,accuracy=accuracy)
    def model(self,cat,pairs):
        try:
            revision=(version(self.path(cat,'model.npz')),len(self.dictionary.entries),pairs)
            return self.cache.get(('model',cat),revision,lambda: self._load_model(cat,pairs))
        except (OSError,ValueError,KeyError,TypeError,EOFError) as exc:
            raise TrainingError('Neuronales Modell nicht lesbar: '+str(exc)) from exc
    def _load_model(self,cat,pairs):
        path=self.path(cat,'model.npz')
        if not path.exists():return None,Embeddings()
        with np.load(path,allow_pickle=False) as d:
            if str(d['digest'])!=self.digest(pairs):return None,Embeddings()
            params=[d[f'p{i}'] for i in range(6)];vocab=d['vocab'].tolist();v=d['vectors']
            if [x.shape for x in params]!=[(8,12),(12,),(12,6),(6,),(6,1),(1,)] or v.shape!=(len(vocab),DIM) or not all(np.isfinite(x).all() for x in [*params,v]):raise TrainingError('Ungültige Modelldatei.')
            return Network(params),Embeddings(vocab,v)
    def candidates(self,cat,kb=None):
        if kb is None:kb=self.store.load_knowledge(cat)
        originals={question_key(c.head.args[0].value):c.head.args[0].value for c in kb.clauses if not c.body and c.head.value=='trainingsfrage' and len(c.head.args)==1 and c.head.args[0].kind=='string'}
        for c in kb.clauses:
            h=c.head
            if c.body or h.value!='training' or len(h.args)!=3 or h.args[0].kind!='string' or h.args[1].kind!='string':continue
            key=h.args[0].value
            yield kb,key,originals.get(key,key),sum(_weight_values(h.args[2]))>=MIN_WEIGHT
    def decide(self,cat,text):
        conversion=answer_conversion(text)
        if conversion is not None:return conversion
        q=self.analyze(text);key=question_key(text);pairs=self.pairs(cat)
        labels={}
        for p in pairs:
            left,right=question_key(p['question']),question_key(p['reference'])
            if left==key:labels[right]=p['label']
            elif right==key:labels[left]=p['label']
        kb=self.store.load_knowledge(cat)
        old=self.store.find_answer(cat,text,kb=kb)
        # Exact knowledge is authoritative; negative feedback applies only to matching references.
        if old.mode in ('exakt', 'logisch'):
            return Decision(old.answers, old.question, old.score, old.mode, old.detail)
        # Numeric geometry must not be superseded by fuzzy or neural retrieval
        # of an answer involving different measures.
        if cat in ('mathe','mathe_grund'):
            calculation=calculate_geometry(text,self.store.data_dir)
            if calculation is not None:
                return Decision((calculation.answer,), '', 1. if calculation.success else 0.,
                                ('zeichnung' if calculation.measures and not calculation.measures.target
                                 else 'berechnet' if calculation.success else 'berechnungsfehler'),
                                calculation.detail, calculation.measures)
        explicit=[];ranked=[];net,emb=self.model(cat,pairs)
        for kb,k,ref,valid in self.candidates(cat,kb):
            if k==key: return Decision(detail='Exakter Datensatz vorhanden, aber nicht gültig.')
            if not valid:continue
            if labels.get(k)==0:continue
            s=self.analyze(ref)
            if not compatible(q,s,self.ontology):continue
            if labels.get(k)==1:
                a=self.store._answers(kb,k)
                if a:explicit.append((a,ref))
            elif eligible(q,s,self.ontology):
                f=features(q,s,self.ontology,emb);base=determine(f)
                score=float(net.predict(f)[0]) if net else base
                if (net and score>=.8 and base>=.65) or (not net and q.intent=='eigenschaft_abfragen' and base>=.76):
                    a=self.store._answers(kb,k)
                    if a:ranked.append((score,a,ref,base))
        if explicit:
            if len({a for a,r in explicit})>1:return Decision(mode='mehrdeutig',detail='Widersprüchliche bestätigte Referenzen.')
            return Decision(explicit[0][0],explicit[0][1],1.,'bestaetigt','Manuell bestätigtes Satzpaar; keine Modellwahrscheinlichkeit.')
        if old.mode=='mehrdeutig':return Decision(mode='mehrdeutig')
        if old.answers and labels.get(question_key(old.question))!=0:
            return Decision(old.answers,old.question,old.score,old.mode)
        answers,query=Facts(self.store,cat).query(q)
        if answers:
            if len(answers)>1:return Decision(mode='mehrdeutig',detail=query)
            return Decision(answers,'',1.,'logisch',query)
        ranked.sort(key=lambda t:(-t[0],t[2]))
        if ranked:
            best=ranked[0]
            if any(t[0]>=best[0]-AMBIGUITY_MARGIN and t[1]!=best[1] for t in ranked[1:]):return Decision(mode='mehrdeutig')
            return Decision(best[1],best[2],best[0],'neuronal' if net else 'merkmale',f'Merkmalswert: {best[3]:.5f}; '+('MLP-Score, nicht kalibriert.' if net else 'Heuristische Bestimmungsfunktion.'))
        return Decision(detail='Kein belastbarer Treffer. Referenz bestätigen oder Sachwissen hinzufügen.')
