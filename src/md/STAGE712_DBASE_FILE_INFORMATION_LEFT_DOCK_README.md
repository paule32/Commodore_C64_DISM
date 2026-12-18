# Stage 712 – Projekt-/Datei-Informationen links

Verbindliche Basis: `d64_dism_stage711.zip`.

## Verhalten

- `Projekt / Informationen` (`right_dock`, historischer Attributname) startet
  links. `Dateisystem und Dateien` (`left_dock`) startet rechts, damit die
  Projektspalte ganz links liegt. Ein altes globales QSettings-Layout wird
  beim Start entsprechend normalisiert. Ein bereits angedockter Dateibrowser
  wird bei Bedarf rechts platziert, ohne seine explizite Sichtbarkeit zu
  verändern. Ein frei schwebender Dateibrowser bleibt frei schwebend.
- Beim Anklicken von `dBASE Programme -> Programme` wird das Projekt-Dock
  links angedockt und das Datei-Dock horizontal rechts davon angeordnet.
  Auch alte projektbezogene Rechts-/Floating-/Tab-Layouts werden bei diesem
  expliziten Öffnen normalisiert. Andere Workspaces und manuelle Docking-
  Funktionen bleiben außerhalb dieses Aufrufs unverändert.
- Die Mindestbreite des Datei-Docks beträgt 300 Qt-Layoutpixel.
  Zielbreite: `max(300, (central.width() + dock.width()) // 2)`.
  Der bereits belegte Platz der anderen sichtbaren Docks ist bei sichtbarem
  Zentralwidget automatisch ausgeschlossen. Bei verborgenem Zentralwidget
  wird ersatzweise die Inhaltsbreite abzüglich der beiden sichtbaren,
  angedockten Primärdocks verwendet. Die Zielbreite wird nach dem Layoutpass
  beim Öffnen, Andocken und bei Hauptfenster-Größenänderungen gesetzt.
  `resizeDocks()` erhält bei der gemeinsamen Seitenfläche auch die aktuelle
  Projektbreite, damit Qt diese nach Möglichkeit beibehält. Die bestehende
  1/4-Obergrenze des Projekt-Docks bleibt erhalten.
- Qt kann bei kleinen Fenstern wegen der Mindestgrößen der übrigen Widgets
  die Zielbreite begrenzen bzw. das Hauptfenster auf eine größere Mindestbreite
  bringen. Floating-Docks behalten ihre freie Größenwahl ab 300 px.
- Dark-Mode, Dateianalyse, ScrollArea und automatisches Ausblenden beim
  Aktivieren eines dBASE-Editors bleiben aus Stage 711 erhalten.

## Tests

94 erfolgreiche Tests: 12 neue Stage-712-Tests, 71 bisherige Tests der
Stages 711, 710, 699, 698, 697, 614, 692 und 696 sowie 11 Tests aus Stage 661.
Qt-unabhängige Testattrappen und AST-Prüfungen; kein installiertes PyQt5,
keine native Windows-Geometrieprüfung. Python 3.13 für die Testumgebung;
die vorhandenen Python-3.15-Lazy-Imports werden nur für die AST-Prüfung
neutralisiert. Keine Änderung des Compilers oder der Runtime-DLL.
