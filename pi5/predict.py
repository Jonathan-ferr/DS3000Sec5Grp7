"""Run the Stage 3 football-position classifier with Python 3 alone."""

import argparse
import csv
import json
import math
import platform
import random
import statistics
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL_PATH = HERE / "model.json"
REFERENCE_PATH = HERE / "reference.csv"
# Largest allowed difference from the saved scikit learn probabilities
PROBABILITY_TOLERANCE = 1e-10


def predict_probabilities(features, model):
    # Apply the medians and scaling learned from the training split
    values = [
        ((median if value is None else value) - mean) / scale
        for value, median, mean, scale in zip(
            features, model["medians"], model["means"], model["scales"], strict=True
        )
    ]

    # Each neuron combines the previous layer with its weights and bias
    for index, layer in enumerate(model["layers"]):
        values = [
            bias + sum(value * weight for value, weight in zip(values, weights, strict=True))
            for weights, bias in zip(layer["weights"], layer["biases"], strict=True)
        ]
        # ReLU keeps positive hidden outputs and sets negative ones to zero
        if index < len(model["layers"]) - 1:
            values = [max(0.0, value) for value in values]

    # Shift scores before softmax so the exponential calculation stays stable
    maximum = max(values)
    if not all(math.isfinite(value) for value in values):
        raise ValueError("Model output overflowed. Check the input values and units.")
    exponentials = [math.exp(value - maximum) for value in values]
    total = sum(exponentials)
    return [value / total for value in exponentials]


def predicted_position(probabilities, classes):
    # Use the position with the highest output probability
    return classes[max(range(len(classes)), key=probabilities.__getitem__)]


def read_rows(path, features, extra_columns=()):
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        # Clean header spacing and check that every required statistic is present
        reader.fieldnames = [name.strip() for name in (reader.fieldnames or [])]
        if len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise ValueError(f"{path.name} has duplicate column names.")
        missing = [name for name in (*features, *extra_columns) if name not in reader.fieldnames]
        if missing:
            raise ValueError(f"{path.name} is missing columns: {', '.join(missing)}")

        # Empty statistics become missing values for the fitted median imputer
        for row in reader:
            values = []
            for feature in features:
                raw = row[feature]
                if raw is None:
                    raise ValueError(f"Line {reader.line_num} is missing a field for {feature}.")
                try:
                    value = float(raw) if raw.strip() else math.nan
                except ValueError:
                    raise ValueError(f"Line {reader.line_num}, {feature}: enter a number or leave it blank.") from None
                if math.isinf(value):
                    raise ValueError(f"Line {reader.line_num}, {feature}: infinity is invalid.")
                values.append(None if math.isnan(value) else value)
            yield values, row


def verify_and_benchmark(model):
    classes = model["classes"]
    probability_columns = [f"prob_{position}" for position in classes]
    columns = ["row_index", "finalist_pred", *probability_columns]
    rows = list(read_rows(REFERENCE_PATH, model["features"], columns))
    if not rows or len(rows) != model["reference_rows"]:
        raise ValueError(f"Expected {model['reference_rows']} reference rows, got {len(rows)}.")

    # Compare every Pi prediction with the saved sklearn class and probabilities
    agreements = 0
    max_error = 0.0
    for features, row in rows:
        probabilities = predict_probabilities(features, model)
        expected = [float(row[column]) for column in probability_columns]
        if any(not math.isfinite(value) for value in expected):
            raise ValueError(f"Invalid reference probabilities at row {row['row_index']}.")
        agreements += predicted_position(probabilities, classes) == row["finalist_pred"]
        row_error = max(abs(a - b) for a, b in zip(probabilities, expected, strict=True))
        max_error = max(max_error, row_error)

    print(f"Held-out prediction agreement: {agreements}/{len(rows)}")
    print(f"Maximum absolute probability difference: {max_error:.3e}")
    if agreements != len(rows) or max_error > PROBABILITY_TOLERANCE:
        raise ValueError("The exported model differs from the saved finalist predictions.")

    print("VERIFICATION PASSED")
    print("Example predictions (cleaned dataset row):")
    # Show a different sample while keeping the full reference check the same
    for features, row in random.sample(rows, k=min(5, len(rows))):
        probabilities = predict_probabilities(features, model)
        print(f"  {row['row_index']}: {predicted_position(probabilities, classes)}")

    # Time single player predictions after model loading and CSV parsing
    timings_ms = []
    for index in range(1_000):
        features, _ = rows[index % len(rows)]
        start = time.perf_counter_ns()
        predicted_position(predict_probabilities(features, model), classes)
        timings_ms.append((time.perf_counter_ns() - start) / 1_000_000)

    # The median shows typical latency and p95 shows a slower run
    timings_ms.sort()
    p95 = timings_ms[math.ceil(0.95 * len(timings_ms)) - 1]
    print(f"Single-row CPU inference ({len(timings_ms):,} runs):")
    print(f"  Median: {statistics.median(timings_ms):.3f} ms")
    print(f"  95th percentile: {p95:.3f} ms")
    if sys.platform.startswith("linux"):
        import resource

        # Linux reports the largest resident memory used by this process
        peak_rss_kib = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        print(f"Peak process RAM: {peak_rss_kib / 1024:.2f} MiB")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="predict from a CSV instead of running the built-in verification")
    args = parser.parse_args()

    try:
        model = json.loads(MODEL_PATH.read_text(encoding="utf-8"))
        # A supplied CSV runs new players while the default run checks the saved test rows
        if args.csv is not None:
            print("input_row,predicted_position,probability")
            for index, (features, _) in enumerate(read_rows(args.csv, model["features"]), 1):
                probabilities = predict_probabilities(features, model)
                position = predicted_position(probabilities, model["classes"])
                print(f"{index},{position},{max(probabilities):.6f}")
        else:
            device_file = Path("/proc/device-tree/model")
            device = device_file.read_bytes().rstrip(b"\0").decode("utf-8") if device_file.is_file() else platform.node()
            print(f"Device: {device} ({platform.machine()}), Python {platform.python_version()}")
            print(f"Finalist: {model['name']}")
            print(f"Checkpoint SHA-256: {model['source_sha256']}")
            print(f"Exported model size: {MODEL_PATH.stat().st_size / 1024:.2f} KiB")
            verify_and_benchmark(model)
    except (OSError, ValueError, TypeError, KeyError, csv.Error) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
