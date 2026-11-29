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
- **Backend (`backend/`):** `.\.venv\Scripts\python.exe -m poethepoet dev` (port 8000). Use `python -m poethepoet` because Windows Application Control blocks the `poe.exe`/`uvicorn.exe` launcher stubs; tasks are `dev`, `start`, `test`, `openapi`, `openapi-check`, `install`, `freeze`.
- **API docs:** http://127.0.0.1:8000/docs. After changing any endpoint or response model, run the `openapi` task to refresh `backend/openapi.json`.
- **Frontend (`frontend/`):** `npm run dev` (http://localhost:5173) | `npm run build`

## 5. Next Recommended Task
Finish **Phase 1** in [docs/ROADMAP.md](docs/ROADMAP.md): install `pytest` + `httpx` in the venv and run the `test` task (tests are written in `backend/tests/` but not yet run), then start **Phase 2** (SQLite WAL setup + folder scanner).
