# LAST BREATH — EARTH'S FINAL ECOSYSTEM

**LAST BREATH** is a browser-based third-person exploration and ecosystem-restoration game built for **Intel Game for Good 2026, Track 3 — Humanity XP (Open Innovation)**. Set on a devastated Earth in 2085, it asks players to rebuild the conditions for life through exploration, resource gathering, restoration work, and wildlife recovery.

> Humanity does not survive by conquering nature. Humanity survives by restoring it.

## About the game

In 2085, environmental collapse has left Earth’s remaining ecosystems fragmented and failing. You are an explorer returning to abandoned research sites to understand the damage and restore the systems that can support life. The world includes a 600 × 600 terrain, dunes, ridges, canyon country, facilities, wreck sites, water, vegetation, and wildlife.

The game’s focus is ecological restoration. Players collect materials, craft tools, repair water infrastructure, prepare soil, plant trees, treat injured wildlife, and create habitat. Missions and ecosystem indicators give context to this work.

## What players do

The implemented gameplay loop is:

1. Explore the desert and locate research stations, resources, and restoration sites.
2. Collect wood, stone, seeds, scrap, plastic, medicinal plants, and water.
3. Use the workbench to craft restoration equipment.
4. Restore soil, plant trees, remove waste, repair and use the purifier, and support wildlife.
5. Follow mission objectives and watch ecosystem indicators respond to restoration progress.
6. Use the world map to find discovered locations, then save locally and continue later.

The game includes five mission chapters, inventory and crafting, restoration tools, planting, wildlife encounters, ecosystem indicators, a map, and browser-local saves. Settings include mouse sensitivity, graphics quality, and shadows. The game currently has no audio system.

## Story and world

The setting is an abandoned future Earth, not a separate alien world. Wind-worn desert, dry river country, eroded ridges, research facilities, wreckage, damaged water, and surviving vegetation describe a world under ecological stress. The player’s task is to re-establish the conditions that allow plants and wildlife to return.

## Features

- Third-person Three.js exploration with camera-relative WASD movement, sprinting, jumping, collision checks, and terrain-based grounding.
- A 600 × 600 generated world with a 240 × 240 terrain grid, world boundary, rivers, ridges, facilities, ruins, wreckage, and points of interest.
- Rigged spacesuit explorer with walk/run clips and a built-in fallback if the model fails to load.
- Resource collection, inventory, six crafting recipes, equipment selection, and deployable wildlife shelter.
- Soil restoration, tree planting, waste collection, water purification, injured-wildlife rescue, and ecosystem indicators.
- Five progressive mission chapters, contextual hints, and location discovery.
- World map with terrain derived from the playable world, discovered locations, zoom, and recenter controls.
- Continuous six-minute day/night cycle.
- LocalStorage save, Continue, five-second active-game autosave, and save feedback.
- React interface using Tailwind CSS and Radix-based dialog, tab, form, and progress components.
- Optional local ecosystem recommendation prototype using scikit-learn, ONNX, and OpenVINO CPU inference.

Feature presence in source does not imply a full gameplay QA pass. The last authorized gameplay session verified only a limited set of core interactions. The source and deployment organization have changed since that session; those changes have not been browser/runtime tested.

## Controls

| Input | Action |
| --- | --- |
| **W / A / S / D** | Move relative to camera heading |
| **Mouse movement** | Look while pointer is locked |
| **Right mouse drag** | Look without pointer lock |
| **Arrow keys** | Rotate the camera |
| **Space** | Jump once per press |
| **Shift** | Sprint while held |
| **E** | Interact with a nearby object; plant when the planting prompt is active |
| **Left click** | Request pointer lock when unlocked; use the equipped tool when locked |
| **1–6** | Select an owned equipment slot |
| **I** | Inventory and equipment |
| **C** | Workbench and crafting |
| **J** | Missions and objectives |
| **M** | Open or close the map |
| **Escape** | Pause, or close the current panel |
| **F3** | Toggle movement diagnostics |

### Beginner guide

