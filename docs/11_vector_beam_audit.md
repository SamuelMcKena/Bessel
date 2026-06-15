# Vector Beam Stage Audit

Stage 5 / Phase 9A audit for the vector / structured-polarisation branch of
`Publication_Study`. This audit was written before major vector-stage edits.
Scalar and lab-realism physics are treated as locked.

## Existing Notebooks

### `notebooks/vector/01_vector_beam_theory_atlas.ipynb`

Purpose:
- Demonstrate scalar SAS/Bessel-Gauss reference planes.
- Demonstrate ideal Jones-vector targets for radial and azimuthal modes.
- Plot total intensity, analyzer panels, and a polarisation quiver.

Current imports and route:
- Imports `publication_diagnostics`, `bessel_twin_core`, `vbb_style`, and
  `vbb_study.vbb_vector`.
- Uses `publication_diagnostics.publication_output_tree(...)` and writes to
  `outputs/csv/publication_study` and `outputs/figures/publication_study`.
- Represents ideal mathematical targets and scalar-reference diagnostics, not
  a current bench hardware route.

Current CSV outputs:
- `outputs/csv/publication_study/vector_atlas_scalar_sas_summary.csv`
- `outputs/csv/publication_study/vector_atlas_jones_summary.csv`

Current figure outputs:
- `outputs/figures/publication_study/vector_atlas_scalar_sas_planes.png`
- `outputs/figures/publication_study/vector_atlas_total_analyzer_panels.png`
- `outputs/figures/publication_study/vector_atlas_ellipse_quiver.png`

Findings:
- Has a saved error output in the final figure cell. The saved output has an
  empty error name/value, but it is still an error output and must be cleared by
  re-execution.
- Uses `Path.cwd()` and manual `sys.path` bootstrapping rather than the current
  `setup_study.bootstrap()` pattern.
- Existing CSVs do not include native Phase 9 metadata such as `run_id`,
  `generated_at_utc`, `source_schema_version`, `vector_model`,
  `hardware_status`, `lab_realizable`, or `simulation_only`.
- Does not clearly stamp ideal radial/azimuthal Jones targets as
  `future_hardware_required` or `simulation_only` under current bench
  assumptions.

### `notebooks/vector/02_vector_ideal_vs_lab_case1.ipynb`

Purpose:
- Compare ideal / scalar / vector fidelity ladder cases.
- Include actual lab Case 1 predictions for the limited SOP-encoded branch.
- Include a paper-replica vector diagnostic branch.
- Export phase-mask and analyzer figures for the Stage 6 historical flow.

Current imports and route:
- Imports `publication_diagnostics`, `bessel_twin_core`, `setup_study`,
  `vbb_style`, and `vbb_vector`.
- Uses `setup_study.bootstrap(Path.cwd())`, but still routes outputs through
  `publication_diagnostics.publication_output_tree(...)`.
- Uses `publication_diagnostics.build_fidelity_ladder_bundles(...)` for the
  comparison stack.

Current CSV outputs:
- `outputs/csv/publication_study/stage6_fidelity_ladder_summary.csv`
- `outputs/csv/publication_study/stage6_fidelity_delta_table.csv`
- `outputs/csv/publication_study/stage6_slm_encoded_vector_summary.csv`
- `outputs/csv/publication_study/stage6_paper_replica_vector_summary.csv`
- `outputs/csv/publication_study/stage6_scalar_depth_audit.csv`
- `calibration_template.csv` is referenced as an older calibration path.

Current figure outputs:
- `stage6_fidelity_ladder.png`
- `stage6_fidelity_delta_table.png`
- `stage6_phase_masks.png`
- `stage6_slm_encoded_vector_panel.png`
- `stage6_paper_replica_vector_panel.png`
- `stage6_slm_encoded_vector_masks.png`
- `stage6_slm_encoded_vector_mask_outputs.png`
- `stage6_slm_encoded_mask_to_output_mapping.png`
- `stage6_slm_encoded_vector_bessel_regions.png`

Findings:
- No saved error outputs were found in this notebook.
- Uses old `stage6_*` names throughout. These are publication-study historical
  names, not canonical Stage 5 vector names.
