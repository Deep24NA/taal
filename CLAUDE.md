# CLAUDE.md — Claude Code Instructions for Taal

## 1. Project Overview
**Taal** is a local-first, AI-powered DJ desktop application for Windows (weddings, Haldi after-parties, dance sessions).
- **Current Phase:** `Phase 1: Project Foundation` (`IN_PROGRESS`) — FastAPI + Vue 3 + Vite skeleton is connected via `/api/status`. Electron is `BLOCKED` locally by Windows Application Control; develop via browser (`http://localhost:5173`).
- **Stack:** Python 3.13 + FastAPI + Uvicorn | Vue 3 + TypeScript + Vite | SQLite (`PLANNED`) | Ollama (`PLANNED`) | `sounddevice` + `miniaudio`/`soundfile` + NumPy (`PROPOSED`).

## 2. Mandatory Architectural Rules
1. **Audio is independent of AI** — playback must never stop or stutter if AI is slow/offline.
2. **AI never controls audio** — AI only returns structured JSON suggestions; backend validates track IDs, repeat rules, and queue constraints.
3. **Fallback tracks are mandatory** — deterministic fallback handles any AI failure.
4. **Guest requests queue by default** — never interrupt the current song unless operator forces it.
5. **Offline-first** — playback, SQLite, STT, and Ollama work without internet.
6. **Provider abstraction** — Ollama sits behind `AIProvider` so OpenAI can be added later.
7. **Manual controls always override** — human operator has final authority.
8. **Modular monolith** — keep all backend subsystems cleanly inside `backend/`.

## 3. Workflow for Claude Code
1. Read `CLAUDE.md` and the relevant doc in `docs/` (`README.md`, `ARCHITECTURE.md`, `ROADMAP.md`, `API_AND_DB.md`).
2. Inspect actual source files before editing; stay strictly within the approved phase scope.
3. Run tests (`pytest` once added, `npm run build` for frontend) after edits.
4. Update `docs/` whenever endpoints, schema, or phase status change.
5. Report completed, pending, and blocked tasks honestly.

## 4. Dev Commands
- **Backend (`backend/`):** `.venv\Scripts\poe dev` (port 8000)
- **Frontend (`frontend/`):** `npm run dev` (http://localhost:5173) | `npm run build`

## 5. Next Recommended Task
Complete **Phase 1** in [docs/ROADMAP.md](docs/ROADMAP.md): add root `.gitignore`, `backend/core/config.py` + logging, align CORS for `localhost` & `127.0.0.1`, add `VITE_API_URL` fallback in `frontend/src/services/api.ts`, and add `pytest` + `test_health.py`.
