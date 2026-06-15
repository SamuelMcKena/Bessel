# Lab-Realism Audit

Date: 2026-06-03

Scope: Phase 8A audit of `Publication_Study` lab-realism notebooks and route
modules. Scalar is treated as locked; this audit does not change scalar physics.

## Stage Inventory

The runner currently defines `lab_realism` as the study overview plus five
lab-realism notebooks:

| Order | Notebook | Exists | Route |
| --- | --- | --- | --- |
| 00 | `notebooks/00_study_overview_and_conventions.ipynb` | yes | stage overview |
| 01 | `notebooks/lab_realism/01_holographic_axicon_route.ipynb` | yes | holographic axicon |
| 02 | `notebooks/lab_realism/02_physical_axicon_route.ipynb` | yes | physical axicon |
| 03 | `notebooks/lab_realism/03_holographic_vs_physical_axicon.ipynb` | yes | method comparison |
| 04 | `notebooks/lab_realism/04_objective_pupil_and_first_order_filtering.ipynb` | no | objective/pupil and first-order geometry |
| 05 | `notebooks/lab_realism/05_through_sample_interface.ipynb` | yes | through-sample interface |
| 06 | `notebooks/lab_realism/06_full_source_to_sample_journey.ipynb` | yes | full source-to-sample journey |

The missing notebook 04 is a real coverage gap. The runner does not currently
include it, so objective-pupil and first-order filtering geometry are only
implicit in modules and route notebooks.

## Notebook Details

### 01 Holographic Axicon Route

Purpose:
- Exercises the SLM holographic route: spiral/vortex phase, axicon phase,
  blaze carrier, first-order filtering, propagation/focusing, and sampling QA.
- Sweeps carrier/filter geometry and compares the baseline holographic route
  against an optimized variant.

Imports:
- `dataclasses.replace`
- `pathlib.Path`
- `pandas`
- `bessel_twin_core as bt`
- `vbb_study.vbb_regime`
- `vbb_study.vbb_train_viz`

Writes:
- `outputs/csv/stage_c/NB_holographic_summary.csv`
- `outputs/csv/stage_c/NB_holographic_carrier_filter_sweep.csv`
- `outputs/csv/stage_c/NB_holographic_optimised_method_comparison.csv`
- Figures under `outputs/figures/stage_c/`, mainly train and carrier/filter
  figures via shared visualizers.

Represented planes:
- `slm_plane`: programmed phase, blaze, quantization, fill factor, aperture.
- `fourier_filter_plane`: first-order selection/filtering.
- `objective_pupil_plane`: implicit pupil/NA limiting.
- `surface_plane`: focused/surface beam in air.
- `propagation_axis_z`: air-side axial coordinate in route diagnostics.

Audit notes:
- Uses fragile root detection:
  `Path.cwd() if Path.cwd().name == 'Publication_Study' else Path.cwd()/'Publication_Study'`.
- CSVs are not born with the Phase 8 lab-realism metadata schema.
- Output names use legacy `NB_*` naming.
- No saved error outputs were found.

### 02 Physical Axicon Route

Purpose:
- Exercises the physical axicon route: SLM vortex/conjugate stage followed by a
  physical conical axicon element.
- Should document that physical and holographic axicons are not identical:
  physical route has different aperture, efficiency, alignment, aberration, and
  order-filtering assumptions.

Imports:
- `dataclasses.replace`
- `pathlib.Path`
- `pandas`
- `bessel_twin_core as bt`
- `vbb_study.vbb_regime`
- `vbb_study.vbb_train_viz`

Writes:
- `outputs/csv/stage_c/NB_physical_summary.csv`
- Figures under `outputs/figures/stage_c/`, mainly physical train figures.

Represented planes:
- `slm_plane`: SLM1 vortex and optional SLM2 conjugate flattening.
- `objective_pupil_plane`: downstream pupil limiting if used.
- `surface_plane`: focused/surface beam in air.
- `propagation_axis_z`: air-side axial coordinate in route diagnostics.

Audit notes:
- Uses the same fragile `Path.cwd()` root detection as notebook 01.
- No separate first-order selection should be implied for the physical axicon
  route; current outputs need explicit route labels to avoid conflation.
- CSVs are not born with the Phase 8 lab-realism metadata schema.
- Output names use legacy `NB_*` naming.
- No saved error outputs were found.

### 03 Holographic vs Physical Axicon

Purpose:
- Compares holographic and physical route metrics side by side.
- Intended to show method differences rather than imply equivalence.

Imports:
- `pathlib.Path`
- `pandas`
- `bessel_twin_core as bt`
- `vbb_study.vbb_train_viz`

Writes:
- `outputs/csv/stage_c/NB_axicon_method_comparison.csv`
- Figures under `outputs/figures/stage_c/`:
  `stage_c_train_holographic.png`, `stage_c_train_physical.png`, and captions.

Represented planes:
- `slm_plane`
- `fourier_filter_plane` for holographic route only.
- `objective_pupil_plane`
- `surface_plane`
- `propagation_axis_z`: air-side route comparison.

