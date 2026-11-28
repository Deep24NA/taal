# Implementation Roadmap — Taal

```mermaid
flowchart LR
    P1["1. Foundation (IN_PROGRESS)"] --> P2["2. Local Player"]
    P2 --> P3["3. Crossfading"]
    P2 --> P4["4. Metadata & BPM"]
    P3 --> P5["5. AI DJ (Ollama)"]
    P4 --> P5
    P5 --> P6["6. Voice & Text Requests"]
    P3 --> P7["7. Beatmatching"]
    P4 --> P7
    P5 & P6 & P7 --> P8["8. Reliability & Packaging"]
```

---

## Phase 1: Project Foundation (`IN_PROGRESS`)
- **Done:** FastAPI (`/`, `/health`, `/api/status`), Vue 3 + Vite (`App.vue`, `api.ts`), Electron security boilerplate.
- **Remaining Tasks:**
  - Add root `.gitignore` (ignore `__pycache__/`, `*.pyc`, `.env`, `*.db`).
  - Add `backend/core/config.py` (`pydantic-settings`) and `backend/core/logging.py`.
  - Allow both `http://localhost:5173` and `http://127.0.0.1:5173` in `backend/main.py` CORS.
  - Add `VITE_API_URL` fallback in `frontend/src/services/api.ts`; clean up unused `HelloWorld.vue`.
  - Set up `pytest` + `backend/tests/test_health.py`.
- **Acceptance:** `pytest` passes; `npm run build` passes; frontend connects on both `localhost` and `127.0.0.1`.

## Phase 2: Local Music Player (`NOT_STARTED` — Deps: Phase 1)
- **Tasks:** SQLite WAL setup (`tracks`, `artists`, `albums`, `queues`, `playback_history`); safe folder scanner + `mutagen` tags; single-deck audio engine (`sounddevice` + `miniaudio`/`soundfile`); queue manager; `WS /ws/live`; Vue Player/Queue/Library UI.
- **Acceptance:** Scan folder, search tracks, play/pause/seek/volume, auto-advance queue, skip corrupt files without crashing.

## Phase 3: Audio Transitions & Crossfading (`NOT_STARTED` — Deps: Phase 2)
- **Tasks:** Two-deck engine (Deck A & Deck B ring buffers); NumPy equal-power crossfade (`2s–12s`); loudness normalization + soft limiter; manual `Crossfade Now` & crossfader slider.
- **Acceptance:** Smooth transitions with zero clicks/dead air; standby deck preloads next track.

## Phase 4: Music Metadata & Library Intelligence (`NOT_STARTED` — Deps: Phase 2)
- **Tasks:** Background `librosa`/`aubio` BPM, energy, key, LUFS worker (`track_metadata`); Event Profiles (`events` CRUD); Fallback playlists; BPM/genre/energy search filters.
- **Acceptance:** Tracks analyzed in background without affecting playback; Event Profiles configurable in UI.

## Phase 5: AI DJ Agent with Ollama (`NOT_STARTED` — Deps: Phases 3, 4)
- **Tasks:** `AIProvider` protocol + `OllamaProvider` (`httpx`, JSON mode, 10s timeout); `AIDecisionValidator` + `ai_decisions` log; `DJOrchestrator` auto-replenishment; deterministic fallback selector; UI AI Status & Energy Nudge.
- **Acceptance:** AI populates queue matching event mood; killing Ollama mid-song causes 0ms audio dropout; invalid/repeated IDs rejected.

## Phase 6: Voice & Text Requests (`NOT_STARTED` — Deps: Phase 5)
- **Tasks:** `guest_requests` table; `faster-whisper` Hindi/English Push-to-Talk STT; `rapidfuzz` + AI mood resolver; non-interrupting priority queue insertion; UI Guest Request panel.
- **Acceptance:** Hindi/English voice & text requests resolve and queue next without cutting off current song; raw audio never saved to disk.

## Phase 7: Advanced DJ Mixing (`NOT_STARTED` — Deps: Phases 3, 4)
- **Tasks:** Beatgrid/intro/outro detection; ±8% tempo-synced beatmatching (`pyrubberband`/WSOLA) during transitions; UI Beatmatch toggle.
- **Acceptance:** BPM-compatible tracks beatmatch cleanly; incompatible BPMs fall back to smooth crossfade.

## Phase 8: Reliability, Testing & Windows Deployment (`NOT_STARTED` — Deps: Phases 5, 6, 7)
- **Tasks:** 6-hour continuous playback soak test; chaos tests (Ollama kill, corrupt files, offline Wi-Fi); PyInstaller backend bundle + Electron `electron-builder` NSIS installer (requires unblocked Windows environment).
- **Acceptance:** >= 6h crash-free soak test; 100% offline operation; verified Windows installer on unblocked machine.
