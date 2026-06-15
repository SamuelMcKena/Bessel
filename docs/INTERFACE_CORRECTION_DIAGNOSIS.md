# Interface Correction Diagnosis

Date: 2026-05-29.

Verdict: **buggy: corrected precompensation was being clipped by the first-order filter; the fix defers the unit-modulus conjugate pupil phase until after order isolation.**

I used the Cr:ZnSe `ell=3`, 300 um write-depth reference and kept the PHAROS
PH2 / SLM configuration unchanged. The uncorrected reference snapshot is
`Publication_Study/outputs/interface_correction/reference_uncorrected_metrics_prechange.json`.

## A. Energy Conservation

Total transverse focal-field power is `sum |E|^2 dx dy`.

| variant | focal_power | relative_power_vs_no_interface | first_order_selected_fraction | peak_fluence_J_cm2 | side_to_core_peak_ratio |
| --- | --- | --- | --- | --- | --- |
| no_interface | 4.24616e-06 | 1 | 0.933512 | 2.11397 | 23.9679 |
| uncorrected | 4.24616e-06 | 1 | 0.933512 | 7.13116 | 0.884832 |
| corrected | 4.24616e-06 | 1 | 0.933512 | 2.11397 | 23.9679 |

Relative power span after the fix: `1.995e-16`.

The old corrected implementation sent the conjugate interface phase through the
finite first-order filter. Reconstructing that legacy path gives selected
fraction `0.170955`
and focal power `5.43489e-08`,
which is the energy leak that made the corrected peak look artificially bad.

## B. Residual Aberration

Zernike fit to the interface phase before correction:

- defocus: `9.48233` waves
- primary spherical: `0.275697` waves
- residual RMS: `0.0233613` rad

Zernike fit after applying the conjugate pupil correction:

- defocus: `0` waves
- primary spherical: `0` waves
- residual RMS: `0` rad

The spherical term is cancelled to numerical zero.

## C. Equivalence To No-Interface Ideal

Corrected vs no-interface complex-field relative L2 error:
`3.110e-16`.

Metric deltas for `ell=3`:

- ring radius delta: `0` um
- Bessel-zone delta: `1.42109e-14` um
- peak-fluence delta: `0` J/cm^2

Recovery table:

| ell | corrected_rel_l2_to_no_interface | corrected_zone_delta_um | corrected_peak_fluence_delta_pct | no_interface_zone_um | uncorrected_zone_um | corrected_zone_um | no_interface_contrast | uncorrected_contrast | corrected_contrast |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 3.07811e-16 | 7.10543e-15 | 0 | 28.3771 | 91.4522 | 28.3771 | 81.2302 | 18.0257 | 81.2302 |
| 3 | 3.1105e-16 | 1.42109e-14 | 0 | 31.4248 | 79.5654 | 31.4248 | 101.77 | 93.1821 | 101.77 |

## D. Why Corrected Peak Can Be Lower Than Uncorrected

Before the fix, the corrected peak was lower because of an energy leak from the
first-order filter. After the fix, all three powers match. The remaining higher
uncorrected peak fluence is therefore a physical aberration hot spot at equal
energy, and its longer axial zone is uncontrolled aberration-induced elongation,
not a designed Bessel writing length.

## Reporting Change

For vortex beams I report `ring_peak_to_vortex_null` contrast rather than using
the old `side_to_core_peak_ratio` as a headline metric. The old ratio remains in
the CSV as a labelled diagnostic because it can explode when a corrected vortex
has a clean on-axis null.

## Recommendation

Enable correction when I want the **designed, predictable feature**: a clean
focus matching the no-interface simulation. Treat the uncorrected longer zone as
an uncontrolled aberration artefact, not a fabrication advantage.

## Artefacts

- Checks JSON: `C:\PhD\Code\Publication_Study\outputs\json\interface_correction\08_interface_correction_checks.json`
- Variant metrics CSV: `C:\PhD\Code\Publication_Study\outputs\csv\interface_correction\08_interface_ell3_variant_metrics.csv`
- Recover-no-interface table CSV: `C:\PhD\Code\Publication_Study\outputs\csv\interface_correction\08_interface_recover_no_interface_table.csv`

Figures:

- `C:\PhD\Code\Publication_Study\outputs\figures\interface_correction\08_interface_ell0_ideal_uncorrected_corrected.png`
- `C:\PhD\Code\Publication_Study\outputs\figures\interface_correction\08_interface_ell3_ideal_uncorrected_corrected.png`

## Verification Gate

