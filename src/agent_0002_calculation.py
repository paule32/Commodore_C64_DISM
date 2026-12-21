# -*- coding: utf-8 -*-
"""Strict natural-language measurements -> typed Prolog geometry arithmetic.

Only known shapes, target quantities, measurement names and metric units
are accepted. No user text is executed as Prolog or Python code.
"""
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
import re
from agent_0002_logic import SHAPE_PATTERNS
from agent_0002_dictionary import SEED
from agent_0002_training import normalize_text
from agent_0002_cache import geometry_rules
from d64prolog import KnowledgePredicate, PrologTerm

_ART = r"(?:(?:ein|eine|einer|eines|einem|einen|der|die|das|des|dem|den)\s+)?"
_FORM = r"(?P<form>" + "|".join(SHAPE_PATTERNS.values()) + ")"
_TARGETS = {"volumen":("volumen",3),"oberfläche":("oberflaeche",2),
    "oberflächeninhalt":("oberflaeche",2),"flächeninhalt":("flaecheninhalt",2),
    "fläche":("flaecheninhalt",2),"umfang":("umfang",1)}
_TARGET = r"(?P<target>" + "|".join(_TARGETS) + ")"
_QUALIFIER = r"(?:(?:gerad|quadratisch)(?:e|er|es|en|em)?\s+)?"
_PREFIX = r"(?:wie gross ist|wie berechnet man|wie berechne ich|berechne|was ist)\s+"
_QUESTION = re.compile(_PREFIX + _ART + _TARGET + r"\s+(?:von\s+)?" + _ART + _QUALIFIER + _FORM + r"\s+mit\s+(?P<measures>.+)")
# Plain metric units; no implicit units, thousands separators or exponents.
_UNIT = {"nm":Decimal("1e-9"),"µm":Decimal("1e-6"),"mm":Decimal("0.001"),"cm":Decimal("0.01"),"dm":Decimal("0.1"),"m":Decimal("1"),"km":Decimal("1000")}
_UNIT_ALIASES = {"nanometer":"nm","mikrometer":"µm","millimeter":"mm","zentimeter":"cm","dezimeter":"dm","meter":"m","kilometer":"km"}
_UNITS = "|".join(sorted([*_UNIT,*_UNIT_ALIASES],key=len,reverse=True))
_LABELS = {
    "kantenlänge":"a","seitenlänge":"a","länge":"a","grundseite":"a",
    "breite":"b","höhe":"h","grundfläche":"G","grundflächeninhalt":"G",
    "mantelfläche":"M","mantellinie":"s","seitenhöhe":"s",
    "radius":"r","durchmesser":"d_radius",
    "erste halbachse":"a","erster halbachse":"a","zweite halbachse":"b","zweiter halbachse":"b","große halbachse":"a","grosse halbachse":"a","kleine halbachse":"b",
    "erste diagonale":"e","erster diagonale":"e","zweite diagonale":"f","zweiter diagonale":"f",
    "seite a":"a","seite b":"b","seite c":"c","seite d":"d",
    "a":"a","b":"b","c":"c","d":"d","h":"h","r":"r","s":"s","e":"e","f":"f","g":"G","m":"M",
}
_LABEL = r"(?P<label>" + "|".join(map(re.escape,sorted(_LABELS,key=len,reverse=True))) + ")"
_AMOUNT = r"(?P<number>[+-]?\d{1,15}(?:[.,]\d{1,12})?)\s*(?P<unit>"+_UNITS+r")(?P<power>²|³|\^2|\^3|2|3)?\b"
# Word-boundary after superscripts works; a negative lookahead also rejects unit suffixes.
_AMOUNT = _AMOUNT.replace(r"\b",r"(?![\w²³])")
_MEASURE = re.compile(_ART + _LABEL + r"\s*(?:(?:von|ist|beträgt)\s+|=\s*)?" + _AMOUNT)
_REVERSE = re.compile(_AMOUNT + r"\s+" + _LABEL)
_SEPARATOR = re.compile(r"(?:\s*,\s*(?:und\s+)?|\s+und\s+|\s*;\s*)")
_NAMES = {"a":"a (Kanten-/Seitenlänge)","b":"b (Breite/zweite Seite)","c":"c (dritte Seite)","d":"d (vierte Seite)","h":"h (Höhe)","r":"r (Radius)","s":"s (Mantellinie/Seitenhöhe)","e":"e (Diagonale)","f":"f (Diagonale)","G":"G (Grundfläche)","M":"M (Mantelfläche)"}

