# Stage 8 Advanced Hexagonal, Polygonal, And Discrete N-Fold Audit

This audit was written before the Stage 8 cleanup edits. It records the
current advanced hexagonal, polygonal, hollow-outline, and discrete N-fold
state so the cleanup can separate focal-plane appearance, propagation-tested
optical structure, hardware feasibility, and material-facing proxy language.

A hexagonal or polygonal focal-plane pattern is not automatically a
propagation-stable Bessel-like beam. Propagation stability must be measured
with z-dependent metrics such as accepted depth, symmetry retention, outline
fidelity, core suppression, and side-lobe contamination.

Phase-only SLM compatibility is not assumed for complex-amplitude polygonal
targets. If complex amplitude is required, the case is labelled
future_hardware_required or simulation_only unless a tested encoding route is
provided.

## Advanced notebooks

- `Publication_Study/notebooks/advanced/01_capsule_weld_feature_design.ipynb`
  is now Stage 7 and belongs to the dedicated `capsule` stage. It should not be
  rerun by Stage 8.
- `Publication_Study/notebooks/advanced/02_hexagonal_polygonal_beams.ipynb`
  is the current hexagonal/polygonal notebook. It currently mixes a segmented
  vector-axicon sixfold harmonic study, in-medium survival diagnostics, a
  thresholded feature check, and `HEXAGON_AMPLIFY.md` writing.
- `Publication_Study/notebooks/advanced/03_discrete_nfold_beams.ipynb`
  is the current discrete N-fold notebook. It compares finite N-wave
  lattice/kaleidoscope patterns, lab-realistic phase-only/complex-amplitude
  proxy encodings, angular-order metrics, continuous-limit diagnostics, CGH
  exports, and a threshold-contour proxy view.

`run_study.py --stage advanced` currently routes to notebooks 02 and 03 only.
The capsule notebook remains separate.

## Saved notebook errors

Both Stage 8 notebooks were inspected for saved `output_type = "error"` cells.
No stale saved notebook errors were found.

## Current notebook purposes

### Notebook 02 - hexagonal/polygonal beams

Current intent:

- sweep segmented-vector-axicon parameters in air;
- select a strongest sixfold harmonic candidate;
- propagate ideal/lab and corrected/uncorrected variants in a medium;
- report sixfold-harmonic survival;
- test a thresholded above-threshold region;
- write a summary table and `HEXAGON_AMPLIFY.md`.

Current risk:

- the notebook title and sections are framed as a "hexagon" study, but much of
  the measurement is sixfold harmonic strength rather than a verified
  propagation-stable hollow polygonal beam;
- the threshold section uses "feature", "written", and material threshold
  language without the full Stage 6 material-proxy metadata;
- output names such as `H2_*` are not canonical Stage 8 names.

### Notebook 03 - discrete N-fold beams

Current intent:

- build finite plane-wave N-fold patterns (`triangular`, `square`,
  `hexagonal`, `kagome`, `honeycomb`, `hexagonal_vortex`);
- compare ideal N-wave and lab-realistic encoded versions;
- compute angular FFT order, contrast, selected analysis radius, and simple
  z-stability standard deviations;
- export phase CGHs;
- compare N-wave and generalized hexagonal-axicon Fourier views;
- show continuous-to-discrete approach to a circular Bessel limit;
- show a threshold-contour proxy for one lab hexagonal case.

Current risk:

- the phrase "non-diffracting" can be read too strongly unless paired with the
  actual z metrics;
- the threshold-contour proxy is material-facing but lacks Stage 6-style
  material-proxy/calibration metadata;
- current CSVs lack Stage 8 metadata such as `beam_family`, `model_level`,
  `generation_method`, `hardware_status`, and
  `propagation_stability_status`.

## Current CSV outputs

Current discrete outputs under
`Publication_Study/outputs/csv/stage10_discrete/`:

- `10_discrete_pattern_summary.csv`
- `10_discrete_cgh_exports.csv`
- `10_discrete_encoding_comparison.csv`
- `10_discrete_continuous_limit.csv`
- `10_discrete_acceptance_summary.csv`

Current polygonal ring outputs under
`Publication_Study/outputs/csv/polygonal_hex_ring/`:

