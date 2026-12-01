# DS3000 Section 5, Group 7: Football Player Position Classification

Predict a football player's position (Defender, Forward, Goalkeeper, Midfielder) from 11 per-match statistics.
Dataset: [OpenML 46763](https://www.openml.org/d/46763) (Football Player Position, Stefan Heid).

## Run order

1. Install the environment (Python 3.13): `pip install -r requirements.txt`
2. From the repository root, open `DS3000_Project_Group07_Stage3.ipynb` and choose **Kernel → Restart & Run All**.
   - Data is read from `data/football_player_position.csv`. If that file is missing, the notebook downloads it from OpenML the first time it runs.
   - The notebook writes `checkpoints/stage2/*`, `checkpoints/stage3/*` and `requirements.txt`.
3. Smoke test (no training): `python smoke_test.py`

## What's in the notebook

| Stage | Sections | Content |
|---|---|---|
| 1 | 1–9 | Data audit, frozen 60/20/20 stratified split (seed 42), EDA, Logistic Regression / KNN / SVM baselines |
| 2 | 10–16 | MLP, Random Forest, XGBoost, 32-trial MLP grid search, paired-bootstrap selection rule, checkpoint |
| 3 | 17–24 | Trivial baselines, k-means check, one controlled comparison, locked finalist, single final test, uncertainty, robustness, failure regime, reproducibility |

## Files

- `DS3000_Project_Group07_Stage3.ipynb`: the single executed notebook (all stages)
- `smoke_test.py`: reloads the locked finalist and reproduces its saved test predictions
- `checkpoints/stage2/`: Stage 2 finalist, config, split indices, comparison tables
- `checkpoints/stage3/`: locked finalist (`finalist.joblib`), config, validation and test result tables, test predictions
