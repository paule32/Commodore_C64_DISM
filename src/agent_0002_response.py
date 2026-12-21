from dataclasses import dataclass

@dataclass(frozen=True)
class Decision:
    answers: tuple = ()
    question: str = ''
    score: float = 0.
    mode: str = 'keine'
    detail: str = ''
    measures: object = None
