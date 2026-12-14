# Architecture

## Repository layout

- `frontend/` contains the Vite app, Three.js game, React UI, styles, and game assets. `frontend/index.html` owns the world and game loop; `frontend/src/game-ui.jsx` mounts the UI.
- `backend/` contains an optional FastAPI game API, Pydantic schemas, SQLAlchemy models, and database configuration.
- `ai-service/` contains the optional local inference API, synthetic-data training/export script, ONNX model, metrics, and tests. It is deliberately separate from the hosted frontend and regular game backend.
- `docs/archive/` preserves the supplied original HTML prototype and the previous legacy static server source. Local phase backups are preserved under the Git-ignored `backups/` directory.
- No separate database folder is needed: database models are in `backend/app/models.py`; the browser game uses localStorage for its primary save path.

## Frontend and game/UI bridge

The Three.js r128 scene and gameplay remain in `frontend/index.html`: terrain generation, instanced props and vegetation, collision lists, player state/input, inventory, crafting, restoration, wildlife, missions, map, atmosphere, and save/load. Vite builds the React 19 interface from `frontend/src/game-ui.jsx`, with Tailwind CSS and Radix UI primitives. `window.LBGame` exposes game snapshots/actions; `window.LBUI` exposes UI refresh, panels, progress, notifications, and save status. The React layer does not replace the Three.js game loop.

The Vite plugin emits the local GLTFLoader and astronaut GLB into the build. Three.js r128 and Google Fonts remain CDN resources. No project secrets are embedded in frontend configuration.

## Player and world update

The player controller is the only code that sets the player root's world position. Movement is camera-relative and normalizes diagonals. It uses acceleration/braking, axis-separated collision checks, terrain-mesh height sampling, a ±296 movement bound, sprint stamina, and edge-triggered jumping. Keyboard state is cleared on UI panels and focus/visibility loss. The astronaut uses the rigged asset's walk/run clips plus small procedural pose adjustments; hip horizontal animation tracks are stripped so the animation does not independently translate the player root.

The world uses a 600 × 600 terrain with 240 × 240 subdivisions. Foundation pads are included in terrain generation for facilities and larger structures. Restoration recolors only vertices in the changed local area. Repeated vegetation/resource assets use instancing where the current implementation supports it.

These are source-level descriptions, not claims of visual or performance verification. The most recent gameplay/browser session was the single authorized session documented in the project history; no browser or gameplay session was run after later source and repository changes.

## Persistence and optional services

The game writes the full local save to browser localStorage, autosaves during active play every five seconds, and saves after important events and page lifecycle events. Guest identifiers and optional remote persistence are attempted only for localhost or when `localStorage.lastbreath_api` is explicitly configured. Failures are caught; core game play does not depend on FastAPI or a database.

The regular backend API uses deterministic ecosystem recommendations and optional SQL persistence. It does **not** load the trained ONNX model. The separate local AI service at `ai-service/` loads the included model with OpenVINO on CPU and serves `POST /api/ai/recommendations`. The browser requests that endpoint only when the player selects local analysis in the Ecosystem Advisor. Missing service/model status is surfaced rather than shown as AI output.

## Service/data flow

```mermaid
flowchart LR
  Browser[Static Vite game] --> Local[Browser localStorage]
  Browser -. optional localhost save .-> API[FastAPI game API]
  API --> DB[(SQLite or PostgreSQL)]
  Browser -. player-requested local advice .-> AIsvc[Local AI FastAPI]
  AIsvc --> OV[OpenVINO CPU]
  OV --> Model[Trained ONNX prototype]
```

The public static frontend requires neither optional service. The AI prototype uses synthetic training labels and is not scientifically validated.

## Deployment

Vercel should use `frontend/` as its project root, with `npm ci`, `npm run build`, and `dist` output. There are no client-side URL routes, so no SPA rewrite is required. The root `render.yaml` is an optional legacy backend blueprint and is not used by the Vercel frontend deployment.
