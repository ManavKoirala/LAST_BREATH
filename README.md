# LAST BREATH — EARTH'S FINAL ECOSYSTEM

<p align="center">
  <strong>A journey to restore life on a dying Earth.</strong>
</p>

<p align="center">
  <a href="https://lastbreath-mk.vercel.app/"><strong>🎮 PLAY THE GAME</strong></a>
  &nbsp; | &nbsp;
  <a href="https://github.com/ManavKoirala/LAST_BREATH">GitHub Repository</a>
</p>

<p align="center">
  <em>Humanity does not survive by conquering nature. Humanity survives by restoring it.</em>
</p>

---

## 🌍 About the Project

**LAST BREATH — EARTH'S FINAL ECOSYSTEM** is a browser-based, third-person exploration and ecosystem-restoration game developed for **Intel Game for Good 2026 — Track 3: Humanity XP (Open Innovation)**.

Set in the year **2085**, the game takes place on a devastated Earth where environmental collapse has left ecosystems fragmented and struggling to survive.

You play as an explorer returning to abandoned research sites to investigate environmental damage and restore the natural systems that support life.

Explore a vast desert world, gather resources, craft restoration equipment, repair damaged infrastructure, revive vegetation, and help wildlife return to recovering habitats.

The experience combines exploration, resource management, crafting, environmental restoration, and ecosystem progression into one interactive game.

## 🎮 Play Online

<p align="center">
  <a href="https://lastbreath-mk.vercel.app/">
    <strong>▶ PLAY LAST BREATH</strong>
  </a>
</p>

**Live Game:** https://lastbreath-mk.vercel.app/

- Play directly in your web browser.
- No installation is required.
- No account or login is required for core gameplay.
- Game progress is saved locally in your browser.

The game is hosted on **Vercel** and is accessible through the public link above.

## ✨ Key Features

### Exploration and World

- Third-person 3D exploration powered by Three.js and WebGL.
- A procedurally generated 600 × 600 world.
- Desert landscapes, dunes, ridges, canyons, rivers, and eroded terrain.
- Abandoned research facilities, ruins, wreckage, and restoration locations.
- A rigged astronaut character with walking and running animations.
- Day and night cycle.

### Resource Gathering and Crafting

- Collect wood, stone, seeds, scrap, plastic, medicinal plants, and water.
- Inventory and equipment management.
- Workbench-based crafting with six recipes.
- Restoration equipment and deployable wildlife shelter.
- Equipment selection and resource-based progression.

### Ecosystem Restoration

- Restore damaged soil.
- Plant trees and revive vegetation.
- Collect and remove environmental waste.
- Repair and operate water purification infrastructure.
- Rescue injured wildlife.
- Establish wildlife habitats.
- Monitor ecosystem indicators as restoration progresses.

### Missions and Progression

- Five progressive mission chapters.
- Objectives and contextual hints.
- Discoverable locations and points of interest.
- Interactive world map based on the playable terrain.
- Local save system with Continue and automatic saving.

### Interface and Settings

- React-based game interface.
- Inventory, crafting, mission, map, and ecosystem advisor panels.
- Mouse sensitivity settings.
- Graphics quality and shadow settings.
- Save feedback and progress restoration.

## 🌱 Gameplay

The core gameplay loop is built around restoring an ecosystem through exploration and meaningful actions.

1. **Explore:** Travel across the devastated landscape and discover abandoned research facilities, resources, and restoration sites.
2. **Gather:** Collect materials needed to rebuild damaged environmental systems.
3. **Craft:** Use the workbench to create restoration equipment.
4. **Restore:** Repair water systems, improve soil, plant trees, remove waste, and support wildlife.
5. **Progress:** Complete mission objectives and monitor ecosystem indicators.
6. **Continue:** Discover new locations, save progress, and continue restoring the world.

## 🎯 Controls

| Input | Action |
|---|---|
| `W` / `A` / `S` / `D` | Move relative to camera direction |
| Mouse Movement | Look around while pointer is locked |
| Right Mouse Drag | Look around without pointer lock |
| Arrow Keys | Rotate the camera |
| `Space` | Jump |
| `Shift` | Sprint |
| `E` | Interact with nearby objects |
| Left Click | Request pointer lock or use equipped tool |
| `1–6` | Select equipment slot |
| `I` | Open inventory and equipment |
| `C` | Open workbench and crafting |
| `J` | Open missions and objectives |
| `M` | Open or close world map |
| `Escape` | Pause or close current panel |
| `F3` | Toggle movement diagnostics |

