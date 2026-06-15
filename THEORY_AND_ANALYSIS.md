# PHAROS + SLM Vortex/Bessel Digital Twin: Theory And Analysis Bible

This document describes the consolidated scalar digital twin in
`bessel_twin_core.py` and interprets the fast-preset analysis outputs generated
under `outputs/`. It is a planning and trend model for PHAROS-written
depressed-cladding waveguides in Cr:ZnSe, not a calibrated material-response or
vectorial high-NA model.

## Model Class And References

The optical propagation engine is scalar, coherent, and monochromatic at the
PHAROS fundamental wavelength unless a user changes the wavelength. The SLM is
phase-only and modelled with physical pixel pitch, phase quantisation, blaze,
fill factor, active aperture, and first-order isolation. The material is Cr:ZnSe
by default with refractive index `n = 2.44` near 1029-1030 nm as a planning
value.

Primary references used by the toolkit are:

- Band-limited angular spectrum propagation: Matsushima and Shimobaba,
  Optics Express 17, 19662 (2009),
  https://pubmed.ncbi.nlm.nih.gov/19997186/
- Planar-interface aberration background: Gibson and Lanni,
  Journal of the Optical Society of America A 6, 1357 (1989),
  https://opg.optica.org/abstract.cfm?uri=josaa-6-9-1357
- Nondiffracting Bessel beams: Durnin,
  Journal of the Optical Society of America A 4, 651 (1987),
  https://opg.optica.org/abstract.cfm?uri=josaa-4-4-651
- HOLOEYE SLM hardware baseline:
  https://holoeye.com/product/pluto-2-1-niro-024/
- PHAROS laser hardware baseline:
  https://lightcon.com/products/pharos-femtosecond-lasers/
- ZnSe index provenance: Marple, Journal of Applied Physics 35, 539 (1964),
  https://doi.org/10.1063/1.1713411
- Incubation-law provenance: Jee, Becker, and Walser,
  Journal of the Optical Society of America B 5, 648 (1988),
  https://opg.optica.org/abstract.cfm?uri=josab-5-3-648

## Conventions And Inverse Design

All internal values are SI. Fourier transforms are centered with
`fftshift(fft2(ifftshift(U)))`, while `fftfreq` grids are in cycles/m and are
converted to angular spatial frequency by `2*pi`. The SLM multiplies the field
by `exp(i*phi)`, and free propagation uses `exp(i*kz*z)`.

The selected holographic axicon convention is

```text
phi_slm = -kr_slm*r + ell*theta + blaze + correction
kr = k0*(n_axicon - n_medium)*tan(gamma)
```

For inverse design, the target core diameter is interpreted as the equivalent
`ell = 0` first-zero diameter, so `kr_sample = 2*2.405/D`. The target Bessel
length uses the Baliyan-style geometric estimate
`L = w0_sample*k_medium/kr_sample`, giving
`w0_sample = L*kr_sample/k_medium`. The relay magnification is then
`M = w0_sample/w_slm`, and the SLM phase gradient is
`kr_slm = M*kr_sample`. For the baseline `ell = 3`, `D = 3 um`,
`L = 150 um`, Cr:ZnSe index 2.44, and 2 mm SLM beam radius, the fast run gives:

- `kr_sample = 1.603e6 1/m`
- SLM axicon angle `gamma = 0.2429 deg`
- relay magnification to sample `M = 0.00807`
- equivalent core radius `1.5 um`
- first vortex ring radius reference `2.62 um`

## Propagation And Interface Physics

The production propagator is the medium-aware Matsushima-Shimobaba
band-limited angular spectrum method. Its transfer function uses
`kz = sqrt((n*k0)^2 - kx^2 - ky^2)`. Propagating terms carry phase; evanescent
terms decay with `abs(z)` to avoid unphysical growth during negative-z focal
scans.

The realistic path renders the exact upload hologram, builds a padded SLM/pupil
field, isolates the blaze order, applies the objective pupil, applies the
air-to-Cr:ZnSe interface phase, performs the ideal-lens FFT, and then scans the
sample volume with BL-ASM. The fast preset uses `device_downsample = 4` for
turnaround and flags this as `qa_status = marginal`; the paper preset uses full
8 um device sampling.

