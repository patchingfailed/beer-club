# 0001: Einfach bleiben: Python-stdlib + Vanilla-Frontend

- **Date:** 2026-12-10
- **Status:** Accepted

## Context
Die App läuft im Heimnetz auf einem Container. Felix will eine super einfache App mit lustigen Features, nicht überkomplex.

## Decision
Backend bleibt stdlib (`http.server`, `sqlite3`), Frontend Vanilla JS/CSS. Fremdpakete nur nach Rückfrage; Test-Tooling (Playwright) ist ausgenommen, weil es nicht in den Container kommt.

## Alternatives considered
- FastAPI + Frontend-Framework: mehr Komfort, aber Build-Kette und Abhängigkeiten für eine Heim-App unnötig.

## Consequences
Container bleibt winzig (python:slim). Dafür schreiben wir Routing/Validierung selbst; Tests sind das Sicherheitsnetz.
