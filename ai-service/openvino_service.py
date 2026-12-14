"""Local OpenVINO CPU inference service for the synthetic restoration advisor."""
import os, time
from pathlib import Path
import numpy as np
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from ecosystem_engine import recommend

MODEL_PATH = Path(os.getenv("OPENVINO_MODEL", str(Path(__file__).resolve().parent / "models" / "ecosystem_advisor.onnx"))).expanduser()
app = FastAPI(title="Last Breath Local Ecosystem AI")
app.add_middleware(CORSMiddleware, allow_origins=["http://127.0.0.1:4173", "http://localhost:4173"], allow_methods=["GET", "POST"], allow_headers=["Content-Type"])
core = compiled = None
load_error = None
try:
    from openvino import Core
    if MODEL_PATH.is_file():
        core = Core(); compiled = core.compile_model(str(MODEL_PATH), "CPU")
except Exception as exc:
    load_error = str(exc)

class State(BaseModel):
    biodiversity: float = Field(ge=0, le=100)
    soil_health: float = Field(ge=0, le=100)
    water_quality: float = Field(ge=0, le=100)
    pollution: float = Field(ge=0, le=100)
    vegetation_coverage: float = Field(ge=0, le=100)
    wildlife_population: int = Field(ge=0)
    available_resources: dict[str, int] = Field(default_factory=dict)
    progress: dict[str, int] = Field(default_factory=dict)

@app.get("/api/health")
def health():
    return {"status": "ok", "engine": "openvino_cpu" if compiled else "deterministic_fallback", "model_available": bool(compiled), "model_path": str(MODEL_PATH), "load_error": load_error}

@app.post("/api/ai/recommendations")
def infer(state: State):
    start = time.perf_counter(); data = state.model_dump()
    if compiled is None:
        return {**recommend(data), "engine": "deterministic_fallback", "is_machine_learning": False, "inference_ms": round((time.perf_counter()-start)*1000, 3), "model_status": load_error or "No compatible ONNX model configured."}
    inv = data["available_resources"]
    vector = np.array([[data["soil_health"], data["water_quality"], data["pollution"], data["biodiversity"], data["vegetation_coverage"], data["wildlife_population"], inv.get("wood",0), inv.get("seeds",0), inv.get("scrap",0)+inv.get("plastic",0)]], dtype=np.float32)
    try:
        output = compiled([vector])
        scores = next(np.asarray(output[o]).reshape(-1) for o in compiled.outputs if np.asarray(output[o]).size == 4).astype(float)
        if scores.size != 4 or not np.isfinite(scores).all(): raise ValueError("Model must return four finite class probabilities")
        names = ["water_purification", "soil_remediation", "vegetation_restoration", "wildlife_habitat_restoration"]
        explanations = ["Prioritize the purification station and contaminated water.", "Prepare damaged soil before expanding plantings.", "Collect seed pods and restore suitable planting areas.", "Build habitat when the recovering ecosystem can support wildlife."]
        order = np.argsort(scores)[::-1][:3]
        return {"engine":"openvino_cpu", "device":"CPU", "is_machine_learning":True,
                "synthetic_prototype":True,
                "recommendations":[{"action":names[int(i)], "confidence":round(float(scores[i]),5), "reason":explanations[int(i)]} for i in order],
                "inference_ms":round((time.perf_counter()-start)*1000,3),
                "note":"Prototype trained on synthetic labels; not scientifically validated or calibrated."}
    except Exception as exc:
        return {**recommend(data), "engine":"deterministic_fallback", "is_machine_learning":False,
                "inference_ms":round((time.perf_counter()-start)*1000,3), "model_status":str(exc)}
