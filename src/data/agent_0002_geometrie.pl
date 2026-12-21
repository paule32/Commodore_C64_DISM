% Agent 0002: kleine, erweiterbare Wissensbasis fuer euklidische Grundformen.
% Dokumentierte Annahme: "rund" meint idealisiert ohne Ecken, nicht
% umgangssprachlich "mit abgerundeten Ecken".
%
% Diese Datei wird neben der EXE unter data/ geladen. Ein fehlender Beweis
% bedeutet NICHT, dass eine Eigenschaft automatisch richtig ist.

form(kreis).
form(dreieck).
form(quadrat).
form(rechteck).
form(ellipse).
form(trapez).
form(raute).
form(parallelogramm).

% Eckenzahl als Atome, weil der Prolog-Resolver auch ohne Arithmetik arbeitet.
ecken(kreis, null).
ecken(dreieck, drei).
ecken(quadrat, vier).
ecken(rechteck, vier).
ecken(ellipse, null).
ecken(trapez, vier).
ecken(raute, vier).
ecken(parallelogramm, vier).

% Anforderungen der geometrischen Eigenschaft.
fordert_ecken(quadratisch, vier).
fordert_ecken(rechteckig, vier).
fordert_ecken(dreieckig, drei).
fordert_ecken(rund, null).
fordert_ecken(kreisfoermig, null).
fordert_ecken(elliptisch, null).
fordert_ecken(trapezfoermig, vier).
fordert_ecken(rautenfoermig, vier).
fordert_ecken(parallelogrammfoermig, vier).

% Explizite Unterschiede: kein NOT-as-failure erforderlich.
verschieden(null, drei).
verschieden(null, vier).
verschieden(drei, null).
verschieden(drei, vier).
verschieden(vier, null).
verschieden(vier, drei).

widerspruch(Eigenschaft, Form) :-
    ebene_form(Form),
    fordert_ecken(Eigenschaft, Erwartet),
    ecken(Form, Vorhanden),
    verschieden(Erwartet, Vorhanden).

vereinbar(Eigenschaft, Form) :-
    ebene_form(Form),
    fordert_ecken(Eigenschaft, Ecken),
    ecken(Form, Ecken).


% Stage 767: explizite Eigenschaften. "Trapez" wird inklusiv definiert
% (mindestens ein Paar paralleler Gegenseiten). Der Kreis ist eine
% spezielle Ellipse; gleich lange Halbachsen bleiben möglich.
gerade_seiten(ellipse, null).
gerade_seiten(trapez, vier).
gerade_seiten(raute, vier).
gerade_seiten(parallelogramm, vier).
halbachsen(ellipse, zwei).
brennpunkte(ellipse, zwei).
keine_ecken(ellipse).
mindestens_parallele_seitenpaare(trapez, eins).
mindestens_parallele_seitenpaare(raute, zwei).
mindestens_parallele_seitenpaare(parallelogramm, zwei).
alle_seiten_gleich_lang(raute).
gegenseiten_gleich_lang(raute).
gegenseiten_gleich_lang(parallelogramm).
gegenwinkel_gleich(raute).
gegenwinkel_gleich(parallelogramm).
diagonalen_halbieren_sich(raute).
diagonalen_halbieren_sich(parallelogramm).
diagonalen_senkrecht(raute).
diagonalen(trapez, zwei).
diagonalen(raute, zwei).
diagonalen(parallelogramm, zwei).
winkelsumme(trapez, 360).
winkelsumme(raute, 360).
winkelsumme(parallelogramm, 360).
ist_ein(kreis, ellipse).
ist_ein(parallelogramm, trapez).
ist_ein(raute, parallelogramm).
ist_ein(rechteck, parallelogramm).
ist_ein(quadrat, raute).
ist_ein(quadrat, rechteck).

% Stage 768: Trennung ebener Figuren und räumlicher Körper.
ebene_form(kreis).
dimension(kreis, 2).
ebene_form(dreieck).
dimension(dreieck, 2).
ebene_form(quadrat).
dimension(quadrat, 2).
ebene_form(rechteck).
dimension(rechteck, 2).
ebene_form(ellipse).
dimension(ellipse, 2).
ebene_form(trapez).
dimension(trapez, 2).
ebene_form(raute).
dimension(raute, 2).
ebene_form(parallelogramm).
dimension(parallelogramm, 2).
form(würfel).
koerper(würfel).
dimension(würfel, 3).
koerperklasse(würfel, quader).
ecken(würfel, acht).
kanten(würfel, zwoelf).
flaechen(würfel, sechs).
form(quader).
koerper(quader).
dimension(quader, 3).
koerperklasse(quader, quader).
ecken(quader, acht).
kanten(quader, zwoelf).
flaechen(quader, sechs).
form(kugel).
koerper(kugel).
dimension(kugel, 3).
koerperklasse(kugel, kugel).
ecken(kugel, null).
kanten(kugel, null).
flaechen(kugel, eins).
form(zylinder).
koerper(zylinder).
dimension(zylinder, 3).
koerperklasse(zylinder, zylinder).
ecken(zylinder, null).
kanten(zylinder, zwei).
flaechen(zylinder, drei).
form(kegel).
koerper(kegel).
dimension(kegel, 3).
koerperklasse(kegel, kegel).
ecken(kegel, eins).
kanten(kegel, eins).
flaechen(kegel, zwei).
form(pyramide).
koerper(pyramide).
dimension(pyramide, 3).
koerperklasse(pyramide, pyramide).

