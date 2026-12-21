% Stage 769: numerische Geometrie, alle Maße bereits in einer gemeinsamen Einheit.
% is/2 nutzt den vorhandenen d64prolog-Resolver. Kein eval von Benutzereingaben.
geo_pi(3.141592653589793).
% Newton-Verfahren, begrenzt auf 64 Schritte; Eingabemaße werden vorher beschränkt.
geo_wurzel(X, R) :- X > 0, X >= 1, geo_newton(X, X, 64, R).
geo_wurzel(X, R) :- X > 0, X < 1, geo_newton(X, 1, 64, R).
geo_newton(X, Y, 0, Y).
geo_newton(X, Y, N, R) :- N > 0, Z is (Y+X/Y)/2, M is N - 1, geo_newton(X,Z,M,R).

berechnungsparameter(würfel, volumen, "a").
berechnungsformel(würfel, volumen, "a", "V = a³").
geometrie_berechnen(würfel, volumen, "a", [A], Ergebnis) :- A > 0, Ergebnis is A*A*A.

berechnungsparameter(würfel, oberflaeche, "a").
berechnungsformel(würfel, oberflaeche, "a", "O = 6 · a²").
geometrie_berechnen(würfel, oberflaeche, "a", [A], Ergebnis) :- A > 0, Ergebnis is 6*A*A.

berechnungsparameter(quader, volumen, "a,b,h").
berechnungsformel(quader, volumen, "a,b,h", "V = a · b · h").
geometrie_berechnen(quader, volumen, "a,b,h", [A,B,H], Ergebnis) :- A > 0, B > 0, H > 0, Ergebnis is A*B*H.

berechnungsparameter(quader, oberflaeche, "a,b,h").
berechnungsformel(quader, oberflaeche, "a,b,h", "O = 2 · (a · b + a · h + b · h)").
geometrie_berechnen(quader, oberflaeche, "a,b,h", [A,B,H], Ergebnis) :- A > 0, B > 0, H > 0, Ergebnis is 2*(A*B+A*H+B*H).

berechnungsparameter(kugel, volumen, "r").
berechnungsformel(kugel, volumen, "r", "V = 4 · π · r³ / 3").
geometrie_berechnen(kugel, volumen, "r", [Radius], Ergebnis) :- Radius > 0, geo_pi(Pi), Ergebnis is 4*Pi*Radius*Radius*Radius/3.

berechnungsparameter(kugel, oberflaeche, "r").
berechnungsformel(kugel, oberflaeche, "r", "O = 4 · π · r²").
geometrie_berechnen(kugel, oberflaeche, "r", [Radius], Ergebnis) :- Radius > 0, geo_pi(Pi), Ergebnis is 4*Pi*Radius*Radius.

berechnungsparameter(zylinder, volumen, "r,h").
berechnungsformel(zylinder, volumen, "r,h", "V = π · r² · h").
geometrie_berechnen(zylinder, volumen, "r,h", [Radius,H], Ergebnis) :- Radius > 0, H > 0, geo_pi(Pi), Ergebnis is Pi*Radius*Radius*H.

berechnungsparameter(zylinder, oberflaeche, "r,h").
berechnungsformel(zylinder, oberflaeche, "r,h", "O = 2 · π · r · (r + h)").
geometrie_berechnen(zylinder, oberflaeche, "r,h", [Radius,H], Ergebnis) :- Radius > 0, H > 0, geo_pi(Pi), Ergebnis is 2*Pi*Radius*(Radius+H).

berechnungsparameter(kegel, volumen, "r,h").
berechnungsformel(kegel, volumen, "r,h", "V = π · r² · h / 3").
geometrie_berechnen(kegel, volumen, "r,h", [Radius,H], Ergebnis) :- Radius > 0, H > 0, geo_pi(Pi), Ergebnis is Pi*Radius*Radius*H/3.

berechnungsparameter(kegel, oberflaeche, "r,s").
berechnungsformel(kegel, oberflaeche, "r,s", "O = π · r · (r + s)").
geometrie_berechnen(kegel, oberflaeche, "r,s", [Radius,S], Ergebnis) :- Radius > 0, S > 0, S > Radius, geo_pi(Pi), Ergebnis is Pi*Radius*(Radius+S).

