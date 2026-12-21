# -*- coding: utf-8 -*-
"""755: explicit relations, queried by the existing Prolog resolver."""
from pathlib import Path
from agent_0002_cache import ResidentKnowledge
from d64prolog import KnowledgePredicate, PrologTerm
from agent_0002_dictionary import SEED

def ontology_path(root):
    path = Path(root)/'semantics'/'ontology.pl'
    return path if path.exists() else SEED/'semantics'/'ontology.pl'


class Ontology:
    def __init__(self, root):
        self.kb = ResidentKnowledge.from_file(ontology_path(root))
    def equivalent(self, left, right):
        if left == right: return True
        return self.kb.query(KnowledgePredicate('gleichbedeutend',2), [PrologTerm('string',left),PrologTerm('string',right)]).matched
    def parents(self, entity):
        return self.kb.query(KnowledgePredicate('ist_ein',2),[PrologTerm('string',entity)]).alternatives
