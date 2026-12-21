% Explicit synonym relationships; no automatic equivalence of related words.
synonym("auto", "pkw").
synonym("auto", "automobil").
synonym("arbeitsspeicher", "ram").
synonym("prozessor", "cpu").
gleichbedeutend(A, B) :- synonym(A, B).
gleichbedeutend(A, B) :- synonym(B, A).
ist_ein("auto", "fahrzeug").
ist_ein("apfel", "obst").
ist_ein("quadrat", "rechteck").
ist_ein("rechteck", "viereck").
