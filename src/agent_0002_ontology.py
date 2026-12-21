# -*- coding: utf-8 -*-
"""755: explicit relations, queried by the existing Prolog resolver."""
from pathlib import Path
from d64prolog import PrologKnowledgeBase, KnowledgePredicate, PrologTerm
from agent_0002_dictionary import SEED

class Ontology:
    def __init__(self, root):
        root = Path(root)/'semantics'
        self.kb = PrologKnowledgeBase.from_files([root/'ontology.pl' if (root/'ontology.pl').exists() else SEED/'semantics'/'ontology.pl'])
    def equivalent(self, left, right):
        if left == right: return True
        return self.kb.query(KnowledgePredicate('gleichbedeutend',2), [PrologTerm('string',left),PrologTerm('string',right)]).matched
    def parents(self, entity):
        return self.kb.query(KnowledgePredicate('ist_ein',2),[PrologTerm('string',entity)]).alternatives
