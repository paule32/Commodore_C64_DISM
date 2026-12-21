% No default numeric values for unspecified real-world objects.
eigenschaft_antwort(Objekt, Eigenschaft, Antwort) :- eigenschaft(Objekt, Eigenschaft, Antwort).
% A numerical geometry fact can also be represented as derived text.
eigenschaft_antwort(Objekt, "winkel", "Die Winkel sind rechte Winkel (90 Grad).") :- rechte_winkel(Objekt).
