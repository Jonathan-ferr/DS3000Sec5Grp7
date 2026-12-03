"""Export the trusted Stage 3 checkpoint on a development computer."""

import csv
import hashlib
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler

from predict import MODEL_PATH, PROBABILITY_TOLERANCE, REFERENCE_PATH, predict_probabilities

ROOT = Path(__file__).resolve().parent.parent
STAGE2 = ROOT / "checkpoints" / "stage2"
STAGE3 = ROOT / "checkpoints" / "stage3"
CHECKPOINT = STAGE3 / "finalist.joblib"


def main():
    # Load the finalist and its feature order from the saved notebook outputs
    config = json.loads((STAGE3 / "finalist_config.json").read_text(encoding="utf-8"))
    features = config["features"]
    pipeline = joblib.load(CHECKPOINT)
    (_, preprocessor), (_, classifier) = pipeline.steps
    # The simple Pi runtime only supports this fitted preprocessing and MLP layout
    if not isinstance(preprocessor, ColumnTransformer) or preprocessor.remainder != "drop":
        raise ValueError("Expected the notebook's numeric column transformer.")
    (_, numeric, input_columns), = preprocessor.transformers_
    (_, imputer), (_, scaler) = numeric.steps
    if (
        list(input_columns) != features
        or not isinstance(imputer, SimpleImputer)
        or imputer.strategy != "median"
        or not np.isnan(imputer.missing_values)
        or imputer.add_indicator
        or not isinstance(scaler, StandardScaler)
        or not (scaler.with_mean and scaler.with_std)
        or not isinstance(classifier, MLPClassifier)
        or classifier.activation != "relu"
        or classifier.out_activation_ != "softmax"
    ):
        raise ValueError("The checkpoint must use median imputation, standard scaling, ReLU and softmax.")

    # Recreate the notebook's row indices before loading the frozen test split
    frame = pd.read_csv(ROOT / "data" / "football_player_position.csv")
    frame.columns = frame.columns.str.strip()
    frame = frame.drop_duplicates().reset_index(drop=True)
    split = json.loads((STAGE2 / "split_indices.json").read_text(encoding="utf-8"))
    test = frame.loc[split["test"], features]
    saved = pd.read_csv(STAGE3 / "finalist_test_predictions.csv")
    predictions = pipeline.predict(test)
    if list(test.index) != list(saved["row_index"]) or not np.array_equal(predictions, saved["finalist_pred"]):
        raise ValueError("This checkpoint does not reproduce the saved Stage 3 test predictions.")

    # Store the fitted medians, scaling values and neuron weights in reading order
    model = {
        "name": config["finalist"],
        "source_sha256": hashlib.sha256(CHECKPOINT.read_bytes()).hexdigest(),
        "features": features,
        "classes": classifier.classes_.tolist(),
        "medians": imputer.statistics_.tolist(),
        "means": scaler.mean_.tolist(),
        "scales": scaler.scale_.tolist(),
        "layers": [
            {"weights": weights.T.tolist(), "biases": biases.tolist()}
            for weights, biases in zip(classifier.coefs_, classifier.intercepts_, strict=True)
        ],
        "reference_rows": len(test),
    }

    # Check all test probabilities and an entirely missing row against sklearn
    native_probabilities = pipeline.predict_proba(test)
    inputs = [
        [None if pd.isna(value) else float(value) for value in row]
        for row in test.itertuples(index=False, name=None)
    ]
    exported_probabilities = [predict_probabilities(row, model) for row in inputs]
    np.testing.assert_allclose(exported_probabilities, native_probabilities, rtol=0, atol=PROBABILITY_TOLERANCE)
    missing = pd.DataFrame([[np.nan] * len(features)], columns=features)
    np.testing.assert_allclose(
        predict_probabilities([None] * len(features), model),
        pipeline.predict_proba(missing)[0],
        rtol=0,
        atol=PROBABILITY_TOLERANCE,
    )

    # Save the small model and the reference rows the Pi will check
    MODEL_PATH.write_text(json.dumps(model, separators=(",", ":"), allow_nan=False) + "\n", encoding="utf-8")
    with REFERENCE_PATH.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        probability_columns = [f"prob_{position}" for position in model["classes"]]
        writer.writerow([*features, "row_index", "finalist_pred", *probability_columns])
        for values, row_index, prediction, probabilities in zip(
            inputs, test.index, predictions, native_probabilities.tolist(), strict=True
        ):
            writer.writerow([*values, row_index, prediction, *probabilities])

    print(f"Exported the locked finalist and {len(test)} verified reference predictions.")


if __name__ == "__main__":
    main()
