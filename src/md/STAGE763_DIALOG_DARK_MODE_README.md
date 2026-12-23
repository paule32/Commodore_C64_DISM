# Stage 763 – Qt5 Dialoge im Dark Mode

Verbindliche Basis: hochgeladenes Archiv `d64_dism_stage762(1).zip`.

## Änderungen

- Zentrales Dark-Mode-QSS in `d64_dism.py`: explizit dunkler
  Dialoghintergrund (`#202630`) und helle Schrift (`#ebeef2`).
  Erfasst QDialog, QMessageBox, QInputDialog, Qt-Datei-, Farb- und Fontdialoge.
- Ergänzt kontrastreiche Beschriftungen, Gruppentitel, Auswahlflächen,
  Text-/Listenfelder, Tabellenkopfzeilen, Toolbuttons und Fokusrahmen.
- `agent_0002.py`: lokales QSS für Dialoge und Meldungen, auch für den
  abgeleiteten Agent 0003. Der Light Mode erhält seine eigenen hellen Farben.
- Eigene Stylesheets spezieller Dialoge sowie die bestehende
  MessageBox-Theming-Logik bleiben erhalten. Keine Änderung der Dialoglogik,
  Trainingsdaten, Prolog-Fakten, Wörterbücher oder IDs.
- Betriebssystemnative Dialoge und Titelleisten werden weiterhin vom
  Betriebssystem gezeichnet; diese Änderung erzwingt keinen Wechsel auf
  Qt-Dateidialoge.

## Prüfung

`test_stage763.py` testet die originalen Theme-Methoden mit Qt5 offscreen
in den Styles Windows und Fusion, einschließlich statischer QMessageBox,
Agent-Dialog (Dark/Light), QInputDialog, nichtnativer QFileDialog und
eigenem Dialogstylesheet. Alle vier Tests bestanden.

Aufruf:

    python test_stage763.py

Die komplette IDE wurde nicht unter Windows gestartet. Die vorhandenen
`lazy import`-Anweisungen der Basis wurden für die Syntaxprüfung des
installierten älteren Python nur im Speicher normalisiert; die Quelldatei
behält sie unverändert.
