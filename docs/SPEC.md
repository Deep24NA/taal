# Product & Requirements Specification — Taal

## 1. Vision & Scope
Taal is an **offline-capable, local-first AI DJ application for Windows**. It continuously plays local music, manages mood and energy for events (Haldi, Sangeet, weddings, parties), handles Hindi/English guest requests without interrupting the current song, and performs smooth DJ transitions—while always letting a human operator override.

**Out of Scope (v1.0):** Cloud streaming (Spotify/YouTube), multi-room sync, stem separation, mobile companion app.

---

## 2. Operator Workflow (Lifecycle)
1. **Setup:** Launch Taal -> verify audio output & Ollama status (if offline, warn and continue in Manual/Fallback mode). Select/create an **Event Profile** (type, target energy, preferred genres, repeat cooldown, crossfade duration).
2. **Library:** Point Taal to local music folders -> background scan indexes tags & computes BPM/energy/loudness without freezing UI or playback.
3. **Live Playback:** Deck A plays current track; Deck B preloads next track. When queue drops below 2 tracks, AI selects upcoming songs.
4. **Guest Requests:** Guests/operator submit text or Push-to-Talk voice requests (Hindi/English). Approved requests enter the **upcoming queue**—never cutting off the current song.
5. **Manual Control:** Operator can Play/Pause, Skip (crossfade now), adjust volume/crossfader, reorder/lock queue, nudge energy (`Chill`/`Peak`), or switch to `Manual` mode at any time.

---

## 3. Core Functional Requirements

| ID | Requirement | Phase | Status |
|---|---|---|---|
| **FR-001** | Scan local folders for `.mp3`, `.wav`, `.flac`, `.ogg`, `.m4a` and extract tags (`mutagen`) | Phase 2 | `NOT_STARTED` |
| **FR-002** | Play, pause, seek, and control volume reliably on Windows | Phase 2 | `NOT_STARTED` |
| **FR-003** | Maintain a persistent, editable queue of upcoming tracks | Phase 2 | `NOT_STARTED` |
| **FR-004** | Perform smooth two-deck equal-power crossfades and loudness normalization | Phase 3 | `NOT_STARTED` |
| **FR-005** | Analyze BPM, energy, and key in background; filter library by BPM/genre/energy | Phase 4 | `NOT_STARTED` |
| **FR-006** | AI DJ (`OllamaProvider`) recommends upcoming tracks as structured JSON | Phase 5 | `NOT_STARTED` |
| **FR-007** | Backend validates AI track IDs, repeat rules, and falls back deterministically on AI failure | Phase 5 | `NOT_STARTED` |
| **FR-008** | Accept Hindi/English text & voice guest requests without interrupting the active track | Phase 6 | `NOT_STARTED` |
| **FR-009** | Beatmatch tempo-compatible tracks (±8% BPM) during transitions | Phase 7 | `NOT_STARTED` |
| **FR-010** | Expose `/health` and `/api/status` and display live backend status in Vue | Phase 1 | `IN_PROGRESS` |

---

## 4. Key Non-Functional Targets (`PROPOSED`)
- **Zero-Dead-Air:** Audio playback never stops or stutters if Ollama crashes or times out.
- **Offline-First:** Playback, SQLite, Whisper STT, and Ollama run 100% without internet.
- **Responsiveness:** Manual transport controls respond in `< 150ms`; API calls `< 50ms`.
- **Stability:** `>= 6 hours` continuous playback without crashes or memory leaks (verified in Phase 8).
- **Security:** `127.0.0.1` binding, canonical path validation against approved library roots, strict AI output validation.

---

## 5. UI/UX Guidelines (`PROPOSED`)
Dark-themed (`#121214` / `#171717`), high-contrast dashboard built for dimly lit venues:
- **Top Bar:** Active Event selector, Energy Nudge (`Chill`/`Peak`), AI Status badge (`Autonomous` / `Fallback` / `Offline`), Master Volume.
- **Now Playing Bar:** Active Deck + Preloaded Deck, BPM/energy badges, waveform/progress, large transport buttons (`>= 48px`), Crossfade Now, Manual Crossfader.
- **Main Area:** Left = Upcoming Queue (tagged `AI`, `Guest`, `Manual`, `Fallback` with lock/reorder); Right = Guest Requests (text + Push-to-Talk mic) & AI reasoning feed.
- **Bottom:** Searchable Music Library browser with one-click `+ Queue` / `Play Next`.
