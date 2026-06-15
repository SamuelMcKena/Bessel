# Stage 0 Repository Audit

Date: 2026-05-28. I inspected the source modules, the `Publication_Study`
notebook code cells, top-level notebooks/scripts, and the repository file
inventory. I treated generated notebook output blobs, images, movies, and CSVs
as artefacts rather than source. The requested `Baliyan_2023_J_Opt_25_095702.pdf`
is not present locally; the repo contains `Simulation Code/Baliyan_Vector.ipynb`
and `Simulation Code/Baliyan_Vector_PAPERSTYLE.ipynb`.

Stage 8 note: the publication workflow has since been reordered into
`Publication_Study/00_publication_theory_conventions.ipynb` through
`Publication_Study/10_publication_discrete_nfold_beams.ipynb`, and the
real `vbb_study` helper package now lives inside `Publication_Study/vbb_study/`
with root-level compatibility shims. On 2026-05-29 I also added
`Publication_Study/vbb_study/equations/` as the categorized formula layer and
copied the legacy Baliyan/shared-kernel sources into
`Publication_Study/reference_kernels/` for provenance only. Later on
2026-05-29 I added `vbb_capsule.py` and `vbb_discrete.py` plus notebooks 09 and
10 for capsule weld-feature and discrete N-fold beam studies. I keep the
original audit below as the historical map that motivated the refactor.

## Repository Map

- `Publication_Study/bessel_twin_core.py`: current physics engine and study runner imported as
  `bt` by the publication notebooks.
- `Publication_Study/`: publication-facing notebooks `00` through `10`,
  `publication_diagnostics.py`, local `vbb_study/`, runners, and generated
  `outputs/`.
- `PhD_Modular_Lab/`: lab/vector notebooks and `research_lab_shared.py`, imported
  as `rls` by the vector atlas notebook.
- `Full Code/`, `Old Code/`, `Simulation Code/`: legacy notebooks/kernels. The
  active vector/lab helper still executes `Full Code/balyian_shared_kernel_v4.py`.
- Root notebooks/scripts such as `Vortex_Bessel*.ipynb`, `ASM_Bessel_Axicon.py`,
  and `Vortex_Bessel.py`: earlier experiments, not part of the current
  publication notebook chain.
- `outputs/` and `Publication_Study/outputs/`: generated artefacts. There is
  duplication between root output trees and the publication output tree.
- `Publication_Study/vbb_study/`: active study package for style, setup,
  metrics, validation, vector/Jones analysis, visualisation, materials proxies,
  capsule weld-feature design, and discrete N-fold beams.
- `Publication_Study/vbb_study/equations/`: later categorized equation modules
  for scalar Bessel fields, holography, propagation sampling, Jones optics, and
  materials formulas.
- `Publication_Study/reference_kernels/`: later provenance snapshots of
  `Full Code/balyian_shared_kernel_v4.py` and
  `PhD_Modular_Lab/research_lab_shared.py`; these are not runtime imports for
  the publication notebooks.
- `docs/`: new documentation scaffold.

## Module And Function Graph

### `bessel_twin_core.py`

- Config dataclasses: `LaserConfig`, `SLMConfig`, `ObjectiveConfig`,
  `RelayConfig`, `MaterialConfig`, `EnergyBudget`, `BeamTarget`, `BeamDesign`,
  `GridConfig`, `PropagationConfig`, `SimulationPreset`, `TwinConfig`.
- Presets and grids: `get_preset`, `default_config`, `make_xy_grid`,
  `make_rect_grid`, `next_power_of_two`.
- FFT/phase helpers: `fft2c`, `ifft2c`, `phase_wrap`, `quantize_phase`,
  `phase_to_gray`, `gray_to_phase`, `apply_orientation`, `gaussian_amplitude`.
- Design and analytic checks: `compute_kr`, `compute_design_from_targets`,
  `analytic_references`, `inverse_design_round_trip`.
- Interface/SLM/device path: `interface_aberration_pupil`,
  `interface_correction_phase`, `fit_interface_zernike_terms`,
  `render_device_hologram`, `fill_factor_amplitude`,
  `build_realistic_slm_field`, `isolate_first_order`, `export_hologram_png`.
- Propagation: `bandlimit_mask_matsushima`, `angular_spectrum_propagate_bl`,
  `make_bl_asm_propagator`, `sas_validity_report`,
  `scalable_angular_spectrum_propagate`, `focus_to_focal_plane`,
  `propagate_volume`, `build_sample_field_ideal`, `realistic_slm_to_sample`.
