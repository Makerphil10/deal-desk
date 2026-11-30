# Arbeitsweise mit KI: von der Idee zum Prototyp

**Themenwahl**
- Thema A (Finanzbildung), weil es mich gerade selbst betrifft: Mein 11-jähriger Sohn spielt vor allem Brawl Stars, Stumble Guys und Roblox und will immer wieder den neuen Season Pass.
- Wir führen oft die Diskussion, warum das keine gute Idee ist und warum Dark Patterns schlecht fürs Gehirn sind. Daraus wurde die Idee für ein Spiel.

**Ideenfindung mit drei KIs**
- Briefing an Claude mit dem Auftrag: ein Spiel, das schnell zu entwickeln ist, Kindern Spaß macht und gleichzeitig etwas beibringt.
- Dieselbe Aufgabe an Gemini und ChatGPT. Von jeder KI je drei Vorschläge, alle Vorschläge mit den anderen KIs gegengecheckt.
- Verworfen: ein actionreiches Tower-Defense-Spiel (gute Angebote durchlassen, schlechte abschießen). Besserer Game Flow, aber für Kinder zu wenig Lerneffekt.
- Verworfen: ein Hexagon-Kartenspiel, bei dem man die richtigen Deals wählen muss, um weiterzukommen. Für den Zeitrahmen zu kompliziert.

**Zwei Prototypen gebaut, getestet und verworfen**
- Prototyp 1 „Gratis.“: Das Spiel ist ein Handy. Ein Monat als 15-Jährige:r in 3,5 Minuten, Push-Angebote mit Fallen (Probeabo, Fake-Countdown, Ratenkauf, Glücksrad, Handy für 1 €), ein absichtlich mühsamer Kündigungsweg, am Ende ein Kontoauszug, der jede Falle markiert. Mit Claude Code gebaut und mit drei Strategien automatisch durchgespielt: alles Ja (pleite), alles Nein (Geld da, Freunde weg), clever (Sieg).
- Beim eigenen Test verworfen: kein Rhythmus, man wartet nur auf Pop-ups. Wer ahnt, worauf das Spiel hinausläuft, sagt einfach zu allem Nein. Und ohne echtes Spiel dahinter will niemand die Gems, anders als bei meinem Sohn, für den der nächste Skin wirklich zählt.
- Prototyp 2 „Gemstorm“: Perspektivwechsel. Man ist Monetization Designer und baut die Tricks selbst in den Shop eines Handyspiels ein, nach dem Vorbild des Cambridge-Spiels „Bad News“. Mit 3D-Szene in three.js, Balancing vorab per Simulation geprüft.
- Verworfen, weil die Täter-Rolle für 12-Jährige die falsche Perspektive ist: Man übt, wie Abzocke funktioniert, statt wie man sich davor schützt.
- Entscheidung danach: ein von „Papers, Please“ inspiriertes Detektivspiel am Schreibtisch. Hier decken die Jugendlichen die Tricks selbst auf, aus ihrer eigenen Sicht.

**Entwicklung in Claude Code**
- Web-basiert entwickelt (Phaser, eine HTML-Datei, Grafik und Sound im Code erzeugt), damit es ohne Installation im Browser läuft.
- Arbeitsweise in Schleifen: Die KI baut einen Prototyp oder Vorschlag, ich teste, gebe Änderungen und Verbesserungen ein, die KI setzt um und testet mit.
- Eingabe fast immer per Spracheingabe: So lassen sich mehr Informationen in kürzerer Zeit übermitteln.
- Wichtige Iterationen: Indizien-Meter als leichter Hinweis, geführter Beweis-Stift, Rechenergebnisse als Beweis im Notizbuch, 16 Fälle mit jeweils fairer und unfairer Variante, neue Werkzeuge (Lupe, Rückseite, Nachfragen per Handy) und Köder-Klauseln gegen Routine, eigenes Handy-Layout, „So geht's“-Tour.

**Herausforderung: die 5-Minuten-Grenze**
- Schwachstelle: Man will die Fälle möglichst gründlich lösen, das Briefing begrenzt eine Runde aber auf 5 Minuten.
- Lösung: Pro Fall darf man sich so viel Zeit lassen, wie man will. Die Frage ist, wie viele Fälle man in 5 Minuten schafft.
- Punkte gibt es für den gelösten Fall und zusätzlich für jeden gefundenen Hinweis, damit niemand einfach nur stempelt.
- Ein falscher Stempel kostet Punkte und Zeit, also eine doppelte Bestrafung. Das motiviert, erst die Hinweise zu finden und zu lesen und dann zu stempeln.
- Der Zeitdruck bleibt trotzdem und sorgt dafür, dass man sich intensiv mit den Fällen beschäftigt.

**Lernen sichern**
- Die Learnings und Hinweise pro Fall kann man sich am Ende in der Abrechnung noch einmal zu jedem einzelnen Fall anschauen.
- Freischaltbare Lernkarten: funktionieren wie ein Highscore (alle sammeln) und zugleich als Nachschlagewerk, welcher Fall welche Dark Patterns hatte.

**Veröffentlichung und Test**
- Die KI hat das Projekt auf GitHub hochgeladen und auf Netlify gehostet, sodass es als Webseite für alle spielbar ist.
- Getestet auf Smartphone und PC, auch von meinem 11-jährigen Sohn, der die Fälle unbedingt knacken wollte. Das Feedback ist eingeflossen, danach wurde final veröffentlicht.

**Zeitaufwand (ca. 4 Stunden)**
- 0,5 h Idee und GDD mit Claude, Gemini und ChatGPT
- 2 h Entwicklung mit Claude
- 1 h Tests und Feedbackrunden
- 0,5 h Dokumentation und Veröffentlichung

**Fazit zur Rollenverteilung**
- Die Designentscheidungen habe immer ich getroffen. Die KIs haben Ideen geliefert, gegengecheckt, programmiert, getestet und dokumentiert.
