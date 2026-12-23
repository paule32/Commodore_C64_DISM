# Stage 821 – Assoziativgesetz Addition

Stage 821 enthält das vollständige Projekt aus Stage 820. Nach dem Entpacken
wie bisher mit `python d64_dism.py` starten. Im Mathematik-Dock unter **Fakten →
Grundwissen → Mathematik → Algebra → Assoziativgesetz Addition** die Übersicht
oder einen Unterknoten auswählen.

Die bisherige Grundformel bleibt auf der Einstiegsseite erhalten. Die Übersicht,
sechs Themeneinführungen und 31 Detailseiten ergeben 38 Lernseiten. Jede Seite
enthält eine Definition, eine Formel, ein Beispiel mit Rechenweg und eine
Erläuterung.

| Themenbereich | Detailseiten | Auswahl |
| --- | ---: | --- |
| Grundlagen und Klammern | 5 | Rechenbäume, Zahlenstrahl und fünf Klammerungen mit vier Summanden |
| Zahlenbereiche | 6 | Natürliche und ganze Zahlen, Brüche, Dezimalzahlen, reelle und komplexe Zahlen |
| Geschickt rechnen | 5 | Ergänzen, Gegenzahlen, Teilsummen, Unterschied zum Vertauschen |
| Terme und Summen | 5 | Konstanten, gleichartige Terme, Polynome, Funktionen und Summenzeichen |
| Weitere Anwendungen | 5 | Vektoren, Matrizen, Uhrzeiten, Restklassen und XOR |
| Grenzen und Fehlerquellen | 5 | Subtraktion, Minusklammern, gemischte Rechenarten, Rundung und Python-Float |

## Beispiele zum Nachvollziehen

- Unter **Grundlagen und Klammern → Rechenbäume** bleiben die Summanden
  2, 3 und 5 in beiden Bäumen in derselben Reihenfolge. Die Zwischensummen
  sind 5 und 8, beide Endwerte sind 10.
- Unter **Weitere Anwendungen → Vektoraddition** führen zwei verschiedene
  Zwischenpunkte zum gemeinsamen Endpunkt (6, 2).
- Unter **Grenzen und Fehlerquellen → Gleitkommaaddition in Python** zeigen
  zwei ausführbare Ausdrücke, warum bei begrenzter Genauigkeit die Klammerung
  das Ergebnis verändern kann. Die exakte Ganzzahlrechnung ergibt in beiden
  Fällen 1.

## Implementierung und Prüfung

`knowledge_tree.py` behält den Schlüssel `law_associative_add` und die Position
im Faktenbaum bei. `associative_addition_facts.py` enthält die Lernseiten, zehn
Tabellen und drei SVG-Grafiken. Die Webansicht lädt MathJax lokal. Im
QTextBrowser sind die Formeln als Text und die zugehörigen Tabellen verfügbar.

Die zehn neuen Tests lassen sich mit `python -m unittest test_stage821` ausführen.
Die 279 Tests der Stages 776–821 liefen erfolgreich. Der lokale MathJax-Parser
verarbeitete 76 Ausdrücke. Ein isolierter Linux-Qt5-Test prüfte die Navigation
im hellen und dunklen Modus mit QTextBrowser. Die Grafiken wurden mit QtSvg
geprüft. Die vollständige Windows-IDE und die visuelle MathJax-Ausgabe in
QWebEngineView wurden hier nicht getestet.
