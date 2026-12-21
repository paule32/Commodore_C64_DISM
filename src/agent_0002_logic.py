# -*- coding: utf-8 -*-
"""Logische Geometrieprüfung für Agent 0002 mit dem vorhandenen d64prolog-Resolver.

Es wird ausschließlich eine begrenzte euklidische Geometrie-Wissensbasis
verwendet. Das Fehlen eines Beweises ist keine Bestätigung der Aussage.
Prolog-Atome stammen nur aus einer Whitelist, nicht aus freiem Benutzercode.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re

from agent_0001_data import application_directory
from agent_0002_cache import geometry_rules
from d64prolog import (KnowledgePredicate,
                       PrologCompilerError)

KNOWLEDGE_FILENAME = "agent_0002_geometrie.pl"

# Flektierte Formen deutscher geometrischer Adjektive -> Prolog-Atome.
# Die Muster sind absichtlich eng: keine allgemeine Lemmatisierung behaupten.
_PROPERTY_PATTERNS = (
    ("wuerfelfoermig", re.compile(r"^w(?:ü|ue)rfelf(?:ö|oe)rmig(?:e|er|es|en|em)?$", re.I)),
    ("quaderfoermig", re.compile(r"^quaderf(?:ö|oe)rmig(?:e|er|es|en|em)?$", re.I)),
    ("kugelfoermig", re.compile(r"^kugelf(?:ö|oe)rmig(?:e|er|es|en|em)?$", re.I)),
    ("zylinderfoermig", re.compile(r"^zylinderf(?:ö|oe)rmig(?:e|er|es|en|em)?$", re.I)),
    ("kegelfoermig", re.compile(r"^kegelf(?:ö|oe)rmig(?:e|er|es|en|em)?$", re.I)),
    ("pyramidenfoermig", re.compile(r"^pyramidenf(?:ö|oe)rmig(?:e|er|es|en|em)?$", re.I)),
    ("quadratisch", re.compile(r"^quadratisch(?:e|er|es|en|em)?$", re.I)),
    ("rechteckig", re.compile(r"^rechteckig(?:e|er|es|en|em)?$", re.I)),
    ("elliptisch", re.compile(r"^elliptisch(?:e|er|es|en|em)?$", re.I)),
    ("trapezfoermig", re.compile(r"^trapezf(?:ö|oe)rmig(?:e|er|es|en|em)?$", re.I)),
    ("rautenfoermig", re.compile(r"^rautenf(?:ö|oe)rmig(?:e|er|es|en|em)?$", re.I)),
    ("parallelogrammfoermig", re.compile(r"^parallelogrammf(?:ö|oe)rmig(?:e|er|es|en|em)?$", re.I)),
    ("dreieckig", re.compile(r"^dreieckig(?:e|er|es|en|em)?$", re.I)),
    ("rund", re.compile(r"^rund(?:e|er|es|en|em)?$", re.I)),
    ("kreisfoermig", re.compile(r"^kreisf(?:ö|oe)rmig(?:e|er|es|en|em)?$", re.I)),
)
SHAPE_PATTERNS = {
    "kreis": r"kreis(?:e|es|en)?",
    "dreieck": r"dreieck(?:e|es|en|s)?",
    "rechteck": r"rechteck(?:e|es|en|s)?",
    "quadrat": r"quadrat(?:e|es|en|s)?",
    "ellipse": r"ellipse(?:n)?",
    "trapez": r"trapez(?:e|es|en)?",
    "raute": r"raute(?:n)?",
    "parallelogramm": r"parallelogramm(?:e|es|en|s)?",
    "würfel": r"w(?:ü|ue)rfel(?:s|n)?",
    "quader": r"quader(?:s|n)?",
    "kugel": r"kugel(?:n)?",
    "zylinder": r"(?:kreis)?zylinder(?:s|n)?",
    "kegel": r"(?:kreis)?kegel(?:s|n)?",
    "pyramide": r"pyramide(?:n)?",
}
SOLID_SHAPES = ("würfel", "quader", "kugel", "zylinder", "kegel", "pyramide")
_WORD = r"[A-Za-zÄÖÜäöüßẞ]+"


@dataclass(frozen=True)
class LogicResult:
    status: str  # widerspruch | vereinbar | unbekannt | fehler
    property_name: str | None
    object_name: str | None
    explanation: str


def knowledge_path() -> Path:
    """Quellenstart: neben .py; EXE: im data-Verzeichnis neben der EXE."""
    return application_directory() / "data" / KNOWLEDGE_FILENAME


def adjective_lemma(word: str) -> str | None:
    for lemma, pattern in _PROPERTY_PATTERNS:
        if pattern.fullmatch(word.strip()):
            return lemma
    return None


def find_property_for_shape(sentence: str, shape: str) -> str | None:
    """Nur benachbarte Attribute oder einfache Kopulasätze sicher zuordnen.

    Bewusst keine pauschale Suche nach Adjektiven irgendwo im Satz; das
    würde etwa 'quadratisches Blatt neben einem Kreis' falsch zuordnen.
    """
    shape_pattern = SHAPE_PATTERNS.get(shape)
    if not shape_pattern:
        return None
    adjective = "(?:" + "|".join(pattern.pattern[1:-1] for _, pattern in _PROPERTY_PATTERNS) + ")"
    forms = [
        # 'einen quadratischen Kreis', 'quadratischen Kreis'
        rf"\b(?P<property>{adjective})\s+(?:sehr\s+)?{shape_pattern}\b",
        # 'Der Kreis ist quadratisch', 'Kreis sieht quadratisch aus'
        rf"\b{shape_pattern}\s+(?:(?:ist|sei|wird)\s+|sieht\s+)(?P<property>{adjective})\b",
    ]
    for pattern in forms:
        match = re.search(pattern, sentence, re.I)
        if match:
            return adjective_lemma(match.group("property"))
    return None


def check_geometric_consistency(
    adjective: str,
    shape: str,
    *,
    path: Path | None = None,
) -> LogicResult:
    """SLD-Abfrage der Projekt-Prolog-Engine, ohne freie Goals zu akzeptieren.

    Nicht aus dem negativen Ergebnis von 'widerspruch' auf Wahrheit schließen:
    Dafür muss 'vereinbar' ebenfalls explizit beweisbar sein.
    """
    if adjective not in {entry[0] for entry in _PROPERTY_PATTERNS} or shape not in SHAPE_PATTERNS:
        return LogicResult("unbekannt", adjective, shape,
                           "Für diese Eigenschaft/Form liegt keine sichere Regel vor.")
    source_path = Path(path) if path is not None else knowledge_path()
    try:
        kb = geometry_rules(source_path)
        args = [kb.parse_value(adjective), kb.parse_value(shape)]
        contradiction = kb.accepts(KnowledgePredicate("widerspruch", 2), args)
        compatible = kb.accepts(KnowledgePredicate("vereinbar", 2), args)
    except (OSError, ValueError, RuntimeError, RecursionError, PrologCompilerError) as exc:
        return LogicResult("fehler", adjective, shape,
                           f"Prolog-Wissensbasis konnte nicht geprüft werden ({source_path.name}): {exc}")
    # Für beschädigte / unvollständige Regeln nicht widersprüchliche Antworten
    # als 'grün' durchreichen.
    if contradiction and compatible:
        return LogicResult("fehler", adjective, shape,
                           "Wissensbasis widersprüchlich: sowohl vereinbar als auch unvereinbar bewiesen.")
    solid_rule = shape in SOLID_SHAPES or adjective in {
        "wuerfelfoermig", "quaderfoermig", "kugelfoermig", "zylinderfoermig",
        "kegelfoermig", "pyramidenfoermig"}
    if contradiction:
        name = "kreisförmig" if adjective == "kreisfoermig" else adjective
        return LogicResult("widerspruch", adjective, shape,
                           f"Logischer Widerspruch: '{name}' ist mit '{shape}' in der "
                           "euklidischen Geometrie nicht vereinbar " +
                           ("(geometrische Formbedingungen). Keine Zeichnung erstellt." if solid_rule else
                            "(unterschiedliche Eckenzahl). Keine Zeichnung erstellt."))
    if compatible:
        return LogicResult("vereinbar", adjective, shape,
                           f"Eigenschaft '{adjective}' und Form '{shape}' sind bezüglich " +
                           ("der in Prolog hinterlegten Formbedingungen vereinbar." if solid_rule else
                            "der in Prolog hinterlegten Eckenzahl vereinbar."))
    return LogicResult("unbekannt", adjective, shape,
                       "Aus den vorhandenen Prolog-Fakten lässt sich weder ein "
                       "Widerspruch noch eine Vereinbarkeit beweisen.")
