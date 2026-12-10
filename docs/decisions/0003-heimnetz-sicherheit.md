# 0003: Sicherheit nur auf Heimnetz-Niveau

- **Date:** 2026-12-10
- **Status:** Accepted

## Context
Nur im Heimnetz. Felix: wer sich ins Admin-Panel einwählen will, darf das.

## Decision
Kein Login-System. Host/Admin-Endpunkte hinter einem einfachen Host-Token (einmalig beim Anlegen des Events, im QR/Link des Hosts). Zweck: Gäste können nicht versehentlich Host-Aktionen auslösen, nicht Angriffsschutz.

## Alternatives considered
- Gar kein Schutz (aktuell): jeder Gast kann per Zufallsklick Runden vorspulen oder das Event löschen.
- Echte Accounts: Overkill.

## Consequences
Kein HTTPS-/Auth-Aufwand. Nicht ins Internet stellen.
