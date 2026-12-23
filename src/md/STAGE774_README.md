# Stage 774 – Agent 0002: Offline MathJax und HTML
Basis: d64_dism_stage773.zip. MathJax 3.2.1 (Apache-2.0) liegt unter data/mathjax; SVG-Bundle und Lizenz sind enthalten. QWebEnginePage lädt lokale Skripte über eine lokale Basis-URL. Remotezugriff bleibt deaktiviert. Die PyInstaller-Spezifikation kopiert die Ressourcen neben die Anwendung.

Antworteditor speichert weiterhin Klartext einschließlich HTML und LaTeX in Prolog. Beispiel:

```html
Flächeninhalt:<br>
<b>Kreis</b><br>
\[A=\pi r^2\]
```

Erlaubt: br, hr, b, strong, i, em, u, s, sub, sup, code ohne Attribute. Andere Tags bleiben sichtbar als Text. LaTeX-Trennzeichen: \(...\), \[...\], $...$, $$...$$. QTextBrowser kann HTML, aber kein MathJax. QtWebEngine-GUI wurde mangels PyQt5 nicht getestet. Tests: python -m unittest test_stage774 test_stage773 (7 erfolgreich).