- Metrics: `radial_profile`, `extract_radial_metrics`, `bessel_zone_metrics`,
  `absolute_zone_length_um`, `fluence_from_intensity`,
  `line_fluence_proxy_xz`, `fluence_metrics`, `modification_proxy_metrics`,
  `extract_vortex_safe_metrics`, `sampling_report`,
  `energy_conservation_report`, `run_sas_self_checks`.
- Study runners and output helpers: `run_case`, `ensure_output_tree`,
  `run_oat_sensitivity`, `run_tradeoff_map`, `run_ell_family_comparison`,
  `run_device_realism_ablation`, `run_interface_depth_sweep`,
  `run_sampling_feasibility_envelope`, `run_self_checks`, `run_all_studies`,
  `generate_standard_figures`, `config_summary`.
- Deferred hooks: `dose_to_delta_n`, `depressed_cladding_layout`,
  `solve_guided_modes`.

### `Publication_Study/publication_diagnostics.py`

- Output/config tables: `publication_output_tree`, `config_from_shortlist_item`,
  `energy_budget_dataframe`, `metrics_summary_dataframe`,
  `build_case_bundle`, `build_shortlist_bundles`,
  `shortlist_summary_dataframe`.
- Plotting/report helpers: `plot_metric_heatmap`,
  `export_case_report_artifacts`, `plot_case_diagnostics`,
  `plot_axial_plane_montage`.
- Self-healing helpers: `thin_obstacle_mask`, `build_self_healing_bundle`,
  `self_healing_summary_dataframe`, `plot_self_healing_diagnostics`.

### `PhD_Modular_Lab/research_lab_shared.py`

- Legacy kernel loading: `_find_existing_file`, then `exec(...)` of
  `Full Code/balyian_shared_kernel_v4.py`.
- Lab contexts and optical train: `make_scalar_lab_context`,
  `make_vector_lab_context`, `NDFilter`, `PhasePlate`, `ThinSample`,
  `list_supported_optical_elements`, `make_optical_element`,
  `run_optical_train`, `capture_order`.
- Vector/Jones utilities: `VectorField`, `apply_signed_phase_pattern`,
  `build_dualpass_slm_fields`, `build_component_propagators`,
  `apply_jones_to_vector`, `apply_paper_optics`, `total_intensity`,
  `stokes_parameters`, `linear_analyzer_intensity`, `analyzer_maps`,
  `predicted_ring_radius`, `ring_roi`, `image_correlation`,
  `petal_modulation_metric`, `phase_winding_estimate`, `conj_match_report`,
  `print_vector_diagnostics`, `select_z_cam_by_overlap`,
  `build_vector_at_camera`, `sweep_vector_orders`, `plot_overlap_scan`,
  `plot_vector_grid`.
- Material exploration: `VoxelGridSpec`, `MaterialSpec`, `PulseTrainSpec`,
  `make_fused_silica_material`, `make_voxel_grid`,
  `axisymmetric_volume_from_row`, `accumulate_material_response`,
  `plot_material_history`, `plot_material_slices`,
  `plot_material_point_cloud`.

## Publication Notebooks And Artefacts

Current ordered notebook chain:

- `00_publication_theory_conventions.ipynb`
- `01_publication_scalar_case_diagnostics.ipynb`
- `02_publication_robustness_metrics_visualisations.ipynb`
- `03_publication_parameter_sweep_atlas.ipynb`
- `04_publication_validation_benchmarks.ipynb`
- `05_publication_vector_parameter_atlas.ipynb`
- `06_publication_lab_vs_ideal_vector.ipynb`
- `07_publication_materials_application.ipynb`
- `08_publication_calibration_report_export.ipynb`
- `09_publication_capsule_weld_feature_design.ipynb`
- `10_publication_discrete_nfold_beams.ipynb`

The older list below is retained as the Stage 0 snapshot because it records
what was actually present when I first audited the repository.

- `00_publication_case_diagnostics.ipynb`: builds shortlist bundles and one
  detailed case; writes `shortlist_realistic_summary.csv`,
  `<case>_diagnostics.png`, and `<case>_plane_montage.png`.
- `01_publication_sweep_atlas.ipynb`: runs OAT, tradeoff, ell-family,
  realism, interface-depth, and sampling sweeps; writes the corresponding
  `*_publication.csv` tables plus sensitivity, heatmap, scaling, realism, and
  capability figures.
- `02_publication_robustness_self_healing.ipynb`: runs thin-obstacle
  self-healing cases and a realistic benchmark; writes
  `self_healing_campaign_ideal.csv`, `self_healing_realistic_benchmark.csv`,
  and self-healing panel/curve figures.
