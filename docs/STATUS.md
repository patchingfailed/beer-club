# Status

_Aktualisiert: 2026-12-10 (Session-Ende-Routine schreibt hier, sonst nirgends)._

## Jetzt
- WP-0 Fundament: Repo-Gerüst steht (CLAUDE.md, Hook, Prüfer-Gremium, apple-design, Docs). Noch nicht committet.

## Als Nächstes
1. Felix beantwortet die offenen Fragen unten (Cluster A), danach Feinplanung WP-1.
2. WP-1 Persistenz & Container (Dockerfile, Daten-Volume, GitHub-Sync-Flow) – Cluster D.
3. WP-2 i18n DE/EN – Cluster D.

## Blockiert & offene Entscheidungen
- Geklärt: Deploy über Coolify (Container auf Felix' Server), Zugriff per IP, Repo wird privat (Deploy Key nötig, Felix richtet ein).
- Frage 2: Bier-Barcode: Open Food Facts (kostenlos, Bierabdeckung mäßig) reicht als Start, oder Untappd (API-Zugang schwer)?
- Frage 3: Live-Monitor als eigene URL `/tv` (Annahme, bitte bestätigen).
- Frage 4: Blind oder offen: pro Event umschaltbar (Blind-Modus bleibt als Option)?

## Zuletzt erledigt
| Datum | Was | Commit | Verifiziert |
|---|---|---|---|
| 2026-12-10 | Gerüst: CLAUDE.md, .claude/, docs/, .gitignore, DB aus Git genommen | – | ja: 8 Tests grün (vor Gerüst) |
