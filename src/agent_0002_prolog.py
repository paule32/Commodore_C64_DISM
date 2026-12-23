# -*- coding: utf-8 -*-
"""760/761: typed facts, fixed-predicate queries and Prolog rule execution."""
from pathlib import Path
from agent_0002_cache import ResidentKnowledge
from d64prolog import KnowledgePredicate, PrologTerm
from agent_0002_training import _atomic_write,_pl_string,TrainingError,MAX_ANSWER_LENGTH
from agent_0002_dictionary import SEED
import re
from agent_0002_logic import SHAPE_PATTERNS, SOLID_SHAPES

_NEW_FORMS = ("ellipse", "trapez", "raute", "parallelogramm") + SOLID_SHAPES
_ART = r"(?:(?:ein|eine|einer|eines|einem|einen|der|die|das|des|dem|den)\s+)?"
_FORM = r"(?:(?:quadratisch(?:e|er|es|en|em)? )(?=pyramide)|(?:gerad(?:e|er|es|en|em)? )(?=(?:kreis)?(?:kegel|zylinder)))?(?P<form>" + "|".join(SHAPE_PATTERNS[k] for k in _NEW_FORMS) + ")"
_PROPS = {
    "ecken":"ecken", "seiten":"seiten", "gerade seiten":"seiten",
    "diagonalen":"diagonalen", "achsen":"halbachsen", "halbachsen":"halbachsen",
    "brennpunkte":"brennpunkte", "symmetrieachsen":"symmetrieachsen",
    "parallele seitenpaare":"parallelitaet", "winkel":"winkel",
    "winkelsumme":"winkelsumme", "fläche":"flaecheninhalt",
    "flächeninhalt":"flaecheninhalt", "umfang":"umfang",
    "eigenschaften":"eigenschaften", "seitenlängen":"seiten",
    "kanten":"kanten", "flächen":"flaechen", "seitenflächen":"seitenflaechen",
    "grundfläche":"grundflaeche", "mantelfläche":"mantelflaeche",
    "volumen":"volumen", "oberfläche":"oberflaeche", "oberflächeninhalt":"oberflaeche",
    "oberflächenformel":"oberflaeche", "volumenformel":"volumen",
    "durchmesser":"durchmesser", "radius":"radius",
    "eckpunkte":"ecken",

}
_PROP = r"(?P<prop>" + "|".join(_PROPS) + ")"
_GEOMETRY_QUESTIONS = (
    (r"(?:was (?:ist|sind)|erkläre|definiere|beschreibe) " + _ART + _FORM, "definition"),
    (r"wie sieht " + _ART + _FORM + " aus", "definition"),
    (r"(?:wie (?:viel|viele)|welche) " + _PROP + r" (?:hat|haben|besitzt|besitzen) " + _ART + _FORM, "eigenschaft_antwort"),
    (r"(?:wie gross ist|wie berechnet man|wie berechne ich|wie lautet|was ist) " + _ART + _PROP + r" (?:(?:von|für) )?" + _ART + _FORM, "eigenschaft_antwort"),
    (r"wie wird " + _ART + _PROP + r" (?:(?:von|für) )?" + _ART + _FORM + " berechnet", "eigenschaft_antwort"),
    (r"wie lautet " + _ART + r"formel für " + _ART + _PROP + r" (?:(?:von|für) )?" + _ART + _FORM, "eigenschaft_antwort"),
)
def geometry_request(text):
    text = " ".join(text.casefold().strip().rstrip("?").strip().split())
    for pattern, pred in _GEOMETRY_QUESTIONS:
        m = re.fullmatch(pattern, text)
        if m:
            form = next(k for k in _NEW_FORMS if re.fullmatch(SHAPE_PATTERNS[k], m["form"]))
            return pred, [form] if pred == "definition" else [form, _PROPS[m["prop"]]]
    return None


KEY=re.compile(r'^[a-z0-9_äöüß]{1,120}$')
_IT_QUESTION = re.compile(
    r"(?:(?:was ist|was bedeutet|was heisst|wofür steht|wofuer steht|erkläre(?: mir)?|definiere|"
    r"was versteht man unter|was ist die langform von|wie lautet die langform von) "
    r"(?:(?:ein|eine|einen|der|die|das|dem|den) )?(?:abkürzung )?)?"
    r"(?P<term>[\w][\w .(),/-]{0,119}?)[?.]?"
)