For depth writing, the physical pupil phase is
`W = k0*d*(n2*cos(theta2) - n1*cos(theta1))`, with piston removed. SLM
correction is `-W` before wrapping and quantisation. In the self-check, the
Elite-style interface validation is run without blaze-order clipping so it
isolates the interface physics: at 300 um depth, the ideal fixed-threshold zone
is 42 um, the aberrated usable zone drops to 30 um, and the SLM-corrected zone
returns to 42 um.

## Energy And Fluence

The energy budget is inherited from the lab-facing PHAROS lineage:
input pulse energy, pre-SLM transmission, SLM reflectivity, first-order
efficiency, relay transmission, focusing transmission, sample-surface
transmission, and user transmission. The baseline 10 uJ input pulse gives
2.624 uJ at the sample.

XY fluence is energy-conserving: the plane integral equals the sample pulse
energy. The XZ threshold map is deliberately labelled
`line_fluence_proxy_xz`; it compares axial trends but is not a 3D
energy-conserving dose volume. Incubation uses
`F_th(N) = F_th(1)*N^(S - 1)`, and the default threshold parameters are
planning placeholders requiring Cr:ZnSe calibration.

## Analysis Outputs

The generated fast-preset tables are:

- `outputs/csv/oat_sensitivity.csv`
- `outputs/csv/oat_sensitivity_ranked.csv`
- `outputs/csv/tradeoff_core_length.csv`
- `outputs/csv/ell_family_comparison.csv`
- `outputs/csv/device_realism_ablation.csv`
- `outputs/csv/interface_depth_sweep.csv`
- `outputs/csv/sampling_feasibility_envelope.csv`
- `outputs/csv/self_checks.csv`

The comparison figures are in `outputs/figures/`.

### 1. One-At-A-Time Sensitivity

The strongest zone-length knob in the fast sweep is the target Bessel length:
the normalised sensitivity of Bessel-zone length is about `0.98`. This is the
expected result because the inverse design sets `w0_sample` directly from the
desired length. Write depth is the next strongest zone-related knob in the
realistic subset, with normalised sensitivity about `0.76`, because
high-index interface aberration redistributes energy along the focal region.

Core diameter has a weaker negative effect on zone length in the fast sweep.
Increasing the target core diameter lowers `kr`, broadens the feature, and
changes the required SLM cone angle. Topological charge has a modest positive
zone sensitivity but a strong footprint effect: higher `ell` pushes energy into
a larger annulus and reduces peak fluence at fixed pulse energy.

Lab implication: choose length and depth first because they dominate whether a
usable writing zone exists. Then tune core diameter and `ell` for footprint and
side-lobe risk. Bit depth, fill factor, and blaze period are still important
for lab parity, but in this baseline they are not the dominant zone-length
knobs.

### 2. Core-Diameter x Bessel-Length Trade-Off Map

The trade-off table maps target core diameter and Bessel length to required
SLM axicon angle and relay magnification. Small cores and long Bessel zones
drive up `gamma_slm_deg` and can exceed the fast-preset phase sampling envelope.
For example, `D = 1 um`, `L = 150 um` is flagged as a numerical sampling fail
in the fast envelope because the required phase frequency exceeds the
down-sampled pupil Nyquist limit.

Physically, this is the usual Bessel trade-off: tighter cores require larger
transverse wavevector; longer zones require a larger illuminated sample radius.
Both demands move burden onto the SLM phase gradient and relay magnification.

Lab implication: the most reachable early tests are the middle of the map,
around `D = 3 um`, `L = 150 um`. The corners with `D = 1 um` and
`L >= 150 um` should be rerun with the paper preset and checked against real
SLM phase-gradient limits before being treated as buildable masks.

### 3. ell-Family: Fixed Energy And Fixed Peak Fluence

At fixed sample energy, increasing `ell` increases the ring radius and reduces
peak/core fluence. In the fast ideal comparison, the ring radius increases from
about 1.23 um at `ell = 1` to 5.45 um at `ell = 10`, while the sample energy
needed to reach the incubated threshold rises from about 0.20 uJ to 0.84 uJ.

