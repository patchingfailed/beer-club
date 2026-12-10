# 0004: Deployment über Coolify, Zugriff per IP

- **Date:** 2026-12-10
- **Status:** Accepted

## Context
Coolify läuft als Container auf Felix' Home-Server. Nur Heimnetz, Zugriff per IP genügt. Repo wird privat.

## Decision
Coolify baut aus dem privaten GitHub-Repo (Deploy Key) per Dockerfile, Auto-Deploy bei Push auf `main`. Daten liegen in einem Persistent Storage unter `/data`. Join-URLs/QR leiten sich aus dem Host-Header ab, nicht aus der Container-IP.

## Alternatives considered
- Eigenes docker-compose per Hand: mehr Pflege, kein Auto-Deploy.

## Consequences
Dockerfile und `DB_PATH` sind Pflicht (WP 1). Kein HTTPS: `getUserMedia` (Kamera für Barcode-Scan, WP 7) braucht einen sicheren Kontext, per `http://<IP>` blockieren Browser die Kamera. Lösung dann: HTTPS über Coolify/Traefik mit lokalem Zertifikat oder Foto-Upload statt Live-Scan.
