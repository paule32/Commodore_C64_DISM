# Stage 710 – Datei-Informationen für dBASE Programme

Verbindliche Basis: `d64_dism_stage709.zip`.

## Bedienung

Ein einfacher Klick auf den Gruppen-Knoten **dBASE Programme → Programme**
öffnet das neue Dock `dbase_program_file_information_dock` mit Titel
**Datei-Informationen**. Das Dock wird bei der ersten Öffnung horizontal
rechts neben dem bestehenden Dock „Projekt / Informationen“ geteilt. Bei
frei schwebendem bzw. bereits tabifiziertem Projekt-Dock wird ein separates
seitliches Dock verwendet, ohne die vorhandene Tab-Gruppe aufzulösen.
Weitere Klicks aktualisieren den Inhalt, ohne ein zweites Dock anzulegen.
Das Dock kann verschoben, geschlossen und über sein Ansicht-Menü wieder
geöffnet werden. Die bisherige Öffnung der einzelnen Programmblätter mit
Preloader und dBASE-Editor bleibt unverändert.

Eine größenanpassbare QScrollArea enthält je direktem Programm-Dateiblatt
eine QGroupBox. Titel ist der tatsächliche Dateiname inklusive Erweiterung.
Pfad, Größe (exakte Byteanzahl), Erstellungs- und Änderungszeit, Zeilen,
Prozeduren, Funktionen und Klassen stehen in schreibgeschützten QLineEdits.
Die Rechte stehen in einem nicht editierbaren QListWidget. Das doppelt
angeforderte Feld Größe wird nur einmal angezeigt. Fehlende, ungespeicherte
oder nicht lesbare Dateien werden mit einem Hinweis und unbekannten Werten
statt falschen Nullwerten angezeigt. Es werden keine Dateien angelegt.

## Datenquelle und Semantik

- Ausschließlich der aktuelle Programme-Knoten, nicht Module oder andere
  Projektgruppen; keine Auswahl eines einzelnen Editors erforderlich.
- Dateigröße, Zeitangaben und Statistik stammen vom gespeicherten Stand
  auf dem Datenträger, nicht aus ungespeicherten Editor-Änderungen.
- Die Zeilenzahl umfasst auch Kommentar- und Leerzeilen. Ein abschließender
  Zeilenumbruch erzeugt keine zusätzliche künstliche Leerzeile.
- Prozeduren, Funktionen und Klassen werden als Deklarationen im physischen
  Quelltext gezählt, inklusive Klassenmethoden und ohne Kommentar- oder
  String-Inhalte. Includes/Makros und bedingte Kompilierung werden nicht
  expandiert oder ausgewertet. Das ist eine lexikalische Statistik, keine
  Syntax-/Semantikprüfung. UTF-8 (auch mit BOM), UTF-16 mit BOM und CP1252
  werden unterstützt.
- Die Erstellungszeit wird aus st_birthtime (Windows mit Python 3.15)
  bezogen. Wo keine Geburtszeit vorliegt, steht „Nicht verfügbar“ (kein
  fälschlicher Ersatz durch POSIX-ctime). Anzeige in lokaler Zeitzone.
- Windows: Eigentümer-SID und DACL über GetNamedSecurityInfoW, Namensauflösung
  über LookupAccountSidW, DACL-Auswertung für den Eigentümer über
  GetEffectiveRightsFromAclW. Das ist keine umfassende Token-AccessCheck-
  Prüfung (z.B. Privilegien, Freigaberechte und vollständige Gruppen-/Deny-
  Auswertung); bei Fehlern werden die Rechte als nicht verfügbar angezeigt.
- POSIX: Eigentümername und dessen R/W/X-Modusbits. Keine Aussage über
  zusätzliche ACLs oder Rechte eines anderen Benutzers.
- Aktualisierung beim erneuten Klick, beim Wiederöffnen, nach erfolgreichem
  Speichern und entprellt bei Änderungen des Projektbaummodells. Keine
  permanente Überwachung externer Dateiänderungen; erneuter Klick liest neu.

## Tests

`python -m pytest -q test_stage710.py test_stage614.py test_stage697.py test_stage698.py test_stage699.py test_stage692.py test_stage696.py`

62 Tests erfolgreich unter Linux/Python 3.13. Die IDE-Methoden werden mit
Qt-unabhängigen Testattrappen ausgeführt. Die AST-Syntaxprüfung von
`d64_dism.py` verwendet die bereits in den Regressionstests vorhandene
Ersetzung der Python-3.15-lazy-import-Syntax. Native Qt5-GUI-, Windows-DACL-
und Python-3.15-/PyInstaller-Laufzeitprüfung sind in dieser Umgebung nicht
möglich. Keine Compiler- oder DLL-Änderung.
