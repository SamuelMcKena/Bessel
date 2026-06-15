# Stage 8.5 Physics, Visualisation, And Usability Audit

Date: 2026-06-10

Scope: audit only. This report covers the locked scalar, lab-realism,
through-sample, vector, materials, capsule, and Stage 8 advanced branches. It
does not start final publication export cleanup, does not add a new physics
stage, and does not rewrite any core model.

## Rating Key

| rating | meaning |
|---|---|
| Green | Internally consistent and safe to use with normal caption review. |
| Amber | Scientifically useful, but needs explicit labels, validation checks, or export gating before final paper figures. |
| Red | Must be fixed or quarantined before final publication exports. |

Overall status: Amber.

No Red core-physics equation error was found in this audit. The Red risk is
publication-facing: legacy/exploratory figures and captions remain in the output
tree and could be exported as if they were current canonical results. Final
publication cleanup should not proceed until the must-fix export and caption
items below are addressed.

## Executive Summary

Rating: Amber.

The project is now much stronger than an exploratory notebook collection. The
locked stages have shared metadata, explicit hardware-status labels, documented
model boundaries, sidecar captions, and validation coverage. The scalar Bessel,
vortex, holographic axicon, physical axicon, through-sample, vector Jones,
materials proxy, capsule proxy, and Stage 8 advanced outputs are conceptually
separated.

The main remaining risks are not hidden formula mistakes. They are
communication risks:

- Old figure directories still contain pre-cleanup or compatibility outputs.
  Some filenames and captions use language such as "hexagonal Bessel",
  "nondiffracting", "threshold", or "feature" more strongly than the locked
  schema now permits.
- Many figures are technically high resolution, but several multi-panel
  galleries are visually dense. They may be hard for a reader or reviewer to
  read without a quick-look comparison notebook and simpler figure set.
- Notebook parameters are usually present in code cells, but they are not
  organized as an adjustable simulator. The current notebooks are good pipeline
  notebooks, not a fast beam-to-sample workbench.
- Material, capsule, and weld-feature outputs are correctly proxy-labelled in
  the canonical CSVs, but old visual outputs can still be misread as calibrated
  fabrication predictions if exported without revised captions.
- Stage 8 advanced CSVs now carry the right taxonomy, but old advanced figures
  should be regenerated, quarantined, or explicitly excluded from final exports.

Correction needed before final exports: create a curated publication-export
manifest that selects only current canonical outputs, blocks legacy exploratory
figures by default, and forces every selected figure to declare model level,
hardware status, display normalization, coordinate frame, and validation status.

Missing validation checks before final exports:

- Figure-level tests that selected publication figures have non-generic
  captions and required model-status labels.
- Grid-convergence checks for the exact publication-resolution scalar,
  through-sample, vector, capsule, and advanced figures.
- A visual/caption review of every exported figure after regeneration, not just
  notebook execution success.
- A check that old compatibility directories cannot be swept into final paper
  exports without explicit allow-listing.

## Scalar Bessel/Vortex Physics Audit

Rating: Green/Amber.

The scalar equation helpers are clear: Bessel-Gauss target fields use
`J_|ell|(kr r) exp(i ell phi)` with Gaussian apodization, and the conical
axicon input is separately documented as an axicon-phase field that produces a
finite-aperture Bessel-like output after propagation. The scalar metrics also
separate ell = 0 core HWHM behavior from ell > 0 vortex-ring metrics.

Corrections needed:

- Keep the distinction between "analytic Bessel-Gauss target" and
  "conical axicon input" in every caption and notebook title.
- Avoid saying that a finite-aperture propagated field is the exact infinite
  Bessel solution.
- For ell > 0 plots, label dark-core/ring metrics as vortex-ring metrics, not
  scalar-core metrics.
- In review-facing comparisons, use the same target length, wavelength,
  grid, normalization rule, and hardware path when comparing ell = 0 with vortex
  ell > 0 beams.

Labels/captions corrections:

- Use "Bessel-like finite-aperture field" for propagated lab routes.
- Use "ideal Bessel-Gauss reference" only where the analytic target is directly
  plotted.
- Put `ell`, core/ring diameter, target length, wavelength, medium, and
  hardware path in figure captions.

Missing validation checks:

- Publication-preset grid convergence for the final selected ell = 0 and
  vortex cases.
- Side-by-side analytic radial profile versus propagated output at the chosen
  focal/peak plane with a shared radial scale.
- A final check that vortex charge sign and phase convention match the intended
  paper convention.

## Propagation/Numerical-Method Audit

Rating: Amber.

The propagation layer uses BL-ASM and SAS with explicit medium wavelength,
longitudinal wavevector, Matsushima-style band limits, SAS output-grid
metadata, retained-power metadata, and power-drift reporting. This is a solid
foundation. The risk is that reviewers will see propagation figures without
knowing which numerical method, grid, bandlimit, output sampling, and cropping
path generated them.

Corrections needed:

- Every propagation figure should state BL-ASM or SAS, input grid spacing,
  output grid spacing if SAS is used, z range, medium index, and whether the
  displayed power drift includes bandlimit/cropping loss.
- Use "propagation-tested" only for rows with explicit z-dependent metrics.
- Do not call a pattern nondiffracting solely from a transverse snapshot.

