# Status: Kleingedrucktes // Deal-Desk

Übergabe für die nächste Session. Stand: 30.11.2026.

**Eingereicht am 30.11.2026 beim Mini Game Jam.** Repo ist öffentlich. Einreichung: Spiel-Link (Netlify) + Repo-Link per E-Mail, Bearbeitungszeit ca. 5,5 h.
Doku im Repo: `README.md` (Einreichungsseite mit Screenshots aus `docs/img/`), `GDD.md`, `KI-DOKUMENTATION.md` (nach Phils Diktat, inkl. Zeitaufwand).

## Kurzfassung
Browser-Spiel zur Finanzbildung für Jugendliche (12–17), entstanden aus dem GDD „KLEINGEDRUCKTES // DEAL-DESK“.
Phaser 3.80.1, eine einzige HTML-Datei, Grafik und Sound komplett prozedural (keine Bild-/Audio-Dateien).

- **Live (öffentlich, Netlify):** https://kleingedrucktes-deal-desk.netlify.app – Projekt `kleingedrucktes-deal-desk`, Site-ID `dcb51800-10d4-4af5-a55a-70cd3867080e`. Neu deployen: `python3 tools/build.py`, dann Netlify-MCP `deploy-site` mit dieser Site-ID (veröffentlicht `dist/` laut `netlify.toml`). Die Cloud-Umgebung „deal-desk“ erlaubt dafür die Hosts `netlify-mcp.netlify.app` und `kleingedrucktes-deal-desk.netlify.app`; Node-Uploader mit `NODE_USE_ENV_PROXY=1` starten.
- Privater Testlink (claude.ai-Artifact): https://claude.ai/artifact/SpKoKf6o4MqniDPUsYBA45
  In einer neuen Session mit `Artifact action:"read"` + dieser URL laden; Updates immer mit `url` veröffentlichen, sonst entsteht ein neuer Link.
- Quelle: `index.html` (Artifact-Format: kein `<!doctype>`/`<head>`, lädt Phaser von cdnjs und Schriften von Google Fonts).
- Hosting-Version: `python3 tools/build.py --zip` erzeugt `dist/` (vollständiges HTML, Phaser + Schriften lokal, null externe Requests) und `deal-desk-web.zip`.

## Spielablauf (aktueller Stand)
- 5-Minuten-Schicht, so viele Fälle wie möglich. Punkte: richtig +100, +25 pro Spur, Serie ab 2 richtigen mit ≥2 Spuren ×1,5/×2/×3. Falsch −50 und −15 s.
- 16 Fälle in 8 Themenfamilien, je faire + Abzock-Variante (`FAMILIES`): Probeabo, Privatkauf Fahrrad, Handy, Ingame-Pass, Ingame-Kauf, Ratenkauf/Outlet, Tickets, Gewinnspiel. Zufällige Reihenfolge, keine Wiederholung pro Schicht.
- Varianz pro Fall (`makeCfg(i)`): Klebezettel optional, versteckter Hinweis per UV / Lupe (Mikroschrift) / Rückseite (Ecke umdrehen), Position unten oder mitten im Text, Notizbuch ab Fall 3 nur „? € (selbst rechnen)“, Nachfragen per Handy (3 Fragen, eine bringt die Spur), Köder: harmlose Fußnote + falsches UV-Echtheitsmerkmal.
- Werkzeuge: Klebezettel (ziehen), UV [U], Lupe [L], Beweis-Stift [R] (geführt: erster Klick sagt „verdächtig/unauffällig/Beweis fehlt noch“), Rechner (Zahlen anklicken), Stempel DEAL OK/ABZOCKE (Kaufen-Button auf dem Blatt reagiert: „GEKAUFT“ bzw. durchgestrichen; Vertrag bekommt Unterschrift).
- Indizien-Meter unter den Stempeln: dezenter Ausschlag (0,12 pro Spur, max. 0,5).
- Schichtbericht: Kassenbon, Fälle anklickbar → Nachbesprechung (Entscheidung, Erklärung, Beleg, gefundene/verpasste Spuren, Merkregel). Bestwert in localStorage.
- Startmenü: SCHICHT STARTEN / SO GEHT'S (Coach-Mark-Tour über den echten Schreibtisch, beim ersten Start automatisch) / LERNKARTEN x/16 (Sammlung, freigeschaltet durch einmal richtig erkannte Fälle, localStorage `dealdesk_tips`).
- Zwei Layouts (`PORTRAIT`, Layout-Tabelle `L`): Querformat-Schreibtisch und Hochformat fürs Handy (Statusleiste oben, Blatt voll breit, Werkzeugleiste unten, Notizbuch/Rechner/Chat als Panels mit Zähler; Lupe/UV schweben bei Touch über dem Finger).

## localStorage-Schlüssel
`dealdesk_best` (Bestwert), `dealdesk_tips` (freigeschaltete Fall-IDs), `dealdesk_tour` (Tour gesehen).

## Offene Punkte / Ideen
- Netlify-Badge „Powered by Netlify“ unten rechts liegt über dem Spiel; prüfen, ob abschaltbar, sonst GitHub Pages als Alternative.
- Bekannte Grenzen (siehe GDD Kap. 12): Beweis-Stift noch etwas Trial-and-Error, Steuerung/Animationen glätten, Grafik-Feinschliff.
- Spielzeit pro Fall mit echten Testern prüfen (Ziel 45–60 s); Bon zeigt max. 14 Fälle.
- Ideen: mehr Fälle, Lehrkräfte-Modus, itch.io-Upload (ZIP aus `dist/`).

## Testen
Headless-Chromium mit Playwright (im Container vorinstalliert). Bei Swiftshader ist die Framerate niedrig: vor Tests
`__deal.game.loop.smoothStep = false` setzen, sonst läuft die Spielzeit stark verlangsamt. Szene ist als `window.__deal`
erreichbar, Fälle als `window.__CASES`. Für erzwungene Varianten `__deal.queue` und `__deal.makeCfg` überschreiben.