Audit notes:
- Uses fragile `Path.cwd()` root detection.
- Existing CSV does not include `generation_method`, `model_level`,
  `hardware_status`, `plane_label`, or `coordinate_frame` consistently.
- Output name uses legacy `NB_*` naming.
- No saved error outputs were found.

### 04 Objective/Pupil and First-Order Filtering

Purpose:
- Missing. This should become the dedicated geometry notebook for:
  objective NA and pupil radius, Fourier-plane carrier/ring mapping,
  first-order filter radius selection, pupil clipping, and connection to
  propagation-power pass/marginal/fail labels.

Expected writes:
- `objective_pupil_geometry_summary.csv`
- `first_order_filter_geometry_summary.csv`
- `pupil_clipping_summary.csv`

Represented planes:
- `slm_plane`
- `fourier_filter_plane`
- `objective_pupil_plane`
- `surface_plane`

Audit notes:
- The underlying formulas are present in `vbb_study/equations/objective_pupil.py`.
- The runner does not currently include this notebook.

### 05 Through-Sample Interface

Purpose:
- Starts from an air-side surface field, applies planar interface/refraction
  handling, and compares uncorrected versus interface-corrected in-medium
  propagation.

Imports:
- `dataclasses.replace`
- `pathlib.Path`
- `pandas`
- `bessel_twin_core as bt`
- `vbb_study.vbb_regime`
- `vbb_study.vbb_sample_study`

Writes:
- `outputs/csv/stage_d/NB_through_sample_summary.csv`
- Figures under `outputs/figures/stage_d/`:
  `NB_through_sample_general_holographic_lab.png`,
  `NB_through_sample_general_physical_lab.png`, and captions.

Represented planes:
- `surface_plane`: air-side beam immediately before the material interface.
- `sample_plane` / `in_medium_plane`: coordinate frame inside material.
- `propagation_axis_z`: measured from the sample surface inside the material.

Audit notes:
- Uses fragile `Path.cwd()` root detection.
- Existing correction label is too generic (`interface`/`none` in module-level
  metrics). Phase 8 needs explicit labels:
  `ideal_numerical_correction`, `physically_implemented_correction`,
  `uncorrected_interface`, or `diagnostic_only`.
- CSV is not born with the Phase 8 lab-realism metadata schema.
- Output name uses legacy `NB_*` naming.
- No saved error outputs were found.

### 06 Full Source-to-Sample Journey

Purpose:
- Stitches air-side source-to-surface propagation to in-medium through-sample
  propagation for holographic and physical routes.
- Checks power continuity and zone-center/depth behavior across the handoff.

Imports:
- `dataclasses.replace`
- `pathlib.Path`
- `numpy`
- `pandas`
- `matplotlib.pyplot`
- `bessel_twin_core as bt`
- `vbb_study.vbb_metrics`
- `vbb_study.vbb_regime`
- `vbb_study.vbb_studies`
- `vbb_study.vbb_style`

Writes:
- `outputs/csv/stage_e/NB_full_journey_summary.csv`
- Figures under `outputs/figures/stage_e/`:
  `NB_full_journey_general_holographic.png`,
  `NB_full_journey_general_physical.png`,
  `NB_full_journey_limits_holographic.png`,
  `NB_full_journey_limits_physical.png`, and captions.

Represented planes:
- `slm_plane`
- `fourier_filter_plane` for holographic route only.
- `objective_pupil_plane`
- `surface_plane`
- `sample_plane` / `in_medium_plane`
- `propagation_axis_z`: stitched air-side plus in-medium coordinates.

Audit notes:
- Uses fragile `Path.cwd()` root detection.
- CSV is not born with the Phase 8 lab-realism metadata schema.
- Output name uses legacy `NB_*` naming.
- Needs explicit hardware-status and correction-feasibility labels.
- No saved error outputs were found.

## Module Inventory

### `vbb_study/vbb_axicon.py`

Public route pieces:
- `AxiconResult`
- `HolographicAxicon`
- `PhysicalAxicon`
- `axicon_stage(method)`

Physics coverage:
- Holographic route encodes axicon phase on the SLM.
- Physical route models SLM1 vortex, optional SLM2 conjugate flattening, and a
  physical refractive axicon.
- Metadata currently distinguishes `method: holographic` and `method: physical`
  but does not use Phase 8 names such as `holographic_axicon`,
  `physical_axicon`, `plane_label`, `model_level`, or `hardware_status`.

### `vbb_study/vbb_studies.py`

Public route pieces:
- `SurfaceField`
- `FullJourneyResult`
- `beam_air_config`
- `build_beam_to_surface_result`
- `run_beam_to_surface`
- `run_through_sample`
- `run_full_source_to_sample`

Physics coverage:
- Builds air-side beam-to-surface fields.
- Applies first-order filtering and pupil clipping for the realistic
  holographic route.
- Hands `SurfaceField` to `vbb_sample_study` for in-medium propagation.

Audit notes:
- Contains useful metadata fields such as `generation_method` and
  `first_order_selected_fraction`.