Labels/captions corrections:

- Replace broad "stable Bessel region" labels with "metric-defined accepted
  depth" or "metric-defined stable region" where possible.
- Label XZ traces as normalized display intensity or absolute/relative fluence,
  whichever is true.

Missing validation checks:

- Method comparison at final publication settings for selected cases:
  BL-ASM versus SAS where both are valid.
- Grid convergence over at least two dx/N choices for selected publication
  figures.
- Power conservation/retained-power summary embedded in figure metadata.
- A failure-mode visual for one intentionally under-sampled case to make the QA
  threshold interpretable.

## Sampling/Interpolation/Pixelation/Visual Resolution Audit

Rating: Amber.

Sampling metadata is present in the scalar engine: SLM phase sampling labels,
output dx ranges, phase Nyquist checks, SAS output dx, and power-drift fields.
The figures are mostly large enough in pixel count, but some are dense galleries
or compressed panoramas where the scientifically important structure may occupy
too few pixels in the final paper layout.

Corrections needed:

- Publication exports should include a per-figure minimum displayed feature
  size check: smallest ring/core/edge feature in output pixels and in final
  printed pixels.
- Figures that compare fields should use shared normalization unless the
  caption explicitly says each panel is independently normalized.
- Where interpolation is used for radial/azimuthal profiles, captions should
  say the profiles are sampled/interpolated, not raw detector-like pixels.
- For SLM masks, show both the commanded phase and a zoomed pixel-level inset
  when pixelation is relevant.

Labels/captions corrections:

- Use "gamma-scaled display intensity [a.u.]" when gamma display scaling is
  applied.
- State whether color limits are shared across panels.
- Include dx in um for transverse planes and dz in um for axial stacks.

Missing validation checks:

- Figure-level pixel-size audit for final selected PNG/PDF outputs.
- Nonblank image and colorbar-label tests for final exported figures.
- A layout check that multi-panel figures remain legible when placed at the
  intended manuscript column width.

## Holographic Axicon/SLM/First-Order Filtering Audit

Rating: Amber.

The holographic axicon route has the right ingredients: axicon plus spiral
phase, blaze carrier, finite aperture, phase quantization, fill-factor effects,
first-order filtering, carrier/filter geometry, and first-order selected
fraction. The route is the current-lab-compatible path when phase-only encoding
and first-order isolation are used.

Corrections needed:

- Keep "current_lab_realizable" limited to phase-only SLM routes that have the
  modeled aperture/filter/SLM path applied.
- Do not transfer current-lab status to complex-amplitude polygonal targets or
  ideal discrete superpositions.
- Make first-order filter feasibility visible in figures where it drives the
  result.
- State that SLM phase response and diffraction efficiency are modeled, not
  experimentally calibrated, unless a calibration dataset is attached.

Labels/captions corrections:

- Captions should name blaze period, filter radius, first-order selected
  fraction, phase bits, fill factor, and whether finite aperture is active.
- Use "SLM command/mask" for phase patterns and "modeled first-order output"
  for filtered output.

Missing validation checks:

- Lab calibration of SLM phase response and first-order diffraction efficiency.
- Sensitivity to carrier/filter radius for final selected cases.
- A figure comparing unfiltered and first-order-filtered output for one scalar
  and one vortex case.

## Physical Axicon Audit

Rating: Amber.

The physical axicon branch is valuable as a future-hardware comparison and as a
physical-route model. It includes a continuous conical phase, aperture and
transmission terms, Fresnel split terms in vector routes, and SLM1/SLM2
conjugate-flattening bookkeeping.

Corrections needed:

- Physical axicon results should be labelled as a modeled physical/future route
  unless the exact hardware exists and is calibrated.
- Avoid implying that the physical axicon route is automatically more
  lab-realistic than the current SLM route. It is a different hardware path.
- State manufacturing and alignment assumptions when comparing physical axicon
  outputs to holographic outputs.

Labels/captions corrections:

- Include axicon base angle, index, aperture, medium index, transmission, and
  whether SLM2 flattening is ideal or quantized.
- Use "modeled physical axicon route" rather than "measured physical axicon".

Missing validation checks:

- Compare modeled cone angle and Bessel ring radius to a physical axicon
  datasheet or measurement.
- Sensitivity to axicon base-angle error, decenter, and finite aperture.
- Physical-route energy/transmission audit against the holographic route.

## Objective/Pupil Audit

Rating: Green/Amber.

The objective and pupil equations are explicit: pupil radius, Gaussian fill,
Fourier-plane ring position, first-order center offset, and filter bounds are
tracked. The main risk is not the formula layer but figure context.

Corrections needed:

- Figures should label whether a plane is the SLM/pupil plane, Fourier-filter
  plane, surface plane, or in-sample plane.
- State NA, effective focal length, immersion/medium index, pupil fill, and
  clipping status.
- Avoid plotting pupil and sample coordinates in the same panel without
  coordinate-frame labels.

Labels/captions corrections:

- Use "surface-plane air um", "in-sample um", "pupil mm", or
  "Fourier-plane lp/mm" consistently.
- Mark clipped cases as clipped in the title or caption, not only in tables.

Missing validation checks:

- Pupil-fill/clipping sanity test for final selected cases.
- First-order filter inner/outer-radius margin check in the export manifest.

