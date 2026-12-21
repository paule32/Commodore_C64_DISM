% Stage 768: ideale räumliche Körper, deutschsprachige Antworten.
% Zylinder/Kegel: gerade Kreiskörper. Pyramide: allgemeine Formel; Illustration
% und konkrete Zählwerte für das Modell einer geraden quadratischen Pyramide.
definition("würfel", "Ein Würfel ist ein geometrischer Körper mit sechs gleich großen quadratischen Flächen, zwölf gleich langen Kanten und acht Ecken. Er ist ein besonderer Quader.").
definition("quader", "Ein Quader ist ein geometrischer Körper mit sechs rechteckigen Flächen, zwölf Kanten und acht Ecken. Gegenüberliegende Flächen sind gleich groß und parallel; alle Flächen treffen rechtwinklig aufeinander, sofern sie benachbart sind.").
definition("kugel", "Eine Kugel ist ein dreidimensionaler Körper, dessen Randpunkte alle denselben Abstand r vom Mittelpunkt besitzen. Ihre Oberfläche ist gekrümmt; sie hat keine Ecken und keine Kanten.").
definition("zylinder", "Ein gerader Kreiszylinder ist ein Körper mit zwei parallelen, gleich großen kreisförmigen Grund- und Deckflächen, die durch einen gekrümmten Mantel verbunden sind.").
definition("kegel", "Ein gerader Kreiskegel ist ein Körper mit kreisförmiger Grundfläche und einer Spitze senkrecht über dem Kreismittelpunkt. Der Mantel verbindet die Grundfläche mit der Spitze.").
definition("pyramide", "Eine Pyramide ist ein Körper mit einer Vieleck-Grundfläche und dreieckigen Seitenflächen, die in einer gemeinsamen Spitze zusammentreffen. Die Zeichnung zeigt eine gerade Pyramide mit quadratischer Grundfläche.").

eigenschaft("würfel","eigenschaften","6 kongruente quadratische Flächen, 12 gleich lange Kanten, 8 Ecken. Alle benachbarten Flächen stehen senkrecht aufeinander.").
eigenschaft("würfel","ecken","Ein Würfel hat 8 Ecken.").
eigenschaft("würfel","kanten","Ein Würfel hat 12 gleich lange Kanten.").
eigenschaft("würfel","flaechen","Ein Würfel hat 6 quadratische Flächen.").
eigenschaft("würfel","grundflaeche","G = a². a ist die Kantenlänge.").
eigenschaft("würfel","mantelflaeche","M = 4 · a².").
eigenschaft("würfel","volumen","V = a³. a ist die Kantenlänge.").
eigenschaft("würfel","oberflaeche","O = 6 · a². a ist die Kantenlänge.").
eigenschaft("würfel","diagonalen","Die 4 Raumdiagonalen haben die Länge d = a · √3. Eine Flächendiagonale hat die Länge a · √2.").

eigenschaft("quader","eigenschaften","6 rechteckige Flächen, 12 Kanten, 8 Ecken. Gegenüberliegende Flächen sind parallel und gleich groß.").
eigenschaft("quader","ecken","Ein Quader hat 8 Ecken.").
eigenschaft("quader","kanten","Ein Quader hat 12 Kanten; jeweils vier sind gleich lang.").
eigenschaft("quader","flaechen","Ein Quader hat 6 rechteckige Flächen.").
eigenschaft("quader","grundflaeche","G = a · b. a und b sind Länge und Breite.").
eigenschaft("quader","mantelflaeche","M = 2 · h · (a + b).").
eigenschaft("quader","volumen","V = a · b · h. a, b und h sind Länge, Breite und Höhe.").
eigenschaft("quader","oberflaeche","O = 2 · (a · b + a · h + b · h).").
eigenschaft("quader","diagonalen","Die 4 Raumdiagonalen haben die Länge d = √(a² + b² + h²).").

