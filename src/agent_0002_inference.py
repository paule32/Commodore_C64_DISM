# -*- coding: utf-8 -*-
"""756: explicit comparable features and hard safety guards."""
from collections import Counter
import numpy as np
from agent_0002_semantic import similarity, profile

FEATURES=('Absicht','Objekt','Eigenschaft','Verb','Kontext','Grammatik','Tokenüberlappung','Embedding')
WEIGHTS=np.array([.15,.30,.23,.08,.08,.03,.10,.03])

def overlap(a,b):
    if not a and not b: return 1.
    a,b=Counter(a),Counter(b)
    return 2*sum((a&b).values())/max(1,sum(a.values())+sum(b.values()))

def compatible(a,b,ontology):
    if a.negative != b.negative or a.protected != b.protected:
        return False
    if (a.negative or a.protected) and profile(a.text).structure != profile(b.text).structure:
        return False
    if a.intent != b.intent: return False
    if a.entities and b.entities and (len(a.entities)!=len(b.entities) or not all(ontology.equivalent(x,y) for x,y in zip(a.entities,b.entities))): return False
    if a.properties != b.properties and (a.properties or b.properties): return False
    # Preserve directional non-definition questions, including role reversals.
    if a.verbs and b.verbs and a.intent not in {'definition','eigenschaft_abfragen'} and a.verbs != b.verbs: return False
    return True

def features(a,b,ontology,embeddings):
    entity=float(bool(a.entities and b.entities) and len(a.entities)==len(b.entities) and all(ontology.equivalent(x,y) for x,y in zip(a.entities,b.entities)))
    return np.array([float(a.intent==b.intent),entity,overlap(a.properties,b.properties),
        overlap(a.verbs,b.verbs),overlap(a.terms,b.terms),float(a.complete==b.complete),
        overlap(tuple(t.lemma for t in a.tokens if t.pos not in {'artikel','zeichen'}),tuple(t.lemma for t in b.tokens if t.pos not in {'artikel','zeichen'})),embeddings.similarity(a.terms,b.terms)])

def determine(values):
    return float(np.dot(WEIGHTS,values))

def eligible(a,b,ontology):
    if not compatible(a,b,ontology): return False
    # Neural score alone may not override missing or unrelated concepts.
    if a.intent=='eigenschaft_abfragen':
        if not (a.entities and b.entities and a.properties and b.properties): return False
        # Extra content terms are not freely discarded; known verbs/articles may differ.
        extras=lambda s: tuple(t.concept for t in s.tokens if t.pos in {'unbekannt','adverb','praeposition','konjunktion'} and t.lemma!='bitte')
        return extras(a)==extras(b) and (not a.verbs or not b.verbs or a.verbs==b.verbs or set(a.verbs+b.verbs)<={'sein','liegen','haben'})
    return similarity(profile(a.text),profile(b.text),{}) is not None