## Through-Sample/Interface Audit

Rating: Amber.

The through-sample model correctly treats a planar interface and in-sample
propagation as a scalar/paraxial planning model. It tracks medium index, Snell
or transverse-wavevector conservation concepts, and corrected/uncorrected
comparison outputs. This is useful but should not be oversold.

Corrections needed:

- Captions must state "planar scalar interface model" and not imply full
  vectorial high-NA refraction, scattering, nonlinear absorption, plasma
  formation, or material modification.
- Corrected/uncorrected comparisons should define what correction means:
  phase/interface precompensation in the model, not an experimental adaptive
  optics measurement.
- In-sample z should be labelled separately from air/surface-plane z.

Labels/captions corrections:

- Use "through-sample propagation proxy" or "interface-corrected scalar
  propagation" as appropriate.
- Add medium index and depth to every through-sample figure caption.

Missing validation checks:

- Compare planar-interface propagation against a higher-fidelity or analytic
  limiting case for one selected geometry.
- Sensitivity to sample index, interface depth, and correction strength.
- Explicit residual-aberration metric for corrected versus uncorrected figures.

## Vector/Jones/Polarisation Audit

Rating: Amber.

The vector branch has well-documented Jones conventions, radial/azimuthal
basis handling, Stokes/analyzer panels, and hardware-route labels. It correctly
separates vector-Jones planning outputs from full Maxwell or experimentally
measured vector fields.

Corrections needed:

- Keep vector outputs labelled as Jones/paraxial vector proxies unless a
  higher-fidelity vectorial propagation model is actually used.
- Do not imply the current Case-1 same-axis setup can synthesize every vector
  route. Route-specific hardware status must remain visible.
- Make the S3/sign convention explicit in captions where handedness matters.
- Avoid using analyzer panels alone as proof of material-writing behavior.

Labels/captions corrections:

- Captions should state analyzer angles, vector mode, hardware route, and
  whether longitudinal field components are included or neglected.
- Use "current Case-1 SOP route" only for the documented current-lab route.

Missing validation checks:

- Analyzer-panel comparison to measured polarimetry for at least one lab case.
- Sensitivity to component imbalance, phase offset, and SLM alignment.
- Figure-level check that quiver arrows are sparse enough to read at manuscript
  size.

## Material Proxy Audit

Rating: Amber, with Red export risk if proxy labels are removed.

The material branch is correctly framed as an optical fluence and threshold
planning proxy. It is not a calibrated material-response or ablation model. The
canonical CSVs include material model status, calibration status, threshold
source, and QA fields, which is exactly the right direction.

Corrections needed:

- Every material-facing figure must say "proxy" unless it is based on
  calibrated experimental material-response data.
- Avoid "written", "machined", "fabricated", or "damage predicted" unless the
  caption also says this is an uncalibrated planning proxy.
- The non-energy-conserving line/capsule geometry proxy should not be presented
  as a physical energy deposition model.

Labels/captions corrections:

- Use "fluence proxy", "thresholded optical geometry proxy", and "calibration
  pending".
- State pulse energy, assumed threshold, incubation assumption, and whether
  the display is normalized or absolute J/cm2.

Missing validation checks:

- Calibrate threshold and incubation parameters with microscope/measurement
  data.
- Compare predicted thresholded widths/lengths to measured features.
- Final export test that no material figure lacks `material_model_status` and
  `calibration_status` metadata.

## Capsule/Weld-Feature Proxy Audit

Rating: Amber, with Red export risk if interpreted as fabrication prediction.

The capsule/weld-feature branch is now separated from Stage 8 and has canonical
capsule outputs. It is useful as a geometry-planning proxy for target width,
length, depth, flat-top, and feasibility ranking. It is not a full material
response model.

Corrections needed:

- Keep "capsule", "weld feature", "threshold", and "feasible" language tied
  to proxy definitions.
- Make target width/length/depth and pass/fail thresholds explicit in captions.
- Avoid presenting old Stage F or Stage 9 figures as final calibrated feature
  predictions.

Labels/captions corrections:

- Use "thresholded fluence geometry proxy" rather than "weld created" or
  "capsule fabricated".
- State whether the route is ideal, lab-realistic, or current-lab-compatible.

Missing validation checks:

- Calibrated comparison to real feature measurements.
- Sensitivity to threshold, incubation, pulse overlap, and scan strategy.
- Publication-export block on old Stage F compatibility figures unless
  captioned as superseded diagnostics.

## Hex/Polygonal/Discrete N-Fold Audit

Rating: Amber, with Red export risk for legacy figures.

The Stage 8 CSV layer now makes the important distinctions: focal-plane-only
targets, propagation-tested cases, phase-only compatibility, complex-amplitude
requirements, simulation-only cases, diagnostic-only cases, and future hardware
requirements. That fixes the main scientific ambiguity at the table level.

The figure tree still contains older exploratory advanced outputs. Those
figures can be useful internally, but they should not be included in final
exports unless regenerated or captioned under the Stage 8 taxonomy.

Corrections needed:

- Do not call a hexagonal/polygonal focal-plane target a propagation-stable
  Bessel-like beam unless it has z-dependent metrics.
- Keep discrete N-fold plane-wave superpositions separate from localized
  hollow polygonal rings.
