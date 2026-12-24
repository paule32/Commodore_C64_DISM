# Stage 840 · Schieberegister

Die vollständige Stage 840 baut auf Stage 839 auf. Das Startskript bleibt `d64_dism.py`.

Öffne im Mathematik-Dock **Fakten → Grundwissen → Technik → Schieberegister**. Die bisherige Übersicht vergleicht acht Vier-Bit-Register einschließlich Schaltzeichen, Steuertabellen und Taktfolgen. Im Baum stehen sieben Gruppen mit 28 Einzelseiten zur Auswahl.

| Gruppe | Unterknoten |
| --- | --- |
| Serielle und parallele Ein- und Ausgabe | SISO, SIPO, PISO, PIPO |
| Schieberichtung und Betriebsarten | Rechts, links, bidirektional, Universalregister |
| Logisches und arithmetisches Schieben | Logische und arithmetische Verschiebung in beide Richtungen |
| Freigabe, Laden und Löschen | Freigabe, synchrones Löschen, paralleles Laden, Priorität |
| Rotation und Rückkopplung | Ringzähler, Linksrotation, Johnson-Zähler, LFSR |
| Anwendungen | Kaskade, Verzögerungsleitung, Lauflicht, Ausgabe mit höchstem Bit zuerst |
| Registerbreite und Übertragungszeit | Kapazität, Taktperiode, serielle Übertragungszeit, Wortrate |

## Beispiel mit vier LEDs

Wähle **SIPO · Seriell ein, parallel aus**. Die obere Reihe zeigt Q vor der nächsten steigenden Flanke, die untere den erwarteten Zustand Q⁺ danach. Die Beschriftungen über der unteren Reihe geben die Quelle jedes neuen Bits an.

1. Starte mit 0000. Wähle viermal **Nächster Takt**. Die Eingabebits 1, 1, 0, 1 werden automatisch der Reihe nach angelegt.
2. Beobachte die Folge 1000 → 1100 → 0110 → 1011. Der aktuelle Takt ist in der Tabelle hervorgehoben.
3. Schalte SI oder ein Registerbit um. Anschließend taktest du mit eigenen Werten weiter. Die Tabelle bleibt als Vergleich erhalten. Im Verlauf siehst du die letzten neun Wörter.
4. Über **Beispiel zurücksetzen** kehrst du zur vorgegebenen Folge zurück.

## Bitreihenfolge und Modell

Q₀ ist das rechte Bit. Beim Rechtsschieben wird das alte Q₀ herausgeschoben. Der neue Pegel an SO entspricht beim SISO- und PISO-Beispiel dem neuen Q₀. Beim PISO-Beispiel liest du das erste Bit bereits nach der Ladeflanke. Die Seite zur Ausgabe mit höchstem Bit zuerst verwendet stattdessen Q₃.

Die 24 Registerbeispiele arbeiten mit diskreten steigenden Flanken. Die vier Rechenseiten behandeln Breite, Zeit und Durchsatz separat. Analoge Laufzeiten oder Signalstörungen werden nicht simuliert.

MathJax und die Bedienelemente verwenden lokale Dateien. Ohne JavaScript bleiben Formeln, die Grafik zur ersten Flanke und die Taktfolge lesbar.

## Prüfung ohne Qt

~~~sh
python -m unittest test_stage794 test_stage840
~~~
