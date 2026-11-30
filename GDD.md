# Game Design Document: Kleingedrucktes // Deal-Desk

| | |
|---|---|
| **Genre** | Investigations- und Entscheidungsspiel am Schreibtisch („Papers, Please“-artiges Prüfen, aber mit Alltagsangeboten) |
| **Thema** | Finanzbildung: Abo-Fallen, Lockpreise, Ratenkäufe, Dark Patterns, Gruppendruck, faire Deals |
| **Zielgruppe** | Jugendliche von 12 bis 17 Jahren |
| **Plattform** | Browser, Desktop und Smartphone (Hoch- und Querformat), ohne Installation |
| **Spielzeit** | Eine Schicht dauert genau 5 Minuten |
| **Technik** | Phaser 3.80.1, eine HTML-Datei, Grafik und Sound vollständig im Code erzeugt |
| **Status** | Spielbarer Prototyp |
| **Spielen** | https://kleingedrucktes-deal-desk.netlify.app |

---

## 1. High Concept

Ein Jugendzimmer-Schreibtisch, eine Schicht von fünf Minuten und ein Stapel Angebote: Probeabos, Handyverträge, Ratenkäufe,
Lootboxen, Konzerttickets, Gewinnspiel-SMS. Mit Klebezettel, UV-Lampe, Lupe, Taschenrechner und Beweis-Stift deckst du auf,
was im Kleingedruckten steht, und stempelst: **DEAL OK** oder **ABZOCKE**. Auf dem Handy schreiben deine Freunde mit und
machen Druck. Wer genau hinschaut, bekommt mehr Punkte als wer rät.

Das Spiel trainiert nicht „Alles ist Abzocke“. Jedes Thema gibt es als faire und als unfaire Variante, die sich auf den ersten
Blick ähneln. Erst die Spuren entscheiden.

## 2. Lernziele

| Lernziel | Wie das Spiel es umsetzt | Fälle |
|---|---|---|
| **Abo- und Probeabo-Fallen erkennen** | Versteckte automatische Verlängerungen, Wochenpreise statt Einmalpreis, Kündigungsfristen im Kleingedruckten | FlixNova-Probeabo, VIP-Pass, Gewinnspiel-SMS; fair: KinoBox-Testmonat, Season-Pass |
| **Ratenkäufe und Gesamtkosten durchschauen** | Rechner und Notizbuch: Laufzeit × Monatspreis + Gebühren gegen den Marktpreis rechnen | Phone X12 für 1 €, Sneaker in 3 Raten; fair: Refurbished-Phone, Outlet-Sneaker |
| **Dark Patterns und Gruppendruck einordnen** | Fake-Countdowns, „nur noch 2 verfügbar“, Freunde im Chat, die drängen | Mega-Truhe, Ticket-Zweitmarkt, Vorkasse-Mountainbike |
| **Budget und soziale Teilhabe ausbalancieren** | Faire Erlebnisse mit Freunden sind ausdrücklich richtig; zu viel Misstrauen kostet Punkte und Freunde-Vibe | Schülerticket, Season-Pass, Lesesommer-Gewinn, Skin direkt kaufen |

Jede richtig erkannte Situation schaltet eine **Lernkarte** mit einer konkreten Regel frei, zum Beispiel
„Lockpreis? Immer rechnen: Laufzeit × Monatspreis + alle Gebühren.“

## 3. Spielablauf (Core Loop)

1. **Fall landet auf dem Tisch.** Ein Angebot fliegt auf den Schreibtisch, im Chat melden sich Freunde.
2. **Spuren suchen.** Jeder Fall hat drei bis fünf Spuren (siehe Abschnitt 4). Welche es gibt, zeigt die Statusleiste.
3. **Entscheiden.** Stempel nehmen und aufs Blatt drücken. Auf dem Blatt passiert sichtbar etwas: Der Kaufen-Button wird zu
   „GEKAUFT“ oder wird durchgestrichen, Verträge bekommen eine Unterschrift.
4. **Feedback.** Ergebniskarte mit Erklärung, Punkten, Budget-Folgen und Merkregel. Freunde reagieren im Chat.
5. **Nächster Fall,** bis die Uhr bei 0:00 steht. Danach folgt der Schichtbericht.

## 4. Mechaniken

### 4.1 Werkzeuge und Spuren