- Do not claim phase-only SLM compatibility for complex-amplitude or
  amplitude-phase polygonal targets.
- Use "sixfold harmonic diagnostic" where a figure measures sixfold symmetry
  rather than a real hollow hexagonal beam.

Labels/captions corrections:

- Required labels: `beam_family`, `model_level`, `generation_method`,
  `hardware_status`, `propagation_stability_status`, `focal_plane_only`, and
  `phase_only_compatible`.
- Avoid unqualified "hexagonal Bessel beam" in captions. Prefer
  "hexagonal/polygonal optical geometry", "hollow hexagonal outline target",
  "sixfold diagnostic", or "discrete N-fold propagation case".

Missing validation checks:

- Regenerated Stage 8 figures directly from the new canonical advanced CSVs or
  current notebooks.
- Z-metric acceptance overlays for propagation-tested cases.
- Negative-control figure showing that a lattice/kaleidoscope pattern is not a
  localized hollow polygonal ring.
- Final export rule that legacy `stage_h`, `stage_h2`, `stage10_discrete`,
  `polygonal_hex_ring`, and `hex_outline` figures are excluded unless explicitly
  allow-listed.

## Figure And Visualisation Audit

Rating: Red for final export readiness, Amber for internal scientific use.

The output tree contains many high-value figures, but it also contains old
compatibility and exploratory figures. Final paper exports must be curated from
an allow-list. A directory sweep is unsafe.

