"""Smoke test for DS3000 Group 7: reload the locked finalist and reproduce its saved test predictions.

Run from the repository root:  python smoke_test.py
Needs: data/football_player_position.csv, checkpoints/stage2/split_indices.json,
       checkpoints/stage2/selected_model.joblib (the finalist locked in Stage 2),
       checkpoints/stage3/finalist_config.json and finalist_test_predictions.csv
No model is trained here.
"""
import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import f1_score

ROOT = Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles default to cp1252, which can't print "α"

config = json.loads((ROOT / "checkpoints/stage3/finalist_config.json").read_text())
split = json.loads((ROOT / "checkpoints/stage2/split_indices.json").read_text())
model = joblib.load(ROOT / "checkpoints/stage2/selected_model.joblib")
saved = pd.read_csv(ROOT / "checkpoints/stage3/finalist_test_predictions.csv")

# Rebuild the cleaned table exactly as the notebook does (strip names, drop exact duplicates, reset index)
df = pd.read_csv(ROOT / "data/football_player_position.csv")
df.columns = df.columns.astype(str).str.strip()
df = df.drop_duplicates().reset_index(drop=True)
names = {0: "Defender", 1: "Forward", 2: "Goalkeeper", 3: "Midfielder"}
X_test = df.loc[split["test"], config["features"]]
y_test = df.loc[split["test"], "class"].map(names)

preds = model.predict(X_test)
assert list(X_test.index) == saved["row_index"].tolist(), "Test rows differ from the saved run"
assert (np.asarray(preds) == saved["finalist_pred"].to_numpy()).all(), "Predictions differ from the saved run"
macro_f1 = f1_score(y_test, preds, average="macro")
assert abs(macro_f1 - config["test_metrics"]["macro_f1"]) < 1e-12, "Macro F1 differs from the saved run"

print(f"Finalist: {config['finalist']}")
print(f"Predicted {len(preds)} test rows; first 5: {list(preds[:5])}")
print(f"Test macro F1 = {macro_f1:.4f} (matches saved value)")
print("SMOKE TEST PASSED")
