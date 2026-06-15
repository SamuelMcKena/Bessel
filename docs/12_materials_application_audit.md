# Stage 6 Materials / Application Proxy Audit

This audit was written before the Stage 6 materials edits. It records the
current materials/application state and the boundary between optical outputs,
planning proxies, calibrated material response, and diagnostic visualisations.

These material-facing results are planning proxies unless explicitly marked
experimentally_calibrated. A thresholded fluence map is not a calibrated
prediction of ablation, void formation, refractive-index change, or weld
success.

Line-fluence XZ maps are diagnostic planning visualisations unless explicitly
generated from an energy-conserving 3D deposition model.

## 1. Existing Material Notebooks

- `Publication_Study/notebooks/materials/01_material_proxy_fluence_and_thresholds.ipynb`
  exists. It is a small shortlist notebook that calls
  `vbb_materials.build_shortlist_design_table`, writes the old
  `outputs/stage7_materials/07_materials_design_table.csv`, and saves one
  threshold-contour figure.
- `Publication_Study/notebooks/materials/02_material_calibration_template.ipynb`
  exists. It is a larger Stage F notebook that mixes material proxy,
  capsule-like morphology, design-gap reporting, and fabrication geometry
  language.
- `Publication_Study/notebooks/materials/03_application_design_tables.ipynb`
  does not exist yet.
- The old moved source `Publication_Study/archive/old_source_copies/07_publication_materials_application.py`
  still exists as an archive copy.
- No old `08_publication_calibration_report_export.ipynb` was found in the
  active notebook tree.

## 2. Notebook Intent

- Notebook 01 is intended to answer: for selected optical cases, what
  plane-fluence and threshold-crossing planning metrics can be computed?
- Notebook 02 is intended to provide calibration and application context, but
  currently also performs capsule/weld/TGV-style analysis that belongs outside
  this Stage 6 material-proxy lock.
- Notebook 03 should be created to own application-facing design tables without
  starting capsule, hexagon, polygonal, or discrete N-fold work.

## 3. Current CSVs And Figures

- Notebook 01 currently writes `Publication_Study/outputs/stage7_materials/07_materials_design_table.csv`.
- Notebook 01 currently writes `Publication_Study/outputs/stage7_materials/07_materials_feature_geometry_*.png`
  and sidecar caption text.
- Notebook 02 currently writes old Stage F CSVs under
  `Publication_Study/outputs/csv/stage_f/`, including `F_capsule_sweep.csv` and
  `F_design_solver.csv`.
- Notebook 02 currently writes Stage F figures under
  `Publication_Study/outputs/figures/stage_f/`, including RZ fluence,
  capsule morphology, design feasibility, TGV taper proxy, and summary-table
  figures.
- Existing CSV README text only documents Stage 5 vector mappings. It does not
  document old-to-new materials naming.

## 4. Metric-Generating Modules And Functions

- `Publication_Study/vbb_study/equations/materials.py` owns compact helper
  equations: non-negative intensity, XY plane fluence, line-fluence proxy,
  scan pulse count, incubation threshold proxy, threshold mask, and equivalent
  diameter.
- `Publication_Study/vbb_study/vbb_materials.py` computes material-facing
  planning metrics from optical results: XY threshold geometry, XZ threshold
  geometry, shortlist design rows, and feature-geometry plots.
- `Publication_Study/vbb_study/vbb_materials_study.py` contains older Stage F
  helpers: incubation threshold, RZ masks, capsule/teardrop metrics, design
  solver gaps, fabrication geometry, and plotting.
- `Publication_Study/publication_diagnostics.py` still computes legacy
  material-facing quantities for diagnostics, including plane fluence,
  line-fluence proxy, energy-budget rows, and material/write-depth metadata.
- `Publication_Study/vbb_study/publication/materials.py` does not yet exist, so
  material CSV metadata are not centralized.

## 5. Output Categories

- `optical_only`: raw scalar/vector fields, intensity stacks, optical
  propagation metrics, canonical zone, strict Bessel region, ring radius,
  propagation power drift, hardware reachability, and energy budget.
- `planning_proxy`: fluence maps normalized to pulse energy, incubated
  threshold comparisons, thresholded areas/diameters, fluence-to-threshold
  ratios, and application design rankings without experimental calibration.
