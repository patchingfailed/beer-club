# Ausgangslage (Upstream-Stand)

### Übernahme vom Fork (2026-12-10)
~2.700 Zeilen Code, stdlib-Backend, SQLite (events, beers, participants, ratings), SSE für Live-Updates, Blindverkostung mit Spoiler-Schutz, Reveal mit Superlativen, 8 grüne Tests. Source: `python -m unittest test_beerclub`, `db.py`, `server.py`.

### Obstacle: `beerclub.db` war in Git (2026-12-10)
Laufende Daten im Repo erzeugen Merge-Konflikte zwischen Laptop und Server. Workaround: jetzt gitignored und aus dem Index genommen. Proper fix: Daten-Volume im Container (WP 1). Source: `git status`.

### Obstacle: kein Host-Schutz (2026-12-10)
Alle POST-/DELETE-Routen in `server.py` sind ohne Prüfung erreichbar, auch für Gäste. Workaround: none yet. Proper fix: Host-Token (ADR 0003, WP 4). Source: `server.py` do_POST/do_DELETE.