The physics is simple but important: higher charge puts the first bright
annulus farther from the axis and spreads energy over a larger circumference.
At fixed pulse energy this lowers the peak fluence; at fixed peak fluence the
required pulse energy climbs.

Lab implication: low `ell` is efficient for thresholding, while high `ell`
is better for larger depressed-cladding tracks but needs more energy and
closer side-lobe inspection. Compare both fixed-energy and fixed-peak-fluence
framings before choosing a charge for a waveguide geometry.

### 4. Device-Realism Impact

The device-realism ablation compares the ideal analytic sample beam to the
realistic SLM path. In the fast baseline, the full-device path shifts the
measured ring radius by about `-40%` and the Bessel-zone length by about
`-38%` relative to the analytic ideal. Quantisation alone is small at 8 bits;
the dominant shift is the optical mapping through the device/pupil/objective
chain plus order selection.

This is the main correction to the older GPT lineage. An analytic
`kr_sample` field is valuable for fast intuition, but it does not know about
finite aperture, blaze filtering, pupil truncation, or how the SLM phase is
actually sampled.

Lab implication: use analytic sweeps to shortlist, but use the realistic path
before exporting masks or quoting sample fluence. If the realistic and ideal
metrics disagree, the realistic path wins for lab planning.

### 5. Interface Aberration And SLM Correction Versus Depth

The interface-depth sweep isolates the planar air-to-Cr:ZnSe aberration. With
no correction, the Strehl-like peak ratio drops from about 0.91 at 50 um depth
to 0.61 at 300 um and near zero by 600-1000 um. The fixed-threshold usable zone
falls from 42 um at shallow depth to 30 um at 300 um, and vanishes at deeper
uncorrected cases in the fast scalar model. With conjugate SLM correction, the
peak ratio stays near 1.0 and the fixed-threshold zone stays at 42 um over the
swept depths.

The relative FWHM zone can broaden under aberration because the peak is lower
and axially smeared. That is why the acceptance analysis also reports a fixed
threshold tied to the ideal peak: it better represents the writing zone that
still exceeds a lab-relevant modification threshold.

Lab implication: shallow tests can be run uncorrected, but at a few hundred
microns in Cr:ZnSe, interface correction becomes mandatory for repeatable
fluence and zone length. Deep writing without correction should be treated as a
deliberate aberration experiment, not a normal production setting.

### 6. Sampling And Feasibility Envelope

The fast-preset sampling envelope intentionally marks many cases as marginal
because `device_downsample = 4`. This is useful for quick planning but should
not be used as paper-grade numerical evidence. Cases with small cores and long
lengths are the most likely to fail because they require larger SLM phase
frequencies.

The QA flags separate hardware reachability from numerical reliability. A case
can be physically reachable on the PHAROS/SLM hardware but still fail a fast
numerical sampling check. Conversely, a numerically clean case can fall outside
the requested lab range if it demands too much sample energy or an out-of-range
target geometry.

Lab implication: never silently trust a sweep row with `qa_status = fail`.
Rerun candidate masks with `PRESET = "paper"` before final figures, mask export,
or experiment-day decisions.

## Validation Summary

Fast self-check results:

- Inverse-design round trip passed with relative error below numerical
  precision.
- Lossless BL-ASM power drift was about `2.3e-16`.
- Analytic core diameter and `zmax` checks passed.
- Sampling QA did not fail, but is marked marginal because the fast preset is
  down-sampled.
- Interface validation passed using a fixed-threshold writing-zone metric:
  ideal 42 um, aberrated 30 um, corrected 42 um at 300 um depth.

## Deferred Fidelity Steps

The next fidelity steps are intentionally left outside this scalar kernel:

- Richards-Wolf/vectorial high-NA focusing and polarisation-sensitive material
  response.
- Calibrated nonlinear ionisation, plasma, heat accumulation, stress, and
  permanent Delta-n response for Cr:ZnSe.
- Depressed-cladding geometry generation and guided-mode solving.

The stubs in `bessel_twin_core.py` mark the intended future integration points.

