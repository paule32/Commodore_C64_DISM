% Agent 0002: automatisch erzeugte Trainingsdaten.
trainingsfrage("Wie tief liegt das Auto?").
training("wie tief liegt das auto", "Die Frage allein legt keine messbare Tiefe fest. Gemeint sein kann die Bodenfreiheit, die Lage relativ zu einem Bezugspunkt oder die Tiefe einer Grube. Bitte Fahrzeug und Bezugspunkt angeben. Ohne diese Angaben lässt sich kein konkreter Messwert ableiten.", gewichte5(0, 100000, 0, 0, 100000, 0)).
antwort("wie tief liegt das auto", Antwort) :- training("wie tief liegt das auto", Antwort, gewichte5(W0, W1, W2, W3, W4, W5)), Summe is ((W0+(W1+W2))+(W3+(W4+W5))), Summe >= 100000.
tokengewicht("wie tief liegt das auto", 1, "Wie", 0.00000).
tokengewicht("wie tief liegt das auto", 2, "tief", 1.00000).
tokengewicht("wie tief liegt das auto", 3, "liegt", 0.00000).
tokengewicht("wie tief liegt das auto", 4, "das", 0.00000).
tokengewicht("wie tief liegt das auto", 5, "Auto", 1.00000).
tokengewicht("wie tief liegt das auto", 6, "?", 0.00000).
