# -*- coding: utf-8 -*-
"""Regelbasierte Text->Form-Assoziationen für Agent 0002 (ohne Qt).

Kein allgemeines Sprachmodell. Nur sicher erkannte geometrische Begriffe
werden als Grafik ausgegeben; mehrdeutige Sätze bleiben ohne Zuordnung.
"""
from __future__ import annotations

from dataclasses import dataclass
import re

from agent_0002_logic import (check_geometric_consistency,
                              find_property_for_shape, SHAPE_PATTERNS, SOLID_SHAPES)

_WORD = re.compile(r"[A-Za-zÄÖÜäöüßẞ]+(?:-[A-Za-zÄÖÜäöüßẞ]+)*|\d+|[^\w\s]", re.UNICODE)
SUPPORTED_SHAPES = tuple(SHAPE_PATTERNS)
_SHAPE_REGEX = {name: re.compile(rf"\b{pattern}\b", re.IGNORECASE)
                for name, pattern in SHAPE_PATTERNS.items()}
_SHAPE_MESSAGES = {
    "kreis": "Kreis erkannt: Alle Randpunkte haben denselben Abstand vom Mittelpunkt.",
    "dreieck": "Dreieck erkannt: Eine geometrische Figur mit drei Seiten und drei Ecken.",
    "rechteck": "Rechteck erkannt: Vier rechte Winkel; gegenüberliegende Seiten sind parallel und gleich lang.",
    "quadrat": "Quadrat erkannt: Vier gleich lange Seiten und vier rechte Winkel.",
    "ellipse": "Ellipse erkannt: Geschlossene Kurve mit zwei Halbachsen und zwei Brennpunkten.",
    "trapez": "Trapez erkannt: Viereck mit mindestens einem Paar paralleler Gegenseiten.",
    "raute": "Raute erkannt: Vier gleich lange Seiten; die Diagonalen stehen senkrecht aufeinander.",
    "würfel": "Würfel: 6 quadratische Flächen, 12 gleich lange Kanten, 8 Ecken.",
    "quader": "Quader: 6 rechteckige Flächen, 12 Kanten, 8 Ecken.",
    "kugel": "Kugel: Alle Oberflächenpunkte haben denselben Abstand vom Mittelpunkt.",
    "zylinder": "Gerader Kreiszylinder: Zwei kreisförmige Grund-/Deckflächen und ein Mantel.",
    "kegel": "Gerader Kreiskegel: Kreisförmige Grundfläche, Mantel und Spitze.",
    "pyramide": "Quadratische Pyramide: Quadratische Grundfläche und vier dreieckige Seitenflächen.",
    "parallelogramm": "Parallelogramm erkannt: Zwei Paare paralleler, gleich langer Gegenseiten.",
}
_NEGATION = re.compile(r"\b(?:kein(?:e|en|em|er|es)?|nicht|ohne)\b", re.IGNORECASE)
_QUESTION = re.compile(r"^\s*(?:was\s+ist|wie\s+sieht|wie\s+ist)\b", re.IGNORECASE)
_COMMAND = re.compile(r"^\s*(?:zeige|zeig|zeichne|male|darstelle|erstelle)\b", re.IGNORECASE)

NEW_GEOMETRY_EXAMPLES = (
    "Was ist eine Ellipse?",
    "Was ist ein Trapez?",
    "Was ist eine Raute?",
    "Was ist ein Parallelogramm?",
)

SOLID_EXAMPLES = (
    "Was ist ein Würfel?", "Was ist ein Quader?", "Was ist eine Kugel?",
    "Was ist ein Zylinder?", "Was ist ein Kegel?", "Was ist eine Pyramide?",
)

CALCULATION_EXAMPLES = (
    "Wie groß ist das Volumen eines Würfels mit einer Kantenlänge von 5 cm?",
    "Wie berechnet man die Oberfläche einer Kugel mit Radius 2,5 cm?",
    "Wie groß ist das Volumen eines Zylinders mit Radius 3 cm und Höhe 10 cm?",
    "Zeichne ein Rechteck mit Länge 8 cm und Breite 20 mm.",
    "Zeichne einen Quader mit Länge 5 cm, Breite 3 cm und Höhe 2 cm.",
)

