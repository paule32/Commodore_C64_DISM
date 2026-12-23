# Stage 766 – Rechteck, Quadrat und animiertes Ladefenster

Basis: d64_dism_stage765.zip.

## Visuelle Assoziation

- Rechteck und Quadrat werden einschließlich geläufiger gebeugter
  Wortformen und Groß-/Kleinschreibung erkannt.
- Der Qt-Canvas zeichnet ein Rechteck mit Seitenverhältnis 1,6:1
  oder ein Quadrat mit Seitenverhältnis 1:1, angepasst an die verfügbare
  Größe. Kreis und Dreieck bleiben erhalten.
- Die Grafik sitzt wie seit Stage 765 direkt unter der Antwort.
- Die vorhandene Prolog-Geometrie-Wissensbasis erhält die Rechteck-Fakten
  und das Attribut „rechteckig“. Die Widerspruchsprüfung (z. B. rundes
  Rechteck) bleibt aktiv; mehrdeutige oder verneinte Formanfragen werden
  nicht gezeichnet. Quadratische Rechtecke werden als Quadrat dargestellt.
- Wörterbücher, Wort-IDs und bisherige Trainingsdaten bleiben unverändert.

## Ladefenster für Neuro-Prolog-Training

- Der Button startet jetzt das vorhandene animierte Ladefenster über
  run_with_operation_prelude() des Hauptfensters, NICHT den
  IDE-/C64-Startbildschirm.
- Import und Erstellung des Trainingsdialogs beginnen erst nach dem
  ersten Paint-Zyklus. Die vorhandene externe GIF-Animation kann während
  des Ladens weiterlaufen.
- Nach dem erfolgreichen Aufbau wird das Ladefenster unmittelbar vor
  dialog.exec_() ausgeblendet. Der vorhandene Vorspann-Manager übernimmt
  Bereinigung, Schutz gegen Doppelöffnung und Fehlerbehandlung.
- Bei eigenständiger Nutzung des Agent-Widgets ohne IDE-Host bleibt
  der bisherige direkte Dialogstart bestehen.

## Prüfung

- python test_stage766.py: sechs Tests bestanden (Formen, Prolog-Regeln,
  tatsächliche Canvas-Pixel und Seitenverhältnisse, Layout, Startreihenfolge,
  Doppelaufruf und Fehlerbereinigung mit dem echten gemeinsamen Loader-
  Manager und Testdialogen).
- python test_stage765.py: drei Layout-Regressionstests bestanden; der alte
  Test ohne Geometrie verwendet jetzt „Apfel“, da Rechteck unterstützt wird.
- Echter Prolog-Antwortpfad und sichtbare Rechteck-/Quadrat-Grafiken
  gemeinsam im Qt5-Offscreen-Modus mit QTextBrowser geprüft.

QtWebEngine ist lokal nicht installiert; der vollständige Windows-IDE-
Start sowie der externe animierte GIF-Renderer wurden hier nicht visuell
getestet. Das bestehende Ladefenster und sein Animation-Bridge-Code werden
unverändert wiederverwendet.

Das Patch-Archiv kann in eine bestehende Stage 765 entpackt werden; bei
eigenen Änderungen in data/agent_0002_geometrie.pl vorher sichern und
die Rechteck-Fakten/Regeln übernehmen. Die übrigen Daten bleiben unangetastet.