| Spur | Werkzeug | Was man tut |
|---|---|---|
| Zettel | Klebezettel | Wegziehen, darunter steht oft der entscheidende Satz |
| UV | UV-Lampe [U] | Über das Blatt leuchten, unsichtbare Tinte wird sichtbar |
| Lupe | Lupe [L] | Mikroschrift vergrößern |
| Rückseite | umgeknickte Ecke | Blatt umdrehen, in den AGB steckt der Haken |
| Rechner | Taschenrechner | Rechnung lösen; Zahlen auf Blatt und Notizbuch lassen sich anklicken. Das richtige Ergebnis wird ins Notizbuch geschrieben |
| Stift | Beweis-Stift [R] | Zwei Stellen verbinden, die sich widersprechen oder bestätigen. Geführt: Der erste Klick verrät, ob die Stelle verdächtig ist oder ob noch ein Beweis fehlt |
| Fragen | Handy | Drei mögliche Fragen an Kundenservice, Verkäufer oder Freunde; nur eine bringt eine Spur |

### 4.2 Varianz statt Routine

Damit sich die Fälle nicht gleich anfühlen, ändert sich der Aufbau von Fall zu Fall:

- Fall 1–2: alle Hilfen, Klebezettel und UV-Lampe, fertige Rechenformel im Notizbuch.
- Ab Fall 3: Formel weg, nur noch die Frage („? € – selbst rechnen“), Mikroschrift für die Lupe, harmlose Köder-Fußnoten.
- Ab Fall 4: Rückseite und Nachfragen per Handy; Klebezettel nur noch manchmal; falsche UV-Echtheitsmerkmale als Ablenkung.
- Neue Werkzeuge werden beim ersten Auftauchen kurz erklärt.

### 4.3 Zeit, Punkte, Serie

- Schicht: 5:00 Minuten, die letzten 30 Sekunden rot, die letzten 10 mit Ticken.
- Richtig: +100 Punkte, +25 pro gefundener Spur.
- Serie: Ab zwei richtigen Entscheidungen in Folge mit jeweils mindestens zwei Spuren gilt ×1,5, dann ×2, maximal ×3.
- Falsch: −50 Punkte und 15 Sekunden Zeitabzug.

Die Wertung macht Raten unattraktiv: Wer schnell prüft, gewinnt, nicht wer schnell stempelt.

### 4.4 Budget und Freunde-Vibe

- Startbudget 250 €. Angenommene Deals kosten Geld, Fallen kosten mehr, als sie versprechen.
- Freunde-Vibe (0–100 %): Faire gemeinsame Erlebnisse abzulehnen kostet Stimmung, Fallen abzulehnen nur wenig.

### 4.5 Indizien-Meter

Ein Balken zwischen den Stempeln. Jede gefundene Spur bewegt die Nadel ein kleines Stück zur richtigen Seite (maximal halber Ausschlag).
Er belohnt das Suchen, nimmt die Entscheidung aber nicht ab.

## 5. Fallkatalog

16 Fälle in 8 Themen, jeweils eine faire und eine unfaire Variante.

| Thema | Fair (DEAL OK) | Falle (ABZOCKE) | Der Haken der Falle |
|---|---|---|---|
| Probeabo | KinoBox-Testmonat | FlixNova-Probeabo | Kündigung nur bis 48 h vor Testende, sonst 12 Monate Laufzeit |
| Privatkauf | Jugendrad vom Kiez-Markt | Mountainbike per Vorkasse | Weit unter Marktwert, nur Überweisung, Konto 2 Tage alt |
| Handy & Vertrag | Refurbished-Phone | Phone X12 für 1 € | 24 × 39,90 € + 29,90 € + 1 € = 988,50 € |
| Ingame-Pass | Season-Pass Saison 7 | VIP-Pass für 4,99 € | Verlängert sich jede Woche: 259,48 € im Jahr |
| Ingame-Kauf | Skin direkt kaufen | Mega-Truhe | Fake-Countdown, 0,5 % Drop-Chance |
| Raten & Rabatte | Sneaker im Outlet | Sneaker in 3 Raten | Servicegebühr pro Rate, 149,85 € statt 129 € |
| Tickets | Schülerticket Konzert | Ticket-Zweitmarkt | Personalisiert, Weiterverkauf ungültig, 113 € statt 45 € |
| Gewinnspiel | Lesesommer-Gewinn | Gewinnspiel-SMS | „Versand“ startet ein Abo für 9,99 € pro Woche |

Fälle sind reine Daten (`CaseData`) und lassen sich ohne Code-Änderung ergänzen: Absender, Klauseln, Klebezettel,
versteckter Hinweis, Notizbuch-Einträge, Rechenziel, Beweis-Verbindungen, Fragen fürs Handy, Chat, Reaktionen,
Feedback-Texte und Merkregel.

