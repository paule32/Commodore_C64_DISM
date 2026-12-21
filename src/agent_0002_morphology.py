# -*- coding: utf-8 -*-
"""753: lexicon-first German morphology with conservative fallback."""
from dataclasses import replace
from agent_0001_core import _category
from agent_0002_dictionary import Entry, norm, unknown_id
from agent_0002_semantic import canonical
from agent_0002_logic import SHAPE_PATTERNS

FALLBACK = {'Fragewort':'fragewort','Artikel':'artikel','Pronomen':'pronomen',
            'Präposition':'praeposition','Verb':'verb','Nomen / Wort':'nomen','Satzzeichen':'zeichen'}

def classify(word, dictionary):
    e = dictionary.get(word)
    if e:
        return replace(e, word=word)
    low = norm(word)
    base = canonical(low)
    e = dictionary.get(base)
    if e:
        # Known synonym/word form, but no invented morphological attributes.
        return Entry(unknown_id(low,e.pos),word,e.lemma,e.pos,concept=e.concept or e.lemma)
    # Missing geometric nouns (e.g. raute) are known from the explicit
    # geometry lexicon, using the existing collision-free fallback ID space.
    # No persistent dictionary entry or existing word ID is changed.
    if base in SHAPE_PATTERNS:
        return Entry(unknown_id(low,'nomen'),word,base,'nomen',concept=base)
    pos = 'zahl' if word.isdigit() else FALLBACK.get(_category(word),'unbekannt')
    return Entry(unknown_id(low,pos),word,low,pos,concept=base)


def annotate(tokens):
    """Infer case only for unambiguous article/noun combinations.

    This is not a full morphological disambiguator; ambiguous forms stay empty.
    """
    result=list(tokens)
    for i,article in enumerate(tokens):
        if article.pos!='artikel':continue
        j=i+1
        while j<len(tokens) and tokens[j].pos=='adjektiv':j+=1
        if j>=len(tokens) or tokens[j].pos!='nomen':continue
        noun=tokens[j];a=norm(article.lemma);case=''
        if a=='dem':case='dativ'
        elif a=='des':case='genitiv'
        elif a=='den' and noun.number=='plural':case='dativ'
        elif noun.genus=='maskulin' and noun.number=='singular':
            if a=='der':case='nominativ'
            elif a in {'den','einen'}:case='akkusativ'
            elif a=='einem':case='dativ'
            elif a=='eines':case='genitiv'
            elif a=='ein':case='nominativ'
        if case:
            for k in range(i,j+1):
                result[k]=replace(result[k],case=case)
    return tuple(result)
