# Backlog

Cluster: **A** Felix wird gebraucht (Input/Entscheidung) · **B** Felix soll anschauen · **C** Felix bewertet (Geschmack/UX) ·
**D** Claude allein, auch nachts (Tests als Sicherheitsnetz). Reihenfolge = Abhängigkeit, nicht Wichtigkeit.

| WP | Inhalt | Cluster | Abhängig von |
|---|---|---|---|
| 0 | Fundament: CLAUDE.md, Hook, Prüfer-Gremium, apple-design, Docs | D (fertig, Review durch Felix: B) | – |
| 1 | Container für Coolify: Dockerfile, `DB_PATH`/Volume `/data`, Healthcheck `/api/info`, SSE-Keepalive hinter Proxy, Join-URL aus Host-Header (+ optional `PUBLIC_URL`) statt Docker-IP | D; Felix: Repo privat + Deploy Key in Coolify (A) | – |
| 2 | i18n: DE/EN-Schlüssel, Sprachwahl pro Gerät, Skript `check_i18n.py` (Parität), alle Texte raus aus HTML/JS | D | – |
| 3 | Testnetz ausbauen: Persistenz über Neustart, Doppel-Submit, Grenzen, Late-Join; Browser-E2E (Playwright) mit 3 simulierten Handys | D | – |
| 4 | Host-Schutz: Host-Token statt offener Host-API; Admin-Screen-Grundlage | D (Entscheidung ADR: A) | – |
| 5 | Verkostungsmodell: Bier-Katalog (global, wiederverwendbar) + Event-Aufstellung; offen statt nur blind (pro Event wählbar) | A (Fragen), C | 4 |
| 6 | Admin-Screen: Biere anlegen/ordnen/löschen, Gäste verwalten, Event starten/zurücksetzen | C | 4, 5 |
| 7 | Barcode: Scan im Browser (BarcodeDetector/zxing) → Open Food Facts → Name/Brauerei/ABV/Stil/Bild vorbefüllen, manuell korrigierbar | B | 5 |
| 8 | Teilnehmer: freie Emoji-Wahl + Avatar-Farbe, **Aussetzen/Abwesend-Knopf** (Runde wartet nicht), **alkoholfrei-Modus** (Gast überspringt alkoholische Runden, zählt nicht als „fehlt“) | C | 5 |
| 9 | Live-Monitor `/tv`: aktuelle Runde, Abgabe-Zähler, bei ≤2 offenen Namen anzeigen, Timer-Option, großes Dark-UI | C | 8 |
| 10 | Mitgebrachte Biere: Gast legt eigenes Bier an (Besitzer gespeichert), Kategorie „Bestes mitgebrachtes Bier“ im Finale | C | 5, 7 |
| 11 | Wrapped: Gruppen-Statistik + persönliche Karte (Lieblingsbier, strengster Bewerter, Stil-Vorlieben, Übereinstimmung mit der Gruppe), teilbar als Bild | C | 5 |
| 12 | Spaßfeatures (siehe unten): Auswahl durch Felix | A | – |
| 13 | Design-Politur mit `apple-design`, Dark Mode, Animationen, Haptik | C | laufend |

## Spaßfeature-Ideen (WP 12, Felix wählt)
- **Tipp-Runde**: vor dem Reveal raten Gäste Stil/ABV/Brauerei, Punkte für Treffer.
- **Prost-Soundboard/Konfetti** beim Reveal, Trommelwirbel am Host.
- **Awards**: „Hopfenkönig“ (höchste Wertung bei IPAs), „Der Ehrliche“ (nähester am Gruppenschnitt), „Der Skandalrichter“ (größte Abweichung).
- **Flavour-Tags** (fruchtig, malzig, rauchig) als Schnell-Tap, später im Wrapped als Geschmacksprofil.
- **Blindes Raten des Mitbringers**: wer hat dieses Bier mitgebracht?
- **Bierdeckel-Karte**: persönliche Karte als PNG zum Teilen.
- **Pausenstimmung**: Wasser-/Brotstopp-Erinnerung zwischen Runden.
- **Hall of Fame** über mehrere Abende (Event-Archiv, ewige Bestenliste).

## Neue Items
(Session-Ende ergänzt hier mit Datum)