### Getting Started

1. Open the game and start a new game.
2. At the abandoned base, interact with the research terminal using `E`.
3. Collect three wood and at least one stone.
4. Open the workbench using `C` and craft the restoration shovel.
5. Collect seeds or craft a tree planting kit.
6. Equip the shovel using `2`.
7. Find the highlighted fertile soil and press `E` to plant.
8. Use `J` to review objectives and `M` to explore the map.

Your progress is saved in your browser, allowing you to continue later.

**Note:** Starting a new game can replace an existing save and requires confirmation.

## 🤖 Ecosystem AI and Intel OpenVINO

LAST BREATH includes an optional local AI-powered Ecosystem Advisor prototype using **scikit-learn, ONNX, and Intel OpenVINO**.

The advisor evaluates game-derived ecosystem indicators and ranks four possible restoration priorities:

1. Water purification.
2. Soil remediation.
3. Vegetation restoration.
4. Wildlife habitat restoration.

The game can provide ecosystem information such as:

- Soil health.
- Water quality.
- Pollution.
- Biodiversity.
- Vegetation indicators.
- Wildlife count.
- Inventory and restoration progress.

### Model Architecture

The included model uses:

- `StandardScaler` for input preprocessing.
- `MLPClassifier` from scikit-learn.
- Two hidden layers containing 24 and 16 ReLU units.
- ONNX for model portability.
- Intel OpenVINO for CPU-based inference.

The model was trained using **8,000 reproducible synthetic ecosystem states** with seed `20261215`.

### Model Evaluation

| Evaluation Metric | Result |
|---|---:|
| Training Accuracy | 94.93% |
| Held-out Test Accuracy | 93.95% |
| Macro F1 Score | 89.63% |
| Wildlife Habitat Class F1 | 73.33% |
| ONNX Model Size | 3,361 bytes |

**Important:** These metrics measure agreement with a synthetic prioritization rubric. They do not establish scientific ecological validity, and model confidence values are not calibrated ecological probabilities. The advisor provides recommendations; it does not automatically perform restoration.

### Running the AI Locally

The AI service is optional and is not required to play the publicly hosted game.

The ONNX model is included in the repository, so retraining is not necessary for inference.