@dataclass(frozen=True)
class Measures:
    form: str
    target: str
    power: int
    base: str
    converted: dict
    original: dict
    given: str
    conversion_lines: tuple

    def labels(self):
        return tuple(("d" if key == "d_radius" else key,
                      f"{_format(value)} {_unit(unit, exponent)}")
                     for key, (value, unit, exponent) in self.original.items())


@dataclass(frozen=True)
class Calculation:
    answer: str
    detail: str
    success: bool
    measures: Measures | None = None

def _error(message):
    return Calculation(message,"Maßangaben konnten nicht eindeutig ausgewertet werden.",False)

def _format(value):
    s=format(value, ".12g")
    if "e" not in s.lower() and "." in s:
        s=s.rstrip("0").rstrip(".")
    return s.replace(".",",")

def _unit(base,power):
    return base+{1:"",2:"²",3:"³"}[power]

_DRAW = re.compile(r"(?:(?:zeichne|zeige|zeig|male|erstelle)(?: mir)? )?" +
                   _ART + _QUALIFIER + _FORM + r"\s+mit\s+(?P<measures>.+)")


def read_measures(text):
    """Return None outside the supported question family; errors are explicit."""
    text=normalize_text(text).casefold().rstrip("?.!").strip()
    if text.startswith("wie wird ") and text.endswith(" berechnet"):
        text="wie berechnet man "+text[len("wie wird "):-len(" berechnet")]
    match=_QUESTION.fullmatch(text)
    if match:
        target,power=_TARGETS[match["target"]]
    else:
        match=_DRAW.fullmatch(text)
        if not match:return None
        target,power="",0
    form=next(k for k,v in SHAPE_PATTERNS.items() if re.fullmatch(v,match["form"]))
    tail=match["measures"]
    if re.search(r"\b(?:nicht|kein(?:e|en|er|em|es)?|ohne)\b",text):
        return _error("Verneinte Maßangaben werden nicht berechnet.")
    # Qualifiers are deliberately only accepted for their matching bodies.
    prefix=text[:match.start("form")]
    if re.search(r"\bquadratisch\w*\s*$",prefix) and form!="pyramide":
        return _error("Die Formbeschreibung ist für diese Berechnung nicht eindeutig.")
    if re.search(r"\bgerad\w*\s*$",prefix) and form not in ("kegel","zylinder","pyramide"):
        return _error("Die Formbeschreibung ist für diese Berechnung nicht eindeutig.")
    measurements={}; order=[]; pos=0
    while pos<len(tail):
        m=_MEASURE.match(tail,pos) or _REVERSE.match(tail,pos)
        if not m:
            return _error("Bitte benenne alle Maße mit einer gültigen Einheit (mm, cm, dm, m oder km), z. B. Kantenlänge 5 cm.")
        label=m["label"]; key=_LABELS[label]
        # d is diameter for circular bodies, fourth side in polygons.
        if key=="d" and label=="d" and form in ("kreis","kugel","zylinder","kegel"):key="d_radius"
        unit=_UNIT_ALIASES.get(m["unit"],m["unit"])
        exponent={None:1,"2":2,"^2":2,"²":2,"3":3,"^3":3,"³":3}[m["power"]]
        expected=2 if key in ("G","M") else 1
        if exponent!=expected:
            return _error(f"Falsche Einheit für {label}: erwartet wird ein {'Flächenmaß' if expected==2 else 'Längenmaß'}.")
        amount=Decimal(m["number"].replace(",","."))
        if amount<=0:
            return _error("Maße müssen größer als 0 sein.")
        if key in measurements:
            return _error(f"Die Maßangabe {label} wurde mehrfach angegeben.")
        measurements[key]=(amount,unit,exponent);order.append(key)
        pos=m.end()
        if pos==len(tail):break
        sep=_SEPARATOR.match(tail,pos)
        if not sep or sep.end()==len(tail):
            return _error("Maßangaben bitte durch Komma oder „und“ trennen; zusätzliche Angaben werden nicht ignoriert.")
        pos=sep.end()
    if not order:return _error("Es fehlen konkrete Maßangaben.")
    base=measurements[order[0]][1]
    converted={k:v*(_UNIT[u]/_UNIT[base])**p for k,(v,u,p) in measurements.items()}
    given=", ".join(f"{k if k!='d_radius' else 'd'} = {_format(v)} {_unit(u,p)}" for k,(v,u,p) in measurements.items())
    conversion_lines=[]
    if any(u!=base for v,u,p in measurements.values()):
        conversion_lines.append("Umrechnung: "+", ".join(f"{k if k!='d_radius' else 'd'} = {_format(converted[k])} {_unit(base,p)}" for k,(v,u,p) in measurements.items()))
    if "d_radius" in converted:
        if "r" in converted:return _error("Bitte entweder den Radius oder den Durchmesser angeben, nicht beide.")
        converted["r"]=converted.pop("d_radius")/2
        conversion_lines.append(f"Radius: r = d / 2 = {_format(converted['r'])} {base}")
    if any(not Decimal("0.000000001")<=v<=Decimal("1000000000") for v in converted.values()):
        return _error("Die umgerechneten Maße liegen außerhalb des unterstützten Bereichs (10⁻⁹ bis 10⁹ in der gewählten Einheit).")
    return Measures(form,target,power,base,converted,measurements,given,tuple(conversion_lines))