- `11_polygonal_hex_ring_acceptance_metrics.csv`
- `11_polygonal_hex_ring_z_stability.csv`
- `11_polygonal_hex_ring_materials_proxy.csv`
- `12_hollow_hex_sidelobe_ideal_sweep.csv`
- `12_hollow_hex_sidelobe_lab_shortlist.csv`

Current hollow-outline outputs under
`Publication_Study/outputs/csv/hex_outline/`:

- `13_hollow_hex_outline_checkpoint.csv`
- `14_hexlike_transient_vs_outline.csv`
- `15_hybrid_transient_seed_lab_gate.csv`
- `16_hex_bessel_like_summary.csv`
- `16_hex_bessel_like_z_profile.csv`
- `17_zernike_hex_bessel_sweep.csv`

Notebook 02 also writes `H2_air_knob_sweep.csv` and
`H2_survival_summary.csv` in the active output tree. These are old
publication-only names, not Stage 8 canonical names.

## Current figure outputs

Current discrete figures under
`Publication_Study/outputs/figures/stage10_discrete/`:

- transverse gallery;
- symmetry summary;
- azimuthal FFT orders;
- hexagonal XZ propagation;
- N-wave versus hexagonal-axicon encoding comparison;
- continuous-to-discrete morph;
- hexagonal threshold-contour proxy.

Current polygonal and outline figures under
`Publication_Study/outputs/figures/polygonal_hex_ring/` and
`Publication_Study/outputs/figures/hex_outline/` include ideal/lab XY-XZ
checkpoints, lattice negative controls, side-lobe sweeps, lab shortlists,
outline checkpoints, transient comparisons, multiplane survival, and Zernike
sweeps.

## Modules and current generators

- `Publication_Study/vbb_study/equations/polygonal.py` owns compact reusable
  equations for regular polygon radius, area, perimeter, N-fold plane-wave
  angles, a discrete N-fold field, axial period, and a basic rotational
  symmetry metric.
- `Publication_Study/vbb_study/vbb_discrete.py` owns finite N-wave
  lattice/kaleidoscope pattern presets, ideal N-wave fields, phase-only and
  complex-amplitude proxy encodings, propagation, symmetry metrics, CGH export,
  continuous-limit checks, and a threshold-contour proxy.
- `Publication_Study/vbb_study/vbb_polygonal.py` owns localized continuous
  k-ring polygonal vortex-ring construction, Fourier-projection refinement,
  lab-realistic SLM/focus propagation, ring metrics, z stability, and a
  thresholded hex-ring proxy.
- `Publication_Study/vbb_study/vbb_hex_outline.py` owns direct hollow hexagon
  outline targets, phase-only retrieval, multiplane retrieval, lab-realistic
  outline cases, outline metrics, and accepted-depth metrics.
- `Publication_Study/vbb_study/vbb_hexagon_metrics.py` owns sixfold harmonic,
  localization, dark-core, edge/corner, and hexagon-acceptance metrics.
- `Publication_Study/vbb_study/vbb_hexagon_study.py` owns the older segmented
  vector-axicon air and in-medium sixfold harmonic study used by notebook 02.

## Beam family meanings in the current code

- `hexagonal_beam`: currently ambiguous. It may refer to a sixfold harmonic
  from a segmented vector-axicon route, a hollow hex outline, a localized
  polygonal vortex ring, or a discrete N-wave hexagonal lattice. Stage 8 should
  avoid this as a canonical family label unless the row clarifies the model.
- `polygonal_beam`: current code most closely maps this to the localized
  continuous k-ring polygonal vortex-ring family in `vbb_polygonal.py`.
- `discrete_nfold`: finite plane-wave superpositions on one transverse-k ring
  in `vbb_discrete.py` and `equations/polygonal.py`. These are tiled
  lattice/kaleidoscope beams, not localized polygonal rings.
- `nfold_vortex_ring`: current code maps to `hexagonal_vortex` and polygonal
  vortex-ring variants with a vortex charge. It should be labelled separately
  from hollow outline targets.
- `hollow_polygon`: current code maps to direct outline targets in
  `vbb_hex_outline.py`, especially the hollow regular hexagon outline.
- `focal_plane_pattern`: any row scored only at the focal/surface plane. It is
  not propagation-tested and should have `focal_plane_only = True`.
