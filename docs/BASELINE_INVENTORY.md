# Baseline Inventory

Created: 2026-05-31T17:20:50

## Baseline Validity

- Stage A checkpoint re-read: holographic metrics were asserted bit-for-bit unchanged against the legacy Stage-0 path.
- Pre-A CSV cross-check: PASSED against `Publication_Study/outputs/csv/publication_study/shortlist_realistic_summary.csv` with abs tolerance `1e-9`.
- Reference snapshot: `outputs/baseline_reference_metrics.json`.
- Latest full test run: `53 passed` using `C:\PhD\.venv2\Scripts\python.exe -m pytest -q -p no:cacheprovider`.

## Modules

| Path | Lines | Status |
|---|---:|---|
| `ASM_Bessel_Axicon.py` | 230 | present |
| `bessel_twin_core.py` | 19 | present |
| `Full Code/balyian_shared_kernel_v4.py` | 4012 | present |
| `Full Code/balyian_shared_kernel_v4_full.py` | 11 | present |
| `Full Code/More_Code_AAA/PHAROS_SLM_Bessel_Digital_Twin/__init__.py` | 0 | present |
| `Full Code/More_Code_AAA/PHAROS_SLM_Bessel_Digital_Twin/pharos_bessel_lab.py` | 815 | present |
| `Old Code/balyian_shared_kernel.py` | 2857 | present |
| `Old Code/balyian_shared_kernel_v3.py` | 3507 | present |
| `Old Code/balyian_shared_kernel_v4.py` | 3716 | present |
| `PhD_Modular_Lab/01_scalar_lab.py` | 148 | present |
| `PhD_Modular_Lab/research_lab_shared.py` | 1155 | present |
| `Publication_Study/07_publication_materials_application.py` | 71 | present |
| `Publication_Study/__init__.py` | 1 | present |
| `Publication_Study/bessel_twin_core.py` | 2737 | present |
| `Publication_Study/finalize_publication_outputs.py` | 83 | present |
| `Publication_Study/interface_correction_diagnosis.py` | 606 | present |
| `Publication_Study/publication_diagnostics.py` | 1564 | present |
| `Publication_Study/reference_kernels/balyian_shared_kernel_v4.py` | 4012 | present |
| `Publication_Study/reference_kernels/balyian_shared_kernel_v4_full.py` | 11 | present |
| `Publication_Study/reference_kernels/research_lab_shared_legacy.py` | 1155 | present |
| `Publication_Study/run_polarized_train_checkpoint.py` | 165 | present |
| `Publication_Study/run_polygonal_hex_ring_checkpoint.py` | 233 | present |
| `Publication_Study/run_publication_study.py` | 95 | present |
| `Publication_Study/vbb_study/__init__.py` | 33 | present |
| `Publication_Study/vbb_study/equations/__init__.py` | 20 | present |
| `Publication_Study/vbb_study/equations/holography.py` | 146 | present |
| `Publication_Study/vbb_study/equations/materials.py` | 74 | present |
| `Publication_Study/vbb_study/equations/propagation.py` | 114 | present |
| `Publication_Study/vbb_study/equations/scalar_bessel.py` | 160 | present |
| `Publication_Study/vbb_study/equations/vector_jones.py` | 164 | present |
| `Publication_Study/vbb_study/setup_study.py` | 182 | present |
| `Publication_Study/vbb_study/vbb_axicon.py` | 411 | present |
| `Publication_Study/vbb_study/vbb_capsule.py` | 417 | present |
| `Publication_Study/vbb_study/vbb_discrete.py` | 552 | present |
| `Publication_Study/vbb_study/vbb_materials.py` | 537 | present |
| `Publication_Study/vbb_study/vbb_metrics.py` | 513 | present |
| `Publication_Study/vbb_study/vbb_polarized_train.py` | 2153 | present |
| `Publication_Study/vbb_study/vbb_polygonal.py` | 650 | present |
| `Publication_Study/vbb_study/vbb_style.py` | 370 | present |
| `Publication_Study/vbb_study/vbb_validation.py` | 423 | present |
| `Publication_Study/vbb_study/vbb_vector.py` | 1340 | present |
| `Publication_Study/vbb_study/vbb_viz.py` | 576 | present |
| `Simulation Code/balyian_shared.py` | 2459 | present |
| `Simulation Code/cell_3_current.py` | 165 | present |
| `Simulation Code/cell_4_current.py` | 80 | present |
| `Simulation Code/cell_5_current.py` | 132 | present |
| `tests/conftest.py` | 19 | present |
| `tests/test_publication_diagnostics.py` | 150 | present |
| `tests/test_vbb_axicon.py` | 183 | present |
| `tests/test_vbb_capsule_discrete.py` | 123 | present |
| `tests/test_vbb_metrics.py` | 146 | present |
| `tests/test_vbb_polarized_train.py` | 298 | present |
| `tests/test_vbb_polygonal.py` | 95 | present |
| `tests/test_vbb_vector.py` | 271 | present |
| `vbb_study/__init__.py` | 21 | present |
| `vbb_study/setup_study.py` | 8 | present |
| `vbb_study/vbb_materials.py` | 8 | present |
| `vbb_study/vbb_metrics.py` | 8 | present |
| `vbb_study/vbb_style.py` | 8 | present |
| `vbb_study/vbb_validation.py` | 8 | present |
| `vbb_study/vbb_vector.py` | 8 | present |
| `vbb_study/vbb_viz.py` | 8 | present |
| `Vortex_Bessel.py` | 741 | present |

## Notebooks

