"""752/753: shared Stage-751 tokenizer and lexical analysis."""
from agent_0002_training import tokens, normalize_text
from agent_0002_morphology import classify, annotate

def lex(text, dictionary):
    return annotate(tuple(classify(w,dictionary) for w in tokens(normalize_text(text))))
