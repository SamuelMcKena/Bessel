# Vortex Bessel Beam Publication Study

This repository is now organised as a reproducible working study of vortex
Bessel and Bessel-Gauss beams for ultrafast laser material processing. The
thread is: theory and conventions, scalar simulation, per-z metrics and
visualisation, parameter sweeps, validation, vector/Jones structure,
lab-versus-ideal fidelity, materials proxies, and calibration/report export.
The current addendum adds two application-facing studies: capsule weld-feature
design and discrete N-fold non-diffracting beams, each with ideal and
lab-realistic branches.

## Where The Study Lives

- `Publication_Study/bessel_twin_core.py` is the scalar physics engine and public API; the root `bessel_twin_core.py` is a compatibility shim.
- `Publication_Study/` is the paper-facing workspace.
- `Publication_Study/vbb_study/` contains the study helpers for style,
  bootstrap, metrics, validation, vector analysis, visualisation, and
  materials proxies, capsule weld-feature design, and discrete N-fold beam
  analysis. `vbb_polygonal.py` is the localized polygonal vortex-ring path; the
  older finite-plane-wave `vbb_discrete.py` path is now explicitly labelled as a
  kaleidoscope/lattice reference.
- `Publication_Study/vbb_study/equations/` is the categorized formula layer:
  scalar Bessel-Gauss, holography/SLM phase, propagation sampling, Jones/vector
  optics, and material thresholds.
- `Publication_Study/reference_kernels/` keeps copied snapshots of the legacy
  `Full Code` Baliyan kernel and `PhD_Modular_Lab` helper for provenance only.
- `vbb_study/` at the repository root is only a compatibility shim for older
  imports.
- `docs/00_theory.md`, `docs/01_conventions.md`,
  `docs/02_validation.md`, `docs/03_materials_application.md`, and
  `docs/04_actual_lab_vector_case1.md` are the written backbone of the study.

## Reproduce The Study

Use the virtual environment with NumPy/SciPy/Jupyter available:

```powershell
C:\PhD\.venv2\Scripts\python.exe Publication_Study\run_publication_study.py --timeout-s 1800
```

The runner executes the notebooks in this order:

1. `00_publication_theory_conventions.ipynb`
2. `01_publication_scalar_case_diagnostics.ipynb`
3. `02_publication_robustness_metrics_visualisations.ipynb`
4. `03_publication_parameter_sweep_atlas.ipynb`
5. `04_publication_validation_benchmarks.ipynb`
6. `05_publication_vector_parameter_atlas.ipynb`
7. `06_publication_lab_vs_ideal_vector.ipynb`
8. `07_publication_materials_application.ipynb`
9. `08_publication_calibration_report_export.ipynb`
10. `09_publication_capsule_weld_feature_design.ipynb`
11. `10_publication_discrete_nfold_beams.ipynb`

On this Windows setup the runner sets `JUPYTER_RUNTIME_DIR` under
`Publication_Study/outputs/jupyter_runtime` and enables
`JUPYTER_ALLOW_INSECURE_WRITES=1` because the local Jupyter install cannot set
Windows ACLs without `pywin32`.

## Outputs

All generated publication artefacts land under `Publication_Study/outputs/`:

- `figures/publication_study/`: manuscript-style PNGs.
- `csv/publication_study/`: computed tables and metric summaries.
- `holograms/publication_study/`: exported SLM hologram PNG/JSON files.
- `stage7_materials/`: materials-proxy design table and threshold figure.
- `figures/stage9_capsule/`, `csv/stage9_capsule/`, and `json/stage9_capsule/`:
  capsule weld-feature design outputs.
- `figures/stage10_discrete/`, `csv/stage10_discrete/`, `json/stage10_discrete/`,
  and `holograms/stage10_discrete/`: discrete N-fold beam outputs and CGHs.
- `captions_manifest.jsonl`: one caption record per PNG.
- `publication_artifact_manifest.csv`: inventory of generated PNG, caption,
  CSV, JSON, JSONL, and HTML artefacts.

The latest checked output tree contains 62 PNG files, 62 central caption
manifest records, 43 CSV files, and the exported Stage 10 CGH JSON/PNG pairs.
Notebook 03 uses the higher-resolution `publication` preset and can take
roughly half an hour on the current Windows workstation.

## Limitations

- The scalar propagation is still a planning-grade model. BL-ASM and SAS are
  validated numerically, but high-NA vectorial focusing and nonlinear material
  response remain approximations.
- The materials layer is a threshold-crossing proxy, not a calibrated ablation
  or refractive-index-change law.
- The vector/Jones notebooks implement the corrected study pipeline, but the
  actual lab branch is restricted to the confirmed Case-1 hardware: one shaped
  H component plus a fixed V reference. Radial/azimuthal CVBs are simulation-only
  until a q-plate, periscope, or waveplate is added.
- Hardware reachability is computed from the current SLM/laser assumptions and
  should be revisited when the lab setup changes.
- Capsule and N-fold material figures are threshold-crossing design proxies.
  They are useful for choosing experiments, but the measured-vs-predicted
  calibration still has to be filled with real microscope/profilometry data.
