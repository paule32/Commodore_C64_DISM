% Stage 767: gemeinsames geometrisches Sachwissen der Mathematik-Kategorien.
% Lokale Fakten und trainierte Antworten haben Vorrang. Keine numerischen
% Maße werden angenommen; Formeln beziehen sich auf die ideale ebene Figur.
definition("ellipse", "Eine Ellipse ist eine geschlossene ebene Kurve. Die Summe der Abstände jedes Kurvenpunktes zu ihren beiden Brennpunkten ist konstant. Sie hat keine Ecken. Ein Kreis ist eine spezielle Ellipse mit gleich langen Halbachsen.").
definition("trapez", "Ein Trapez ist ein Viereck mit mindestens einem Paar paralleler Gegenseiten. Bei dieser inklusiven Definition sind auch Parallelogramme Trapeze.").
definition("raute", "Eine Raute ist ein Viereck mit vier gleich langen Seiten. Die Gegenseiten sind parallel; die Diagonalen halbieren sich und stehen senkrecht aufeinander. Das Quadrat ist eine besondere Raute.").
definition("parallelogramm", "Ein Parallelogramm ist ein Viereck mit zwei Paaren paralleler Gegenseiten. Jeweils gegenüberliegende Seiten sind gleich lang, die gegenüberliegenden Winkel sind gleich groß. Die Diagonalen halbieren sich.").
eigenschaft("ellipse","eigenschaften","Keine Ecken oder geraden Seiten, zwei Hauptachsen und zwei Brennpunkte; die Brennpunkte fallen beim Kreis zusammen.").
eigenschaft("ellipse","ecken","Eine Ellipse hat keine Ecken (0).").
eigenschaft("ellipse","seiten","Eine Ellipse hat keine geraden Seiten (0).").
eigenschaft("ellipse","halbachsen","Eine Ellipse hat zwei Halbachsenlängen a und b; ihre beiden Hauptachsen stehen senkrecht aufeinander.").
eigenschaft("ellipse","brennpunkte","Eine Ellipse hat zwei Brennpunkte; beim Kreis fallen beide zusammen.").
eigenschaft("ellipse","symmetrieachsen","Eine nichtkreisförmige Ellipse hat zwei Symmetrieachsen; ein Kreis hat unendlich viele.").
eigenschaft("ellipse","diagonalen","Eine Ellipse besitzt keine Diagonalen im Sinne eines Vielecks.").
eigenschaft("ellipse","flaecheninhalt","A = π · a · b, wobei a und b die Halbachsenlängen sind.").
eigenschaft("ellipse","umfang","Näherungsformel nach Ramanujan: U ≈ π · (3(a+b) − √((3a+b)(a+3b))). a und b sind die Halbachsenlängen.").
eigenschaft("trapez","eigenschaften","Vier Ecken, vier Seiten, mindestens ein Paar paralleler Gegenseiten und eine Innenwinkelsumme von 360°.").
eigenschaft("trapez","ecken","Ein Trapez hat vier Ecken.").
eigenschaft("trapez","seiten","Ein Trapez hat vier Seiten; mindestens ein Paar gegenüberliegender Seiten ist parallel.").
eigenschaft("trapez","parallelitaet","Ein Trapez besitzt mindestens ein Paar paralleler Gegenseiten.").
eigenschaft("trapez","diagonalen","Ein Trapez hat zwei Diagonalen. Sie sind im Allgemeinen weder gleich lang noch halbieren sie sich gegenseitig.").
eigenschaft("trapez","winkel","Die Innenwinkel an einer nichtparallelen Verbindungsseite ergänzen sich zu 180°. Insgesamt beträgt die Winkelsumme 360°.").
eigenschaft("trapez","winkelsumme","Die Innenwinkelsumme beträgt 360°.").
eigenschaft("trapez","symmetrieachsen","Ein allgemeines Trapez hat keine Symmetrieachse. Ein achsensymmetrisches Trapez hat mindestens eine.").
eigenschaft("trapez","flaecheninhalt","A = (a + c) · h / 2. a und c sind die parallelen Seiten, h ist ihr senkrechter Abstand.").
eigenschaft("trapez","umfang","U = a + b + c + d.").
eigenschaft("raute","eigenschaften","Vier gleich lange Seiten, zwei Paare paralleler Gegenseiten, gleich große Gegenwinkel und senkrechte, sich halbierende Diagonalen.").
eigenschaft("raute","ecken","Eine Raute hat vier Ecken.").
eigenschaft("raute","seiten","Eine Raute hat vier gleich lange Seiten.").
eigenschaft("raute","parallelitaet","Eine Raute hat zwei Paare paralleler Gegenseiten.").
eigenschaft("raute","diagonalen","Eine Raute hat zwei Diagonalen, die sich gegenseitig halbieren und senkrecht schneiden.").
eigenschaft("raute","winkel","Gegenwinkel sind gleich groß, benachbarte Winkel ergeben zusammen 180°.").
eigenschaft("raute","winkelsumme","Die Innenwinkelsumme beträgt 360°.").
eigenschaft("raute","symmetrieachsen","Eine Raute hat zwei diagonale Symmetrieachsen; ein Quadrat hat vier.").
eigenschaft("raute","flaecheninhalt","A = a · h oder A = e · f / 2; e und f sind die Diagonalenlängen.").
eigenschaft("raute","umfang","U = 4 · a.").
eigenschaft("parallelogramm","eigenschaften","Vier Ecken, zwei Paare paralleler und gleich langer Gegenseiten, gleiche Gegenwinkel und sich gegenseitig halbierende Diagonalen.").
eigenschaft("parallelogramm","ecken","Ein Parallelogramm hat vier Ecken.").
eigenschaft("parallelogramm","seiten","Ein Parallelogramm hat vier Seiten; die Gegenseiten sind gleich lang.").
eigenschaft("parallelogramm","parallelitaet","Ein Parallelogramm hat zwei Paare paralleler Gegenseiten.").
eigenschaft("parallelogramm","diagonalen","Ein Parallelogramm hat zwei Diagonalen, die sich gegenseitig halbieren.").
eigenschaft("parallelogramm","winkel","Gegenwinkel sind gleich groß, benachbarte Winkel ergeben zusammen 180°.").
eigenschaft("parallelogramm","winkelsumme","Die Innenwinkelsumme beträgt 360°.").
eigenschaft("parallelogramm","symmetrieachsen","Ein allgemeines Parallelogramm hat keine Symmetrieachse, aber ein Symmetriezentrum. Rechtecke, Rauten und Quadrate sind Sonderfälle.").
eigenschaft("parallelogramm","flaecheninhalt","A = a · h_a, wobei h_a die senkrechte Höhe zur Grundseite a ist.").
eigenschaft("parallelogramm","umfang","U = 2 · (a + b).").
