# CLAUDE.md: beer-club

Heim-Bierprobe als Web-App: Gäste bewerten per Handy, Host steuert, ein Monitor zeigt live den Stand. Läuft später als
Container auf Felix' Home-Server (nur Heimnetz). Fork von `dkaemmerer/beer-club` (Remote `upstream`), eigener Weg ab jetzt.
Status steht nur in `docs/STATUS.md`, Aufgaben nur in `docs/BACKLOG.md`, Entscheidungen nur in `docs/decisions/`.
Diese Datei enthält keinen Status.

## Layout

```
server.py        HTTP + SSE (stdlib ThreadingHTTPServer), alle Routen
db.py            SQLite-Schicht, Schema, Seed-Daten, Auswertungen
app.js/index.html   Gäste-Ansicht (Handy)
host.js/host.html   Host-Dashboard
style.css        gemeinsames Styling
qrcode_gen.py    QR-Code ohne Fremdpaket
test_beerclub.py Tests (unittest, echter HTTP-Server auf Port 8999, Test-DB)
docs/            STATUS.md, BACKLOG.md, decisions/, knowledge/
.claude/         agents/ (Prüfer), commands/ (/review-board), skills/ (apple-design), hooks/
```

## Befehle

```bash
python server.py [port] [--fresh]     # starten, Port 8080
python -m unittest test_beerclub -v   # Tests (alle müssen grün sein)
```

Datenbank `beerclub.db` ist gitignored (laufende Daten, nicht versionieren). Seed-/Demo-Daten kommen aus `db.py`.

## Arbeitsweise

- **Opus (Hauptsession)**: spricht mit Felix, plant, entscheidet, prüft Worker-Ergebnisse.
- **Sonnet-Worker** (`dev-workflow:implementer | researcher | verifier`): setzen präzise Briefs um. Brief = Ziel, Dateien,
  Fertig-Kriterium. Höchstens 3 parallel, keine überlappenden Dateien. Siehe Skill `dev-workflow:orchestrate`.
- **Prüfer-Gremium** vor Abschluss größerer Arbeitspakete: `/review-board` (Backend, Frontend/UX, Tests, Gast-Chaos).
- Backlog-Items haben ein Cluster (A–D, siehe `docs/BACKLOG.md`), damit klar ist, wo Felix gebraucht wird.
- **Frontend-Design**: Skill `apple-design` bei jeder UI-Arbeit und jedem UI-Review.

## Regeln

1. Jede Änderung am Verhalten bekommt einen Test. Backend-Logik zuerst per Test, dann Code. „Fertig“ heißt: `unittest` grün.
2. Spoiler-Schutz ist heilig: Gäste-Endpunkte liefern vor dem Reveal nie echte Biernamen/Brauerei/Bild (Test existiert, nie aufweichen).
3. Heimnetz-Sicherheit reicht: kein Login-Zirkus. Aber nichts, was Gäste versehentlich kaputt machen können
   (Host-Aktionen serverseitig geschützt durch Host-Token, Eingaben validieren, Schreiben atomar).
4. Zwei Sprachen: alle sichtbaren Texte über i18n-Schlüssel (DE Standard, EN), nie fest im HTML/JS verdrahten (ADR 0002).
5. Einfach bleiben: keine Frameworks, keine Build-Pipeline, keine Fremdpakete ohne Rückfrage (ADR 0001).
6. Installationen (Pakete, Skills, MCPs): erst Felix zeigen, dann installieren. Fremde Skills vorher lesen.
7. Alles sauber nach GitHub: kleine Commits auf Deutsch mit Präfix (`feat:`, `fix:`, `test:`, `docs:`, `chore:`),
   Push auf Rückfrage. Laptop und Server synchronisieren nur über GitHub, nie per Dateikopie.
8. Claude-Code-Features über den claude-code-guide prüfen, nicht aus dem Gedächtnis.

## Session

Start: `/dev-workflow:project-kb start` (der Hook spielt `docs/STATUS.md` schon ein). Ende: `/dev-workflow:project-kb end`
(Fortschritt, neue Arbeitspakete, neue Probleme, Entscheidungen niederschreiben). Lieber eine neue Session pro Arbeitspaket.

## Stil

Deutsch, kurz, Zahlen statt Adjektive. Empfehlungen mit Trade-offs. Code, Bezeichner, Commit-Präfixe englisch/deutsch wie oben.
