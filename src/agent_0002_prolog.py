# -*- coding: utf-8 -*-
"""760/761: typed facts, fixed-predicate queries and Prolog rule execution."""
from pathlib import Path
from d64prolog import PrologKnowledgeBase, KnowledgePredicate, PrologTerm
from agent_0002_training import _atomic_write,_pl_string,TrainingError,MAX_ANSWER_LENGTH
from agent_0002_dictionary import SEED
import re

KEY=re.compile(r'^[a-z0-9_äöüß]{1,120}$')
class Facts:
    def __init__(self,store,category):
        self.path=store.category_dir(category)/'fakten.pl'
        self.rules=store.data_dir/'0002'/'semantics'/'rules.pl'
    def load(self):
        paths=[self.rules if self.rules.exists() else SEED/'semantics'/'rules.pl']
        if self.path.exists():paths.append(self.path)
        return PrologKnowledgeBase.from_files(paths)
    def add(self,kind,entity,prop,value):
        entity=entity.strip().casefold();prop=prop.strip().casefold()
        if kind not in {'definition','eigenschaft'} or not KEY.fullmatch(entity) or (kind=='eigenschaft' and not KEY.fullmatch(prop)) or not value.strip() or len(value)>MAX_ANSWER_LENGTH or '\x00' in value:
            raise TrainingError('Gültige Konzept-/Eigenschaftskennung und Sachwissen erforderlich.')
        old=self.path.read_text(encoding='utf8') if self.path.exists() else ''
        fact=kind+'('+', '.join(_pl_string(x) for x in ([entity,value] if kind=='definition' else [entity,prop,value]))+').\n'
        if fact in old:return
        _atomic_write(self.path,old+'\n'+fact)
    def query(self,s):
        if s.negative or s.protected or len(s.entities)!=1:return (),''
        # Only constrained question forms: do not drop unrelated modifiers.
        e=s.entities[0]
        if s.intent=='definition' and not s.properties and (set(s.terms)=={e} or set(s.terms)=={next(t.lemma for t in s.tokens if t.concept==e)}):
            pred='definition';args=[e]
        elif s.intent=='eigenschaft_abfragen' and len(s.properties)==1:
            if any(t.pos in {'unbekannt','praeposition','konjunktion','zahl'} for t in s.tokens):return (),''
            if any(t.pos=='adverb' and t.lemma not in {'bitte','viel'} for t in s.tokens):return (),''
            if any(t.pos=='adjektiv' and t.concept not in s.properties for t in s.tokens):return (),''
            if any(v not in {'sein','liegen','haben','betragen'} for v in s.verbs):return (),''
            pred='eigenschaft_antwort';args=[e,s.properties[0]]
        else:return (),''
        kb=self.load();r=kb.query(KnowledgePredicate(pred,len(args)+1),[PrologTerm('string',x) for x in args])
        return r.alternatives,pred+'('+', '.join(_pl_string(x) for x in args)+', Antwort).'