DEFAULT_EXAMPLES = (
    "Was ist ein Kreis?",
    "Wie sieht ein Kreis aus?",
    "Zeige mir ein Dreieck",
    "Was ist ein Rechteck?",
    "Was ist ein Quadrat?",
) + NEW_GEOMETRY_EXAMPLES + SOLID_EXAMPLES


@dataclass(frozen=True)
class AssociationResult:
    text: str
    shape: str | None       # eine unterstützte Grundform oder None
    intent: str             # fragen, zeichnen, beschreiben, unbekannt
    message: str
    tokens: tuple[str, ...]
    logic_status: str = "nicht_geprüft"
    logic_property: str | None = None


def recognize_association(text: str) -> AssociationResult:
    source = " ".join(str(text).split())
    tokens = tuple(_WORD.findall(source))
    if not source:
        return AssociationResult(source, None, "unbekannt",
                                 "Bitte einen Satz eingeben.", tokens)
    shapes = [name for name, pattern in _SHAPE_REGEX.items() if pattern.search(source)]
    if len(shapes) > 1:
        return AssociationResult(source, None, "mehrdeutig",
                                 "Mehrere Formen genannt: bitte eine einzelne Form auswählen.", tokens)
    if not shapes:
        return AssociationResult(source, None, "unbekannt",
                                 "Keine bekannte geometrische Form erkannt. Unterstützt: Kreis, Dreieck, Rechteck, Quadrat, Ellipse, Trapez, Raute, Parallelogramm, Würfel, Quader, Kugel, Zylinder, Kegel, Pyramide.", tokens)
    if _NEGATION.search(source):
        return AssociationResult(source, None, "mehrdeutig",
                                 "Verneinte Formbeschreibung: keine Zeichnung erzeugt.", tokens)
    # Der Parser kennt nur klare Fragen, Befehle und einfache Beschreibungen.
    if _COMMAND.match(source):
        intent = "zeichnen"
    elif _QUESTION.match(source) or source.endswith("?"):
        intent = "fragen"
    else:
        intent = "beschreiben"
    shape = shapes[0]
    adjective = find_property_for_shape(source, shape)
    if adjective:
        logic = check_geometric_consistency(adjective, shape)
        if logic.status != "vereinbar":
            # Im Zweifel keine grafische Behauptung bei bekanntem Adjektiv:
            # 'widerspruch', 'unbekannt' und 'fehler' sind getrennte Zustände.
            return AssociationResult(source, None, intent, logic.explanation,
                                     tokens, logic.status, adjective)
        caption = logic.explanation
        # Draw a representative of the intersection of explicitly compatible
        # classes, rather than a generic figure that violates the adjective.
        original = shape
        quadrilaterals = {"rechteck", "quadrat", "trapez", "raute", "parallelogramm"}
        if shape in quadrilaterals:
            if adjective == "quadratisch":
                shape = "quadrat"
            elif adjective == "rechteckig":
                shape = "quadrat" if shape in {"raute", "quadrat"} else "rechteck"
            elif adjective == "rautenfoermig":
                shape = "quadrat" if shape in {"rechteck", "quadrat"} else "raute"
            elif adjective == "parallelogrammfoermig" and shape == "trapez":
                shape = "parallelogramm"
        elif shape == "ellipse" and adjective == "kreisfoermig":
            shape = "kreis"
        elif shape == "quader" and adjective == "wuerfelfoermig":
            shape = "würfel"
        if shape != original:
            caption = f"Passender Sonderfall: {_SHAPE_MESSAGES[shape]}"
        return AssociationResult(source, shape, intent, caption, tokens,
                                 "vereinbar", adjective)
    return AssociationResult(source, shape, intent, _SHAPE_MESSAGES[shape], tokens)