- `propagation_tested_pattern`: any row with explicit z-dependent stack metrics
  and an accepted-depth definition. It may still fail or be marginal.

## Output category audit

- `optical_only`: ideal/lab transverse fields, angular spectra, CGHs, Fourier
  comparisons, and propagation stacks that do not invoke material thresholding.
- `geometry_proxy`: threshold contours, outline masks, accepted-depth masks, or
  shape metrics used as application-planning geometry. These must not imply
  material modification.
- `propagation_tested`: rows with z-dependent metrics and accepted-depth or
  stability summaries.
- `diagnostic_only`: negative controls, continuous-limit checks,
  analysis-radius scans, and visual Fourier comparisons.
- `simulation_only`: ideal continuous-ring targets, complex-amplitude targets,
  and any route not generated by current phase-only hardware.

## Generation-route audit

- `phase_only_slm`: current-lab route only when a phase-only hologram or
  generalized axicon command is the actual tested input.
- `complex_amplitude_proxy`: current `vbb_discrete.phase_only_lab_field(...,
  method="complex_amplitude")` branch approximates amplitude information in a
  proxy way and should not be called plain phase-only compatible without an
  encoding proof.
- `amplitude_phase_target`: ideal target fields from continuous ring or direct
  outline construction generally require amplitude and phase control.
- `discrete_beam_superposition`: ideal finite N-wave sums.
- `future_hardware_required`: rows needing complex-amplitude modulation,
  segmented/polarization optics not present in the current route, or untested
  dedicated polygonal beam shapers.
- `simulation_only`: ideal fields, negative controls, and complex targets used
  for diagnosis.

## Current-lab hardware route

The current hardware route is phase-only SLM based, with the already documented
lab-realism path for holographic/physical axicon work. Rows should only claim
`current_lab_realizable` when the generation method is compatible with that
route and the case has actually been encoded/tested as a phase-only command.

Complex-amplitude polygonal targets, ideal continuous k-ring polygonal fields,
and direct amplitude-phase outline targets should be labelled
`future_hardware_required` or `simulation_only` unless a tested phase-only
encoding route is present.

## Metadata gaps

The current advanced CSVs generally lack the following required Stage 8 fields:

- `run_id`
- `generated_at_utc`
- `source_schema_version`
- `beam_family`
- `model_level`
- `generation_method`
- `hardware_status`
- `qa_status`
- `optical_model_status`
- `propagation_stability_status`
- `focal_plane_only`
- `propagation_tested`
- `phase_only_compatible`
- `complex_amplitude_required`
- `simulation_only`

Some rows include partial physical metrics such as order fidelity, z stability,
outline F1, accepted depth, or encoded power fraction, but the metadata is not
native to the rows.

## Old naming and mapping needs

Current old names should not remain the only names. Stage 8 should write
canonical outputs under `Publication_Study/outputs/csv/advanced/`, at minimum:

- `hexagonal_polygonal_beam_summary.csv`
- `hexagonal_polygonal_acceptance_summary.csv`
- `discrete_nfold_beam_summary.csv`
- `discrete_nfold_acceptance_summary.csv`

If compatibility copies are kept, the mapping should be documented in
`Publication_Study/outputs/csv/README.md`.

## Overclaim risks to fix

- Do not describe a focal-plane sixfold pattern as a stable hexagonal channel.
- Do not describe threshold contours as written features or material
  modification unless they are explicitly labelled as geometry/material
  planning proxies.
- Do not imply propagation invariance without accepted-depth or stability
  metrics.
- Do not treat an ideal N-wave or complex-amplitude target as current-lab
  feasible unless a tested phase-only encoding route is documented.
- Avoid names such as `stable_hexagonal_channel`, `material_written_hexagon`,
  or `true_hexagonal_bessel` unless the row has the required evidence and
  labels.

## Cleanup tasks

- Add a Stage 8 advanced beam publication schema with native metadata helpers.
- Extend `equations/polygonal.py` with reusable geometry, symmetry, outline,
  core, side-lobe, and accepted-depth helpers.
- Rewrite notebooks 02 and 03 so all canonical rows are born with Stage 8
  metadata.
- Keep capsule separate from advanced.
- Add tests for imports, polygonal equations, model labels, and advanced CSV
  schema logic.
- Regenerate canonical `advanced/` CSVs and, if useful, old compatibility
  copies.
