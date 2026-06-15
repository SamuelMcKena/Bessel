# Stage 7 Capsule / Weld-Feature Geometry Audit

This audit was written before the Stage 7 capsule edits. It records the current
state of the capsule/weld-feature planning code and the boundary between
optical geometry, thresholded fluence proxies, diagnostic visualisations, and
calibrated material response.

These capsule/weld-feature results are application-planning geometry proxies.
They do not predict actual weld success, bonding, void formation, ablation, or
refractive-index change without experimental calibration.

A pass score means the simulated optical/proxy geometry matches the requested
target under the model assumptions. It does not mean the material will
physically produce that feature.

## 1. Existing Capsule Notebooks

- `Publication_Study/notebooks/advanced/01_capsule_weld_feature_design.ipynb`
  exists and is the active capsule/weld-feature notebook.
- It is currently part of the broad `advanced` stage together with hexagonal,
  polygonal, and discrete N-fold notebooks. There is no dedicated `capsule`
  runner stage yet.
- No separate capsule notebook exists under `notebooks/materials/`.

## 2. Notebook Intent

- The notebook asks whether a Bessel writing beam can match a transverse target
  of roughly `2-5 um` and an axial target of roughly `200 um`.
- It runs an inverse-design feasible-set table over `ell`, target spot size,
  and pulse energy.
- It runs an ideal-vs-lab-realistic axial apodization sweep and computes
  capsule-like shape metrics from thresholded XZ proxy maps.
- It writes an acceptance table for ideal and lab cases, but the current table
  only contains `check` and `pass` columns.

## 3. Current CSVs And Figures

Current CSVs under `Publication_Study/outputs/csv/stage9_capsule/`:

- `09_capsule_design_feasible_set.csv`
- `09_capsule_apodization_sweep.csv`
- `09_capsule_acceptance_summary.csv`

Current Stage F carry-over CSVs under `Publication_Study/outputs/csv/stage_f/`:

- `F_capsule_sweep.csv`
- `F_design_solver.csv`

Current figures under `Publication_Study/outputs/figures/stage9_capsule/`:

- `09_capsule_design_feasibility_map.png`
- `09_capsule_rz_threshold_ideal_vs_lab.png`
- `09_capsule_capsule_index_sweep.png`
- `09_capsule_axial_flat_top_trace.png`
- `09_capsule_radial_profile_ridgelines.png`
- `09_capsule_teardrop_to_capsule_morph.png`

The old Stage 9 names are useful compatibility artefacts, but they are not a
schema-consistent Stage 7 canonical output set.

## 4. Metric-Generating Modules And Functions

- `Publication_Study/vbb_study/vbb_capsule.py` owns the current capsule study
  logic:
  - `design_solver`
  - `apply_axial_flatness_proxy`
  - `_absolute_centerline_fluence_xz`
  - `capsule_shape_metrics`
  - `simulate_capsule_case`
  - `sweep_capsule_apodization`
  - `plot_capsule_rz_pair`
  - `plot_capsule_sweep`
- `Publication_Study/vbb_study/vbb_materials.py` supplies thresholded material
  planning geometry via `feature_geometry_from_result` and
  `xz_feature_geometry`.
- `Publication_Study/vbb_study/publication/materials.py` supplies material
  schema labels that should be reused by the capsule schema.
- `vbb_study/publication/capsule.py` does not exist yet.
- `vbb_study/equations/capsule_geometry.py` does not exist yet.
- `vbb_study/studies/capsule_cases.py` does not exist yet.

## 5. Output Categories

- `optical_geometry_proxy`: inverse-design rows, target spot/zone comparisons,
  optical propagation QA, canonical zone, strict Bessel region, and hardware
  reachability.
- `thresholded_fluence_proxy`: XZ threshold length, width, capsule-like contour
  dimensions, and fluence-to-threshold comparisons.