| stage | notebook | figure/output name | current visualisation type | what it tries to show | does it show it clearly | risk of misleading interpretation | pixelation/resolution issue | recommended replacement or improvement | priority |
|---|---|---|---|---|---|---|---|---|---|
| Scalar | scalar/02 | `ell0_core3_L150_diagnostics.png` | multi-panel scalar diagnostics | ell = 0 ideal/lab metrics and field behavior | Mostly yes | Medium if "ideal" and "lab" route are not defined in caption | Low pixel count risk, but dense panels | Add model-path labels, shared normalization statement, grid/dx and validation status | Must fix |
| Scalar | scalar/02 | `ell3_core3_L150_diagnostics.png` | multi-panel vortex diagnostics | ell = 3 vortex case metrics | Mostly yes | Medium if vortex ring metrics read as core metrics | Low | Add vortex-ring metric definitions and dark-core/ring labels | Must fix |
| Scalar | scalar/02 | `ell5_core4_L200_diagnostics.png` | multi-panel vortex diagnostics | longer/charge-5 case behavior | Mostly yes | Medium if compared to ell = 0 without same assumptions | Low | Add comparison assumptions and power-drift annotation | Must fix |
| Scalar | scalar/02 | `ell0/ell3/ell5_*_plane_montage.png` | transverse plane montage | z-plane evolution | Partly | Medium if each plane is independently normalized | Low | State normalization per plane or use shared scale and colorbar | Must fix |
| Scalar | publication_exports/03 | `shortlist_lab_comparison.png` | comparison panel/table figure | lab shortlist comparison | Partly | Medium if current-lab/future labels are hidden | Low | Add hardware-status badges and metric definitions | Must fix |
| Scalar | publication_exports/03 | `radial_profile_overlay.png` | radial line plot | radial profile comparison | Yes | Low/Medium if peak normalization hides absolute differences | Low | State normalization and add predicted radii/null overlays | Should fix |
| Scalar | publication_exports/03 | `axial_xz_traces.png` | XZ maps and axial traces | axial propagation and peak trace | Mostly | Medium if gamma scaling or normalized intensity is unclear | Low | Add display scaling, dx/dz, and accepted-zone overlay | Must fix |
| Scalar | scalar/03 | `disk_large_self_healing_panel.png` | obstacle/self-healing panel | recovery after obstruction | Mostly | Medium if called material self-healing | Low | Label optical propagation recovery and obstacle geometry | Should fix |
| Scalar | scalar/03 | `self_healing_recovery_curves.png` | line plot | recovery versus z | Yes | Low | Low | Add confidence/metric definition if used in paper | Optional |
| Scalar | scalar/03 | `self_healing_realistic_benchmark.png` | benchmark panel | realistic route self-healing | Mostly | Medium if hardware losses not visible | Low | Add route, aperture/filter, and power-drift labels | Must fix |
| Scalar | scalar/04 | `03_sweep_*_heatmap.png` | parameter heatmaps | scalar design sweeps | Mostly | Medium if interpolation/failed regions not masked | Low | Add failed/marginal mask and preset label | Must fix |
| Scalar | scalar/04 | `ell_family_atlas.png` | charge-family atlas | ell sweep visual family | Mostly | Medium if fields use independent scales | Medium when printed small | Split into key charges plus table, or add zoom panels | Should fix |
| Scalar | scalar/04 | `ell_family_scaling.png` | scaling plot | ring/core scaling versus ell | Yes | Low | Low | Add formula-reference overlay | Optional |
| Scalar | scalar/04 | `sampling_capability_slice_L150.png` | capability map | sampling limits | Mostly | Medium if pass/fail semantics unclear | Low | Add Red/Amber/Green legend and exact thresholds | Must fix |
| Scalar | scalar/05 | `sas_validation_montage.png` | validation montage | SAS vs BL-ASM comparison | Yes | Low/Medium if retained-power caveat absent | Low | Include retained power and resampling note in caption | Must fix |
| Scalar | scalar/05 | `sas_validation_radial_profiles.png` | validation radial profiles | profile agreement | Yes | Low | Low | Add tolerance band and final pass/fail marker | Should fix |
| Lab realism | lab_realism/01 | `stage_c_train_holographic.png` | source-to-sample route diagram/panels | holographic SLM route | Mostly | Medium if modeled route read as measurement | Low | Add current-lab status, SLM parameters, filter selection fraction | Must fix |
| Lab realism | lab_realism/02 | `stage_c_train_physical.png` | physical axicon route panels | modeled physical route | Mostly | Medium/High if read as available current lab route | Low | Add future/current hardware status and axicon assumptions | Must fix |
| Lab realism | lab_realism/03 | `stage_c_lab_comparison_panel.png` | route comparison panel | holographic vs physical route metrics | Mostly | Medium | Low | Add equalized assumptions and hardware status badges | Must fix |
| Lab realism | lab_realism/04 | `stage_c5_holographic_carrier_filter_tradeoff.png` | carrier/filter tradeoff | first-order filter feasibility | Mostly | Medium if filter geometry not explained | Low | Add carrier, filter radius, selected fraction, fail region | Must fix |
| Lab realism | lab_realism/04 | `stage_c_sampling_qa_limits.png` | QA limit plot | sampling and first-order limits | Mostly | Medium if thresholds hidden | Low | Add pass/marginal/fail definitions in caption | Must fix |
| Lab realism | lab_realism/04 | `stage_c_polarization_quiver_ring.png` | quiver plot | polarization state around ring | Partly | Medium if quiver density hides details | Medium at paper size | Reduce arrows, add analyzer/Stokes companion panel | Should fix |
| Lab realism | lab_realism/05 | `stage_c_interface_depth_sample_study.png` | depth sweep | interface-depth effect | Mostly | Medium | Low | Add planar scalar interface caveat and index/depth labels | Must fix |
| Through sample | lab_realism/05 | `through_sample_general_holographic_lab.png` | XY/XZ through-sample panel | in-sample holographic route | Mostly | Medium if material response implied | Low | Add "propagation only", medium index, correction status | Must fix |
| Through sample | lab_realism/05 | `through_sample_general_physical_lab.png` | XY/XZ through-sample panel | in-sample physical route | Mostly | Medium/High if physical route status hidden | Low | Add modeled physical-route status and correction definition | Must fix |
| Full journey | lab_realism/06 | `full_source_to_sample_journey_*` | end-to-end route panels | full source-to-sample chain | Mostly | Medium if too dense for reader | Low | Curate one holographic and one physical figure with route badges | Must fix |
| Vector | vector/01 | `vector_beam_theory_atlas_quiver.png` | quiver/stokes figure | vector mode atlas | Partly | Medium if arrows too dense or sign convention hidden | Medium at paper size | Use fewer arrows, add S3 convention and analyzer labels | Should fix |
| Vector | vector/01 | `vector_beam_theory_atlas_analyzer_panels.png` | analyzer panel grid | analyzer response | Mostly | Medium if read as measured polarimetry | Low | Label simulated analyzer angles and Jones model | Must fix |
| Vector | vector/02 | `vector_current_lab_case1_sop_panel.png` | analyzer/SOP panel | current Case-1 route | Mostly | Medium if generalized to all vector beams | Low | Add "Case-1 only" and hardware path labels | Must fix |
| Vector | vector/02 | `vector_paper_replica_radial_panel.png` | radial comparison panel | paper-replica diagnostic | Mostly | Medium if benchmark source not clear | Low | Add source/assumption labels and metric definitions | Should fix |
| Vector | vector/03 | `stage6_slm_encoded_vector_masks.png` | SLM mask panels | encoded vector masks | Mostly | Medium if masks imply complete field synthesis | Low | Add phase-only/current route and output validation labels | Must fix |
| Vector | vector/03 | `stage6_slm_encoded_mask_to_output_mapping.png` | mask-to-output mapping | SLM masks to modeled outputs | Mostly | Medium | Low | Add per-panel method and normalization notes | Must fix |
| Materials | materials/01 | `F01_rz_fluence_pair.png` | RZ fluence maps | fluence proxy comparison | Mostly | High if treated as calibrated material response | Low | Supersede or caption as old proxy diagnostic only | Must fix |
| Materials | materials/01 | `F02_capsule_morph.png` | morphology proxy | thresholded shape changes | Partly | High if read as fabricated feature morphology | Low | Replace with canonical materials/capsule proxy figure and calibration label | Must fix |
| Materials | materials/03 | `F03_design_feasibility.png` | feasibility map | design pass/fail | Mostly | High if threshold source hidden | Low | Add calibration status and threshold assumptions | Must fix |
| Capsule | advanced/01 | `09_capsule_rz_threshold_ideal_vs_lab.png` | thresholded RZ maps | ideal vs lab capsule proxy | Mostly | High if read as predicted weld | Low | Add "thresholded fluence geometry proxy", route status, threshold source | Must fix |
| Capsule | advanced/01 | `09_capsule_radial_profile_ridgelines.png` | radial ridgelines | profile evolution with z | Mostly | Medium if normalized profiles hide absolute fluence | Low | Add normalization, z coloring, target bounds | Should fix |
| Capsule | advanced/01 | `09_capsule_axial_flat_top_trace.png` | axial trace | flat-top proxy | Yes | Medium if flat-top means material modification | Low | Add optical-proxy label and acceptance threshold | Must fix |
| Capsule | advanced/01 | `09_capsule_design_feasibility_map.png` | feasibility heatmap | capsule candidate feasibility | Mostly | High if calibration omitted | Low | Add calibration status and hardware reachability labels | Must fix |
| Capsule | advanced/01 | `09_capsule_teardrop_to_capsule_morph.png` | morphology gallery | proxy morphology transition | Partly | High if read as real morphology | Low | Add proxy-only labels and measured-data absence | Must fix |
| Stage 8 old | advanced/02 | `H2_01_knob_sweep.png` | parameter sweep | sixfold diagnostic sweep | Partly | High if read as canonical hex beam result | Low | Quarantine or regenerate under Stage 8 taxonomy | Must fix |
| Stage 8 old | advanced/02 | `H2_02_air_sixfold_zone.png` | air sixfold plot | sixfold zone metric | Partly | High if zone means stable hex beam | Medium when printed | Rename/caption as harmonic diagnostic only | Must fix |
| Stage 8 old | advanced/02 | `H2_03_best_hexagon_ideal_lab.png` | ideal/lab comparison | best sixfold candidate | Partly | High due "best hexagon" wording | Low | Replace with canonical focal-plane/propagation-tested labels | Must fix |
| Stage 8 old | advanced/02 | `H2_04_in_medium_survival.png` | survival plot | sixfold survival in medium | Partly | High if survival means material survival | Low | Add metric definition and propagation-test status | Must fix |
| Stage 8 old | advanced/02 | `H2_05_transient_hexlike_candidates.png` | candidate gallery | transient hex-like candidates | Partly | High if treated as final beam family | Medium | Quarantine from final exports or regenerate | Must fix |
| Stage 8 old | advanced/03 | `10_discrete_transverse_gallery.png` | tall transverse gallery | ideal/lab discrete N-fold patterns | Partly | High because caption says nondiffracting broadly | High: very tall gallery hard to read | Split into compact current-canonical comparison panels | Must fix |
| Stage 8 old | advanced/03 | `10_discrete_symmetry_summary.png` | metric summary | angular symmetry metrics | Mostly | Medium | Low | Add hardware status and propagation status | Must fix |
| Stage 8 old | advanced/03 | `10_discrete_azimuthal_fft_orders.png` | FFT-order plots | N-fold harmonic content | Mostly | Medium if FFT peak treated as propagation proof | Low | Add "transverse harmonic metric only" caveat | Must fix |
| Stage 8 old | advanced/03 | `10_discrete_hexagonal_xz_propagation.png` | XZ propagation | discrete hexagonal z behavior | Mostly | Medium | Low | Add z metrics and pass/marginal/fail overlay | Must fix |
| Stage 8 old | advanced/03 | `10_discrete_continuous_to_discrete_morph.png` | morphology strip | continuous-to-discrete limit | Partly | Medium | Medium: shallow strip may be compressed | Regenerate as larger panels or use selected N values only | Should fix |
| Stage 8 old | advanced/03 | `10_discrete_hexagonal_threshold_polygon.png` | threshold contour | thresholded polygon proxy | Partly | High if material writing implied | Low | Remove from final or relabel as geometry proxy only | Must fix |
| Stage 8 old | advanced/02 | `11_polygonal_hex_ring_ideal_lab_xy_xz.png` | XY/XZ checkpoint | polygonal ring ideal/lab | Mostly | High if hardware status hidden | Low | Regenerate from canonical Stage 8 schema with route labels | Must fix |
| Stage 8 old | advanced/02 | `12_hollow_hex_sidelobe_ideal_candidates.png` | candidate gallery | ideal sidelobe tradeoff | Partly | Medium/High | Medium in gallery layout | Add side-lobe metrics and simulation-only labels | Must fix |
| Stage 8 old | advanced/02 | `12_hollow_hex_sidelobe_lab_shortlist.png` | shortlist gallery | lab shortlist | Partly | High if phase-only/complex-amplitude status hidden | Medium | Regenerate with current-lab/future labels | Must fix |
| Stage 8 old | advanced/02 | `13_hollow_hex_outline_checkpoint.png` | outline checkpoint | hollow outline target | Mostly | High if target read as propagated stable beam | Low | Add focal-plane-only/propagation-tested status | Must fix |
| Stage 8 old | advanced/02 | `16_hex_bessel_like_multiplane_survival.png` | multiplane survival | z survival of hex-like seed | Partly | High because "Bessel-like" plus "survival" can overstate | Low | Replace/caption with metric-defined propagation status | Must fix |
| Stage 8 current | advanced/02 | `advanced/hexagonal_polygonal_*.csv` | canonical tables | Stage 8 label-safe rows | Yes | Low | Not visual | Use as source for regenerated figures | Must fix |
| Stage 8 current | advanced/03 | `advanced/discrete_nfold_*.csv` | canonical tables | Stage 8 discrete label-safe rows | Yes | Low | Not visual | Use as source for regenerated figures | Must fix |
| Interface correction | interface_correction | `08_interface_*_ideal_uncorrected_corrected.png` | corrected/uncorrected panels | interface correction effect | Mostly | Medium if correction read as experiment | Low | Add planar scalar interface and correction definition | Must fix |
| Polarized train | vector/advanced | `12_polarized_train_ideal_lab_xy_xz.png` | ideal/lab vector train panel | polarized train output | Mostly | Medium/High if route hardware status hidden | Low | Add hardware route, Jones model, axicon status | Must fix |
| Polarized train | vector/advanced | `12_polarized_train_mechanism_gate.png` | mechanism gate | mechanism/no-interface check | Mostly | Medium | Low | Add matched-index gate explanation | Should fix |