| Path | Size bytes | Status |
|---|---:|---|
| `00_Digital_Twin_and_Method.ipynb` | 880741 | present, not executed in Stage 0 |
| `01_Parameter_Studies_and_Sensitivity.ipynb` | 523486 | present, not executed in Stage 0 |
| `02_Experiment_Planning_and_Calibration.ipynb` | 9562 | present, not executed in Stage 0 |
| `Annular_Slit_Vortex copy.ipynb` | 1587425 | present, not executed in Stage 0 |
| `Annular_Slit_Vortex.ipynb` | 3513037 | present, not executed in Stage 0 |
| `Full Code/01_core_scalar_design_sweeps_v4.ipynb` | 10077 | present, not executed in Stage 0 |
| `Full Code/02_axial_observables_v4.ipynb` | 265125 | present, not executed in Stage 0 |
| `Full Code/03_slm_pixelation_limits_v4.ipynb` | 2966662 | present, not executed in Stage 0 |
| `Full Code/04_actual_device_capability_map.ipynb` | 4594135 | present, not executed in Stage 0 |
| `Full Code/_tmp_04_actual_device_capability_map_smoke.ipynb` | 38447 | present, not executed in Stage 0 |
| `Full Code/Elite Lab Forward Model.ipynb` | 1303617 | present, not executed in Stage 0 |
| `Full Code/More_Code_AAA/PHAROS_SLM_Bessel_Digital_Twin/00_PHAROS_SLM_Bessel_Digital_Twin.ipynb` | 3476668 | present, not executed in Stage 0 |
| `Full Code/More_Code_AAA/PHAROS_SLM_Bessel_Digital_Twin/01_Sweeps_Calibration_and_Experiment_Planning.ipynb` | 8906 | present, not executed in Stage 0 |
| `Full Code/SLM_Phase_Code/SLM_Test.ipynb` | 3396559 | present, not executed in Stage 0 |
| `Full Code/Test/Hexagon.ipynb` | 0 | present, not executed in Stage 0 |
| `Old Code/01_core_scalar_design_sweeps_clean.ipynb` | 1467821 | present, not executed in Stage 0 |
| `Old Code/01_core_scalar_design_sweeps_v3.ipynb` | 3100713 | present, not executed in Stage 0 |
| `Old Code/01_core_scalar_design_sweeps_v4.executed.ipynb` | 1313002 | present, not executed in Stage 0 |
| `Old Code/01_core_scalar_design_sweeps_v4.ipynb` | 10112 | present, not executed in Stage 0 |
| `Old Code/02_richard_axial_observables_v3.ipynb` | 252373 | present, not executed in Stage 0 |
| `Old Code/02_richard_axial_observables_v4.ipynb` | 8112 | present, not executed in Stage 0 |
| `Old Code/03_slm_pixelation_limits_v3.ipynb` | 916787 | present, not executed in Stage 0 |
| `Old Code/03_slm_pixelation_limits_v4.ipynb` | 780187 | present, not executed in Stage 0 |
| `Old Code/Test copy.ipynb` | 604604 | present, not executed in Stage 0 |
| `Old Code/Test.ipynb` | 1785287 | present, not executed in Stage 0 |
| `PhD_Modular_Lab/01_scalar_lab.ipynb` | 1028933 | present, not executed in Stage 0 |
| `PhD_Modular_Lab/02_vector_lab.ipynb` | 2657695 | present, not executed in Stage 0 |
| `PhD_Modular_Lab/03_optical_train_lab.ipynb` | 280771 | present, not executed in Stage 0 |
| `PhD_Modular_Lab/04_material_response_lab.ipynb` | 5117 | present, not executed in Stage 0 |
| `Publication_Study/00_publication_theory_conventions.ipynb` | 20358 | present, not executed in Stage 0 |
| `Publication_Study/01_publication_scalar_case_diagnostics.ipynb` | 1877268 | present, not executed in Stage 0 |
| `Publication_Study/02_publication_robustness_metrics_visualisations.ipynb` | 2241516 | present, not executed in Stage 0 |
| `Publication_Study/03_publication_parameter_sweep_atlas.ipynb` | 400312 | present, not executed in Stage 0 |
| `Publication_Study/04_publication_validation_benchmarks.ipynb` | 273192 | present, not executed in Stage 0 |
| `Publication_Study/05_publication_vector_parameter_atlas.ipynb` | 6201709 | present, not executed in Stage 0 |
| `Publication_Study/06_publication_lab_vs_ideal_vector.ipynb` | 8427131 | present, not executed in Stage 0 |
| `Publication_Study/07_publication_materials_application.ipynb` | 10909 | present, not executed in Stage 0 |
| `Publication_Study/08_publication_calibration_report_export.ipynb` | 1233896 | present, not executed in Stage 0 |
| `Publication_Study/09_publication_capsule_weld_feature_design.ipynb` | 48789 | present, not executed in Stage 0 |
| `Publication_Study/10_publication_discrete_nfold_beams.ipynb` | 45594 | present, not executed in Stage 0 |
| `Simulation Code/Baliyan_Vector.ipynb` | 2248818 | present, not executed in Stage 0 |
| `Simulation Code/Baliyan_Vector_PAPERSTYLE.ipynb` | 7366354 | present, not executed in Stage 0 |
| `Simulation Code/Balyian_Code_1_patched.ipynb` | 3572196 | present, not executed in Stage 0 |
| `Simulation Code/Balyian_Code_1_realistic.ipynb` | 3648624 | present, not executed in Stage 0 |
| `Simulation Code/Balyian_Code_1_realistic_self_healing.ipynb` | 10469203 | present, not executed in Stage 0 |
| `Simulation Code/Balyian_Code_1_self_healing_3D.ipynb` | 8220513 | present, not executed in Stage 0 |
| `Simulation Code/Balyian_Code_1_self_healing_v2 (1).ipynb` | 2417805 | present, not executed in Stage 0 |
| `Simulation Code/Balyian_Code_Design_Sweeps copy.ipynb` | 4350867 | present, not executed in Stage 0 |
| `Simulation Code/Balyian_Code_Design_Sweeps.ipynb` | 6665729 | present, not executed in Stage 0 |
| `Simulation Code/Balyian_Code_Scalar.ipynb` | 1891193 | present, not executed in Stage 0 |
| `Vortex_Bessel.ipynb` | 5737185 | present, not executed in Stage 0 |
| `Vortex_Bessel_3D.ipynb` | 2915578 | present, not executed in Stage 0 |
| `Vortex_Bessel_rotatable_3D.ipynb` | 43684219 | present, not executed in Stage 0 |
| `Vortex_Bessel_xyz_cube.ipynb` | 2907421 | present, not executed in Stage 0 |

