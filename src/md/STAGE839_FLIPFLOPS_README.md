# Stage 839 · Flip-Flops

Diese vollständige Stage baut auf Stage 838 auf. Das Startskript bleibt `d64_dism.py`.

Öffne im Mathematik-Dock **Fakten → Grundwissen → Technik → Flip-Flops**. Die bisherige Übersicht vergleicht weiterhin die vier Grundtypen mit Schaltzeichen und Tabellen. Im Baum stehen sieben Gruppen mit 28 Einzelseiten zur Auswahl.

| Gruppe | Unterknoten |
| --- | --- |
| Grundtypen | RS, JK, D, T |
| Latches und Pegelsteuerung | RS aus NOR, RS aus NAND, RS mit Freigabe, transparentes D-Latch |
| Takt und Freigabe | Fallende Flanke bei D und JK, D mit Taktfreigabe, Master-Slave |
| Setzen und Rücksetzen | Synchroner Reset, asynchroner Reset, Preset, Preset und Clear |
| Umwandlung von Flip-Flops | JK als D, JK als T, D als T, D als JK |
| Anwendungen | Frequenzteiler, Umschalter, Fehlerspeicher, serielle Paritätsprüfung |
| Zeitbedingungen | Setup-Zeit, Hold-Zeit, Clock-to-Q-Zeit, maximale Taktfrequenz |

## Einen Zustandswechsel ausprobieren

Öffne **Grundtypen → JK-Flip-Flop**. Im Beispiel sind J, K und der Startwert Q jeweils 1. F = 1 bedeutet, dass der Schritt eine aktive Taktflanke enthält. F ist ein Ereignis und gibt keinen dauerhaften Taktpegel an.

1. Wähle **Schritt ausführen**. Der Ausgang wechselt auf 0.
2. Führe einen zweiten Schritt aus. Der Ausgang wechselt auf 1 zurück.
3. Schalte F auf 0. Bei weiteren Schritten bleibt Q erhalten.
4. Über **Beispiel zurücksetzen** stellst du die Anfangsbelegung wieder her.

Die Schalter ändern zunächst die Vorschau. Die markierte Tabellenzeile zeigt den aktuellen und den nächsten Zustand. Ein Klick auf Q setzt einen neuen Startwert und beginnt den Verlauf von vorn. Unzulässige Kombinationen sperren den Schritt, bis du die Eingaben änderst.

## Grenzen des Modells

Die Beispielfolge zeigt diskrete Schritte mit ihren Eingaben und dem gespeicherten Wert nach dem Schritt. Die Spalten sind keine physikalischen Zeitintervalle. Bei Latches wertet jeder Schritt die anliegenden Pegel aus. Asynchrone Eingänge wirken auch bei F = 0. Das Modell bildet weder analoge Übergänge noch Metastabilität nach. Die vier Seiten zu Zeitbedingungen behandeln diese zeitlichen Anforderungen mit Zahlenbeispielen.

Die Webansicht verwendet lokales MathJax und `data/ff_examples.js`. Die Textansicht enthält Formeln, Zustandsbilder, Beispielfolgen und Tabellen ohne JavaScript.

## Tests

Im Projektordner prüft der folgende Befehl Übersicht, Navigation, Gleichungen, Übergänge und Darstellung ohne Qt.

~~~sh
python -m unittest test_stage793 test_stage838 test_stage839
~~~