- Existing Stage 6 CSVs include some vector-specific labels, but lack
  `run_id`, `generated_at_utc`, `source_schema_version`, `beam_family`,
  `model_level`, `generation_method`, `hardware_status`,
  `uses_two_slm`, and `uses_shared_director_axis`.
- Existing `stage6_fidelity_ladder_summary.csv` currently contains only the
  lab-realizable Method B branch and therefore does not fully answer the
  ideal-vs-current-lab-vs-paper-replica taxonomy.
- The notebook text already distinguishes "actual Case-1 H-shaped plus
  V-reference" from paper-replica diagnostics, but the distinction should be
  made unavoidable in CSV schema columns and captions.

### Missing `notebooks/vector/03_vector_hardware_routes.ipynb`

The requested hardware-route comparison notebook does not currently exist. It
should be created and added to both `run_study.STAGE_NOTEBOOKS["vector"]` and
`setup_study.REQUIRED_NOTEBOOKS`.

## Active Vector Modules

### `vbb_study/vbb_vector.py`

Owns most current vector-stage behaviour:
- `VectorField`, `SLMVectorProgram`, and `LabVectorHardware`.
- Ideal/paper vector construction through `build_analytic_vector_mode`,
  `build_vector_mode_from_seed`, `build_paper_vector_field`, and paper Jones
  chain helpers.
- SLM encoded branch through `build_slm_encoded_vector_mode`.
- Current bench Case 1 through `actual_lab_hardware`,
  `lab_vector_realizability`, and `build_actual_lab_vector_case`.
- Analyzer, Stokes, ellipse, ring ROI, petal-count, winding, and harness
  utilities.

Good current behaviour:
- The module docstring explicitly says the current lab path is two phase-only
  SLMs with one shared director axis and no waveplates.
- `build_actual_lab_vector_case(..., target="radial", future_element="none")`
  refuses the true radial/azimuthal request instead of plotting it as a lab
  result.
- Future-element branches (`qplate`, `periscope`, `waveplate`) are marked
  simulation-only in the existing API.

Gaps:
- No publication schema helper stamps vector rows natively.
- `lab_vector_realizability("radial", future_element="none")` returns
  `simulation_only=False` but does not provide a canonical `hardware_status`;
  the Stage 5 CSV schema should turn this into
  `future_hardware_required` or `simulation_only`, never
  `current_lab_realizable`.
- Current Case 1 booleans exist in case dictionaries, but old CSV helpers do
  not consistently export `uses_two_slm` and `uses_shared_director_axis`.

### `vbb_study/equations/vector_jones.py`

Owns reusable Jones equations:
- Linear polarizer, QWP, HWP, and SLM-half matrices.
- Jones matrix composition/application.
- Circular/linear conversion.
- Stokes parameters and ellipse angles.
- Linear analyzer intensity.

Findings:
- S3 sign convention is documented in `stokes_from_linear_components`.
- The paper typo for ellipse angles is documented in
  `ellipse_angles_from_stokes`.
- The file needs clearer reusable helpers/docstrings for ideal radial and
  azimuthal basis fields, centre-singularity handling, scalar envelope versus
  vector polarisation, and normalized Stokes values.

### `Publication_Study/publication_diagnostics.py`

Still owns historical Stage 6 helpers:
- `publication_output_tree(...)`
- `build_fidelity_ladder_bundles(...)`
- `fidelity_ladder_summary_dataframe(...)`
- `fidelity_delta_table(...)`
- `plot_fidelity_ladder(...)`
- `plot_fidelity_delta_table(...)`

Findings:
- Existing vector notebooks still depend on it.
- It exports old `stage6_*` CSV/figure names.
- It knows about Case 1 labels but does not stamp the new vector schema.

## Existing Vector Outputs

Current vector CSVs found under `outputs/csv/publication_study`:

- `vector_atlas_scalar_sas_summary.csv`
  - 4 rows.
  - Columns: scalar/SAS geometry and retained power.
  - Missing all Phase 9 vector metadata.