class _ComputerFacts(ResidentKnowledge):
    """Combine the shipped glossary with the user's facts without writing to either."""
    def __init__(self, paths, glossary):
        personal = ResidentKnowledge.from_files(paths)
        supplied = ResidentKnowledge.from_file(glossary)
        overrides = {c.head.args[0].value for c in personal.clauses
                     if not c.body and c.head.value == "definition" and len(c.head.args) == 2}
        clauses = list(personal.clauses)
        self.terms = {}
        for clause in supplied.clauses:
            head = clause.head
            if head.value == "definition" and head.args[0].value in overrides:
                continue
            if head.value == "abkuerzung" and len(head.args) == 3:
                code, concept, expansion = (a.value for a in head.args)
                for name in (code, concept, concept.replace("_", " "), expansion):
                    key = name.casefold()
                    if self.terms.setdefault(key, concept) != concept:
                        raise TrainingError("Mehrdeutige Informatik-Abkürzung: " + name)
            clauses.append(clause)
        super().__init__(clauses, filename=personal.filename + "; " + str(glossary))


class Facts:
    def __init__(self,store,category):
        self.cache=store.cache
        self.category=store._category(category)
        self.path=store.category_dir(category)/'fakten.pl'
        self.solids=store.data_dir/'0002'/'semantics'/'solids.pl'
        self.geometry=store.data_dir/'0002'/'semantics'/'geometry.pl'
        self.rules=store.data_dir/'0002'/'semantics'/'rules.pl'
    def load(self, *, refresh=False):
        paths=[self.rules if self.rules.exists() else SEED/'semantics'/'rules.pl']
        if self.path.exists():paths.append(self.path)
        if self.category == 'informatik_allgemein':
            source = self.path.with_name('abkuerzungen.pl')
            if not source.exists():
                source = SEED / self.category / source.name
            return self.cache.files(('facts', self.category), [*paths, source],
                                    lambda: _ComputerFacts(paths, source), refresh=refresh)
        return self.cache.files(('facts',self.category),paths,
                                lambda: ResidentKnowledge.from_files(paths),refresh=refresh)

    def abbreviation(self, text):
        if self.category != 'informatik_allgemein':
            return (), ''
        match = _IT_QUESTION.fullmatch(' '.join(text.casefold().split()))
        if not match:
            return (), ''
        kb = self.load()
        concept = kb.terms.get(match['term'].strip())
        if concept is None:
            return (), ''
        return self._query_fact('definition', [concept])

    def add(self,kind,entity,prop,value):
        entity=entity.strip().casefold();prop=prop.strip().casefold()
        if kind not in {'definition','eigenschaft'} or not KEY.fullmatch(entity) or (kind=='eigenschaft' and not KEY.fullmatch(prop)) or not value.strip() or len(value)>MAX_ANSWER_LENGTH or '\x00' in value:
            raise TrainingError('Gültige Konzept-/Eigenschaftskennung und Sachwissen erforderlich.')
        old=self.path.read_text(encoding='utf8') if self.path.exists() else ''
        fact=kind+'('+', '.join(_pl_string(x) for x in ([entity,value] if kind=='definition' else [entity,prop,value]))+').\n'
        if fact in old:return
        _atomic_write(self.path,old+'\n'+fact)
        self.load(refresh=True)
    def query(self,s):
        if s.negative:return (),''
        if self.category == 'informatik_allgemein':
            result = self.abbreviation(s.text)
            if result[0]:
                return result
        # Full question match also excludes numerical and unrelated modifiers.
        # This handles geometry words absent from (or ambiguous in) the lexicon.
        if self.category in {'mathe','mathe_grund'}:
            req=geometry_request(s.text)
            if req:return self._query_fact(*req)
        if s.protected or len(s.entities)!=1:return (),''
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
        return self._query_fact(pred,args)
    def _query_fact(self,pred,args):
        predicate=KnowledgePredicate(pred,len(args)+1)
        terms=[PrologTerm('string',x) for x in args]
        r=self.load().query(predicate,terms)
        if not r.alternatives and self.category in {'mathe','mathe_grund'} and args[0] in _NEW_FORMS:
            rules=self.rules if self.rules.exists() else SEED/'semantics'/'rules.pl'
            source=self.solids if args[0] in SOLID_SHAPES else self.geometry
            geometry=source if source.exists() else SEED/'semantics'/source.name
            if geometry.exists():
                paths=[rules,geometry]
                kb=self.cache.files(('geometry',source.name),paths,
                                    lambda: ResidentKnowledge.from_files(paths))
                r=kb.query(predicate,terms)
        return r.alternatives,pred+'('+', '.join(_pl_string(x) for x in args)+', Antwort).'