## Generated CSVs

| Path | Rows incl header | Size bytes | Status |
|---|---:|---:|---|
| `outputs/csv/device_realism_ablation.csv` | 6 | 4814 | correct |
| `outputs/csv/ell_family_comparison.csv` | 8 | 5669 | correct |
| `outputs/csv/experiment_plan_shortlist.csv` | 4 | 813 | correct |
| `outputs/csv/interface_depth_sweep.csv` | 11 | 7963 | correct |
| `outputs/csv/oat_sensitivity.csv` | 39 | 26158 | correct |
| `outputs/csv/oat_sensitivity_ranked.csv` | 13 | 955 | correct |
| `outputs/csv/publication_study/ell0_core3_L150_energy_budget.csv` | 9 | 408 | correct |
| `outputs/csv/publication_study/ell0_core3_L150_summary.csv` | 26 | 826 | correct |
| `outputs/csv/sampling_feasibility_envelope.csv` | 64 | 15558 | correct |
| `outputs/csv/self_checks.csv` | 7 | 297 | correct |
| `outputs/csv/tradeoff_core_length.csv` | 10 | 6904 | correct |
| `outputs/stage3_validation/csv/sas_self_checks.csv` | 7 | 390 | correct |
| `outputs/stage3_validation/validation_suite.csv` | 15 | 7372 | correct |
| `outputs/stage7_materials/07_materials_design_table.csv` | 4 | 1536 | correct |
| `Publication_Study/outputs/csv/interface_correction/08_interface_ell3_variant_metrics.csv` | 4 | 1293 | correct |
| `Publication_Study/outputs/csv/interface_correction/08_interface_recover_no_interface_table.csv` | 3 | 951 | correct |
| `Publication_Study/outputs/csv/polarized_train/12_polarized_train_acceptance_summary.csv` | 5 | 284 | correct |
| `Publication_Study/outputs/csv/polarized_train/12_polarized_train_fair_ideal_lab_delta.csv` | 5 | 7427 | correct |
| `Publication_Study/outputs/csv/polarized_train/12_polarized_train_ideal_lab_metrics.csv` | 3 | 1088 | correct |
| `Publication_Study/outputs/csv/polarized_train/12_polarized_train_mechanism_gate.csv` | 3 | 1106 | correct |
| `Publication_Study/outputs/csv/polygonal_hex_ring/11_polygonal_hex_ring_acceptance_metrics.csv` | 4 | 1004 | correct |
| `Publication_Study/outputs/csv/polygonal_hex_ring/11_polygonal_hex_ring_materials_proxy.csv` | 3 | 244 | correct |
| `Publication_Study/outputs/csv/polygonal_hex_ring/11_polygonal_hex_ring_z_stability.csv` | 83 | 6598 | correct |
| `Publication_Study/outputs/csv/publication_study/00_theory_document_index.csv` | 5 | 615 | correct |
| `Publication_Study/outputs/csv/publication_study/03_sweep_device_realism_publication.csv` | 6 | 7812 | correct |
| `Publication_Study/outputs/csv/publication_study/03_sweep_ell_family_publication.csv` | 8 | 8750 | correct |
| `Publication_Study/outputs/csv/publication_study/03_sweep_interface_depth_publication.csv` | 11 | 12412 | correct |
| `Publication_Study/outputs/csv/publication_study/03_sweep_oat_sensitivity_publication.csv` | 43 | 44636 | correct |
| `Publication_Study/outputs/csv/publication_study/03_sweep_sampling_publication.csv` | 253 | 77199 | correct |
| `Publication_Study/outputs/csv/publication_study/03_sweep_tradeoff_publication.csv` | 37 | 36160 | correct |
| `Publication_Study/outputs/csv/publication_study/calibration_template.csv` | 4 | 680 | correct |
| `Publication_Study/outputs/csv/publication_study/ell0_core3_L150_energy_budget.csv` | 9 | 408 | correct |
| `Publication_Study/outputs/csv/publication_study/ell0_core3_L150_summary.csv` | 46 | 1591 | correct |
| `Publication_Study/outputs/csv/publication_study/ell3_core3_L150_energy_budget.csv` | 9 | 408 | correct |
| `Publication_Study/outputs/csv/publication_study/ell3_core3_L150_summary.csv` | 46 | 1611 | correct |
| `Publication_Study/outputs/csv/publication_study/ell5_core4_L200_energy_budget.csv` | 9 | 406 | correct |
| `Publication_Study/outputs/csv/publication_study/ell5_core4_L200_summary.csv` | 46 | 1610 | correct |
| `Publication_Study/outputs/csv/publication_study/ell_family_comparison.csv` | 8 | 8275 | correct |
| `Publication_Study/outputs/csv/publication_study/oat_sensitivity_ranked.csv` | 13 | 479 | correct |
| `Publication_Study/outputs/csv/publication_study/oat_sensitivity_raw.csv` | 43 | 42534 | correct |
| `Publication_Study/outputs/csv/publication_study/sas_validation_summary.csv` | 10 | 1361 | correct |
| `Publication_Study/outputs/csv/publication_study/self_healing_campaign_ideal.csv` | 5 | 665 | correct |
| `Publication_Study/outputs/csv/publication_study/self_healing_realistic_benchmark.csv` | 3 | 437 | correct |
| `Publication_Study/outputs/csv/publication_study/shortlist_artifact_manifest.csv` | 4 | 1937 | correct |
| `Publication_Study/outputs/csv/publication_study/shortlist_extended_comparison.csv` | 4 | 604 | correct |
| `Publication_Study/outputs/csv/publication_study/shortlist_realistic_summary.csv` | 4 | 1662 | correct |
| `Publication_Study/outputs/csv/publication_study/stage6_fidelity_delta_table.csv` | 4 | 893 | correct |
| `Publication_Study/outputs/csv/publication_study/stage6_fidelity_ladder_summary.csv` | 4 | 1478 | correct |
| `Publication_Study/outputs/csv/publication_study/stage6_paper_replica_vector_summary.csv` | 2 | 841 | correct |
| `Publication_Study/outputs/csv/publication_study/stage6_scalar_depth_audit.csv` | 5 | 633 | correct |
| `Publication_Study/outputs/csv/publication_study/stage6_slm_encoded_vector_summary.csv` | 2 | 933 | correct |
| `Publication_Study/outputs/csv/publication_study/vector_atlas_jones_summary.csv` | 5 | 363 | correct |
| `Publication_Study/outputs/csv/publication_study/vector_atlas_scalar_sas_summary.csv` | 5 | 631 | correct |
| `Publication_Study/outputs/csv/publication_study/vortex_charge_length_sensitivity.csv` | 17 | 6317 | correct |
| `Publication_Study/outputs/csv/publication_study/vortex_charge_sweep.csv` | 6 | 833 | correct |
| `Publication_Study/outputs/csv/sas_self_checks.csv` | 7 | 390 | correct |
| `Publication_Study/outputs/csv/stage10_discrete/10_discrete_acceptance_summary.csv` | 5 | 170 | correct |
| `Publication_Study/outputs/csv/stage10_discrete/10_discrete_cgh_exports.csv` | 7 | 1249 | correct |
| `Publication_Study/outputs/csv/stage10_discrete/10_discrete_continuous_limit.csv` | 6 | 147 | correct |
| `Publication_Study/outputs/csv/stage10_discrete/10_discrete_encoding_comparison.csv` | 3 | 491 | correct |
| `Publication_Study/outputs/csv/stage10_discrete/10_discrete_pattern_summary.csv` | 13 | 2781 | correct |
| `Publication_Study/outputs/csv/stage9_capsule/09_capsule_acceptance_summary.csv` | 6 | 218 | correct |
| `Publication_Study/outputs/csv/stage9_capsule/09_capsule_apodization_sweep.csv` | 9 | 2883 | correct |
| `Publication_Study/outputs/csv/stage9_capsule/09_capsule_design_feasible_set.csv` | 49 | 6777 | correct |
| `Publication_Study/outputs/publication_artifact_manifest.csv` | 219 | 22734 | correct |
| `Publication_Study/outputs/stage7_materials/07_materials_design_table.csv` | 4 | 1536 | correct |