- `planning_proxy`: capsule fit scores, candidate ranks, and acceptance labels
  for design comparison.
- `diagnostic_only`: gamma-scaled RZ figures, independently normalised
  ridgelines, old Stage F capsule/weld/TGV visualisations, and any visual
  normalisation not tied to an energy-conserving material-deposition model.
- `experimentally_calibrated` / `experimentally_measured`: no current capsule
  output qualifies.

## 6. What "Capsule" Means Today

In the current code, "capsule" means a geometric descriptor of a thresholded
XZ fluence proxy:

- A radius trace is extracted at each z column where `F_xz >= threshold`.
- A capsule-like proxy has a long central interval, relatively constant
  radius, and roughly symmetric end regions.
- `capsule_index` combines radius flatness, sidewall straightness, and end
  symmetry.
- It is not a measured weld/channel outline and not a material response law.

## 7. Hardcoded Assumptions

- Target width: the notebook uses `2-5 um` as a target transverse feature range.
- Target length/depth: the notebook uses `200 um` with a `+/- 50 um` acceptance
  band.
- Axial sample points: the notebook currently uses `np.linspace(0, 250 um, 9)`.
- Threshold: inherited from the material proxy, currently the incubated
  threshold from configured material constants.
- Geometry tolerance: `zone_pass` uses `abs(predicted_zmax - target_zone) <=
  0.25 * target_zone`; acceptance uses `200 +/- 50 um`.
- Symmetry/aspect assumptions: `capsule_shape_metrics` rewards low diameter
  coefficient of variation, sidewall straightness, and end symmetry.
- Material parameters: inherited defaults are Cr:ZnSe, refractive index `2.44`,
  placeholder single-pulse threshold `2.0 J/cm^2`, incubation exponent `0.84`,
  and write depth `300 um`.
- Energy/proxy normalisation: `_absolute_centerline_fluence_xz` normalises all
  z slices by the peak plane power to preserve the axial envelope. This is a
  planning proxy, not an energy-conserving 3D deposition model.

## 8. Saved Notebook Errors

- The active capsule notebook has saved execution outputs.
- No saved error outputs were found.

## 9. Old Naming

- Outputs use `stage9_capsule` and `09_capsule_*` names.
- Stage F outputs under `stage_f/` also contain capsule/material-geometry
  content.
- Canonical Stage 7 capsule outputs under `outputs/csv/capsule/` do not exist
  yet.
- `Publication_Study/outputs/csv/README.md` does not yet document old-to-new
  capsule output mappings.

## 10. Missing Native Metadata

Current capsule CSV outputs do not consistently include:

- `run_id`
- `generated_at_utc`
- `source_schema_version`
- `geometry_model_status`
- `material_model_status`
- `material_response_model`
- `calibration_status`
- `qa_status`
- `propagation_power_label`

The current acceptance CSV has only `check` and `pass`, so it cannot carry the
required schema metadata.

## 11. Overclaiming Risks

- The notebook title and filenames contain "weld-feature"; this is acceptable
  only if every result is clearly labelled as a planning proxy.
- Current prose asks a "fabrication question directly" and uses "write length"
  wording. Without schema labels, this could be misread as predicting physical
  feature formation.
- Existing captions mention "capsule feature-shape metrics" and "final capsule
  design". They should be tightened to say application-planning geometry proxy.
- No functions named `predict_weld`, `damage_prediction`, or
  `ablation_prediction` were found in the active capsule module.

## 12. Required Stage 7 Cleanup

- Add a capsule publication schema helper with strict allowed labels.
- Add formula-only capsule geometry helpers.
- Rewrite the capsule notebook so rows are born with metadata.
- Add a dedicated `capsule` runner stage so hexagonal, polygonal, and discrete
  notebooks are not executed.
- Write canonical CSVs under `Publication_Study/outputs/csv/capsule/`.
- Keep old `stage9_capsule` names only as compatibility copies or document the
  mapping.