berechnungsparameter(kegel, oberflaeche, "r,h").
berechnungsformel(kegel, oberflaeche, "r,h", "O = π · r · (r + √(r² + h²))").
geometrie_berechnen(kegel, oberflaeche, "r,h", [Radius,H], Ergebnis) :- Radius > 0, H > 0, geo_pi(Pi), X is Radius*Radius+H*H, geo_wurzel(X,S), Ergebnis is Pi*Radius*(Radius+S).

berechnungsparameter(pyramide, volumen, "G,h").
berechnungsformel(pyramide, volumen, "G,h", "V = G · h / 3").
geometrie_berechnen(pyramide, volumen, "G,h", [G,H], Ergebnis) :- G > 0, H > 0, Ergebnis is G*H/3.

berechnungsparameter(pyramide, volumen, "a,h").
berechnungsformel(pyramide, volumen, "a,h", "V = a² · h / 3").
geometrie_berechnen(pyramide, volumen, "a,h", [A,H], Ergebnis) :- A > 0, H > 0, Ergebnis is A*A*H/3.

berechnungsparameter(pyramide, oberflaeche, "G,M").
berechnungsformel(pyramide, oberflaeche, "G,M", "O = G + M").
geometrie_berechnen(pyramide, oberflaeche, "G,M", [G,M], Ergebnis) :- G > 0, M > 0, Ergebnis is G+M.

berechnungsparameter(pyramide, oberflaeche, "a,s").
berechnungsformel(pyramide, oberflaeche, "a,s", "O = a² + 2 · a · s").
geometrie_berechnen(pyramide, oberflaeche, "a,s", [A,S], Ergebnis) :- A > 0, S > 0, S > A/2, Ergebnis is A*A+2*A*S.

berechnungsparameter(pyramide, oberflaeche, "a,h").
berechnungsformel(pyramide, oberflaeche, "a,h", "O = a² + 2 · a · √(h² + (a/2)²)").
geometrie_berechnen(pyramide, oberflaeche, "a,h", [A,H], Ergebnis) :- A > 0, H > 0, X is H*H+A*A/4, geo_wurzel(X,S), Ergebnis is A*A+2*A*S.

berechnungsparameter(kreis, flaecheninhalt, "r").
berechnungsformel(kreis, flaecheninhalt, "r", "A = π · r²").
geometrie_berechnen(kreis, flaecheninhalt, "r", [Radius], Ergebnis) :- Radius > 0, geo_pi(Pi), Ergebnis is Pi*Radius*Radius.

berechnungsparameter(kreis, umfang, "r").
berechnungsformel(kreis, umfang, "r", "U = 2 · π · r").
geometrie_berechnen(kreis, umfang, "r", [Radius], Ergebnis) :- Radius > 0, geo_pi(Pi), Ergebnis is 2*Pi*Radius.

berechnungsparameter(quadrat, flaecheninhalt, "a").
berechnungsformel(quadrat, flaecheninhalt, "a", "A = a²").
geometrie_berechnen(quadrat, flaecheninhalt, "a", [A], Ergebnis) :- A > 0, Ergebnis is A*A.

berechnungsparameter(quadrat, umfang, "a").
berechnungsformel(quadrat, umfang, "a", "U = 4 · a").
geometrie_berechnen(quadrat, umfang, "a", [A], Ergebnis) :- A > 0, Ergebnis is 4*A.

berechnungsparameter(rechteck, flaecheninhalt, "a,b").
berechnungsformel(rechteck, flaecheninhalt, "a,b", "A = a · b").
geometrie_berechnen(rechteck, flaecheninhalt, "a,b", [A,B], Ergebnis) :- A > 0, B > 0, Ergebnis is A*B.

berechnungsparameter(rechteck, umfang, "a,b").
berechnungsformel(rechteck, umfang, "a,b", "U = 2 · (a + b)").
geometrie_berechnen(rechteck, umfang, "a,b", [A,B], Ergebnis) :- A > 0, B > 0, Ergebnis is 2*(A+B).

berechnungsparameter(dreieck, flaecheninhalt, "a,h").
berechnungsformel(dreieck, flaecheninhalt, "a,h", "A = a · h / 2").
geometrie_berechnen(dreieck, flaecheninhalt, "a,h", [A,H], Ergebnis) :- A > 0, H > 0, Ergebnis is A*H/2.