- `03_publication_calibration_report.ipynb`: makes shortlist/calibration
  tables, exports holograms/report artefacts, charge sweeps, charge-length
  sensitivity, radial overlays, axial traces, ell-family atlas, and tornado
  ranking figures.
- `04_publication_sas_propagation_validation.ipynb`: runs SAS self-checks and
  BL-ASM/SAS comparisons; writes `sas_validation_summary.csv`,
  `sas_validation_montage.png`, and `sas_validation_radial_profiles.png`.
- `05_publication_vector_parameter_atlas.ipynb`: combines scalar SAS planes
  with a Jones/vector study; writes `vector_atlas_scalar_sas_summary.csv`,
  `vector_atlas_jones_summary.csv`, `vector_atlas_scalar_sas_planes.png`, and
  `vector_atlas_jones_panels.png`.
- `06_publication_slm_lab_vs_ideal.ipynb`: compares ideal analytic, ideal SLM,
  current lab realistic, and corrected lab cases; writes
  `slm_lab_vs_ideal_summary.csv`, `slm_lab_vs_ideal_xy_xz.png`, and
  `slm_lab_vs_ideal_phase_masks.png`.

## Notebook Public Dependencies

- `00`: `bt.default_config`, `bt.ensure_output_tree`, `bt.uJ`, `bt.um`;
  `pdiag.build_case_bundle`, `pdiag.plot_axial_plane_montage`,
  `pdiag.plot_case_diagnostics`, `pdiag.shortlist_summary_dataframe`.
- `01`: `bt.default_config`, `bt.run_oat_sensitivity`,
  `bt.run_tradeoff_map`, `bt.run_ell_family_comparison`,
  `bt.run_device_realism_ablation`, `bt.run_interface_depth_sweep`,
  `bt.run_sampling_feasibility_envelope`; `pdiag.publication_output_tree`,
  `pdiag.plot_metric_heatmap`.
- `02`: `bt.default_config`, `bt.um`; `pdiag.publication_output_tree`,
  `pdiag.build_self_healing_bundle`,
  `pdiag.self_healing_summary_dataframe`,
  `pdiag.plot_self_healing_diagnostics`.
- `03`: `bt.default_config`, `bt.compute_design_from_targets`,
  `bt.export_hologram_png`, `bt.run_ell_family_comparison`,
  `bt.run_oat_sensitivity`, `bt.um`; `pdiag.DEFAULT_SHORTLIST`,
  `pdiag.publication_output_tree`, `pdiag.config_from_shortlist_item`,
  `pdiag.build_shortlist_bundles`, `pdiag.shortlist_summary_dataframe`,
  `pdiag.export_case_report_artifacts`.
- `04`: `bt.EPS`, `bt.um`, `bt.default_config`, `bt.run_sas_self_checks`,
  `bt.make_xy_grid`, `bt.gaussian_amplitude`, `bt.compute_design_from_targets`,
  `bt.build_sample_field_ideal`, `bt.angular_spectrum_propagate_bl`,
  `bt.scalable_angular_spectrum_propagate`, `bt.radial_profile`,
  `bt._resample_intensity_to_common_grid`; `pdiag.publication_output_tree`.
- `05`: `bt.EPS`, `bt.um`, `bt.default_config`, `bt.make_xy_grid`,
  `bt.compute_design_from_targets`, `bt.build_sample_field_ideal`,
  `bt.scalable_angular_spectrum_propagate`, `bt.extract_radial_metrics`;
  `pdiag.publication_output_tree`; `rls.VectorField`,
  `rls.apply_paper_optics`, `rls.total_intensity`,
  `rls.stokes_parameters`, `rls.analyzer_maps`,
  `rls.petal_modulation_metric`.
- `06`: `bt.EPS`, `bt.um`, `bt.mm`, `bt.GridConfig`, `bt.default_config`,
  `bt.compute_design_from_targets`, `bt.render_device_hologram`;
  `pdiag.publication_output_tree`, `pdiag.build_case_bundle`.

## Current Metric Keys

`extract_radial_metrics(...)` emits:

- `core_radius_m`
- `diameter_m`
- `feature_radius_m`
- `r_half_inner_m`
- `r_half_outer_m`
- `r_profile_m`
- `radial_profile_norm`
- `radial_profile_smooth`
- `ring_radius_m`
- `ring_width_m`

`run_case(...)[ "metrics" ]` currently emits:

