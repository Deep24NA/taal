# Taal Documentation

**Taal** is a local-first, AI-powered DJ desktop application for Windows (weddings, Haldi after-parties, dance sessions, and live events).

> **Status Legend:** `IMPLEMENTED` | `IN_PROGRESS` | `PLANNED` | `PROPOSED` | `BLOCKED` | `NOT_STARTED`

## Documents

| File | What's Inside |
|---|---|
| [SPEC.md](SPEC.md) | Vision, operator workflow, functional/non-functional requirements, and UI/UX guidelines |
| [ARCHITECTURE.md](ARCHITECTURE.md) | System architecture, tech stack, Audio Engine, AI DJ (Ollama), Voice (Hindi/English), and Security |
| [API_AND_DB.md](API_AND_DB.md) | Existing & proposed FastAPI endpoints and proposed SQLite schema |
| [ROADMAP.md](ROADMAP.md) | 8-phase implementation plan, milestones, tasks, and acceptance criteria |
| [DEV_AND_DEPLOY.md](DEV_AND_DEPLOY.md) | Dev workflow, coding/testing standards, troubleshooting, and Windows/Electron deployment |

## Current Project Status

- **Active Phase:** `Phase 1: Project Foundation` (`IN_PROGRESS`)
- **Implemented:** FastAPI skeleton (`/`, `/health`, `/api/status`), Vue 3 + TypeScript + Vite skeleton (`App.vue`, `services/api.ts`), Electron security boilerplate (`main.cjs`, `preload.cjs`).
- **Blocked:** Electron execution is `BLOCKED` locally by Windows Application Control; UI development runs in the browser at `http://localhost:5173`.
- **Not Started:** SQLite, audio engine, metadata/BPM analysis, Ollama AI DJ, Hindi/English voice requests.
