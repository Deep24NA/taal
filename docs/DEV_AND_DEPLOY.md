# Development, Testing & Deployment — Taal

## 1. Development Commands

### Backend (`D:\coding\projects\Taal\backend`)
```powershell
.\.venv\Scripts\python.exe -m poethepoet dev            # FastAPI with auto-reload on port 8000
.\.venv\Scripts\python.exe -m poethepoet start          # Start without reload
.\.venv\Scripts\python.exe -m poethepoet test           # Run pytest
.\.venv\Scripts\python.exe -m poethepoet openapi        # Regenerate backend/openapi.json
.\.venv\Scripts\python.exe -m poethepoet openapi-check  # Fail if openapi.json is stale
.\.venv\Scripts\python.exe -m poethepoet freeze         # Sync requirements.txt from .venv
```
> Windows Application Control blocks the `poe.exe` / `uvicorn.exe` launcher stubs on the dev machine, so run Poe via `python -m poethepoet`. A PowerShell function `poe { & <venv python> -m poethepoet -C <backend> @args }` in `$PROFILE` restores the short form.
> API docs: http://127.0.0.1:8000/docs

### Frontend (`D:\coding\projects\Taal\frontend`)
```powershell
npm run dev      # Start Vite dev server (http://localhost:5173)
npm run build    # Type-check (vue-tsc -b) + Vite production build
npm run preview  # Preview production build
```

---

## 2. Coding & Testing Standards
- **Python 3.13:** PEP 8, full type hints, Pydantic v2 models, thin route handlers, never block `asyncio` event loop with audio/DSP/scanning.
- **Vue 3 / TypeScript:** `<script setup lang="ts">`, strict TS (`noUnusedLocals`, `noUnusedParameters`), centralize API/WS calls in `src/services/`.
- **Testing (`PLANNED`):** `pytest` for backend unit/integration/audio/AI-mock tests; `npm run build` + `vitest` for frontend. Never report tests as passing unless run after the final edit.

---

## 3. Troubleshooting Known Issues

| Issue | Cause | Fix |
|---|---|---|
| Frontend shows `Disconnected` / CORS error | `backend/main.py` only allows `http://localhost:5173` | Open `http://localhost:5173` (not `127.0.0.1:5173`), ensure `frontend/.env` exists from `.env.example`, and run `poe dev`. |
| Electron fails to launch | Windows Application Control blocks `electron.exe` | **Known `BLOCKED` limitation.** Use browser dev mode (`http://localhost:5173`). |

---

## 4. Windows Deployment (`PLANNED` — Phase 8 / `BLOCKED` Locally)
- Production target: `electron-builder` NSIS installer bundling `frontend/dist/` + PyInstaller `taal-backend.exe`, storing DB/config in `%APPDATA%\Taal\`, with **Ollama for Windows** installed locally.
- **Blocker:** Electron execution is currently blocked by Windows Application Control on the dev machine; packaging verification must run in an unblocked/signed environment.
