# System Architecture & Subsystem Design — Taal

## 1. Architectural Invariants (Mandatory)
1. **Decoupled Audio & AI:** Audio runs in its own thread/callback and never blocks on AI inference.
2. **Backend Authority:** AI only suggests decisions as JSON; the backend validates track IDs, repeat rules, and queue constraints before acting.
3. **No Direct Frontend Audio:** Vue renders state and sends commands to FastAPI; it never touches audio hardware.
4. **Offline-First:** Playback, SQLite, local STT, and Ollama work with zero internet.
5. **Modular Monolith:** All backend subsystems live inside `backend/` as clean Python packages.

---

## 2. High-Level Architecture

```mermaid
flowchart TB
    UI["Vue 3 + TS (Browser / Blocked Electron)"] <-->|"HTTP REST + WS (127.0.0.1:8000)"| API["FastAPI Modular Monolith"]
    subgraph Backend["backend/"]
        API --> DJ["DJ Orchestrator"]
        DJ --> Queue["Queue Manager + Fallback"]
        DJ --> Val["AI Validator"] --> AI["AIProvider (Ollama / Future OpenAI)"]
        Queue --> Audio["Two-Deck Audio Engine (Deck A / Deck B)"]
        API --> Lib["Library & BPM Analyzer"]
        API --> Voice["Voice STT & Request Resolver"]
    end
    Lib --> DB[("SQLite (PLANNED)")]
    Queue --> DB
    Audio --> Speakers["Windows Audio (WASAPI)"]
    AI --> Ollama["Ollama (:11434)"]
```

---

## 3. Verified Tech Stack

| Layer | Technology | Status |
|---|---|---|
| Backend | Python `3.13.17`, FastAPI `0.165.0`, Uvicorn `0.55.0`, Pydantic `2.14.4` | `IMPLEMENTED` (skeleton) |
| Database | SQLite 3 (WAL mode, `PRAGMA foreign_keys = ON`) | `PLANNED` (Phase 2) |
| Frontend | Vue `^3.5.46`, TypeScript `5.7.3`, Vite `4.5.14`, `vue-tsc` `2.2.12` | `IMPLEMENTED` (skeleton) |
| Desktop | Electron `^45.5.0` (`contextIsolation: true`, `nodeIntegration: false`, `sandbox: true`) | `BLOCKED` (Windows App Control) |
| AI Runtime | Ollama (local) behind `AIProvider` protocol; OpenAI API optional future | `PLANNED` (Phase 5) |

---

## 4. Audio Engine Design (`PROPOSED`)

### Library Choice (Windows)
- **Recommended:** `sounddevice` (PortAudio/WASAPI low-latency output) + `miniaudio`/`soundfile` (streaming decode) + **NumPy** (real-time mixing/equal-power crossfade), paired with `mutagen` (tags) and `librosa`/`aubio` (background BPM/energy).
- **Why not alternatives:** `playsound` lacks pause/seek/crossfade; `pygame.mixer` lacks sample-accurate DSP for crossfading/beatmatching; `python-vlc` requires external VLC; `pydub` + `simpleaudio` is offline-only and `simpleaudio` is unmaintained.

### Two-Deck Architecture
- **Phase 2 (v1):** Single-deck playback, play/pause/seek/volume, auto-skip corrupt files.
- **Phase 3:** Deck A & Deck B decode into ring buffers; NumPy mixer applies equal-power $\cos/\sin$ crossfade + loudness normalization + soft limiter.
- **Phase 7:** Beatgrid phase alignment and ±8% tempo-synced beatmatching (`pyrubberband`/WSOLA).

---

## 5. AI DJ Agent Design (`PLANNED` — Phase 5)

```
DJ Orchestrator ──► AIProvider (Protocol)
                       ├── OllamaProvider (Initial, http://127.0.0.1:11434, JSON mode, 10s timeout)
                       └── OpenAIProvider (Future)
```

- **Context Window Efficiency:** Backend pre-filters 25–50 eligible tracks from SQLite (playable, off cooldown, matching event genres) and sends them with Event Profile, Now Playing, and Last 10 Played tracks.
- **Validation Pipeline:** Parse JSON via Pydantic v2 -> verify `selected_track_id` exists in candidate pool -> verify repeat cooldown -> log to `ai_decisions`.
- **Fallback:** On timeout, Ollama offline, or invalid JSON, a deterministic scorer picks the best energy/BPM-matched track from the pool or fallback playlist.

---

## 6. Voice Interaction Design (`NOT_STARTED` — Phase 6)
- **Push-to-Talk Mic -> `faster-whisper` (local, Hindi/English/Hinglish) -> `rapidfuzz` library match (or AI mood match) -> Priority Queue (non-interrupting).**
- Raw voice audio is processed in memory and never saved to disk.

---

## 7. Security Rules
- Bind Uvicorn to `127.0.0.1`; allow `http://localhost:5173` and `http://127.0.0.1:5173` in CORS.
- Canonicalize all music file paths (`Path.resolve()`) and verify they reside inside user-approved library roots.
- Parameterize all SQLite queries; never log `.env` secrets or stack traces in production responses.
- Keep Electron `contextIsolation: true`, `nodeIntegration: false`, `sandbox: true`.