## Generated Figures

| Path | Shows what | Status | Notes |
|---|---|---|---|
| `docs/assets/00_theory_bessel_radial_profiles.png` | Normalised radial intensity J_l(rho)^2 for several Bessel orders. For ell>0 the annular peak occurs at the first zero of J_l prime; for ell=0 the core reference used by the current | correct | caption sidecar present; 152065 bytes |
| `outputs/figures/device_realism_impact.png` | inferred: device realism impact | correct | no caption sidecar; 64005 bytes |
| `outputs/figures/ell_family_comparison.png` | inferred: ell family comparison | correct | no caption sidecar; 74995 bytes |
| `outputs/figures/interface_depth_sweep.png` | inferred: interface depth sweep | correct | no caption sidecar; 87671 bytes |
| `outputs/figures/oat_sensitivity_ranked.png` | inferred: oat sensitivity ranked | correct | no caption sidecar; 59769 bytes |
| `outputs/figures/publication_study/05_stage5_vector_analyzer_grid.png` | Ideal Baliyan-Nishchal cylindrical-vector diagnostic grid for l=1 and l=3 in radial and azimuthal modes. Each row shows total intensity followed by the 0 degree, 45 degree, 90 degr | correct | caption sidecar present; 6912788 bytes |
| `outputs/figures/publication_study/05_stage5_vector_ellipse_quiver.png` | Local polarization-orientation quiver for the same ideal cylindrical-vector cases. The inferno background shows total intensity and the cyan line elements show the major-axis orien | correct | caption sidecar present; 3686601 bytes |
| `outputs/figures/publication_study/06_stage4_annotated_bessel_region.png` | Sample x-z intensity section for one vortex-Bessel case with the non-diffracting zone highlighted. The dashed boundaries and shaded band mark the 50% Bessel zone, the dotted line m | correct | caption sidecar present; 192868 bytes |
| `outputs/figures/publication_study/06_stage4_ell_parameter_morph.png` | Parameter-morph panel for the topological charge l sweep. The left montage shows gamma-scaled peak-plane transverse intensity for each sweep value using one consistent inferno colo | correct | caption sidecar present; 911310 bytes |
| `outputs/figures/publication_study/06_stage4_radial_profile_waterfall.png` | Azimuthally averaged radial intensity profiles sampled across the propagation range for one vortex-Bessel case. Left: ridgeline waterfall with profiles coloured by z and the extrac | correct | caption sidecar present; 187465 bytes |
| `outputs/figures/publication_study/ell0_core3_L150_diagnostics.png` | inferred: ell0 core3 L150 diagnostics | correct | no caption sidecar; 1603072 bytes |
| `outputs/figures/publication_study/ell0_core3_L150_plane_montage.png` | inferred: ell0 core3 L150 plane montage | correct | no caption sidecar; 219507 bytes |
| `outputs/figures/sampling_feasibility_envelope.png` | inferred: sampling feasibility envelope | correct | no caption sidecar; 45476 bytes |
| `outputs/figures/tradeoff_core_length_gamma.png` | inferred: tradeoff core length gamma | correct | no caption sidecar; 35884 bytes |
| `outputs/holograms/baseline_fast_hologram.png` | inferred: baseline fast hologram | correct | no caption sidecar; 182737 bytes |
| `outputs/holograms/ell0_core3_L150.png` | inferred: ell0 core3 L150 | correct | no caption sidecar; 174782 bytes |
| `outputs/holograms/ell3_core3_L150.png` | inferred: ell3 core3 L150 | correct | no caption sidecar; 182737 bytes |
| `outputs/holograms/ell5_core4_L200.png` | inferred: ell5 core4 L200 | correct | no caption sidecar; 179849 bytes |
| `outputs/holograms/validation_export.png` | inferred: validation export | correct | no caption sidecar; 182737 bytes |
| `outputs/stage0_style_demo/00_stage0_style_intensity_demo.png` | Synthetic non-negative intensity image rendered with the study intensity colormap. The display transform is I_display = (I/I_max)^0.45, so the physical array is not modified. | correct | caption sidecar present; 85284 bytes |
| `outputs/stage0_style_demo/00_stage0_style_signed_demo.png` | Synthetic signed map rendered with the study diverging colormap and symmetric color limits centered on zero. This is the policy for Stokes components, deviations, and sensitivities | correct | caption sidecar present; 98787 bytes |
| `outputs/stage2_metrics_demo/02_metrics_ring_radius_power_vs_z.png` | Stage 2 per-z metrics demo for the default ideal ell=3 case. Ring radius is measured from the azimuthally averaged radial intensity in each plane; ring power uses the fixed annulus | correct | caption sidecar present; 108203 bytes |
| `outputs/stage3_validation/03_validation_sas_vs_bl_asm.png` | SAS and BL-ASM intensity comparison for the default vortex Bessel case at z=120 um. The BL-ASM field is resampled onto the SAS output grid; the right panel shows the absolute diffe | correct | caption sidecar present; 416969 bytes |
| `outputs/stage7_materials/07_materials_feature_geometry_ell3_core3_l150.png` | Threshold-contour feature proxy for ell3_core3_L150. The white contour is the incubated threshold 0.803 J/cm^2; the XZ panel uses plane-normalized centerline fluence, not a calibra | correct | caption sidecar present; 238768 bytes |
| `Publication_Study/outputs/figures/interface_correction/08_interface_ell0_ideal_uncorrected_corrected.png` | Interface-correction comparison for ell=0 at 300 um write depth. The corrected branch recovers the no-interface focal plane and designed axial zone; the uncorrected longer zone is  | correct | caption sidecar present; 335460 bytes |
| `Publication_Study/outputs/figures/interface_correction/08_interface_ell3_ideal_uncorrected_corrected.png` | Interface-correction comparison for ell=3 at 300 um write depth. The corrected branch recovers the no-interface focal plane and designed axial zone; the uncorrected longer zone is  | correct | caption sidecar present; 349076 bytes |
| `Publication_Study/outputs/figures/polarized_train/12_polarized_train_ideal_lab_xy_xz.png` | Ideal and lab-realistic upgraded-bench simulations use the same segmented-waveplate plus physical-axicon train; only deterministic realism toggles differ. The x-z panels use vector | correct | caption sidecar present; 699931 bytes |
| `Publication_Study/outputs/figures/polarized_train/12_polarized_train_mechanism_gate.png` | Mechanism gate for the segmented radial/azimuthal train: the same field is run with the real index-contrast axicon and with n_axicon set equal to n_medium. The sixfold contrast rat | correct | caption sidecar present; 198690 bytes |
| `Publication_Study/outputs/figures/polygonal_hex_ring/11_polygonal_hex_ring_ideal_lab_xy_xz.png` | Localized hexagonal vortex-ring checkpoint. The white contour is the requested regular hexagon; the panels show one continuous ring with a dark vortex core rather than the old tile | correct | caption sidecar present; 768742 bytes |
| `Publication_Study/outputs/figures/polygonal_hex_ring/11_polygonal_hex_ring_lattice_negative_control.png` | Negative control distinguishing the old finite-plane-wave kaleidoscope lattice from the new continuous-ring localized hexagonal vortex beam. Both carry sixfold structure, but only  | correct | caption sidecar present; 817608 bytes |
| `Publication_Study/outputs/figures/publication_study/03_sweep_peak_fluence_heatmap.png` | Peak fluence across the extended target map using the publication preset. Fluence is computed from the simulated plane intensity and the sample-side pulse energy budget, not hard-c | correct | caption sidecar present; 66672 bytes |
| `Publication_Study/outputs/figures/publication_study/03_sweep_required_slm_cone_angle_heatmap.png` | Required holographic axicon cone angle across the extended target map. This panel is read alongside the sampling QA table because high cone angles push phase and focal-plane Nyquis | correct | caption sidecar present; 57104 bytes |
| `Publication_Study/outputs/figures/publication_study/03_sweep_stable_bessel_region_heatmap.png` | Stable Bessel-region heatmap across the extended core-diameter and target-length map. The metric intersects the peak-in-plane FWHM criterion with fixed ring/core power retention an | correct | caption sidecar present; 72139 bytes |
| `Publication_Study/outputs/figures/publication_study/axial_xz_traces.png` | Publication study figure `axial_xz_traces.png` (axial xz traces). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, and units are show | correct | caption sidecar present; 510704 bytes |
| `Publication_Study/outputs/figures/publication_study/device_realism_and_interface_depth.png` | Publication study figure `device_realism_and_interface_depth.png` (device realism and interface depth). The figure is generated directly by the ordered notebook run; axes, colorbar | correct | caption sidecar present; 131313 bytes |
| `Publication_Study/outputs/figures/publication_study/disk_large_self_healing_panel.png` | Publication study figure `disk_large_self_healing_panel.png` (disk large self healing panel). The figure is generated directly by the ordered notebook run; axes, colorbars, display | correct | caption sidecar present; 632961 bytes |
| `Publication_Study/outputs/figures/publication_study/ell0_core3_L150_diagnostics.png` | Publication study figure `ell0_core3_L150_diagnostics.png` (ell0 core3 L150 diagnostics). The figure is generated directly by the ordered notebook run; axes, colorbars, display sca | correct | caption sidecar present; 1631302 bytes |
| `Publication_Study/outputs/figures/publication_study/ell0_core3_L150_plane_montage.png` | Publication study figure `ell0_core3_L150_plane_montage.png` (ell0 core3 L150 plane montage). The figure is generated directly by the ordered notebook run; axes, colorbars, display | correct | caption sidecar present; 270092 bytes |
| `Publication_Study/outputs/figures/publication_study/ell3_core3_L150_diagnostics.png` | Publication study figure `ell3_core3_L150_diagnostics.png` (ell3 core3 L150 diagnostics). The figure is generated directly by the ordered notebook run; axes, colorbars, display sca | correct | caption sidecar present; 1666446 bytes |
| `Publication_Study/outputs/figures/publication_study/ell3_core3_L150_plane_montage.png` | Publication study figure `ell3_core3_L150_plane_montage.png` (ell3 core3 L150 plane montage). The figure is generated directly by the ordered notebook run; axes, colorbars, display | correct | caption sidecar present; 347120 bytes |
| `Publication_Study/outputs/figures/publication_study/ell5_core4_L200_diagnostics.png` | Publication study figure `ell5_core4_L200_diagnostics.png` (ell5 core4 L200 diagnostics). The figure is generated directly by the ordered notebook run; axes, colorbars, display sca | correct | caption sidecar present; 1570837 bytes |
| `Publication_Study/outputs/figures/publication_study/ell5_core4_L200_plane_montage.png` | Publication study figure `ell5_core4_L200_plane_montage.png` (ell5 core4 L200 plane montage). The figure is generated directly by the ordered notebook run; axes, colorbars, display | correct | caption sidecar present; 352123 bytes |
| `Publication_Study/outputs/figures/publication_study/ell_family_atlas.png` | Publication study figure `ell_family_atlas.png` (ell family atlas). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, and units are sh | correct | caption sidecar present; 295737 bytes |
| `Publication_Study/outputs/figures/publication_study/ell_family_scaling.png` | Publication study figure `ell_family_scaling.png` (ell family scaling). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, and units ar | correct | caption sidecar present; 93521 bytes |
| `Publication_Study/outputs/figures/publication_study/oat_sensitivity_ranking.png` | Publication study figure `oat_sensitivity_ranking.png` (oat sensitivity ranking). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, an | correct | caption sidecar present; 75607 bytes |
| `Publication_Study/outputs/figures/publication_study/radial_profile_overlay.png` | Publication study figure `radial_profile_overlay.png` (radial profile overlay). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, and  | correct | caption sidecar present; 181619 bytes |
| `Publication_Study/outputs/figures/publication_study/sampling_capability_slice_L150.png` | Publication study figure `sampling_capability_slice_L150.png` (sampling capability slice L150). The figure is generated directly by the ordered notebook run; axes, colorbars, displ | correct | caption sidecar present; 62719 bytes |
| `Publication_Study/outputs/figures/publication_study/sas_validation_montage.png` | Publication study figure `sas_validation_montage.png` (sas validation montage). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, and  | correct | caption sidecar present; 341998 bytes |
| `Publication_Study/outputs/figures/publication_study/sas_validation_radial_profiles.png` | Publication study figure `sas_validation_radial_profiles.png` (sas validation radial profiles). The figure is generated directly by the ordered notebook run; axes, colorbars, displ | correct | caption sidecar present; 86199 bytes |
| `Publication_Study/outputs/figures/publication_study/self_healing_realistic_benchmark.png` | Publication study figure `self_healing_realistic_benchmark.png` (self healing realistic benchmark). The figure is generated directly by the ordered notebook run; axes, colorbars, d | correct | caption sidecar present; 1791939 bytes |
| `Publication_Study/outputs/figures/publication_study/self_healing_recovery_curves.png` | Publication study figure `self_healing_recovery_curves.png` (self healing recovery curves). The figure is generated directly by the ordered notebook run; axes, colorbars, display s | correct | caption sidecar present; 125542 bytes |
| `Publication_Study/outputs/figures/publication_study/sensitivity_tornado.png` | Publication study figure `sensitivity_tornado.png` (sensitivity tornado). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, and units  | correct | caption sidecar present; 113294 bytes |
| `Publication_Study/outputs/figures/publication_study/shortlist_lab_comparison.png` | Publication study figure `shortlist_lab_comparison.png` (shortlist lab comparison). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling,  | correct | caption sidecar present; 179207 bytes |
| `Publication_Study/outputs/figures/publication_study/stage6_fidelity_delta_table.png` | Computed realism penalty relative to the analytic ideal for the current Stage 6 ladder branches. The table now includes the ideal vector benchmark and the actual Case-1 H-shaped pl | correct | caption sidecar present; 59988 bytes |
| `Publication_Study/outputs/figures/publication_study/stage6_fidelity_ladder.png` | Matched zone-representative transverse planes and x-z comparison across the current Stage 6 fidelity ladder: analytic ideal, lab realistic scalar, the ideal vector benchmark, and t | correct | caption sidecar present; 330826 bytes |
| `Publication_Study/outputs/figures/publication_study/stage6_paper_replica_vector_panel.png` | Representative total-intensity and analyzer maps for the paper-replica vector diagnostic. This comparison branch assumes the paper post-SLM QWP chain and is retained only as a simu | correct | caption sidecar present; 322225 bytes |
| `Publication_Study/outputs/figures/publication_study/stage6_phase_masks.png` | Wrapped device phase for the lab-realistic scalar branch and the full interface-pre-correction diagnostic branch. The correction diagnostic is not shown in the main ladder because  | correct | caption sidecar present; 314215 bytes |
| `Publication_Study/outputs/figures/publication_study/stage6_slm_encoded_mask_to_output_mapping.png` | Direct mapping from the realistic +ell and -ell SLM uploads to the simulated vector outputs under the legacy two-channel encoder diagnostic (not the actual Case-1 lab model). Each  | correct | caption sidecar present; 4288251 bytes |
| `Publication_Study/outputs/figures/publication_study/stage6_slm_encoded_vector_bessel_regions.png` | Axial Bessel-region view for the realistic SLM-encoded vector program states. The total XZ column is built from the same realistic +ell and -ell propagated component fields used in | correct | caption sidecar present; 451681 bytes |
| `Publication_Study/outputs/figures/publication_study/stage6_slm_encoded_vector_mask_outputs.png` | Total intensity and analyzer maps for the realistic SLM-encoded vector program states shown in the phase-mask panel. Each row starts from the legacy diagnostic +ell and -ell scalar | correct | caption sidecar present; 836488 bytes |
| `Publication_Study/outputs/figures/publication_study/stage6_slm_encoded_vector_masks.png` | Exact rectangular +ell and -ell SLM uploads for the lab-realistic vector program. Each row uses the same realistic component holograms and changes only the uniform inter-pass phase | correct | caption sidecar present; 3036004 bytes |
| `Publication_Study/outputs/figures/publication_study/stage6_slm_encoded_vector_panel.png` | Representative total-intensity and analyzer maps for the actual Case-1 H-shaped plus V-reference branch. The branch shapes only H and keeps V as the fixed reference; it applies no  | correct | caption sidecar present; 191523 bytes |
| `Publication_Study/outputs/figures/publication_study/tradeoff_gamma_heatmap.png` | Publication study figure `tradeoff_gamma_heatmap.png` (tradeoff gamma heatmap). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, and  | correct | caption sidecar present; 50367 bytes |
| `Publication_Study/outputs/figures/publication_study/tradeoff_peak_fluence_heatmap.png` | Publication study figure `tradeoff_peak_fluence_heatmap.png` (tradeoff peak fluence heatmap). The figure is generated directly by the ordered notebook run; axes, colorbars, display | correct | caption sidecar present; 57405 bytes |
| `Publication_Study/outputs/figures/publication_study/vector_atlas_ellipse_quiver.png` | Local polarization-orientation quiver for the same ideal cylindrical-vector cases. The inferno background shows total intensity and the cyan line elements show the major-axis orien | correct | caption sidecar present; 856376 bytes |
| `Publication_Study/outputs/figures/publication_study/vector_atlas_scalar_sas_planes.png` | Publication study figure `vector_atlas_scalar_sas_planes.png` (vector atlas scalar sas planes). The figure is generated directly by the ordered notebook run; axes, colorbars, displ | correct | caption sidecar present; 267652 bytes |
| `Publication_Study/outputs/figures/publication_study/vector_atlas_total_analyzer_panels.png` | Ideal Baliyan-Nishchal cylindrical-vector diagnostic grid for l=1 and l=3 in radial and azimuthal modes. Each row shows total intensity followed by the 0 degree, 45 degree, 90 degr | correct | caption sidecar present; 7506826 bytes |
| `Publication_Study/outputs/figures/publication_study/vortex_charge_length_sensitivity.png` | Publication study figure `vortex_charge_length_sensitivity.png` (vortex charge length sensitivity). The figure is generated directly by the ordered notebook run; axes, colorbars, d | correct | caption sidecar present; 192714 bytes |
| `Publication_Study/outputs/figures/publication_study/vortex_charge_sweep.png` | Publication study figure `vortex_charge_sweep.png` (vortex charge sweep). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, and units  | correct | caption sidecar present; 255423 bytes |
| `Publication_Study/outputs/figures/stage10_discrete/10_discrete_azimuthal_fft_orders.png` | Azimuthal FFT spectra for the ideal discrete-beam patterns. The dashed red line marks the requested order N, measured on the reported analysis radius for each pattern. | correct | caption sidecar present; 110603 bytes |
| `Publication_Study/outputs/figures/stage10_discrete/10_discrete_continuous_to_discrete_morph.png` | Continuous-to-discrete morph of finite plane-wave beams. As N increases, the normalized intensity approaches the circular Bessel-Gauss limit; the accompanying CSV reports the L2 tr | correct | caption sidecar present; 1363699 bytes |
| `Publication_Study/outputs/figures/stage10_discrete/10_discrete_hexagonal_threshold_polygon.png` | Threshold-contour polygon proxy for the lab-realistic hexagonal beam. The white contour is the incubated threshold and the summary table reports the sector fluence uniformity. | correct | caption sidecar present; 205819 bytes |
| `Publication_Study/outputs/figures/stage10_discrete/10_discrete_hexagonal_xz_propagation.png` | Centerline XZ propagation of the hexagonal discrete beam in ideal and lab-realistic paths. Both panels use the same gamma display transform for intensity. | correct | caption sidecar present; 89728 bytes |
| `Publication_Study/outputs/figures/stage10_discrete/10_discrete_nwave_vs_hex_axicon.png` | Encoding comparison for a sixfold beam. The N-wave sum and the Fourier-plane view of the generalized hexagonal axicon both report sixfold symmetry, although their detailed intensit | correct | caption sidecar present; 221645 bytes |
| `Publication_Study/outputs/figures/stage10_discrete/10_discrete_symmetry_summary.png` | Discrete-beam symmetry fidelity and azimuthal contrast for ideal and lab-realistic encodings. | correct | caption sidecar present; 183936 bytes |
| `Publication_Study/outputs/figures/stage10_discrete/10_discrete_transverse_gallery.png` | Ideal and lab-realistic transverse intensity gallery for discrete N-fold nondiffracting beams. | correct | caption sidecar present; 1071177 bytes |
| `Publication_Study/outputs/figures/stage9_capsule/09_capsule_axial_flat_top_trace.png` | Normalised axial peak intensity for the final capsule design. The pale spans mark the target 200 um write length and the computed flat-top portions where the peak trace remains abo | correct | caption sidecar present; 68034 bytes |
| `Publication_Study/outputs/figures/stage9_capsule/09_capsule_capsule_index_sweep.png` | Capsule feature-shape metrics versus axial-apodization strength for ideal and lab-realistic paths. The capsule index combines radius flatness, sidewall straightness, and end symmet | correct | caption sidecar present; 137892 bytes |
| `Publication_Study/outputs/figures/stage9_capsule/09_capsule_design_feasibility_map.png` | Candidate spot-length designs from the inverse equations. The green target box marks 2-5 um transverse size and 200 +/- 50 um axial length; square markers are hardware-reachable ca | correct | caption sidecar present; 69436 bytes |
| `Publication_Study/outputs/figures/stage9_capsule/09_capsule_radial_profile_ridgelines.png` | Radial-profile ridgelines through the final ideal and lab-realistic capsule cases. Each curve is a sampled z plane and is individually normalised so the transverse width, not absol | correct | caption sidecar present; 290012 bytes |
| `Publication_Study/outputs/figures/stage9_capsule/09_capsule_rz_threshold_ideal_vs_lab.png` | Ideal and lab-realistic capsule r-z fluence maps with the incubated threshold contour overlaid. The display uses matched gamma scaling; the contour is computed from the plane-norma | correct | caption sidecar present; 158735 bytes |
| `Publication_Study/outputs/figures/stage9_capsule/09_capsule_teardrop_to_capsule_morph.png` | Teardrop-to-capsule morph panel across the axial-apodization sweep. The white contour is the same incubated threshold in each panel; the display scale is matched across ideal and l | correct | caption sidecar present; 313887 bytes |
| `Publication_Study/outputs/holograms/polarized_train/segmented_ra_physical_axicon_train_fast_axis_8bit.png` | Publication study figure `segmented_ra_physical_axicon_train_fast_axis_8bit.png` (segmented ra physical axicon train fast axis 8bit). The figure is generated directly by the ordere | correct | caption sidecar present; 2379 bytes |
| `Publication_Study/outputs/holograms/polygonal_hex_ring/11_polygonal_hexagonal_vortex_ring.png` | Publication study figure `11_polygonal_hexagonal_vortex_ring.png` (11 polygonal hexagonal vortex ring). The figure is generated directly by the ordered notebook run; axes, colorbar | correct | caption sidecar present; 18990 bytes |
| `Publication_Study/outputs/holograms/publication_study/ell0_core3_L150.png` | Publication study figure `ell0_core3_L150.png` (ell0 core3 L150). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, and units are show | correct | caption sidecar present; 174782 bytes |
| `Publication_Study/outputs/holograms/publication_study/ell3_core3_L150.png` | Publication study figure `ell3_core3_L150.png` (ell3 core3 L150). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, and units are show | correct | caption sidecar present; 182737 bytes |
| `Publication_Study/outputs/holograms/publication_study/ell5_core4_L200.png` | Publication study figure `ell5_core4_L200.png` (ell5 core4 L200). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, and units are show | correct | caption sidecar present; 179849 bytes |
| `Publication_Study/outputs/holograms/stage10_discrete/10_discrete_hexagonal_lab.png` | Publication study figure `10_discrete_hexagonal_lab.png` (10 discrete hexagonal lab). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling | correct | caption sidecar present; 15435 bytes |
| `Publication_Study/outputs/holograms/stage10_discrete/10_discrete_hexagonal_vortex_lab.png` | Publication study figure `10_discrete_hexagonal_vortex_lab.png` (10 discrete hexagonal vortex lab). The figure is generated directly by the ordered notebook run; axes, colorbars, d | correct | caption sidecar present; 27715 bytes |
| `Publication_Study/outputs/holograms/stage10_discrete/10_discrete_honeycomb_lab.png` | Publication study figure `10_discrete_honeycomb_lab.png` (10 discrete honeycomb lab). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling | correct | caption sidecar present; 18518 bytes |
| `Publication_Study/outputs/holograms/stage10_discrete/10_discrete_kagome_lab.png` | Publication study figure `10_discrete_kagome_lab.png` (10 discrete kagome lab). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, and  | correct | caption sidecar present; 26487 bytes |
| `Publication_Study/outputs/holograms/stage10_discrete/10_discrete_square_lab.png` | Publication study figure `10_discrete_square_lab.png` (10 discrete square lab). The figure is generated directly by the ordered notebook run; axes, colorbars, display scaling, and  | correct | caption sidecar present; 14749 bytes |
| `Publication_Study/outputs/holograms/stage10_discrete/10_discrete_triangular_lab.png` | Publication study figure `10_discrete_triangular_lab.png` (10 discrete triangular lab). The figure is generated directly by the ordered notebook run; axes, colorbars, display scali | correct | caption sidecar present; 23981 bytes |
| `Publication_Study/outputs/stage7_materials/07_materials_feature_geometry_ell3_core3_l150.png` | Threshold-contour feature proxy for ell3_core3_L150. The white contour is the incubated threshold 0.803 J/cm^2; the XZ panel uses plane-normalized centerline fluence, not a calibra | correct | caption sidecar present; 238768 bytes |