Start a new game from the title screen. At the abandoned base, use **E** at the research terminal to read the opening objective. Collect three wood and at least one stone, then use the workbench (**C**) to craft the restoration shovel. Collect seeds from seed pods or craft a tree planting kit. Equip the shovel with **2**, find the highlighted fertile soil, and press **E** to plant. Use **J** to review objectives and **M** to view the map. Progress saves on this device while playing and after important actions.

Starting a new game can replace an existing save and requires confirmation. Continue is disabled if the browser has no valid local save.

## Technology stack

- **Game:** JavaScript, Three.js r128, WebGL, HTML and CSS.
- **Interface:** React 19, Vite 8, Tailwind CSS 4, Radix UI primitives, and Lucide icons.
- **Optional backend:** Python, FastAPI, Pydantic, SQLAlchemy, SQLite or PostgreSQL.
- **Optional local AI:** scikit-learn, ONNX, NumPy, and Intel OpenVINO CPU inference.

The Three.js game loop and gameplay remain in `frontend/index.html`. The React interface is in `frontend/src/game-ui.jsx` and communicates with the game through `window.LBGame` and `window.LBUI`.

## Ecosystem AI and Intel OpenVINO

The optional Ecosystem Advisor ranks four possible restoration actions:

1. Water purification.
2. Soil remediation.
3. Vegetation restoration.
4. Wildlife habitat restoration.

When requested, the game sends soil health, water quality, pollution, biodiversity, a game-derived vegetation proxy, wildlife count, inventory, and progress to the separate local FastAPI service. OpenVINO loads the included ONNX model on **CPU** and returns class probabilities. The hosted browser game does not need this service, a hosted backend, cloud AI, or a database. If the local service or model is unavailable, the Advisor reports that instead of presenting deterministic fallback output as model inference.

The included model is a small `StandardScaler` + `MLPClassifier` with 24 and 16 ReLU hidden units. It was trained on 8,000 reproducible synthetic ecosystem states (seed `20261215`) whose labels come from a transparent prioritization rubric. The model is a technical demonstration, not a scientifically validated ecological tool. Its confidence values are not calibrated ecological probabilities.

| Evaluation | Result |
| --- | ---: |
| Training accuracy | 94.93% |
| Held-out test accuracy | 93.95% |
| Macro F1 | 89.63% |
| Wildlife habitat class F1 | 73.33% |
| ONNX model size | 3,361 bytes |

Metrics are stored in `ai-service/models/training_metrics.json`. The dataset is generated in memory by `ai-service/train_model.py`; no unrelated or external dataset is required. Reproduce training and ONNX export only when needed:

```powershell
Set-Location C:\Users\manav\OneDrive\Desktop\LAST-BREATH
.\.venv\Scripts\python.exe ai-service\train_model.py
```

## Installation and local setup (Windows PowerShell)

Clone the repository and install frontend dependencies:

```powershell
git clone https://github.com/Sand3shh/-LAST-BREATH.git
Set-Location .\-LAST-BREATH\frontend
npm ci
npm run dev
```

Open **http://127.0.0.1:4173**. The Vite server binds to loopback port 4173. To build and preview the static frontend:

```powershell
npm run build
npm run preview
```

### Optional local OpenVINO service

Use a separate PowerShell window from the repository root. Python 3.11 is recommended. The ONNX model is included, so retraining is not required to run inference.

```powershell
Set-Location C:\Users\manav\OneDrive\Desktop\LAST-BREATH
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r ai-service\requirements.txt
.\.venv\Scripts\python.exe -m uvicorn openvino_service:app --app-dir ai-service --host 127.0.0.1 --port 8010
```

Start the frontend separately using the commands above. In the game, open an interface panel, choose **Ecosystem advisor**, and select **Analyze ecosystem locally**. The API health endpoint is `http://127.0.0.1:8010/api/health`.

Run the local AI tests without starting a server:

```powershell
Set-Location C:\Users\manav\OneDrive\Desktop\LAST-BREATH\ai-service
..\.venv\Scripts\python.exe -m unittest -v test_openvino_service.py
```

### Optional FastAPI game backend

The separate `backend/` service provides optional guest saves, ecosystem snapshots, mission progress, and deterministic recommendations. The browser game uses localStorage as its primary save path; the backend is not required for core play or Vercel hosting. Its SQLAlchemy models create the configured tables at service startup. The default database is local SQLite; PostgreSQL can be configured with `DATABASE_URL`.