- Does not yet standardize `hardware_status`, `model_level`, `plane_label`, or
  `coordinate_frame` across lab-realism outputs.

### `vbb_study/vbb_sample_study.py`

Public route pieces:
- `RefractedField`
- `SampleResult`
- `refract_surface_field`
- `run_through_sample`
- `plot_sample_result_comparison`

Physics coverage:
- Refracts air-side surface fields into the sample medium.
- Uses planar interface phase/aberration and optional phase-only correction.
- Propagates inside material with `z` measured from the sample surface.

Audit notes:
- Existing labels `interface` and `none` are too generic for Phase 8.
- Needs explicit correction feasibility terms:
  `ideal_numerical_correction`, `physically_implemented_correction`,
  `uncorrected_interface`, `diagnostic_only`.

### `vbb_study/equations/objective_pupil.py`

Useful primitives:
- `pupil_radius_m`
- `focal_plane_pixel_size_m`
- `slm_to_pupil_magnification`
- `fourier_plane_ring_radius_m`
- `fourier_plane_carrier_separation_m`
- `first_order_filter_inner_radius_m`
- `first_order_filter_outer_radius_m`
- `gaussian_pupil_fill_fraction`
- `gaussian_clipping_power_fraction`
- `pupil_fill_ratio`

Audit notes:
- This module is ready to support notebook 04 and geometry tests.

### `vbb_study/equations/interface.py`

Useful primitives:
- `snell_cone_angle_rad`
- `in_sample_transverse_wavevector_m_inv`
- `in_sample_wavenumber_m_inv`
- `in_sample_longitudinal_wavevector_m_inv`
- `non_diffracting_length_in_sample_m`
- `in_sample_core_radius_m`
- `interface_aberration_pupil_rad`
- `fit_piston_defocus_spherical_rad`

Audit notes:
- Documentation already states that the transverse wavevector `k_r` is
  conserved at a flat interface under the current convention.
- Tests should lock this convention.

## Output Inventory

Current lab-realism CSV outputs are older than the locked scalar run and should
be treated as stale until regenerated by Phase 8 notebooks:

### `outputs/csv/stage_c`

Current/legacy notebook outputs:
- `NB_holographic_summary.csv`
- `NB_holographic_carrier_filter_sweep.csv`
- `NB_holographic_optimised_method_comparison.csv`
- `NB_physical_summary.csv`
- `NB_axicon_method_comparison.csv`

Older Stage-C artifacts:
- `stage_c5_beam_fingerprints.csv`
- `stage_c5_holographic_carrier_filter_sweep.csv`
- `stage_c5_limits_first_order_geometry.csv`
- `stage_c5_method_comparison_optimised_holographic.csv`
- `stage_c5_zone_definition_audit.csv`
- `stage_c_interface_depth_sweep_sample_study.csv`
- `stage_c_method_comparison.csv`
- `stage_c_oat_tornado.csv`
- `stage_c_stable_bessel_region.csv`

### `outputs/csv/stage_d`

Current/legacy notebook outputs:
- `NB_through_sample_summary.csv`

### `outputs/csv/stage_e`

Current/legacy notebook outputs:
- `NB_full_journey_summary.csv`

### Figures

Stage-C, Stage-D, and Stage-E figure folders contain corresponding legacy
figures and `captions_manifest.jsonl` files. The Stage-D and Stage-E figure
names still use `NB_*` prefixes.

## Naming and Path Findings

Old/stale outputs:
- Stage-C/D/E CSVs and figures are stale relative to the locked scalar run.
- Many outputs use legacy `NB_*` names.
- Some older Stage-C outputs use `stage_c5_*`; these are historical and should
  not be treated as the Phase 8 canonical output set unless deliberately
  retained.

Publication-only naming:
- Lab-realism notebooks do not write into `outputs/csv/publication_study`.
- They do still use legacy notebook prefixes rather than a stage schema.

Saved notebook errors:
- No saved `error` outputs were found in the five existing lab-realism
  notebooks.

Path assumptions:
- All five existing lab-realism notebooks infer `project_dir` from `Path.cwd()`.
- This is fragile when executed from repo root, `Publication_Study`, or another
  caller. They should use `vbb_study.setup_study.bootstrap(...)` like scalar
  notebooks.

Moved/archived imports:
- No notebook imports from `archive`, `Old Code`, or `Full Code`.
- Imports use active modules in `Publication_Study` and `vbb_study`.

## Phase 8 Risks To Address

- Notebook 04 is missing and the runner does not include it.
- Lab-realism CSVs lack native Phase 8 metadata:
  `run_id`, `generated_at_utc`, `source_schema_version`, `generation_method`,
  `model_level`, `hardware_status`, and `qa_status`.
- Plane/coordinate labels are implicit or absent in CSV rows.
- Holographic and physical routes need stronger labels so first-order filtering
  is not implied for the physical route.
- Interface correction is currently too generically labelled and must not be
  overclaimed as physically implemented unless a route actually implements it.
- Existing stage outputs are stale and should be regenerated after schema and
  terminology fixes.