% Die Illustration ist eine gerade quadratische Pyramide.
% Die allgemeine n-eckige Pyramide hat n+1 Ecken, 2n Kanten, n+1 Flächen.
modell(pyramide, quadratische_pyramide).
ecken(quadratische_pyramide, fuenf).
kanten(quadratische_pyramide, acht).
flaechen(quadratische_pyramide, fuenf).
ecken(pyramide, Anzahl) :- modell(pyramide, Modell), ecken(Modell, Anzahl).
kanten(pyramide, Anzahl) :- modell(pyramide, Modell), kanten(Modell, Anzahl).
flaechen(pyramide, Anzahl) :- modell(pyramide, Modell), flaechen(Modell, Anzahl).
ist_ein(würfel, quader).
alle_kanten_gleich_lang(würfel).
rechteckige_flaechen(quader, sechs).
quadratische_flaechen(würfel, sechs).
kreisflaechen(zylinder, zwei).
kreisflaechen(kegel, eins).
spitzen(kegel, eins).
spitzen(quadratische_pyramide, eins).
keine_ecken(kugel).
keine_ecken(zylinder).
koerperattribut(wuerfelfoermig, quader).
koerperattribut(quaderfoermig, quader).
koerperattribut(kugelfoermig, kugel).
koerperattribut(zylinderfoermig, zylinder).
koerperattribut(kegelfoermig, kegel).
koerperattribut(pyramidenfoermig, pyramide).
verschiedene_koerperklassen(quader, kugel).
verschiedene_koerperklassen(quader, zylinder).
verschiedene_koerperklassen(quader, kegel).
verschiedene_koerperklassen(quader, pyramide).
verschiedene_koerperklassen(kugel, quader).
verschiedene_koerperklassen(kugel, zylinder).
verschiedene_koerperklassen(kugel, kegel).
verschiedene_koerperklassen(kugel, pyramide).
verschiedene_koerperklassen(zylinder, quader).
verschiedene_koerperklassen(zylinder, kugel).
verschiedene_koerperklassen(zylinder, kegel).
verschiedene_koerperklassen(zylinder, pyramide).
verschiedene_koerperklassen(kegel, quader).
verschiedene_koerperklassen(kegel, kugel).
verschiedene_koerperklassen(kegel, zylinder).
verschiedene_koerperklassen(kegel, pyramide).
verschiedene_koerperklassen(pyramide, quader).
verschiedene_koerperklassen(pyramide, kugel).
verschiedene_koerperklassen(pyramide, zylinder).
verschiedene_koerperklassen(pyramide, kegel).

widerspruch(Eigenschaft, Form) :-
    koerperattribut(Eigenschaft, Erwartet),
    koerperklasse(Form, Vorhanden),
    verschiedene_koerperklassen(Erwartet, Vorhanden).
widerspruch(Eigenschaft, Form) :-
    koerperattribut(Eigenschaft, Klasse),
    ebene_form(Form).
vereinbar(Eigenschaft, Form) :-
    koerperattribut(Eigenschaft, Klasse),
    koerperklasse(Form, Klasse).
vereinbar(quadratisch, pyramide).
vereinbar(rund, kugel).
vereinbar(rund, zylinder).
widerspruch(rund, würfel).
widerspruch(rund, quader).
widerspruch(rund, pyramide).

% Formeln als direkt abfragbare Prolog-Fakten (Symbolausdrücke, keine
% Auswertung freier Benutzereingaben). Vollständige Erläuterungen: solids.pl.
volumenformel(würfel, "a^3").
oberflaechenformel(würfel, "6*a^2").
volumenformel(quader, "a*b*h").
oberflaechenformel(quader, "2*(a*b+a*h+b*h)").
volumenformel(kugel, "4*pi*r^3/3").
oberflaechenformel(kugel, "4*pi*r^2").
volumenformel(zylinder, "pi*r^2*h").
oberflaechenformel(zylinder, "2*pi*r^2+2*pi*r*h").
volumenformel(kegel, "pi*r^2*h/3").
oberflaechenformel(kegel, "pi*r^2+pi*r*s").
mantellinienformel(kegel, "sqrt(r^2+h^2)").
volumenformel(pyramide, "G*h/3").
oberflaechenformel(pyramide, "G+M").
volumenformel(quadratische_pyramide, "a^2*h/3").
oberflaechenformel(quadratische_pyramide, "a^2+2*a*s").
seitenhoehenformel(quadratische_pyramide, "sqrt(h^2+(a/2)^2)").
