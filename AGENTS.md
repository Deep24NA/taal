# AGENTS.md — AI Coding Agent Guidelines for Taal

## 1. Repository Overview
**Taal** is a local-first AI DJ desktop application for Windows:
- `backend/`: Python 3.13 + FastAPI + Uvicorn modular monolith (`backend/main.py`).
- `frontend/`: Vue 3 + TypeScript + Vite web UI (`frontend/src/`) with Electron wrapper (`frontend/electron/`).
- `docs/`: Concise project specs, architecture, API/DB design, roadmap, and dev guide.

Start with [docs/README.md](docs/README.md) and [CLAUDE.md](CLAUDE.md).

## 2. Architecture Constraints
- **Decoupled Audio & AI:** Audio playback runs in its own backend thread and must never block on AI inference.
- **Backend Authority:** AI only returns structured suggestions; backend validates track IDs, repeat rules, and queue constraints.
- **No Direct Frontend Audio:** Frontend sends commands to FastAPI and renders state.
- **Offline-First & Modular Monolith:** Playback, SQLite, and Ollama work offline inside `backend/`.

## 3. Rules & Standards
- Stay within the assigned phase scope; do not commit `.env`, `.venv/`, `node_modules/`, `__pycache__/`, or `*.db`.
- Keep `backend/requirements.txt` and `backend/pyproject.toml` synced (`poe freeze`).
- Python: PEP 8, type hints, Pydantic v2, explicit error handling.
- TypeScript/Vue: Strict TS (`vue-tsc -b`), `<script setup lang="ts">`.
- Security: Canonicalize file paths against approved library roots, validate all AI JSON outputs, never log secrets, keep Electron `contextIsolation: true`, `nodeIntegration: false`, `sandbox: true`.
- Testing: Run `pytest` (when configured) and `npm run build` after edits; never claim tests pass without running them.
- **Electron Limitation:** Currently `BLOCKED` locally by Windows Application Control; verify UI in browser at `http://localhost:5173`.
