# Kleingedrucktes // Deal-Desk

Ein Browser-Spiel zur Finanzbildung für Jugendliche (12–17 Jahre). Auf einem Schreibtisch landen Alltagsangebote:
Probeabos, Handyverträge, Ratenkäufe, Ingame-Käufe, Tickets, Gewinnspiele. Mit Klebezettel, UV-Lampe, Lupe,
Taschenrechner und Beweis-Stift findest du die Haken im Kleingedruckten und stempelst: **DEAL OK** oder **ABZOCKE**.
Eine Schicht dauert 5 Minuten.

## Starten
- **Live:** https://kleingedrucktes-deal-desk.netlify.app
- Hosting-Version: Ordner `dist/` auf einen beliebigen statischen Webserver legen und `index.html` öffnen.
  Läuft ohne externe Requests (Phaser und Schriften liegen lokal).
- Lokal testen: `cd dist && python3 -m http.server` und http://localhost:8000 öffnen.

## Struktur
| Pfad | Inhalt |
|---|---|
| `index.html` | Quelle (Artifact-Format für claude.ai: lädt Phaser von cdnjs, Schriften von Google Fonts) |
| `tools/build.py` | Baut `dist/index.html` als vollständiges Dokument mit lokalen Abhängigkeiten; `--zip` erzeugt `deal-desk-web.zip` |
| `dist/` | Fertige Hosting-Version inkl. `vendor/phaser-3.80.1.min.js` und `fonts/` |
| `STATUS.md` | Aktueller Entwicklungsstand und offene Punkte |

## Hosting-Empfehlung
- **Game Jam:** itch.io, Projekttyp „HTML“, `deal-desk-web.zip` hochladen, Vollbild-Button aktivieren.
- **Dauerhaft:** Netlify oder Cloudflare Pages (funktionieren auch mit privatem Repo) oder GitHub Pages (im Free-Plan nur bei öffentlichem Repo).
- Schriften werden lokal ausgeliefert, nicht von Google Fonts: Das vermeidet Datenschutzprobleme, die gerade im Schulkontext relevant sind.

## Lizenzen
Phaser: MIT. Schriften (Bricolage Grotesque, Caveat, IBM Plex Sans/Mono, Black Ops One): SIL Open Font License.