Figure-level conclusion: keep the old figures for internal traceability, but
do not let final publication exports collect figures by directory. Build a
publication allow-list from canonical tables and regenerated figures only.

## Notebook Usability/Adjustability Audit

Rating: Amber.

The notebooks are useful and mostly coherent as a reproducible atlas. They are
not yet a compact adjustable simulator for a reader to open, change a few
beam/sample parameters, and immediately inspect the result.

Current usability assessment:

| notebook group | current role | adjustability | issue | recommendation |
|---|---|---|---|---|
| `00_study_overview_and_conventions.ipynb` | index and conventions | Low | not a simulator | Keep as index; link to quick-look notebook later. |
| `scalar/02_*` | scalar case diagnostics | Medium | parameters exist but are pipeline-oriented | Add top config summary and standard comparison presets later. |
| `scalar/03_*` | self-healing/robustness | Medium | good diagnostics, not beginner-facing | Keep as analysis notebook; expose obstacle presets only if needed. |
| `scalar/04_*` | sweeps | Low/Medium | sweep-focused, not quick interactive use | Keep as atlas generator; do not use as quick-look UI. |
| `scalar/05_*` | validation | Low | validation-only | Keep non-interactive and strict. |
| `lab_realism/01-06` | hardware-route studies | Medium | route parameters are scattered across cells | Add a shared route-config cell in any future quick-look or export notebook. |
| `vector/01-03` | vector atlas/routes | Medium | good physics content, dense figures | Keep as route catalog; add simplified review comparison later. |
| `materials/01-03` | proxy and design tables | Medium | proxy caveats are present, but quick parameter change is not the focus | Keep calibration template separate from quick-look simulator. |
| `advanced/01` | capsule/weld-feature proxy | Medium | useful, but proxy status must remain loud | Keep as Stage 7 canonical notebook. |
| `advanced/02` | Stage 8 polygonal/hex canonical tables | Medium | current version is table-safe but not visual-first | Regenerate figures later from canonical labels. |
| `advanced/03` | Stage 8 discrete N-fold canonical tables | Medium | current version is table-safe but not visual-first | Regenerate compact comparison figures later. |
| `publication_exports/03` | export layer | Low | paper-facing export, not exploration | Do not use until Red export-risk items are fixed. |