```powershell
Set-Location C:\Users\manav\OneDrive\Desktop\LAST-BREATH
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
Set-Location .\backend
..\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

The regular backend recommendation endpoint is deterministic. **It does not load or call the trained ONNX model.** The actual OpenVINO inference is in the separate `ai-service/` service.

## Hosting on Vercel

The public browser game is a static Vite frontend. The user can manually import the GitHub repository into Vercel and configure:

| Vercel setting | Value |
| --- | --- |
| Root Directory | `frontend` |
| Framework Preset | Vite |
| Install Command | `npm ci` |
| Build Command | `npm run build` |
| Output Directory | `dist` |
| Environment Variables | None required for core gameplay |

The same build settings are recorded in `frontend/vercel.json`. No SPA rewrite is required because the app has no client-side URL routes. After Vercel finishes its build, it provides the public project URL. **No public deployment has been created by this project preparation.**

The frontend’s optional guest-save code only selects a backend URL on localhost or when a player explicitly sets `localStorage.lastbreath_api`. On a hosted domain that setting is empty by default. Core gameplay and browser-local saves do not call FastAPI, a database, or cloud AI.

The game loads Three.js r128 from cdnjs and Bricolage Grotesque from Google Fonts. Those two resources need network access; a system font is used if the web font cannot load. The GLTFLoader and astronaut model are bundled locally into the production output.

## Save system

Progress is stored in the browser’s localStorage. It is specific to that browser profile and device. Clearing site data can erase the save, and saves do not automatically transfer between browsers or devices. The optional backend is separate and is not needed for the public game.

## Project architecture

```text
LAST-BREATH/
├── frontend/
│   ├── assets/                 # Astronaut GLB, GLTFLoader, asset license notes
│   ├── src/                    # React interface, styles, Radix-based UI components
│   ├── index.html              # Three.js world, game loop, controls and game/UI bridge
│   ├── package.json            # Frontend scripts and dependencies
│   ├── package-lock.json       # Reproducible npm dependency lockfile
│   ├── vite.config.js          # Vite, Tailwind and local game asset bundling
│   └── vercel.json             # Frontend build/output settings
├── backend/                    # Optional FastAPI, schemas, SQLAlchemy models
├── ai-service/                 # Optional local OpenVINO API, training code, ONNX, metrics and tests
├── docs/                       # Architecture, AI, performance and demo documentation
│   └── archive/                # Preserved original prototype and legacy server source
├── backups/                    # Local phase backups; excluded from Git
├── .env.example                # Example optional backend/local AI configuration
├── .gitignore
├── README.md
└── render.yaml                 # Optional legacy backend deployment blueprint; not needed for Vercel
```

There is no separate `database/` directory: database tables are defined in `backend/app/models.py`. The browser game itself uses localStorage rather than a database.

## Creators and credits

The game menu credits the following creators. No individual roles are assigned here:

**Manav Koirala · Sandesh Kunwar · Alan Basnet · Dhendup Norphel Sherpa**

## Hackathon

Developed for **Intel Game for Good 2026** — **Track 3: Humanity XP (Open Innovation)**. No award, finalist status, or endorsement is claimed.

## Assets and acknowledgements

- The rigged astronaut model is credited in `frontend/assets/ASSET_LICENSES.md` to Grab3D and marked CC0 1.0.
- The Three.js r128 GLTFLoader is credited in that same file under the MIT License.
- Three.js r128 itself is loaded from cdnjs at runtime.

## Limitations and verification

- AI labels and evaluation data are synthetic; the recommendation model is not scientifically validated.
- The vegetation input is a game-derived proxy, not a direct measurement.
- Saves are browser-local unless a player separately configures an optional backend.
- Three.js and the web font load from external CDNs.
- The only authorized gameplay/browser session was limited; movement, restoration, map, save, and visual behavior were not comprehensively tested. No browser/game session was run after the latest code and repository changes. A production build and in-process AI tests are not substitutes for visual gameplay verification.
- No project-wide `LICENSE` file is present. The third-party asset licenses above apply only to those assets; no general reuse license for the project is implied.