eigenschaft("kugel","eigenschaften","Eine geschlossene gekrümmte Oberfläche, keine Ecken, keine Kanten. Radius r; Durchmesser d = 2 · r.").
eigenschaft("kugel","ecken","Eine Kugel hat 0 Ecken.").
eigenschaft("kugel","kanten","Eine Kugel hat 0 Kanten.").
eigenschaft("kugel","flaechen","Eine Kugel hat eine zusammenhängende gekrümmte Oberfläche.").
eigenschaft("kugel","volumen","V = (4/3) · π · r³. r ist der Radius.").
eigenschaft("kugel","oberflaeche","O = 4 · π · r². r ist der Radius.").
eigenschaft("kugel","radius","r = d / 2.").
eigenschaft("kugel","durchmesser","d = 2 · r.").

eigenschaft("zylinder","eigenschaften","Beim geraden Kreiszylinder: zwei gleich große parallele Kreisflächen und ein gekrümmter Mantel; keine Ecken, zwei kreisförmige Randkanten.").
eigenschaft("zylinder","ecken","Ein Kreiszylinder hat 0 Ecken.").
eigenschaft("zylinder","kanten","Ein Kreiszylinder hat 2 kreisförmige Randkanten.").
eigenschaft("zylinder","flaechen","Ein Kreiszylinder hat 3 Flächen: zwei ebene Kreisflächen und einen gekrümmten Mantel.").
eigenschaft("zylinder","grundflaeche","G = π · r².").
eigenschaft("zylinder","mantelflaeche","M = 2 · π · r · h.").
eigenschaft("zylinder","volumen","V = π · r² · h = G · h. r ist der Radius, h die Höhe.").
eigenschaft("zylinder","oberflaeche","O = 2 · π · r² + 2 · π · r · h = 2 · G + M.").
eigenschaft("zylinder","durchmesser","d = 2 · r (Grundkreis).").

eigenschaft("kegel","eigenschaften","Gerader Kreiskegel: eine Spitze, eine kreisförmige Randkante, eine ebene Kreisfläche und ein gekrümmter Mantel. Mantellinie s = √(r² + h²).").
eigenschaft("kegel","ecken","Ein Kreiskegel hat 1 Spitze.").
eigenschaft("kegel","kanten","Ein Kreiskegel hat 1 kreisförmige Randkante.").
eigenschaft("kegel","flaechen","Ein Kreiskegel hat 2 Flächen: Grundfläche und Mantel.").
eigenschaft("kegel","grundflaeche","G = π · r².").
eigenschaft("kegel","mantelflaeche","M = π · r · s. Beim geraden Kreiskegel ist s = √(r² + h²) die Mantellinie.").
eigenschaft("kegel","volumen","V = (1/3) · π · r² · h = G · h / 3.").
eigenschaft("kegel","oberflaeche","O = π · r² + π · r · s = G + M. Beim geraden Kreiskegel gilt s = √(r² + h²).").
eigenschaft("kegel","durchmesser","d = 2 · r (Grundkreis).").

eigenschaft("pyramide","eigenschaften","Bei einer n-eckigen Grundfläche: n+1 Ecken, 2n Kanten und n+1 Flächen. Bei der dargestellten quadratischen Pyramide: 5 Ecken, 8 Kanten, 5 Flächen.").
eigenschaft("pyramide","ecken","Eine quadratische Pyramide hat 5 Ecken; allgemein n+1 bei n Grundflächenecken.").
eigenschaft("pyramide","kanten","Eine quadratische Pyramide hat 8 Kanten; allgemein 2n bei n Grundflächenecken.").
eigenschaft("pyramide","flaechen","Eine quadratische Pyramide hat 5 Flächen; allgemein n+1 bei n Grundflächenecken.").
eigenschaft("pyramide","seitenflaechen","Bei einer n-eckigen Grundfläche hat die Pyramide n dreieckige Seitenflächen; im quadratischen Fall 4.").
eigenschaft("pyramide","grundflaeche","G ist die Fläche des Grundvielecks. Für eine quadratische Pyramide gilt G = a².").
eigenschaft("pyramide","mantelflaeche","M ist die Summe der dreieckigen Seitenflächen. Für eine gerade quadratische Pyramide gilt M = 2 · a · s mit Seitenhöhe s = √(h² + (a/2)²).").
eigenschaft("pyramide","volumen","V = G · h / 3. Für eine quadratische Grundfläche: V = a² · h / 3.").
eigenschaft("pyramide","oberflaeche","O = G + M. Für eine gerade quadratische Pyramide gilt O = a² + 2 · a · s, mit Seitenhöhe s = √(h² + (a/2)²).").