berechnungsparameter(dreieck, umfang, "a,b,c").
berechnungsformel(dreieck, umfang, "a,b,c", "U = a + b + c").
geometrie_berechnen(dreieck, umfang, "a,b,c", [A,B,C], Ergebnis) :- A > 0, B > 0, C > 0, A+B > C, A+C > B, B+C > A, Ergebnis is A+B+C.

berechnungsparameter(ellipse, flaecheninhalt, "a,b").
berechnungsformel(ellipse, flaecheninhalt, "a,b", "A = π · a · b").
geometrie_berechnen(ellipse, flaecheninhalt, "a,b", [A,B], Ergebnis) :- A > 0, B > 0, geo_pi(Pi), Ergebnis is Pi*A*B.

berechnungsparameter(ellipse, umfang, "a,b").
berechnungsformel(ellipse, umfang, "a,b", "U ≈ π · (3(a+b) − √((3a+b)(a+3b)))").
geometrie_berechnen(ellipse, umfang, "a,b", [A,B], Ergebnis) :- A > 0, B > 0, geo_pi(Pi), X is (3*A+B)*(A+3*B), geo_wurzel(X,S), Ergebnis is Pi*(3*(A+B)-S).

berechnungsparameter(trapez, flaecheninhalt, "a,c,h").
berechnungsformel(trapez, flaecheninhalt, "a,c,h", "A = (a + c) · h / 2").
geometrie_berechnen(trapez, flaecheninhalt, "a,c,h", [A,C,H], Ergebnis) :- A > 0, C > 0, H > 0, Ergebnis is (A+C)*H/2.

berechnungsparameter(trapez, umfang, "a,b,c,d").
berechnungsformel(trapez, umfang, "a,b,c,d", "U = a + b + c + d").
geometrie_berechnen(trapez, umfang, "a,b,c,d", [A,B,C,D], Ergebnis) :- A > 0, B > 0, C > 0, D > 0, geo_trapez(A,B,C,D), Ergebnis is A+B+C+D.

berechnungsparameter(raute, flaecheninhalt, "a,h").
berechnungsformel(raute, flaecheninhalt, "a,h", "A = a · h").
geometrie_berechnen(raute, flaecheninhalt, "a,h", [A,H], Ergebnis) :- A > 0, H > 0, H =< A, Ergebnis is A*H.

berechnungsparameter(raute, flaecheninhalt, "e,f").
berechnungsformel(raute, flaecheninhalt, "e,f", "A = e · f / 2").
geometrie_berechnen(raute, flaecheninhalt, "e,f", [E,F], Ergebnis) :- E > 0, F > 0, Ergebnis is E*F/2.

berechnungsparameter(raute, umfang, "a").
berechnungsformel(raute, umfang, "a", "U = 4 · a").
geometrie_berechnen(raute, umfang, "a", [A], Ergebnis) :- A > 0, Ergebnis is 4*A.

berechnungsparameter(parallelogramm, flaecheninhalt, "a,h").
berechnungsformel(parallelogramm, flaecheninhalt, "a,h", "A = a · h").
geometrie_berechnen(parallelogramm, flaecheninhalt, "a,h", [A,H], Ergebnis) :- A > 0, H > 0, Ergebnis is A*H.

berechnungsparameter(parallelogramm, umfang, "a,b").
berechnungsformel(parallelogramm, umfang, "a,b", "U = 2 · (a + b)").
geometrie_berechnen(parallelogramm, umfang, "a,b", [A,B], Ergebnis) :- A > 0, B > 0, Ergebnis is 2*(A+B).

% Parallele Grundseiten a,c; Schenkel b,d. Bei gleicher Basislänge
% muss ein Parallelogramm vorliegen; sonst nichtentartetes Dreieck aus
% der Längendifferenz und beiden Schenkeln.
geo_trapez(A,B,C,D) :- A >= C, A =< C, B >= D, B =< D.
geo_trapez(A,B,C,D) :- X is (A - C)*(A - C), Y is (B - D)*(B - D), Z is (B+D)*(B+D), X > Y, X < Z.