def calculate_geometry(text, data_dir):
    measures=read_measures(text)
    if not isinstance(measures, Measures):
        return measures
    form,target,power=measures.form,measures.target,measures.power
    base,converted=measures.base,measures.converted
    given,conversion_lines=measures.given,measures.conversion_lines
    if not target:
        # A drawing request can use any supported parameter set for the figure.
        from agent_0002_projection import project, GeometryError
        try:
            project(measures)
        except GeometryError as exc:
            return _error(str(exc))
        return Calculation("Gegeben: "+given, "Maßzeichnung", True, measures)
    path=data_dir/"0002"/"semantics"/"calculation.pl"
    if not path.exists():path=SEED/"semantics"/"calculation.pl"
    kb=geometry_rules(path)
    terms=[PrologTerm("atom",form),PrologTerm("atom",target)]
    variants=kb.query(KnowledgePredicate("berechnungsparameter",3),terms).alternatives
    if not variants:return _error("Für diese Form und Zielgröße ist noch keine numerische Formel hinterlegt.")
    possible=[v for v in variants if set(v.split(","))==set(converted)]
    if len(possible)!=1:
        requirements=" oder ".join(" + ".join(_NAMES.get(k,k) for k in v.split(",")) for v in variants)
        return _error("Maßangaben fehlen, sind mehrdeutig oder überschüssig. Benötigt: "+requirements+".")
    variant=possible[0]
    args=[*terms,PrologTerm("string",variant)]
    formula=kb.query(KnowledgePredicate("berechnungsformel",4),args).alternatives
    numbers="["+",".join(format(converted[k],"f") for k in variant.split(","))+"]"
    result=kb.query(KnowledgePredicate("geometrie_berechnen",5),[*args,kb.parse_value(numbers)]).alternatives
    if len(formula)!=1 or len(result)!=1:
        return _error("Die Prolog-Regel hat kein eindeutiges Ergebnis geliefert. Prüfe, ob die Maße eine gültige Figur bilden.")
    try:value=Decimal(result[0])
    except InvalidOperation:return _error("Die Prolog-Regel hat kein numerisches Ergebnis geliefert.")
    if not value.is_finite() or value<=0:return _error("Die Prolog-Regel hat kein gültiges positives Ergebnis geliefert.")
    symbol={"volumen":"V","oberflaeche":"O","flaecheninhalt":"A","umfang":"U"}[target]
    # Mark approximations involving pi, square roots or display rounding.
    value_text=_format(value)
    approx=("π" in formula[0] or "√" in formula[0] or Decimal(value_text.replace(",","."))!=value)
    unit=_unit(base,power)
    substitution=re.sub(r"(?<![A-Za-z])(?:[a-zGM])(?![A-Za-z])",
                        lambda m: _format(converted[m[0]]) if m[0] in converted else m[0],
                        formula[0])
    # Show the chosen formula with concrete values, in the normalized unit.
    substitution=substitution.replace("≈","=") if "≈" not in formula[0] else substitution
    assumption=" (Modell: gerade quadratische Pyramide)" if form=="pyramide" and "a" in converted else ""
    answer="\n".join([f"Gegeben: {given}{assumption}",*conversion_lines,
        f"Formel: {formula[0]}",f"Einsetzen (Maße in {base}): {substitution}",
        f"Ergebnis: {symbol} {'≈' if approx else '='} {value_text} {unit}"])
    query=f'geometrie_berechnen({form}, {target}, "{variant}", {numbers}, Ergebnis).'
    return Calculation(answer,query,True,measures)
