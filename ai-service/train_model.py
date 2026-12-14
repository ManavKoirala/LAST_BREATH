"""Train and export the small synthetic restoration advisor prototype.

The labels come from a transparent synthetic prioritization rubric. This is a
software demonstration, not ecological research or a validated forecast.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import onnx
import openvino as ov
from onnx import TensorProto, helper, numpy_helper
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
MODEL_DIR = ROOT / "models"
MODEL_PATH = MODEL_DIR / "ecosystem_advisor.onnx"
METRICS_PATH = MODEL_DIR / "training_metrics.json"
FEATURES = ["soil_health", "water_quality", "pollution", "biodiversity",
            "vegetation_coverage", "wildlife_population", "resource_wood",
            "resource_seeds", "resource_materials"]
ACTIONS = ["water_purification", "soil_remediation",
           "vegetation_restoration", "wildlife_habitat_restoration"]


def generate_dataset(samples: int = 8000, seed: int = 20261215):
    """Generate reproducible indicator/resource states and synthetic labels."""
    rng = np.random.default_rng(seed)
    soil = rng.uniform(0, 100, samples)
    water = rng.uniform(0, 100, samples)
    pollution = rng.uniform(0, 100, samples)
    biodiversity = rng.uniform(0, 100, samples)
    vegetation = np.clip(.58 * biodiversity + .22 * soil + rng.normal(0, 17, samples), 0, 100)
    wildlife = np.maximum(0, np.rint((biodiversity * .12) + rng.normal(0, 4, samples))).astype(np.float32)
    wood = rng.integers(0, 13, samples)
    seeds = rng.integers(0, 13, samples)
    materials = rng.integers(0, 13, samples)
    X = np.column_stack([soil, water, pollution, biodiversity, vegetation,
                         wildlife, wood, seeds, materials]).astype(np.float32)

    # Synthetic training rubric: choose the largest actionable ecosystem deficit.
    water_score = np.maximum(0, 62 - water) + np.maximum(0, pollution - 48) * .18 + np.maximum(0, 4 - materials) * 1.2
    soil_score = np.maximum(0, 60 - soil) + np.maximum(0, pollution - 68) * .12
    vegetation_score = np.maximum(0, 56 - vegetation) + np.minimum(seeds, 6) * .9
    habitat_score = np.where((biodiversity >= 38) & (wildlife < 4), 34 + (biodiversity - 38) * .2, 0)
    scores = np.column_stack([water_score, soil_score, vegetation_score, habitat_score])
    y = np.argmax(scores, axis=1).astype(np.int64)
    return X, y


def export_standard_onnx(pipeline, path: Path):
    """Export learned MLP weights as portable ONNX math (no ai.onnx.ml ops)."""
    scaler = pipeline.named_steps["standardscaler"]
    mlp = pipeline.named_steps["mlpclassifier"]
    weights, biases = [w.astype(np.float32) for w in mlp.coefs_], [b.astype(np.float32) for b in mlp.intercepts_]
    # Fold StandardScaler into the first affine layer so the graph uses common ops only.
    weights[0] = weights[0] / scaler.scale_.astype(np.float32)[:, None]
    biases[0] = biases[0] - (scaler.mean_.astype(np.float32) / scaler.scale_.astype(np.float32)) @ mlp.coefs_[0].astype(np.float32)
    nodes, initializers, previous = [], [], "ecosystem_features"
    for layer, (weight, bias) in enumerate(zip(weights, biases)):
        w_name, b_name, mm_name, affine_name = f"W{layer}", f"B{layer}", f"MatMul{layer}", f"Affine{layer}"
        initializers.extend([numpy_helper.from_array(weight, w_name), numpy_helper.from_array(bias, b_name)])
        nodes.append(helper.make_node("MatMul", [previous, w_name], [mm_name]))
        nodes.append(helper.make_node("Add", [mm_name, b_name], [affine_name]))
        if layer < len(weights) - 1:
            activated = f"Relu{layer}"
            nodes.append(helper.make_node("Relu", [affine_name], [activated]))
            previous = activated
        else:
            nodes.append(helper.make_node("Softmax", [affine_name], ["class_probabilities"], axis=1))
    graph = helper.make_graph(nodes, "last_breath_synthetic_ecosystem_advisor",
                              [helper.make_tensor_value_info("ecosystem_features", TensorProto.FLOAT, [None, len(FEATURES)])],
                              [helper.make_tensor_value_info("class_probabilities", TensorProto.FLOAT, [None, len(ACTIONS)])],
                              initializer=initializers)
    model = helper.make_model(graph, opset_imports=[helper.make_opsetid("", 17)], producer_name="last-breath-synthetic-demo")
    model.ir_version = 10
    onnx.checker.check_model(model)
    onnx.save_model(model, path)


def main():
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    X, y = generate_dataset()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=.25, random_state=41, stratify=y)
    model = make_pipeline(StandardScaler(), MLPClassifier(hidden_layer_sizes=(24, 16),
                                  activation="relu", solver="adam", alpha=.002,
                                  max_iter=300, early_stopping=True,
                                  validation_fraction=.15, n_iter_no_change=18,
                                  random_state=41))
    model.fit(X_train, y_train)
    predicted = model.predict(X_test)
    report = classification_report(y_test, predicted, labels=np.arange(4),
                                   target_names=ACTIONS, output_dict=True, zero_division=0)
    export_standard_onnx(model, MODEL_PATH)

    # Validate the exported graph by compiling and executing it with OpenVINO CPU.
    core = ov.Core()
    compiled = core.compile_model(str(MODEL_PATH), "CPU")
    output = compiled([X_test[:1]])
    probability_output = np.asarray(output[compiled.output(0)]).reshape(-1)
    sklearn_probability = model.predict_proba(X_test[:1]).reshape(-1)
    if probability_output.size != 4 or not np.isfinite(probability_output).all():
        raise RuntimeError("OpenVINO produced invalid class probabilities")
    if not np.allclose(probability_output, sklearn_probability, atol=2e-4):
        raise RuntimeError(f"OpenVINO/ONNX output differs from trained sklearn model: {probability_output} vs {sklearn_probability}")
    metrics = {
        "model": "StandardScaler + MLPClassifier(hidden_layer_sizes=(24, 16), activation=relu)",
        "seed": 20261215, "samples": int(len(X)), "features": FEATURES,
        "classes": ACTIONS, "dataset": "synthetic labels from documented prioritization rubric",
        "train_accuracy": float(accuracy_score(y_train, model.predict(X_train))),
        "test_accuracy": float(accuracy_score(y_test, predicted)),
        "test_classification_report": report,
        "test_confusion_matrix": confusion_matrix(y_test, predicted, labels=np.arange(4)).tolist(),
        "onnx_bytes": MODEL_PATH.stat().st_size,
        "openvino_smoke_prediction": ACTIONS[int(np.argmax(probability_output))],
        "openvino_smoke_confidence": float(np.max(probability_output)),
        "openvino_device": "CPU",
        "limitation": "Synthetic demonstration only; not scientifically validated or calibrated for ecological decisions."
    }
    METRICS_PATH.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: metrics[k] for k in ["train_accuracy", "test_accuracy", "onnx_bytes",
                                               "openvino_smoke_prediction", "openvino_smoke_confidence",
                                               "openvino_device"]}, indent=2))


if __name__ == "__main__":
    main()
