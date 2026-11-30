# Kleingedrucktes // Deal-Desk

**Ein Browser-Spiel zur Finanzbildung für Jugendliche (12–17 Jahre).**
Fünf Minuten Schicht, ein Stapel Alltagsangebote und die Frage: fairer Deal oder Abzocke?

### [Jetzt spielen: kleingedrucktes-deal-desk.netlify.app](https://kleingedrucktes-deal-desk.netlify.app)

Läuft im Browser auf Desktop und Handy, ohne Installation und ohne Anmeldung.

![Ein Fall auf dem Schreibtisch: Beweis-Stift verbindet „jederzeit kündbar“ mit der unsichtbaren Kündigungsfrist](docs/img/desktop-beweise.jpg)

## Worum es geht

Auf dem Schreibtisch landen Probeabos, Handyverträge, Ratenkäufe, Lootboxen, Konzerttickets und Gewinnspiel-SMS.
Mit Klebezettel, UV-Lampe, Lupe, Taschenrechner und Beweis-Stift findest du, was im Kleingedruckten steht, und
stempelst **DEAL OK** oder **ABZOCKE**. Im Chat drängeln deine Freunde. Jedes Thema gibt es als faire und als unfaire
Variante, damit niemand mit „ist eh alles Abzocke“ durchkommt.

**Lernziele:** Abo-Fallen erkennen · Gesamtkosten von Raten und Lockpreisen ausrechnen · Dark Patterns und Gruppendruck
einordnen · Budget und Teilhabe ausbalancieren.

## Dokumentation

- [Game Design Document](GDD.md): Konzept, Lernziele, Mechaniken, Fallkatalog, Technik, QA-Checkliste
- [Arbeitsweise mit KI](KI-DOKUMENTATION.md): der Weg von der Idee zum Prototyp

## Screenshots

| Unsichtbare Tinte mit der UV-Lampe | Ergebnis nach dem Stempeln |
|---|---|
| ![UV-Lampe](docs/img/desktop-uv.jpg) | ![Ergebniskarte](docs/img/desktop-ergebnis.jpg) |
| **Schichtbericht mit Nachbesprechung** | **Lernkarten-Sammlung** |
| ![Schichtbericht](docs/img/desktop-bericht.jpg) | ![Lernkarten](docs/img/lernkarten.jpg) |

| Handy hochkant | Chat mit Nachfragen |
|---|---|
| <img src="docs/img/mobil-fall.jpg" width="300" alt="Mobile Ansicht"> | <img src="docs/img/mobil-chat.jpg" width="300" alt="Chat auf dem Handy"> |

## Technik

- Phaser 3.80.1 in einer einzigen HTML-Datei; alle Grafiken und Sounds werden im Code erzeugt.
- Die Hosting-Version lädt nichts von fremden Servern (keine Google Fonts, kein CDN, kein Tracking).
  Gespeichert wird nur lokal im Browser: Bestwert, Lernkarten, Tour gesehen.

| Pfad | Inhalt |
|---|---|
| `index.html` | Quelle (Entwicklungsfassung, lädt Phaser und Schriften aus dem Netz) |
| `tools/build.py` | Baut `dist/` mit lokalem Phaser und lokalen Schriften; `--zip` erzeugt `deal-desk-web.zip` |
| `dist/` | Fertige Hosting-Version, liegt auf Netlify |
| `STATUS.md` | Entwicklungsstand und Hinweise für die Weiterarbeit |

Lokal starten: `cd dist && python3 -m http.server`, dann http://localhost:8000 öffnen.

## Lizenzen

Phaser: MIT. Schriften (Bricolage Grotesque, Caveat, IBM Plex Sans/Mono, Black Ops One): SIL Open Font License.
