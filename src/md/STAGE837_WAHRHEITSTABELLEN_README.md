# Stage 837 · Wahrheits-Tabellen

Die vollständige Stage 837 baut auf Stage 836 auf. Das Startskript bleibt `d64_dism.py`.

Im Mathematik-Dock unter **Fakten → Grundwissen → Informatik → Boolesche Algebra → Wahrheits-Tabellen** öffnet sich die Gesamtübersicht. Über die sieben Gruppen lassen sich die Funktionen vergleichen. Jede Gruppe zeigt die Wahrheitsvektoren und ein ausgearbeitetes Beispiel. Die 36 Einzelseiten enthalten Definition, Formel, Beispiel und sämtliche Belegungen.

| Gruppe | Tabellen |
| --- | ---: |
| Grundverknüpfungen | 4 |
| Weitere Gatter | 4 |
| Implikation und Ausschluss | 4 |
| Einzeleingänge und Konstanten | 6 |
| Drei Eingänge und Parität | 6 |
| Anzahl und Vergleich | 6 |
| Auswahl und Arithmetik | 6 |

## Beispiel zum Ausprobieren

Öffne **Drei Eingänge und Parität → Ungerade Parität**. Bei 111 ist der Ausgang 1. Schalte C auf 0, dann zeigt die markierte Zeile 110 den Ausgang 0. Mit „Beispiel zurücksetzen“ gelangst du wieder zu 111. Vergleiche anschließend unter **Anzahl und Vergleich → Genau eine Eins** dieselbe Belegung 111. Dort ist der Ausgang 0, weil drei Eingänge aktiv sind.

Die Nummer jeder Zeile ist der Dezimalwert der Eingabe mit A als höchstwertigem Bit. Die DNF entsteht aus allen Einszeilen, die KNF aus allen Nullzeilen. Beim Volladdierer und Vollsubtrahierer zeigt die Tabelle beide Ausgänge. Die Normalformen beziehen sich auf den im Seitentitel gewählten Ausgang Y.

Die Webansicht verwendet die lokalen MathJax-Dateien und die vorhandenen Schalter. In der Textansicht bleiben die Formeln, Beispiele, Tabellen und Normalformen ohne JavaScript lesbar.

## Prüfung

Im Projektordner prüft der folgende Befehl den Tabellenbestand, die Navigation, die Formeln und die Textdarstellung ohne Qt.

~~~sh
python -m unittest test_stage791 test_stage836 test_stage837
~~~