Corrections needed:

- Do not force users to learn the full pipeline to answer "what happens if I
  change ell, core diameter, length, medium, SLM route, and sample depth?".
- Add, later, one quick-look notebook with a single top configuration block and
  immediate figures.
- Keep validation notebooks strict and non-interactive.

Missing validation checks:

- Notebook smoke checks already help, but final quick-look work should include
  a "fast run completes in under a bounded time" test.
- If widgets are introduced later, add a non-widget fallback path for batch
  execution.

## Quick-Look Simulation Notebook Design Proposal

Rating: Green as a design proposal. Not implemented in Stage 8.5.

Proposed path:

`Publication_Study/notebooks/quicklook/00_quick_beam_to_sample_simulator.ipynb`

Purpose:

Provide one review-facing notebook for fast beam-to-sample exploration. It
should be a front door into the locked engines, not a new physics branch.

Top-level controls:

- `beam_family`: scalar_bessel, vortex_bessel, vector_case1, polygonal_target,
  discrete_nfold, capsule_proxy.
- `ell`: vortex charge for scalar/vortex routes.
- `target_core_or_ring_diameter_um`.
- `target_length_um`.
- `wavelength_nm`, `pulse_energy_uJ`, `pulse_duration_fs`.
- `medium_index`, `sample_depth_um`.
- `route`: ideal_target, holographic_slm_current_lab, physical_axicon_model,
  phase_only_polygonal_proxy, complex_amplitude_reference.
- `grid_preset`: quick, fast, publication.
- `show`: XY, XZ, radial profile, axial trace, SLM mask, first-order filter,
  pupil, through-sample, material proxy.

Suggested notebook layout:

1. Configuration cell with plain Python dataclass or dictionary.
2. Derived design table: kr, cone angle, Bessel length estimate, NA use,
   sampling labels, first-order filter feasibility, hardware status.
3. Input route panel: SLM/axicon mask, pupil/filter geometry, route labels.
4. Output field panel: XY at peak plane, XZ propagation, radial profile,
   axial trace.
5. Through-sample panel: air/surface/in-sample coordinate labels and optional
   corrected/uncorrected comparison.
6. Optional vector panel: analyzer images and Stokes summary for Case 1.
7. Optional material/capsule proxy panel: thresholded geometry with calibration
   status made explicit.
