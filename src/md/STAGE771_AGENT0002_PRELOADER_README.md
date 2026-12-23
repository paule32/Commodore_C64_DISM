# Stage 771 – Ladefenster beim Nachdenken

Grundlage ist die vollständige Stage 770. Zum Aktualisieren das Patch-Archiv
im Projektverzeichnis entpacken und beide Laufzeitdateien gemeinsam übernehmen.
Alternativ die Vollversion separat entpacken. Eigene Trainingsdaten vor dem
Überschreiben einer Installation sichern. Das Patch-Archiv enthält keine Wissensdaten.
Das Startskript bleibt `d64_dism.py`.

Agent 0002 beginnt die Analyse im nächsten Qt-Ereigniszyklus ohne Wartezeit.
Ein einmaliger präziser Qt-Timer prüft nach 500 ms, ob der Arbeitsthread noch
läuft. Nur dann wird das vorhandene animierte Ladefenster vorbereitet. Vor
dem Einblenden wird der Status erneut geprüft. Bei Abschluss oder Fehler wird
der Timer gestoppt und ein geöffnetes Fenster geschlossen. Während des Vorgangs
sind Doppelaufrufe gesperrt. Der RAM-Cache mit automatischer Aktualisierung
und die Maßzeichnungen aus Stage 770 bleiben erhalten.

Das Öffnen des Neuro-Prolog-Trainings und die bisherigen IDE-Vorgänge verwenden
weiterhin die sofortige Anzeige. Die anschließende erneute Analyse der Frage
verwendet die 500-ms-Schwelle.

## Prüfung

`python -m unittest test_stage766 test_stage770 test_stage771`

Die Tests laufen mit Qt5 im Offscreen-Modus und prüfen schnelle und langsame
Anfragen, Fehler, eine verspätete Timerzustellung, den Cache sowie den
Trainingsdialog. Für den Animationstest läuft das echte Ladefenster mit
QMovie und der mitgelieferten GIF-Datei. Der externe Windows-Animationsprozess
ist im Test deaktiviert.