- A energy conservation pass: `True`
- B residual aberration pass: `True`
- C corrected matches no-interface pass: `True`
- Uncorrected snapshot bit-for-bit unchanged: `True`

## Stage D Through-Sample Gate

Date: 2026-06-01.

Verdict: **pass: the interface now lives in the separate through-sample study
fed by the air-side `SurfaceField`.** The beam study remains air-only; the
sample study applies the air->Cr:ZnSe hand-off, the sample-surface energy loss,
the interface aberration phase, and the optional conjugate correction.

Representative executed notebook cases:

| case | beam air zone um | uncorrected sample zone um | corrected sample zone um | power rel. err | spherical after waves | corrected rel-L2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| general_holographic_lab | 39.7954 | 145.024 | 98.620 | 1.593e-16 | -1.61e-4 | 7.087e-3 |
| general_physical_lab | 112.266 | 114.871 | 281.878 | 0 | -8.91e-5 | 6.995e-3 |

Checks:

- Refraction: angular-spectrum hand-off preserves transverse spatial frequency;
  subsequent propagation recomputes `kz` with `n=2.44`.
- Energy: corrected, uncorrected, and no-interface input powers match after the
  sample-surface transmission to better than `1e-6`.
- Residual aberration: conjugate interface correction leaves primary spherical
  Zernike below `2e-4` waves in the representative executed cases with the
  default 8-bit phase mask.
- Recovery: the no-interface reference is an independent homogeneous-medium
  propagation from the refracted `SurfaceField`, not the corrected array. With
  the default 8-bit phase mask, the corrected in-medium field matches that
  reference to about `7e-3` relative L2 for the representative lab cases; the
  uncorrected branches are about `1.36` relative L2.

Stage-D artefacts:

- Notebook: `C:\PhD\Code\Publication_Study\NB_through_sample.ipynb`
- Summary CSV: `C:\PhD\Code\Publication_Study\outputs\csv\stage_d\NB_through_sample_summary.csv`
- Figures:
  - `C:\PhD\Code\Publication_Study\outputs\figures\stage_d\NB_through_sample_general_holographic_lab.png`
  - `C:\PhD\Code\Publication_Study\outputs\figures\stage_d\NB_through_sample_general_physical_lab.png`

## Stage E Full-Journey Gate

Date: 2026-06-01.

The full journey stitches the air-only beam result to the through-sample result
with the sample surface set to `z=0`. Refraction preserves the surface-field
power before sample-surface transmission; the sample-surface loss remains a
sample-side energy-budget term.

Representative lab corrected cases from `NB_full_journey`:

| case | continuity rel. power err | target depth um | corrected zone centre um | error um | sample dz um |
| --- | ---: | ---: | ---: | ---: | ---: |
| general_holographic_lab | 3.058e-16 | 300.0 | 279.825 | -20.175 | 8.125 |
| general_physical_lab | 3.582e-16 | 300.0 | 289.071 | -10.929 | 8.125 |

The corrected clean zone now lands at the intended write depth rather than
hugging the surface. The target is inside the corrected FWHM zone for the
representative lab cases.

Stage-E artefacts:

- Notebook: `C:\PhD\Code\Publication_Study\NB_full_journey.ipynb`
- Summary CSV: `C:\PhD\Code\Publication_Study\outputs\csv\stage_e\NB_full_journey_summary.csv`
- Figures:
  - `C:\PhD\Code\Publication_Study\outputs\figures\stage_e\NB_full_journey_general_holographic.png`
  - `C:\PhD\Code\Publication_Study\outputs\figures\stage_e\NB_full_journey_general_physical.png`
  - `C:\PhD\Code\Publication_Study\outputs\figures\stage_e\NB_full_journey_limits_holographic.png`
  - `C:\PhD\Code\Publication_Study\outputs\figures\stage_e\NB_full_journey_limits_physical.png`

## Stage E Display And Validity Patch

Date: 2026-06-01.

The missing `PLOTTING_AND_SAMPLING.md` addendum is now in the repo. The
full-journey notebook was regenerated with:

- shared linear heatmap scaling per figure, using one robust 99.5th-percentile
  scale across panels;
- visible validity stamps on out-of-validity panels;
- limits-regime axial sampling increased to `sample_axial_dz_um = 4.50`.

For `limits_holographic_lab_corrected`, the panel is stamped
`OUT OF VALIDITY` with:

- `phase_sampling_marginal`
- `first_order_geometry_invalid`
- `low_first_order_fraction=1.64e-04`

The limits figure is therefore diagnostic evidence of an unreachable operating
point, not a clean-beam result.
