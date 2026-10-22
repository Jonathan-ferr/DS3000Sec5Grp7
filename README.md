# DS3000 Group 07, Stage 1

The authoritative analysis is `DS3000_Project_Group07_Stage1.ipynb`. All modelling, analysis, and figures live in that notebook.

Use Python 3.11 (verified on 3.11.9). From this repository in PowerShell:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m ipykernel install --sys-prefix --name ds3000-stage1 --display-name "DS3000 Stage 1 (.venv)"
.venv\Scripts\python.exe -m jupyterlab
```

Select **DS3000 Stage 1 (.venv)**, then restart the kernel and run all cells. In VS Code, select `.venv/Scripts/python.exe`. Installing packages in a different interpreter will not fix a missing `matplotlib` in the selected kernel. If `py` is unavailable, use the full path to a working Python 3.11 interpreter in the first command.

The notebook first reads `data/football_player_position.csv`; only if absent does it fetch the approved OpenML `data_id=46763` and cache that CSV. Keep the cache for offline execution; do not substitute another dataset or reorder its rows. The original cleaning and stratified 60/20/20 assignments with seed 42 are preserved.

Fresh-kernel verification completed on Python 3.11.9 with all 13 code cells executed and saved without error outputs. Expect roughly a minute on a typical laptop after dependencies are installed; first installation/download takes longer. The supplied project PDF and Lecture 4 were reviewed. The final submission naming convention is `DS3000_Project_Group07.ipynb`; this repository retains its existing Stage 1 filename to keep one authoritative notebook. No commit or push was performed; the group should record its chosen demo checkpoint hash when ready.

Stage 1 compares validation results only. Logistic Regression remains the reference for signed percentage-point improvements; the most-frequent dummy is an additional sanity check. Test scores and test prediction timings are deferred until Stage 3. Timing results are approximate and machine-dependent.