## 6. Motivation und Wiederspielwert

- **Zufällige Schichten:** Reihenfolge und Variante (fair oder Falle) wechseln, ebenso Werkzeuge und Fundorte der Hinweise.
- **Punkte, Serie, Bestwert** (pro Gerät gespeichert), Rang auf dem Kassenbon.
- **Lernkarten-Sammlung:** 16 Karten, gesperrte zeigen ein Fragezeichen. Jeder einmal richtig erkannte Fall schaltet seine Karte frei.

## 7. Lernen aus Fehlern

Unter Zeitdruck liest kaum jemand die Erklärung nach jedem Fall. Deshalb gibt es am Ende den **Schichtbericht**:
Auf dem Kassenbon ist jeder Fall anklickbar und zeigt die Nachbesprechung (deine Entscheidung, die richtige,
die Erklärung, den entscheidenden Satz aus dem Kleingedruckten, gefundene und verpasste Spuren, die Merkregel).
Die Lernkarte am Ende beginnt immer mit: „Zeitdruck ist genau der Trick, mit dem Abzocker arbeiten.“

## 8. Art Direction und Audio

- Heller Birkenholz-Schreibtisch im Jugendzimmer, RGB-LED-Leiste, Kopfhörer, Skateboard, Notizbuch, Smartphone.
- Alles sind physische Objekte mit Schatten und leichter Drehung; die UI ist Teil des Tisches (Display, Ablage, Kassenbon).
- Farbsprache: Papier und Holz als ruhige Basis, Violett für UV, Rot für Widersprüche und Warnungen, Grün für faire Deals.
- Schriften: Bricolage Grotesque (Titel), IBM Plex Sans/Mono (Text, Zahlen), Caveat (Handschrift), Black Ops One (Stempel).
- Sound komplett synthetisiert (WebAudio): Papier, Stempel, Rechner-Tasten, Chat, dazu ein ruhiger Lo-fi-Loop. Musik und Effekte abschaltbar.

## 9. Bedienung und Layouts

- **Desktop:** Maus, Tastaturkürzel U (UV), L (Lupe), R (Stift), Esc (Werkzeug weglegen), Ziffern für den Rechner.
- **Handy hochkant:** Statusleiste oben, Angebot in voller Breite, Werkzeugleiste unten. Notizbuch, Rechner und Chat klappen als Panels auf.
  Lupe und UV-Licht schweben über dem Finger, damit er die Stelle nicht verdeckt.
- **Einstieg:** Startmenü mit „So geht's“-Tour (hebt die echten Bereiche des Tisches nacheinander hervor), läuft beim ersten Start automatisch.

## 10. Technik und Datenschutz

- Phaser 3.80.1, eine HTML-Datei. Keine Bild- oder Audiodateien: Texturen werden zur Laufzeit gezeichnet, Sounds synthetisiert.
- Hosting-Version (`dist/`) liefert Phaser und Schriften selbst aus: keine Anfragen an Google Fonts oder CDNs, keine Cookies, kein Tracking.
  Gespeichert wird nur lokal im Browser (Bestwert, freigeschaltete Lernkarten, Tour gesehen).
- Gehostet auf Netlify; Quellcode, Build-Skript und Doku auf GitHub.

## 11. QA-Checkliste (aus dem ursprünglichen GDD)

- [x] Läuft im Browser ohne Installation und skaliert auf 16:9 und andere Fenstergrößen, inklusive Handy hochkant.
- [x] Spielzeit liegt bei 3–5 Minuten (feste Schicht von 5 Minuten).
- [x] Mindestens ein fairer Deal und mindestens ein Budget-/Hype-Fall ohne klassischen Scam (8 faire Fälle, darunter Season-Pass und Schülerticket).
- [x] UV-Lampe, Beweis-Stift, Taschenrechner und beide Stempel reagieren auf Maus und Touch.

## 12. Bekannte Grenzen und Ausblick

- Beweis-Stift: trotz Führung noch etwas Ausprobieren nötig. Idee: Verbindungen als Lückentext („Behauptung ↔ Beleg“) anbieten.
- Steuerung und Animationen an einigen Stellen weicher machen (Panels, Stempel auf Touch).
- Grafischer Feinschliff einzelner Objekte.
- Spielzeit pro Fall mit mehr Testpersonen messen (Ziel 45–60 Sekunden).
- Mehr Fälle pro Thema, zum Beispiel Handyvertrag der Eltern, Buy-now-pay-later im Onlineshop, Sparplan.
- Lehrkräfte-Modus: feste Fallauswahl, Auswertung für die Klasse.
