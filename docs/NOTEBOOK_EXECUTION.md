# Notebook Execution

Stage C.5 verified the Stage-C notebooks with `nbconvert` on Windows using the
project `.venv2` kernel. Stage D re-ran those notebooks in place and executed
the new `NB_through_sample.ipynb`. Stage E executed `NB_full_journey.ipynb`
and refreshed `NB_through_sample.ipynb` after depth targeting. This machine's
Jupyter install cannot set Windows ACLs
on connection files without `pywin32`, so the run uses a workspace-local runtime
directory and Jupyter's documented insecure-write escape hatch for the kernel
connection file.

From `C:\PhD\Code`:

```powershell
$env:JUPYTER_RUNTIME_DIR='C:\PhD\Code\Publication_Study\outputs\jupyter_runtime'
$env:JUPYTER_ALLOW_INSECURE_WRITES='1'
$env:MPLBACKEND='Agg'
$env:PYTHONDONTWRITEBYTECODE='1'
$env:PYTHONPATH='C:\PhD\Code\Publication_Study'
C:\PhD\.venv2\Scripts\python.exe -B -m jupyter nbconvert --to notebook --execute Publication_Study\NB_holographic_axicon.ipynb --output-dir Publication_Study\outputs\notebook_check --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=1200 --Application.log_level=WARN
```

Repeat the final command for:

- `NB_holographic_axicon.ipynb`
- `NB_physical_axicon.ipynb`
- `NB_axicon_method_comparison.ipynb`
- `NB_through_sample.ipynb`
- `NB_full_journey.ipynb`

The executed copies are written to `Publication_Study/outputs/notebook_check`.
The source notebooks are not rewritten by this check.

Stage D/E source-notebook execution used the same environment with `--inplace`;
the Stage C notebooks, `NB_through_sample.ipynb`, and
`NB_full_journey.ipynb` completed on 2026-06-01.

The Stage-E full-journey notebook follows `PLOTTING_AND_SAMPLING.md`: limits
figures use finer axial sampling, heatmaps use a shared linear figure scale, and
out-of-validity panels are stamped with their validity reasons.
