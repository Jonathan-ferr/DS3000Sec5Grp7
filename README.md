# Football Player Position Classification

**DS 3000 · Section 5 · Group 7**

We predict whether a football player is a **defender, forward, goalkeeper, or midfielder** from 11 player attributes and match statistics. We compare baseline classifiers, tree models, and a multilayer perceptron (MLP), then evaluate the selected model on a held-out test set and deploy it to a Raspberry Pi 5.

[Full project notebook](DS3000_Project_Group07.ipynb) · [Raspberry Pi 5 deployment guide](pi5/README.md)

The dataset is Stefan Heid’s [Football Player Position collection on OpenML](https://www.openml.org/d/46763) (dataset 46763).

## Results

The tuned MLP was selected on validation. Goalkeepers were easiest to identify (test F1 of 0.964), and confusion between defenders and midfielders accounted for 65 of the 126 errors across 723 held-out players.

| Metric | Validation | Held-out test |
| --- | ---: | ---: |
| Accuracy | 87.0% | **82.6%** |
| Macro F1 | 0.884 | **0.841** |

On the Raspberry Pi 5, the exported model matched all 723 scikit-learn predictions and recorded a median inference time of **0.303 ms per player**.

## Project workflow

| Stage | Notebook sections | What we did |
| --- | --- | --- |
| 1. Data and baselines | 1–9 | Audited and explored the data, fixed a stratified 60/20/20 split, and compared logistic regression, k-nearest neighbors, and an RBF SVM. |
| 2. Model selection | 10–16 | Compared MLP, Random Forest, and XGBoost models, ran a 32-trial MLP grid search, and used paired bootstrap intervals and inference time to select the finalist. |
| 3. Final evaluation | 17–21 | Evaluated the locked finalist on held-out data, checked model sensitivity and error patterns, and verified inference on the Raspberry Pi 5. |

## Run locally

The saved notebook run used Python 3.11.9. From the repository root, install the dependencies and verify the saved predictions without retraining.

```bash
python -m pip install -r requirements.txt
python smoke_test.py
```

To rerun the analysis, open the [full project notebook](DS3000_Project_Group07.ipynb) in Jupyter or VS Code with the same Python environment, then restart the kernel and run all cells. The notebook reads the bundled CSV first and downloads it from OpenML if the file is missing. A full run rewrites the checkpoint files and `requirements.txt`.

| Path | Contents |
| --- | --- |
| [`data/`](data/) | Local copy of the OpenML dataset and its checksum |
| [`checkpoints/stage2/`](checkpoints/stage2/) | Frozen split indices, tuning results, and the selected model |
| [`checkpoints/stage3/`](checkpoints/stage3/) | Held-out metrics, individual predictions, and the finalist checkpoint |
| [`pi5/`](pi5/) | Model export, standalone inference script, and reference predictions |

## Team contributions

| Team member | GitHub | Main contributions |
| --- | --- | --- |
| Elias Coleshill | [@EColeshill8](https://github.com/EColeshill8), [@EcoleshillWE](https://github.com/EcoleshillWE) | Stage 1 notebook implementation, model sensitivity analysis, Raspberry Pi 5 model export, and on-device inference verification |
| Jonathan Ferraioli | [@Jonathan-ferr](https://github.com/Jonathan-ferr) | Dataset caching, Stage 2 model comparison setup, and notebook documentation |
| Owen Gater | [@ogater3-git](https://github.com/ogater3-git) | Initial notebook implementation, stage 3 notebook implementation exploratory data analysis, and baseline evaluation |
| Trevor Li | [@trevorclli](https://github.com/trevorclli) | MLP tuning and finalist selection, held-out evaluation, and the reproducibility smoke test |
