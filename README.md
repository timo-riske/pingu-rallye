# Pingu-Rallye

Rätsel-Rallye (Schnitzeljagd) zum 8. Geburtstag. Jede Station hat einen QR-Code,
der auf eine Rätselseite führt. Bei richtiger Antwort erscheint der nächste Hinweis.

## Seiten

| Nr. | Ort | Adresse | Lösung |
|---|---|---|---|
| 1 | Start | `r/schneeflocke/` | – (Hinweis steht direkt da) |
| 2 | Glöcknerhaus / Bücherei | `r/eiszapfen/` | 16 |
| 3 | Ortsausgang Feld Süden | `r/eisscholle/` | Bilder zuordnen |
| 4 | Bank unten | `r/polarlicht/` | Südafrika, Antarktis, Argentinien, Neuseeland |
| 5 | T-Kreuzung | `r/iglu/` | 4 |
| 6 | Bank oben / Villa Silius | `r/schlitten/` | Norden |
| 7 | Ortsschild Dienheim | `r/fischfang/` | 2 |

## Texte ändern

Alle Texte stehen in `texte/raetsel-N.md` – Anleitung in `texte/LIESMICH.md`.

## Lokal testen

```
py -m http.server 8000
```
Dann http://localhost:8000/r/schneeflocke/ öffnen. (Direktes Öffnen per Doppelklick
funktioniert nicht, weil die Texte nachgeladen werden.)

## QR-Codes

Nach dem Veröffentlichen `tools/qr.html` auf der GitHub-Pages-Seite öffnen und drucken
(z. B. https://timo-riske.github.io/pingu-rallye/tools/qr.html).

## Offline

`sw.js` speichert beim ersten Aufruf alle Seiten auf dem Tablet. Fällt unterwegs das
Netz aus, funktionieren die Seiten trotzdem. Neue Dateien dort eintragen.
Tipp: Am Morgen einmal Hinweis 1 auf dem Tablet öffnen – dann ist alles gespeichert.

## Werkzeuge

- `tools/build_images.py` – verkleinert die Fotos aus `data/` nach `assets/img/`
- `tools/build_map.py` – erzeugt die Weltkarte aus Natural Earth (gemeinfrei)
- `tools/lib/qrcode.js` – QR-Code-Generator von Kazuhiko Arase (MIT-Lizenz)