- `vector_atlas_jones_summary.csv`
  - 4 rows.
  - Columns: `ell`, `mode`, analyzer petal counts, S3/S0 ROI metrics,
    `Py_over_Px`.
  - Missing all Phase 9 vector metadata.

- `stage6_slm_encoded_vector_summary.csv`
  - 1 row.
  - Already includes `vector_model`, `vector_program`,
    `vector_encoder_hardware`, `vector_method`, `lab_realizable`,
    `simulation_only`, `uses_waveplates`, `encoded_power_fraction`,
    and `vector_mode`.
  - Missing `run_id`, `generated_at_utc`, `source_schema_version`,
    `beam_family`, `model_level`, `generation_method`, `hardware_status`,
    `uses_two_slm`, and `uses_shared_director_axis`.

- `stage6_paper_replica_vector_summary.csv`
  - 1 row.
  - Already marks `lab_realizable=False` and `simulation_only=True`.
  - Existing `vector_model` value is the generic string `ideal`, which should
    become `paper_replica_baliyan_nishchal` or another allowed Phase 9 value.

- `stage6_fidelity_ladder_summary.csv`
  - 3 rows.
  - Contains scalar/vector comparison labels but lacks the new canonical vector
    metadata and does not fully expose hardware feasibility.

- `stage6_fidelity_delta_table.csv`
  - 3 rows.
  - Delta table lacks the new metadata and should either be regenerated with
    canonical metadata or mapped as a compatibility output.

- `stage6_scalar_depth_audit.csv`
  - 4 rows.
  - Scalar depth-audit compatibility output. It is not central to Stage 5
    vector schema unless retained as a compatibility sidecar.

Stale/old naming:
- Old `stage6_*` vector names are still the only names for notebook 02 outputs.
- No `outputs/csv/vector/` canonical vector directory exists yet.
- `outputs/csv/README.md` mapping was not found.

## Hardware Route Taxonomy

Current-lab Case 1:
- Uses two phase-only SLMs.
- Uses one shared director axis.
- Uses no waveplates under current bench assumptions.
- Shapes H and uses V as a fixed reference.
- Should be labelled:
  - `hardware_status=current_lab_realizable`
  - `vector_model=current_lab_case1_sop_encoded`
  - `generation_method=two_slm_same_axis_sop`
  - `lab_realizable=True`
  - `simulation_only=False`
  - `uses_two_slm=True`
  - `uses_shared_director_axis=True`
  - `uses_waveplates=False`

Ideal radial/azimuthal Jones targets:
- Valid mathematical targets.
- Not current-lab realizable under the same-axis/no-waveplate bench.
- Should be labelled `future_hardware_required` or `simulation_only`, not
  `current_lab_realizable`.

Paper-replica Baliyan-Nishchal simulation:
- Uses paper Jones chain assumptions and QWP/HWP optics.
- Useful as a diagnostic/benchmark.
- Should remain `simulation_only` unless a hardware route explicitly includes
  those elements.

Future true vector routes:
- Possible required elements include:
  - `qplate_or_vector_mode_converter`
  - `waveplate_chain`
  - `interferometric_combiner`
  - `independent_polarisation_axis_modulation`
  - periscope/Sagnac/common-path interferometer.
- These should be `future_hardware_required` unless explicitly present and
  modelled.

## Overclaim Risk

The current laboratory vector case is not a claim of full true radial or
azimuthal vector-beam generation. It is a limited current-lab SOP-encoded
approximation unless additional polarisation-conversion or independent-axis
hardware is introduced.

Ideal radial/azimuthal vector Bessel beams remain useful reference targets, but
their `hardware_status` is `future_hardware_required` or `simulation_only`
under the current bench assumptions.

## Immediate Phase 9 Risks

- Notebook 01 must be regenerated to clear a saved error output.
- Notebook 02 should stop using old `stage6_*` names as the only canonical
  outputs.
- A new vector publication schema helper is needed so rows are born with
  metadata rather than post-processed.
- A new hardware-routes notebook is needed to make current/future/simulation
  route distinctions explicit.
- `docs/06_hardware_routes.md` does not currently exist; either create it or
  update the existing `docs/04_actual_lab_vector_case1.md` vector route note.
