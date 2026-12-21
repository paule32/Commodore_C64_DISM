% Agent 0002: interner Kategorie-Hauptcode.
% lade_datei/1 ist die deklarative Dateiliste fuer den Python-Loader.
% Der Loader oeffnet nur lokale, automatisch erzeugte Wissensdateien.
lade_datei("wissen_*.pl").

% Der Schluessel ist die vollstaendige normalisierte Tokenfolge der Frage.
% Gewichte sind Hundertstel, damit die Schwelle exakt geprueft wird.
gewichtssumme([], 0).
gewichtssumme([Kopf|Rest], Summe) :-
    gewichtssumme(Rest, Teil),
    Summe is Kopf + Teil.

antwort(Schluessel, Antwort) :-
    training(Schluessel, Antwort, Gewichte),
    gewichtssumme(Gewichte, Summe),
    Summe >= 100.
