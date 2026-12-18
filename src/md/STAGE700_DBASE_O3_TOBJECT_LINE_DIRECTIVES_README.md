# Stage 700 - Kompakte O3-TObject-Kommentare mit %line

Basis: d64_dism_stage699.zip. Nur der TObject-O3-Postpass und seine Tests sind geaendert.

- `; O3: unreferenzierte TObject Standardmethode` erscheint hoechstens einmal pro ASM-Ausgabe.
- `; O3: TObject Standardtabelle liegt in libd64_qt5.dll` erscheint hoechstens einmal pro ASM-Ausgabe.
- Wiederholungen werden physisch entfernt, nicht durch Leerzeilen ersetzt. Vorhandene Leerzeilen ausserhalb der entfernten Bloecke bleiben erhalten.
- Nach einem entfernten Zeilenblock setzt `%line N` die logische Nummer der unmittelbar folgenden erhaltenen ASM-Zeile, bezogen auf die Eingabe des TObject-Postpasses. Die vorhandene integrierte Windows-ASM-Praeprozessierung versteht diese Direktive bereits. Sie erzeugt keine Maschineninstruktionen.
- Auch nach Einfuegung des ABI-Importguards wird die logische Zeilennummer wiederhergestellt. Keine Aenderung an der DLL-ABI, den VMT-Verweisen oder der Auswahl der entfernten Standardmethoden.
- O0, O1 und O2 bleiben unveraendert. Benutzerdefinierte TObject-Methoden und referenzierte Methoden bleiben erhalten.

## Nachweise

`python -m pytest -q test_stage700.py`: 8 Tests erfolgreich (PE32, PE64, LF, CRLF, Kommentaranzahl, logische Zeilen, keine neuen Leerzeilen, Idempotenz, benutzerdefinierte TObject-Klasse).

`python -m pytest -q test_stage679.py -k real_coff_and_pe_link_with_o3`: 2 Tests erfolgreich (COFF-Assemblierung und PE-Link fuer PE32 und PE64).

Zwei alte Tests `test_no_redundant_table_and_o1_o2_inheritance` scheitern bereits in Stage 699 an der veralteten Erwartung zur Anzahl der RuntimeWriteText-Aufrufe (O3: 4, O2: 7). Diese Erwartung bleibt unveraendert; der Test wurde nur an die gewuenschte Kommentaranzahl und kuerzere Ausgabe angepasst. Die gesamte Regressionstestreihe wurde nicht abgeschlossen.

Python-Syntax und ZIP-Integritaet geprueft. Keine native Windows-Ausfuehrung oder PyInstaller-Build in dieser Pruefumgebung.
