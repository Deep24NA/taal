# API & Database Specification — Taal

## 1. FastAPI Endpoints

### Implemented (`IMPLEMENTED` in `backend/main.py`)
| Method | Path | Response (`200 OK`) |
|---|---|---|
| `GET` | `/` | `{"app": "Taal", "status": "running"}` |
| `GET` | `/health` | `{"status": "healthy"}` |
| `GET` | `/api/status` | `{"app": "Taal", "backend": "connected", "version": "0.1.0", "message": "Server is running successfully"}` |

**OpenAPI:** interactive docs at `http://127.0.0.1:8000/docs` (Swagger) and `/redoc`. The committed schema snapshot is `backend/openapi.json`; regenerate it with `poe openapi` after changing any endpoint or response model, and verify with `poe openapi-check`. Response models live in `backend/schemas/`.

### Proposed Endpoints (`PROPOSED` / `PLANNED`)
| Domain | Endpoints | Phase |
|---|---|---|
| **Library** | `POST /api/library/scan`, `GET /api/library/scan/status`, `GET /api/tracks`, `GET /api/tracks/{id}` | Phase 2 & 4 |
| **Playback** | `GET /api/playback/state`, `POST /api/playback/play`, `POST /api/playback/pause`, `POST /api/playback/next`, `POST /api/playback/seek`, `POST /api/playback/volume`, `POST /api/playback/crossfade` | Phase 2 & 3 |
| **Queue** | `GET /api/queue`, `POST /api/queue`, `PATCH /api/queue/reorder`, `DELETE /api/queue/{id}` | Phase 2 |
| **Events & AI** | `GET/POST /api/events`, `POST /api/events/{id}/activate`, `GET /api/ai/status`, `POST /api/ai/mode`, `POST /api/ai/nudge`, `GET /api/ai/decisions` | Phase 4 & 5 |
| **Requests** | `GET /api/requests`, `POST /api/requests/text`, `POST /api/requests/voice`, `POST /api/requests/{id}/approve`, `POST /api/requests/{id}/reject` | Phase 6 |
| **Live Telemetry** | `WS /ws/live` (pushes playback position, deck state, queue, AI status) | Phase 2+ |

---

## 2. Proposed SQLite Schema (`PLANNED` — Phase 2 & 4)

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS artists (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS albums (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    artist_id INTEGER REFERENCES artists(id) ON DELETE SET NULL,
    release_year INTEGER,
    UNIQUE(title, artist_id)
);

CREATE TABLE IF NOT EXISTS tracks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    file_path TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    artist_id INTEGER REFERENCES artists(id) ON DELETE SET NULL,
    album_id INTEGER REFERENCES albums(id) ON DELETE SET NULL,
    genre TEXT,
    language TEXT,
    duration_sec REAL NOT NULL,
    file_format TEXT NOT NULL,
    is_playable INTEGER NOT NULL DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS track_metadata (
    track_id INTEGER PRIMARY KEY REFERENCES tracks(id) ON DELETE CASCADE,
    bpm REAL,
    musical_key TEXT,
    energy_score REAL CHECK(energy_score BETWEEN 0.0 AND 1.0),
    loudness_lufs REAL,
    mood_tags TEXT, -- JSON array
    intro_sec REAL DEFAULT 0.0,
    outro_sec REAL,
    analyzed_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS playlists (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    is_fallback_pool INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS playlist_tracks (
    playlist_id INTEGER NOT NULL REFERENCES playlists(id) ON DELETE CASCADE,
    track_id INTEGER NOT NULL REFERENCES tracks(id) ON DELETE CASCADE,
    position INTEGER NOT NULL,
    PRIMARY KEY (playlist_id, track_id)
);

CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    event_type TEXT NOT NULL, -- 'haldi' | 'sangeet' | 'wedding' | 'party'
    target_energy REAL DEFAULT 0.6,
    preferred_genres TEXT, -- JSON array
    repeat_cooldown_min INTEGER DEFAULT 60,
    crossfade_sec REAL DEFAULT 6.0,
    ai_mode TEXT NOT NULL DEFAULT 'autonomous',
    is_active INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS queues (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER REFERENCES events(id) ON DELETE CASCADE,
    track_id INTEGER NOT NULL REFERENCES tracks(id) ON DELETE CASCADE,
    position INTEGER NOT NULL,
    source TEXT NOT NULL, -- 'manual' | 'ai' | 'guest_request' | 'fallback'
    is_locked INTEGER NOT NULL DEFAULT 0,
    status TEXT NOT NULL DEFAULT 'pending'
);

CREATE TABLE IF NOT EXISTS playback_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER REFERENCES events(id) ON DELETE SET NULL,
    track_id INTEGER NOT NULL REFERENCES tracks(id) ON DELETE CASCADE,
    source TEXT NOT NULL,
    started_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    was_skipped INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS guest_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER REFERENCES events(id) ON DELETE CASCADE,
    raw_input TEXT NOT NULL,
    input_type TEXT NOT NULL, -- 'text' | 'voice'
    detected_language TEXT,
    resolved_track_id INTEGER REFERENCES tracks(id) ON DELETE SET NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS ai_decisions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER REFERENCES events(id) ON DELETE CASCADE,
    provider TEXT NOT NULL,
    model_name TEXT NOT NULL,
    recommended_track_id INTEGER REFERENCES tracks(id) ON DELETE SET NULL,
    reasoning TEXT,
    validation_passed INTEGER NOT NULL,
    rejection_reason TEXT,
    latency_ms INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```
