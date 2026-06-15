# Material Proxy And Calibration Boundary

These material-facing results are planning proxies unless explicitly marked
experimentally_calibrated. A thresholded fluence map is not a calibrated
prediction of ablation, void formation, refractive-index change, or weld
success.

Line-fluence XZ maps are diagnostic planning visualisations unless explicitly
generated from an energy-conserving 3D deposition model.

## Output Categories

- `optical_only`: optical field metrics such as intensity, fluence normalized
  to a pulse energy, propagation power QA, canonical zone, strict Bessel
  region, and hardware route labels.
- `planning_proxy`: thresholded optical fluence, fluence-to-threshold ratios,
  thresholded areas, equivalent diameters, and application ranks that have not
  been experimentally calibrated.
- `experimentally_calibrated`: reserved for rows with a calibrated material
  response model, full calibration status, and calibration evidence fields.
- `diagnostic_only`: line-fluence XZ maps, display normalisations, and any
  view that is not an energy-conserving material-deposition model.

## Calibration Status

The Stage 6 schema uses:

- `uncalibrated`
- `literature_placeholder`
- `measured_threshold_only`
- `partially_calibrated`
- `fully_calibrated`

Uncalibrated and placeholder rows must not be labelled
`experimentally_calibrated`. A measured threshold alone is still not a complete
ablation, void, refractive-index-change, or weld-success model.

## Required Measurements

The calibration template records the fields needed before material claims can
be made:

- material and refractive index
- wavelength
- pulse duration
- repetition rate
- pulse count
- NA or cone angle
- measured modification threshold
- measured line width or depth
- microscope, profilometry, or etch method
- uncertainty
- calibration dataset or curve identifier

## XZ Proxy Labels

`energy_conserving_plane_fluence` is appropriate for a single transverse plane
normalised to pulse energy. XZ visualisations that normalise each z plane or
each line independently must use `normalised_visualisation` or
`non_energy_conserving_line_proxy`.

## Canonical CSVs

Stage 6 writes canonical CSVs under
`Publication_Study/outputs/csv/materials/`:

- `material_proxy_fluence_threshold_summary.csv`
- `material_calibration_template.csv`
- `material_application_design_table.csv`

Compatibility copies may exist, but they are not the canonical names.

## Capsule / Weld-Feature Geometry Proxies

Capsule/weld-feature rows compare a geometric target with simulated optical or
thresholded-fluence proxy geometry. They do not predict actual weld success,
bonding, void formation, ablation, or refractive-index change without
experimental calibration.

A pass score means the simulated optical/proxy geometry matches the requested
target under the model assumptions. It does not mean the material will
physically produce that feature.