From the project root, create and configure the Python environment:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r ai-service\requirements.txt
```

Start the local OpenVINO service:

```powershell
.\.venv\Scripts\python.exe -m uvicorn openvino_service:app --app-dir ai-service --host 127.0.0.1 --port 8010
```

Open the game locally, access the Ecosystem Advisor, and select **Analyze ecosystem locally**.

Health endpoint:

```text
http://127.0.0.1:8010/api/health
```

To reproduce model training and ONNX export:

```powershell
.\.venv\Scripts\python.exe ai-service\train_model.py
```

## 🛠️ Technology Stack

| Component | Technologies |
|---|---|
| 3D Game Engine | Three.js, WebGL |
| Game Development | JavaScript, HTML, CSS |
| Frontend Interface | React 19 |
| Build Tool | Vite 8 |
| Styling | Tailwind CSS 4 |
| UI Components | Radix UI, Lucide Icons |
| AI / Machine Learning | Python, scikit-learn |
| Model Format | ONNX |
| AI Runtime | Intel OpenVINO |
| Optional Backend | FastAPI, Pydantic, SQLAlchemy |
| Database Support | SQLite / PostgreSQL |
| Deployment | Vercel |
| Version Control | Git and GitHub |

## 🏗️ Project Architecture

```text
LAST_BREATH/
│
├── frontend/
│   ├── assets/                 # Astronaut model and game assets
│   ├── src/                    # React interface and UI components
│   ├── index.html              # Three.js game world and game logic
│   ├── package.json            # Frontend dependencies and scripts
│   ├── package-lock.json       # Dependency lockfile
│   ├── vite.config.js          # Vite configuration
│   └── vercel.json             # Vercel deployment configuration
│
├── backend/                    # Optional FastAPI backend
│   ├── app/                    # API, schemas, and database models
│   └── requirements.txt
│
├── ai-service/                 # Local AI and OpenVINO service
│   ├── models/                 # ONNX model and evaluation metrics
│   ├── train_model.py          # Model training and export
│   ├── openvino_service.py     # OpenVINO inference API
│   ├── test_openvino_service.py
│   └── requirements.txt
│
├── docs/                       # Technical documentation
│   └── archive/                # Preserved legacy source
│
├── .env.example
├── .gitignore
├── README.md
└── render.yaml                 # Optional legacy backend blueprint
```

## 💻 Local Installation and Setup

### Prerequisites

- Node.js and npm.
- Git.
- A modern web browser with WebGL support.

### 1. Clone the Repository

```powershell
git clone https://github.com/ManavKoirala/LAST_BREATH.git
```

### 2. Navigate to the Frontend

```powershell
cd LAST_BREATH\frontend
```

### 3. Install Dependencies

```powershell
npm ci
```

### 4. Start the Development Server

```powershell
npm run dev
```

Open the local URL printed by Vite in your browser.

### 5. Build for Production

```powershell
npm run build
```

To preview the production build locally:

```powershell
npm run preview
```

## ☁️ Deployment

The game is deployed as a static frontend application using **Vercel**.

**Live deployment:** https://lastbreath-mk.vercel.app/

The frontend can run independently without requiring a hosted FastAPI backend, database, or cloud AI service for core gameplay.

### Vercel Configuration

| Setting | Configuration |
|---|---|
| Root Directory | `frontend` |
| Framework Preset | Vite |
| Install Command | `npm ci` |
| Build Command | `npm run build` |
| Output Directory | `dist` |
| Environment Variables | None required for core gameplay |

The optional OpenVINO AI service runs locally and is not required for the public browser deployment.

### Save System

Game progress is stored using browser `localStorage`.

- Saves are specific to the browser profile and device.
- Clearing browser site data can erase saved progress.
- Saves do not automatically transfer between devices or browsers.
- A hosted database is not required for the core game.

**External dependencies:** Three.js r128 and the Bricolage Grotesque web font load from external CDNs and therefore require network access. The GLTFLoader and astronaut model are bundled locally.

## 🧪 Testing and Verification

The project includes automated checks for the local AI service and build process.

Reported development verification includes:

- Successful frontend production build.
- Python compilation checks.
- OpenVINO inference tests.
- AI service API tests.
- Dependency and configuration checks.
- Git whitespace and diff checks.

The public Vercel deployment has also been opened and manually checked by the project owner, who confirmed that the game works.

## 👥 Creators

**Manav Koirala · Sandesh Kunwar · Alan Basnet · Dhendup Norphel Sherpa**

## 🏆 Hackathon

Developed for:

**Intel Game for Good 2026**

**Track 3 — Humanity XP (Open Innovation)**

## 🙏 Assets and Acknowledgements

- The rigged astronaut model is credited to Grab3D under CC0 1.0, as documented in `frontend/assets/ASSET_LICENSES.md`.
- The Three.js r128 GLTFLoader is credited under the MIT License.
- Three.js r128 is loaded from cdnjs at runtime.
- Other asset and dependency acknowledgements are documented in the project files.

## ⚠️ Limitations

- The AI model uses synthetic training data and is not scientifically validated for real-world ecological decisions.
- Vegetation is represented by a game-derived proxy rather than direct environmental measurements.
- Core game saves are browser-local.
- The optional AI advisor requires the local OpenVINO service.
- Three.js and the web font require external network access.
- The repository does not currently include a project-wide `LICENSE` file. Third-party asset licenses apply only to their respective assets.

---

<p align="center">
  <strong>LAST BREATH — EARTH'S FINAL ECOSYSTEM</strong>
  <br>
  Restoring nature. Rebuilding hope. Giving Earth another chance.
  <br><br>
  <a href="https://lastbreath-mk.vercel.app/">🎮 Play Now</a>
  &nbsp; | &nbsp;
  <a href="https://github.com/ManavKoirala/LAST_BREATH">⭐ View on GitHub</a>
</p>
