from dataclasses import dataclass

@dataclass(frozen=True)
class Node:
    role: str
    value: str = ''
    children: tuple = ()

@dataclass(frozen=True)
class Sentence:
    text: str
    tokens: tuple
    tree: Node
    intent: str
    entities: tuple
    properties: tuple
    verbs: tuple
    protected: tuple
    negative: tuple
    complete: bool
    diagnostics: tuple
    terms: tuple
