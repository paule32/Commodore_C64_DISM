% Agent 0002: automatisch erzeugte Trainingsdaten.
trainingsfrage("Was ist ein Rechteck?").
training("was ist ein rechteck", "Ein Rechteck ist ein Viereck mit vier rechten Winkeln (je 90°). Gegenüberliegende Seiten sind parallel und gleich lang. Ein Quadrat ist ein besonderes Rechteck, bei dem alle vier Seiten gleich lang sind. Der Flächeninhalt ist A = Länge × Breite, der Umfang U = 2 × (Länge + Breite).", [25, 25, 10, 100, 0]).
tokengewicht("was ist ein rechteck", 1, "Was", 0.25).
tokengewicht("was ist ein rechteck", 2, "ist", 0.25).
tokengewicht("was ist ein rechteck", 3, "ein", 0.10).
tokengewicht("was ist ein rechteck", 4, "Rechteck", 1.00).
tokengewicht("was ist ein rechteck", 5, "?", 0.00).
