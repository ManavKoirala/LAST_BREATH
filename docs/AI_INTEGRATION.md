# Local ecosystem AI prototype

## What it is

`ai-service/train_model.py` generates 8,000 reproducible synthetic ecosystem states (seed `20261215`), creates labels from a transparent prioritization rubric, trains a small `StandardScaler` + scikit-learn `MLPClassifier` (24 and 16 hidden units), exports its learned weights and scaling into a standard ONNX graph, and validates that OpenVINO compiles and executes it on CPU. The persisted held-out metrics are in `ai-service/models/training_metrics.json`.

This is a genuine trained-model software demonstration. The labels and test data are synthetic, the model is not scientifically validated, and its class probabilities are not calibrated ecological confidence or forecasts.

## Setup and run

From the repository root in PowerShell (Python 3.11 recommended), install the AI dependencies and run the service:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r ai-service\requirements.txt
```

The model is already included, so training is not part of normal setup. To reproduce training/export and regenerate the model and metrics, run `..venvScriptspython.exe ai-service	rain_model.py` from the repository root.

In a second PowerShell window, from the repository root, start the local CPU inference API:

```powershell
.\.venv\Scripts\python.exe -m uvicorn openvino_service:app --app-dir ai-service --host 127.0.0.1 --port 8010
```

Start the game separately from `frontend/` with `npm ci` and `npm run dev`; the Vite URL is `http://127.0.0.1:4173`. The AI service is at `http://127.0.0.1:8010`. Open a game interface panel, choose **Ecosystem advisor**, then choose **Analyze ecosystem locally**. It sends current game indicators and inventory to `POST /api/ai/recommendations`; the UI displays the actual OpenVINO CPU result. `GET /api/health` reports whether the ONNX model loaded. No browser/game runtime verification is implied by the build or unit tests.

## Model contract

- Input: float32 `[batch, 9]`, ordered as soil health, water quality, pollution, biodiversity, vegetation coverage proxy, wildlife count, wood, seeds, and combined scrap/plastic.
- Output: float32 `[batch, 4]` class probabilities in this order: water purification, soil remediation, vegetation restoration, wildlife habitat restoration.
- OpenVINO target: `CPU`.
- Missing/incompatible model: endpoint identifies deterministic fallback with `is_machine_learning: false`; the game UI reports that inference is unavailable instead of presenting fallback output as AI.

The vegetation value is a game-derived proxy based on planted trees and restored soil, not a direct field measurement. The regular backend advisor remains deterministic and optional; the browser's explicit local AI button calls this separate localhost service.