8. Export cell: save a quick-look PNG and CSV with `qa_status =
   exploratory_quicklook`, never `publication_candidate`.

Guardrails:

- Do not write into canonical publication CSV directories by default.
- Always stamp output category and hardware status.
- Always display sampling warnings at the top.
- If sampling fails, still show the result but watermark/caption it as
  out-of-validity.
- Use the locked engines and schemas. Do not duplicate propagation or metric
  logic inside the notebook.

Recommended first comparisons:

- ell = 0 scalar Bessel versus ell = 3 vortex Bessel at matched target length.
- Holographic SLM route versus modeled physical axicon route.
- Ideal target versus current-lab route.
- Air propagation versus through-sample propagation.
- Phase-only polygonal approximation versus complex-amplitude reference.
- Discrete N = 6, 8, 12 comparison with propagation status.

## Must-Fix Issues Before Final Publication Exports

Rating: Red.

1. Create a final export allow-list. Do not sweep all `outputs/figures`
   directories into publication exports.
2. Quarantine or explicitly mark legacy/exploratory figure directories:
   `stage_h`, `stage_h2`, `stage10_discrete`, `polygonal_hex_ring`,
   `hex_outline`, old `stage_f`, and old compatibility outputs.
3. Regenerate or relabel Stage 8 figures from the new canonical advanced CSVs
   before including them in final paper exports.
4. Add a figure-caption gate: every exported figure must have model level,
   generation method, hardware status, propagation status, normalization rule,
   coordinate frame, and validation/proxy status.
5. Replace unqualified "nondiffracting", "hexagonal Bessel",
   "threshold feature", "weld", and "capsule" language with schema-safe
   labels unless the figure has the necessary validation/calibration.
6. Add display-normalization labels to every multi-panel intensity comparison.
7. Add grid/sampling/pixel-size metadata to publication figures or their
   captions.
8. Keep material/capsule figures explicitly proxy-labelled unless calibrated
   data are attached.
9. Make route status visible in holographic versus physical axicon comparisons.
10. Add review-facing beam comparisons in a quick-look or dedicated
    comparison notebook before final narrative assembly.

## Recommended-But-Not-Blocking Improvements

Rating: Amber/Green.

- Add compact one-page figure summaries for each locked stage.
- Add visual badges or caption prefixes: Ideal target, Current lab route,
  Future hardware, Simulation only, Geometry proxy, Calibration pending.
- Add per-figure JSON metadata mirrors for normalization, dx, dz, color scale,
  and source CSV.
- Add one negative-control figure per ambiguous family: focal-plane-only
  polygon, discrete lattice, material proxy, and vector-Jones route.
- Add a README in `outputs/figures` explaining which directories are canonical,
  compatibility, legacy, and diagnostic.
- Add a publication figure review checklist that can be signed off without
  rerunning the whole study.
- Add a compact "what changed since Stage 8" note for research group.

## Group-Discussion Beam Comparisons

Rating: Amber.

The required comparison pieces mostly exist, but they are spread across many
notebooks and figures. A review-facing review should not require opening
the full pipeline.

Recommended comparison set:

| comparison | purpose | current coverage | gap |
|---|---|---|---|
| ell = 0 scalar Bessel vs ell = 3 vortex Bessel | show core versus dark-core/ring behavior | scalar diagnostics and radial overlays | needs one matched-parameter comparison panel |
| ell sweep 0 to 10 | show charge scaling and feasibility | charge-family atlas/scaling | needs simpler selected-charge version for manuscript |
| ideal target vs current-lab holographic SLM | show hardware degradation honestly | scalar/lab-realism outputs | needs route badges and shared normalization |
| holographic axicon vs modeled physical axicon | show route tradeoff | lab-realism comparison panels | needs future/current hardware status in figure |
| with vs without first-order filtering | explain SLM route constraint | carrier/filter sweep exists | needs one intuitive visual pair |
| air vs through-sample | show interface/depth impact | through-sample figures | needs planar scalar caveat and depth labels |
| scalar vortex vs vector Case 1 | show why vector route matters | vector notebooks | needs matched scalar reference panel and analyzer labels |
| capsule proxy ideal vs lab | show application-planning consequence | capsule figures and CSVs | needs calibration-pending label made unavoidable |
| phase-only polygonal vs complex-amplitude reference | show current-lab versus future hardware | Stage 8 canonical CSVs | needs regenerated figure under new schema |
| discrete N = 6/8/12 propagation | show N-fold behavior and limits | Stage 8 canonical CSVs and old figures | needs compact, label-safe regenerated figure |

Recommended implementation path:

1. Build the quick-look notebook proposed above, or a smaller
   `notebooks/quicklook/01_group_discussion_beam_comparisons.ipynb`.
2. Use locked engines only.
3. Write outputs to a quick-look or review directory, not final publication
   outputs.
4. Stamp every row and figure as exploratory/group-review until final
   export review is complete.

## Final Readiness Statement

Core physics status: no Red equation-level issue found in this audit.

Publication-export status: Red until figure allow-listing, legacy-output
quarantine, caption gates, and regenerated Stage 8 visualizations are complete.

Recommended next step: do not start final publication/export cleanup yet. First
perform the must-fix publication-facing visual/caption work above, then run a
focused final export pass.
