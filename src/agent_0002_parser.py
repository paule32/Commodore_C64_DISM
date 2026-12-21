# -*- coding: utf-8 -*-
"""754: partial AST; unknown or elliptical syntax is not rejected."""
from agent_0002_ast import Node, Sentence
from agent_0002_lexer import lex
from agent_0002_semantic import profile
from agent_0002_dictionary import norm

PROPERTY = {'tief':'tiefe','hoch':'hoehe','breit':'breite','lang':'laenge',
            'bodenfreiheit':'bodenfreiheit','höhe':'hoehe','tiefe':'tiefe','breite':'breite',
            'länge':'laenge','flächeninhalt':'flaecheninhalt','umfang':'umfang',
            'seiten':'seiten','winkel':'winkel'}

def parse_sentence(text, dictionary):
    ts = lex(text,dictionary)
    p = profile(text)
    props = tuple(dict.fromkeys(PROPERTY.get(norm(t.lemma),t.concept) for t in ts
                   if norm(t.lemma) in PROPERTY))
    # A property noun is not an entity. Never fabricate a missing entity.
    entities = tuple(t.concept or t.lemma for t in ts if t.pos == 'nomen'
                     and (norm(t.lemma) not in PROPERTY or p.intent=='definition') and norm(t.lemma) not in {'begriff','definition','eigenschaft','unterschied','formel'})
    if p.intent=='definition' and len(entities)==1 and len(props)==1 and any(t.pos=='nomen' and t.concept==entities[0] and norm(t.lemma) in PROPERTY for t in ts):
        props=()
    verbs = tuple(t.lemma for t in ts if t.pos == 'verb')
    intent = p.intent
    if props and entities and p.intent!='definition' and (intent in {'wie','berechnung','eigenschaften'} or any(t.lemma in {'welche','welcher','welches'} for t in ts)):
        intent = 'eigenschaft_abfragen'
    elif ts[0].lemma == 'wo':
        intent = 'ort'
    elif ts[0].lemma == 'wann':
        intent = 'zeit'
    complete = bool(verbs and entities)
    diagnostics = []
    if not verbs: diagnostics.append('Prädikat fehlt oder nicht erkannt (Ellipse möglich).')
    if not entities: diagnostics.append('Kein eindeutiger Objektbegriff erkannt.')
    if any(t.pos=='unbekannt' for t in ts): diagnostics.append('Unbekannte Wortformen vorhanden.')
    # Explicit token order is retained, no universal claim about subject/object.
    roles = {'artikel':'Artikel', **dictionary.roles}
    nodes=[]; i=0
    while i<len(ts):
        t=ts[i]
        if t.pos=='artikel':
            j=i+1
            while j<len(ts) and ts[j].pos=='adjektiv':j+=1
            if j<len(ts) and ts[j].pos=='nomen':
                noun=ts[j]; article=norm(t.lemma)
                role='Nominalgruppe'
                # Conservative, unambiguous case forms in this limited grammar.
                if noun.case=='dativ':role='Dativgruppe'
                elif noun.case=='genitiv':role='Genitivgruppe'
                elif noun.case=='nominativ':role='Subjektkandidat (Nominativ)'
                elif noun.case=='akkusativ':role='Akkusativobjektkandidat'
                nodes.append(Node(role,noun.concept,tuple(Node(roles.get(x.pos,x.pos),x.word) for x in ts[i:j+1])))
                i=j+1;continue
        nodes.append(Node(roles.get(t.pos,t.pos),t.word));i+=1
    tree = Node('Fragesatz' if ts[0].pos=='fragewort' or text.rstrip().endswith('?') else 'Satz', children=tuple(nodes))
    return Sentence(text,ts,tree,intent,entities,props,verbs,p.protected,p.negative,complete,tuple(diagnostics),p.terms)
