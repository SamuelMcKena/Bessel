# Changelog

## 2026-05-28 - SAS Propagation And Publication Notebook Upgrade

### Added

- Added `PropagationConfig` and selectable `bl_asm`/`sas` propagation in
  `bessel_twin_core.py`; BL-ASM remains the default.
- Added a NumPy scalable angular spectrum propagator with medium-wavelength
  handling, SAS z-limit reporting, output-grid metadata, physical FFT
  normalization, and retained-window power diagnostics.
- Added `run_sas_self_checks()` for lightweight SAS validity, grid, power, and
  BL-ASM overlap checks.
- Added publication notebooks `04`, `05`, and `06` for SAS validation,
  scalar/vector parameter visuals, and lab-realistic versus ideal SLM
  comparisons.

## 2026-05-27 - Root PHAROS + SLM Bessel Twin Consolidation

### Added

- Added `CONVENTIONS.md` as the single reconciliation record for units, FFTs,
  phase signs, `kr`, device sampling, material/interface treatment, and fluence.
- Added `bessel_twin_core.py` as the authoritative scalar planning kernel.
- Added root-level output structure:
  `outputs/csv`, `outputs/figures`, `outputs/holograms`, and `outputs/json`.
- Added fast and paper simulation presets. The fast preset down-samples the
  device grid for notebook turnaround; the paper preset uses the exact 8 um
  device pitch on a 2048 square padded pupil grid.
- Added explicit deferred hooks:
  `dose_to_delta_n`, `depressed_cladding_layout`, and `solve_guided_modes`.

### Merged From GPT Lineage

- PHAROS PH2 defaults: 1029 nm, 260 fs, 400 uJ max pulse energy, 10 W max
  average power.
- HOLOEYE-style SLM defaults: 1920 x 1080, 8 um pitch, 8-bit phase, 0.93 fill,
  blaze carrier, orientation flips, and PNG/JSON hologram export.
- Energy budget from input pulse to sample pulse energy.
- Inverse design from target core diameter and Bessel length to `kr_sample`,
  relay magnification, SLM `kr`, and SLM axicon angle.
- Tidy DataFrame sweep API and lab-facing summary tables.

### Merged From Elite Lineage

- Medium-aware Matsushima-Shimobaba band-limited angular-spectrum propagation.
- Realistic SLM/pupil field propagated through an ideal-lens objective with
  `dx_f = lambda0*f_eff/(N*dx_pupil)`.
- Planar air-to-Cr:ZnSe interface aberration in the objective pupil.
- SLM pre-correction as the derived conjugate interface phase.
- Vortex-safe peak-in-plane and ring-aware metrics.
- Interface-aberration validation: ideal, aberrated, and SLM-corrected cases.

### Merged From Legacy Lineage

- Baliyan-style analytic references: `zmax = w0*k/kr`, `2.405/kr` core radius,
  and vortex ring radii from zeros of `J'_ell`.
- Mature radial/ring metric ideas, including annular vortex handling and
  second-lobe side-risk comparisons.
- Sampling reports connecting SLM pitch, local phase frequency, numerical
  Nyquist limits, and hardware feasibility.
- Device-realism ablation logic for pixel/bit/fill/aperture/blaze effects.

### Corrected Or Replaced

- Replaced the GPT heuristic ASM clip with a rigorous per-z BL-ASM mask.
- Replaced the old default fused-silica material assumption with Cr:ZnSe as the
  primary material; fused silica remains available as a cross-check.
- Replaced hand-tuned defocus/spherical "correction" with a physical interface
  phase and a derived conjugate SLM correction. Zernike coefficients are now
  fitted reports, not free correction guesses.
- Preserved the old XZ line-integral fluence only as
  `line_fluence_proxy_xz`; energy-conserving XY fluence is the primary metric.
- Kept the analytic sample beam only as `build_sample_field_ideal()` and made
  ideal-vs-device comparison an explicit study.

### Known Limits

- The model is scalar and planning/trend grade. It does not implement
  Richards-Wolf vectorial high-NA focusing.
- The material response is a threshold/incubation proxy, not a calibrated
  nonlinear ionisation, plasma, heat, stress, or Delta-n model.
- Fast-preset realistic propagation uses `device_downsample=4`; use the paper
  preset for full 8 um device sampling.
- This workspace currently has no `.git` directory and `git` is not on PATH, so
  requested commits could not be created here.