- `NA`
- `beam_radius_on_slm_mm`
- `bessel_zone_um`
- `blaze_period_px`
- `case_id`
- `core_or_ring_peak_fluence_J_cm2`
- `core_radius_um`
- `device_downsample`
- `device_grid_label`
- `effective_pulses`
- `ell`
- `feature_diameter_um`
- `fill_factor`
- `first_order_selected_fraction`
- `focal_dx_um`
- `focal_kt_nyquist_over_kr`
- `focal_sampling_label`
- `gamma_slm_deg`
- `hardware_reachable`
- `incubated_threshold_J_cm2`
- `k_medium_m_inv`
- `kr_sample_m_inv`
- `line_proxy_threshold_area_um2`
- `line_proxy_threshold_length_um`
- `line_proxy_threshold_width_um`
- `magnification_to_sample`
- `material`
- `onaxis_to_peak_ratio`
- `output_dx_at_peak_um`
- `output_dx_max_um`
- `output_dx_min_um`
- `path`
- `peak_fluence_J_cm2`
- `peak_in_plane`
- `peak_onaxis`
- `phase_bits`
- `phase_frequency_lpmm`
- `phase_sampling_label`
- `plane_fluence_integral_J`
- `propagation_method`
- `propagation_power_drift_fraction`
- `pulse_energy_at_sample_uJ`
- `pupil_N`
- `pupil_dx_um`
- `pupil_nyquist_lpmm`
- `pupil_window_mm`
- `qa_status`
- `ring_radius_um`
- `ring_width_um`
- `sas_bandlimit_retained_fraction_min`
- `sas_output_magnification_at_peak`
- `sas_retained_power_fraction_at_peak`
- `sas_retained_power_fraction_mean`
- `sas_retained_power_fraction_min`
- `sas_z_limit_min_um`
- `sas_z_over_limit_max`
- `side_lobe_peak_fluence_J_cm2`
- `side_to_core_peak_ratio`
- `study`
- `target_bessel_length_um`
- `target_core_diameter_um`
- `write_depth_um`
- `zone_capped`
- `zone_end_um`
- `zone_start_um`

## Weak Points Seen In Stage 0

- Bootstrap code is duplicated across all publication notebooks; `vbb_study.setup_study`
  now exists but the notebooks have not been rewritten yet.
- Colormaps and display transforms are inconsistent (`inferno`, `magma`, `hot`,
  `coolwarm`, raw normalization, square-root, and `**0.45` all appear).
- Most optical/fluence metrics are extracted from the peak transverse plane,
  so axial morphology, z-dependent ring width, and drift are not yet first-class.
- `05_publication_vector_parameter_atlas.ipynb` seeds the vector study with
  `VectorField(Ex=U, Ey=np.conj(U))`; that is a convenient construction but not
  yet a documented derivation of the Baliyan dual-pass vector method.
- `research_lab_shared.py` depends on `exec` of a legacy scalar kernel, which
  makes the public API harder to audit and test.
- `04_publication_sas_propagation_validation.ipynb` calls private
  `bt._resample_intensity_to_common_grid`; this should become public or move
  into validation utilities.
- Naming is inconsistent: `Publication_Study`, `PhD_Modular_Lab`, `Full Code`,
  `Simulation Code`, and `Old Code` mix casing and spaces.
- Output paths are split between root `outputs/` and `Publication_Study/outputs/`.
- Figure captions and run manifests are not yet used by the existing notebooks.
- The line-fluence XZ quantity is explicitly a proxy, not an energy-conserving
  fluence; it needs stronger naming and glossary treatment.
- The requested Baliyan PDF is absent locally, so equation-level verification
  will need the PDF added or a reliable accessible source.
- `git` is not available in the current shell, so `code_version` manifests will
  report `null` until git is installed or the repo is exposed differently.

## Proposed Target Tree

```text
Publication_Study/vbb_study/
  __init__.py
  equations/
    __init__.py
    scalar_bessel.py
    holography.py
    propagation.py
    vector_jones.py
    materials.py
  vbb_style.py
  setup_study.py
  vbb_metrics.py
  vbb_validation.py
  vbb_viz.py
  vbb_vector.py
  vbb_materials.py
docs/
  README.md
  REPO_AUDIT.md
  00_theory.md
  01_conventions.md
Publication_Study/
  reference_kernels/
  00_publication_case_diagnostics.ipynb
  01_publication_sweep_atlas.ipynb
  02_publication_robustness_self_healing.ipynb
  03_publication_calibration_report.ipynb
  04_publication_sas_propagation_validation.ipynb
  05_publication_vector_parameter_atlas.ipynb
  06_publication_slm_lab_vs_ideal.ipynb
  publication_diagnostics.py
bessel_twin_core.py
PhD_Modular_Lab/research_lab_shared.py
requirements.txt
```