- `experimentally_calibrated`: no current materials output qualifies. The repo
  has calibration templates but no measured fitted material-response model.
- `diagnostic_only`: independently normalized line-fluence XZ maps,
  gamma-scaled figure displays, old Stage F capsule/weld/TGV visualisations,
  and any material-facing view that is not an energy-conserving deposition
  model.

## 6. Hardcoded Material Assumptions

- Refractive index: `MaterialConfig.cr_znse()` uses Cr:ZnSe with `n = 2.44`;
  `MaterialConfig.fused_silica()` uses a cross-check value `n = 1.45`.
- Threshold fluence: default `single_pulse_threshold_J_cm2 = 2.0`.
- Incubation coefficient/exponent: default `incubation_exponent = 0.84`.
- Pulse number: scan mode uses `N_eff = rep_rate_Hz * feature_width_m /
  scan_speed_m_s`, floored at 1. Static mode uses `n_static_pulses`.
- Absorption model: none. No nonlinear absorption, heat, plasma, stress, melt,
  void, or index-change model is implemented.
- Sample depth: default write depth is `300 um`.
- Energy transmission: the sample energy uses the configured product of
  pre-SLM, first-order efficiency, relay, focusing, sample-surface, and user
  transmission factors. Defaults include relay `0.90`, focusing `0.90`, and
  sample surface `0.96`.
- Material names: the active default is Cr:ZnSe. Fused silica appears only as a
  cross-check configuration.

## 7. Threshold Meaning

Current thresholding means `fluence >= threshold_fluence_J_cm2` under the
configured threshold proxy. It is an optical planning comparison. It is not a
damage prediction, ablation prediction, void prediction, refractive-index-change
prediction, or weld-success prediction unless a future row is explicitly marked
with a calibrated material-response model and calibration evidence.

## 8. XZ And Volume Energy Conservation

- XY plane fluence from `fluence_from_intensity_J_cm2` is energy-conserving for
  one transverse plane because the plane integral is normalized to the requested
  pulse energy.
- Plane-normalized XZ centerline views created from a per-z stack have
  comparable `J/cm^2` units per plane, but they are not a true 3D deposited
  energy model.
- `line_fluence_proxy_J_cm2` and `line_fluence_proxy_xz` normalize each z
  column by `sum_x I dx`. These are non-energy-conserving line proxies and must
  be labelled diagnostic/planning visualisations.
- Gamma-scaled figures are display normalisations and are diagnostic only.

## 9. Saved Notebook Errors

- Notebook 01 currently has a stale saved error output in cell 3.
- Notebook 02 currently has no saved execution counts and no saved error
  outputs.
- Stage 6 must clear stale outputs or re-execute notebooks cleanly.

## 10. Old Publication-Only Naming

- Notebook 01 still uses `stage7_materials` and `07_materials_design_table.csv`.
- Notebook 02 still uses `stage_f`, `F_capsule_sweep.csv`,
  `F_design_solver.csv`, and `F01` to `F05` figure names.
- `Publication_Study/outputs/csv/publication_study/calibration_template.csv`
  exists as an old publication-export name.
- Canonical Stage 6 material outputs under `outputs/csv/materials/` are missing.

## 11. Missing Native Metadata

Current material CSV generation does not consistently add these columns at row
creation time:

- `run_id`
- `generated_at_utc`
- `source_schema_version`
- `material_model_status`
- `material_response_model`
- `calibration_status`
- `qa_status`

Some optical rows contain `qa_status`, but material-specific schema metadata are
not native because no material publication schema helper exists yet.

## 12. Overclaiming Risks

- Current prose in notebook 02 says it "computes what feature is written" and
  includes "Fabrication geometry", "TGV taper", "depressed-cladding ring", and
  "weld symmetry" language. Those names can imply measured fabrication success.
- `vbb_materials.py` uses columns such as `annular_modified_ring_radius_um`,
  `xy_modified_fraction`, `written_feature_to_bessel_zone_ratio`, and `tgv_*`.
  These should be renamed or clearly aliased as threshold/planning proxies in
  Stage 6 outputs.
- Figure captions already include some proxy warnings, but the schema and
  canonical CSVs must make the calibration status unavoidable.
