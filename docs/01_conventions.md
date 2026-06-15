# 01 Conventions And Metric Glossary

This document is the single source of truth for quantities reported by the
publication study. The code is still catching up to this glossary; every known
disagreement is listed at the end as `TODO(Stage 2)`.

## Global Conventions

- Internal distances are SI metres. Display columns ending in `_um` are
  micrometres; `_mm` are millimetres.
- Energies are SI joules internally. Display columns ending in `_uJ` are
  microjoules.
- Fluence columns ending in `_J_cm2` are joules per square centimetre.
- Intensities in the scalar propagation code are arbitrary optical-intensity
  weights until converted to fluence with the pulse energy.
- `I(x,y,z)=|U(x,y,z)|^2`.
- The azimuthal mean radial profile is
  `Ibar(r,z)=<I(r,phi,z)>_phi`, computed by
  [radial_profile](../Publication_Study/bessel_twin_core.py:1395).
- For all integrals over a transverse plane, the discrete implementation is
  `sum(mask*I)*dx*dy`, with `dx=dy` on the current square grids.
- `EPS` is the small positive guard used to avoid division by zero.

## Canonical Shape Metrics

### Ring/core radius as a function of `z`

Symbol: `r_ring(z)` for vortex beams, `r_core,HWHM(z)` for bright-core beams.

For `abs(l)>0`, the canonical ring radius is the radius of the annular maximum
in the azimuthally averaged radial intensity:

`r_ring(z) = argmax_r Ibar(r,z)` near the first analytic Bessel ring.

The analytic starting estimate is

`r_ring approximately alpha_l,1/k_r`, where `J_l'(alpha_l,1)=0`.

For `l=0`, the canonical core radius for Stage 2 onward is the half-width at
half maximum of the bright central lobe:

`Ibar(r_core,HWHM,z) = 0.5 Ibar(0,z)`.

Implementation now:

- [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) measures
  `ring_radius_m` for `abs(l)>0` from the smoothed radial profile.
- The current `core_radius_m` is the HWHM bright-core radius for `l=0`. For
  vortex beams it reports the inner half-maximum boundary of the dark core, so
  `ring_radius_m` remains the primary feature-size metric.

Caveat: `r_ring(z)` can drift with propagation, aberration, device realism, or
SAS output scaling. A single `ring_radius_um` in the current metrics is measured
only at the selected peak plane.

### Ring width

Symbol: `w_ring(z)`.

For `abs(l)>0`, once the annular peak radius is found, the inner and outer
half-maximum radii satisfy

`Ibar(r_in,z) = Ibar(r_out,z) = 0.5 Ibar(r_ring,z)`,

with `r_in < r_ring < r_out`. The FWHM annular width is

`w_ring(z) = r_out(z) - r_in(z)`.

Implementation now:

- [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) emits
  `r_half_inner_m`, `r_half_outer_m`, and `ring_width_m` for the measured plane.

Caveat: for `l=0`, `ring_width_m` is currently the central-lobe FWHM around the
bright peak but is named like a ring width. Stage 2 should split bright-core and
annular names.

### Ring power and energy

Symbols: `P_ring(z)`, `E_ring(z)`.

For axial comparisons, the canonical annular power should use a fixed reference
bucket defined at a reference plane `z_ref`, normally the canonical peak plane:

`P_ring,ref(z) = integral_{r_in(z_ref)<=r<=r_out(z_ref)} I(r,phi,z) dA`.

For pulse energy in that bucket:

`E_ring,ref(z) = E_pulse * P_ring,ref(z) / P_total(z)`.

This fixed-bucket definition is canonical for comparing propagation along `z`
because it does not hide broadening by changing the aperture at every plane.

The local annular power is also useful for per-plane morphology:

`P_ring,local(z) = integral_{r_in(z)<=r<=r_out(z)} I(r,phi,z) dA`.

Alternative definition: fixed-fraction encircled energy, where `r_q(z)` solves

`integral_0^{r_q} I(r,phi,z)dA / P_total(z) = q`.

This is useful for beam concentration but is less specific to annular vortex
features, so it is not the canonical ring-power metric.

Implementation now: not emitted by `bt.run_case`. Stage 2 will add this in
`vbb_study.vbb_metrics`.

### Encircled energy and power-in-the-bucket

Symbol: `EE(R,z)`.

`EE(R,z) = integral_{r<=R} I(r,phi,z)dA / integral I(r,phi,z)dA`.

The power-in-the-bucket for a chosen radius or aperture `B` is

`PIB(B,z) = integral_B I(r,phi,z)dA / integral I(r,phi,z)dA`.

Implementation now: not emitted. Stage 2 metric engine should compute the
curve and selected radii (`50%`, `80%`, `90%`) from the same radial profile.

### Dark-core contrast and ring visibility

Symbols: `C_dark(z)`, `V_ring(z)`.

For a vortex beam, the dark-core contrast should compare the central intensity
to the ring intensity:

`C_dark(z) = 1 - I_core(z)/(I_ring(z)+EPS)`.

A Michelson-style visibility can also be reported:

`V_ring(z) = [I_ring(z)-I_core(z)]/[I_ring(z)+I_core(z)+EPS]`.

Here `I_core` can be the mean intensity inside a small central bucket, not a
single pixel, and `I_ring` should be the mean or peak in the canonical annulus.

Implementation now:

- [extract_vortex_safe_metrics](../Publication_Study/bessel_twin_core.py:1596) emits
  `onaxis_to_peak_ratio = max_z I(0,0,z) / max_z max_xy I(x,y,z)`.

Caveat: `onaxis_to_peak_ratio` is not the same as a robust dark-core contrast.
It is retained for backward compatibility but should be supplemented in Stage 2.

### Side-lobe-to-ring ratio

Canonical symbol: `R_side`.

For `abs(l)>0`,

`R_side = max_{r >= f_excl*r_feature} F(r,z_peak) / max_{r_in<=r<=r_out} F(r,z_peak)`.

For `l=0`, the denominator is the core peak inside the central core mask. The
current exclusion factor is `f_excl = material.side_lobe_exclusion_radius_factor`.

Implementation now:

- [fluence_metrics](../Publication_Study/bessel_twin_core.py:1536) emits
  `side_to_core_peak_ratio`, using fluence at the selected peak plane.

Caveat: the name says "core" even when the denominator is the vortex ring.
Stage 2 should introduce `side_lobe_to_feature_peak_ratio` and keep the old key
as a deprecated alias.

## Bessel Zone

Legacy optical symbol: `L_B,FWHM`.

Publication-planning symbol: `L_B,stable`.

The legacy measured Bessel zone is the FWHM length of the
axial peak-in-plane trace:

`p(z) = max_{x,y} I(x,y,z)`,

`L_B,FWHM = z_end - z_start`, where `p(z) >= 0.5 max_z p(z)`.

Implementation now:

- [bessel_zone_metrics](../Publication_Study/bessel_twin_core.py:1473) emits
  `bessel_zone_um`, `zone_start_um`, `zone_end_um`, and `zone_capped`.
- [propagate_volume](../Publication_Study/bessel_twin_core.py:1199) stores the axial `peak` trace.

Stage C.5 convention: `bessel_zone_um` is the canonical beam-study zone.  It is
the FWHM length of the air-side axial peak trace at the surface-in-air focused
plane.  `bessel_region_um` is kept as a compatibility alias of that same
canonical zone so diagnostic figures and tables cannot collapse to a single
sampled plane when stricter auxiliary criteria fail.

The stricter stable-region intersection is still computed, but under explicit
`strict_bessel_region_*` fields:

`L_B,stable = z_end - z_start` for the contiguous region around the reference
plane where all three conditions hold:

- `max_xy I(x,y,z) >= 0.5 max_z max_xy I(x,y,z)`;
- fixed-bucket ring/core power is at least 50% of its maximum;
- ring/core radius drift is within 15% of the reference-plane value.

Implementation now:

- [bessel_region_metrics](../Publication_Study/bessel_twin_core.py) emits
  the auxiliary strict intersection.
- [extract_vortex_safe_metrics](../Publication_Study/bessel_twin_core.py)
  exposes the canonical FWHM zone as `bessel_region_um`,
  `bessel_region_start_um`, and `bessel_region_end_um`, and keeps the stricter
  intersection as `strict_bessel_region_um`,
  `strict_bessel_region_start_um`, and `strict_bessel_region_end_um`.
- `feature_power_zone_um` and `radius_stability_zone_um` remain labelled
  alternatives, not aliases for the canonical zone.

Defensible alternatives:

- Fixed-annulus ring-power zone:
  `P_ring,ref(z) >= 0.5 max_z P_ring,ref(z)`.
- Radius-stability zone:
  `|r_ring(z)/r_ring(z_ref)-1| <= X`, for example `X=0.10`.
- Thresholded fluence zone:
  `F_feature(z) >= F_threshold`, useful for material-processing planning but
  not a pure optical non-diffracting length.

Stage C.5 nominal air-beam audit:

| Case | Target [um] | Canonical FWHM zone [um] | Strict region [um] | Feature-power zone [um] | Radius-stability zone [um] |
| --- | ---: | ---: | ---: | ---: | ---: |
| ell0_core3_L150 | 150 | 37.632 | 9.375 | 37.500 | 65.625 |
| ell3_core3_L150 | 150 | 38.016 | 0.000 | 9.375 | 28.125 |
| ell5_core4_L200 | 200 | 36.331 | 0.000 | 0.000 | 0.000 |

The ell3 change from the earlier `68.135 um` run to `38.016 um` is a beam
change, not a `bessel_zone_um` definition change.  Both values are the peak-trace
FWHM zone; the earlier run had a broken first-order selection fraction of
`2.04e-6`, while the corrected carrier/filter geometry selects `0.732` of the
encoded first order.  The corrected canonical zone is therefore only about 25%
of the 150 um general-regime target, which is a beam-performance finding rather
than a unit or labelling artifact.

## Fluence And Material-Processing Proxies

### Plane fluence

Symbol: `F(x,y)`.

For a selected transverse plane and pulse energy `E_pulse`,

`F(x,y) = E_pulse * max(I(x,y),0) / [sum max(I,0) dx dy] / 1e4`.

The division by `1e4` converts from `J/m^2` to `J/cm^2`.

Implementation now:

- [fluence_from_intensity](../Publication_Study/bessel_twin_core.py:1520).
- [fluence_metrics](../Publication_Study/bessel_twin_core.py:1536).

### Incubated modification threshold

Symbol: `F_th,N`.

The current planning proxy uses

`N_eff = rep_rate * feature_width / scan_speed` for scan writing,

or `N_eff = n_static_pulses` for static exposure, then

`F_th,N = F_th,1 * N_eff^(S-1)`,

where `S` is the incubation exponent.

Implementation now:

- [MaterialConfig.effective_pulses](../Publication_Study/bessel_twin_core.py:159).
- [MaterialConfig.incubated_threshold_J_cm2](../Publication_Study/bessel_twin_core.py:164).

Caveat: these are planning proxies, not calibrated Cr:ZnSe or fused-silica
material-response laws.

### Line-write XZ proxy

Symbol: `F_line(x,z)`.

The current XZ proxy normalizes each axial column independently:

`F_line(x,z) = E_pulse * max(I_xz(x,z),0) / [sum_x max(I_xz(x,z),0) dx] / 1e4`.

Implementation now:

- [line_fluence_proxy_xz](../Publication_Study/bessel_twin_core.py:1528).
- [modification_proxy_metrics](../Publication_Study/bessel_twin_core.py:1566).

Caveat: this is not an energy-conserving 2D or 3D fluence. It is a labelled
line-write planning proxy and should never be plotted as absolute deposited
energy without that label.

Stage 7 update: absolute thresholded axial feature geometry now uses the
plane-normalized centerline fluence stack in
[`vbb_materials.plane_fluence_stack_from_intensity`](../Publication_Study/vbb_study/vbb_materials.py),
not this legacy line proxy. The legacy metric keys remain documented below for
backward compatibility with existing notebooks.

## Capsule Weld-Feature Metrics

These metrics are used by
[`vbb_capsule`](../Publication_Study/vbb_study/vbb_capsule.py) and notebook 09.
They are simulation-side design proxies for a thresholded `r-z` feature, not a
calibrated melt, void, crack, or refractive-index-change model.

### Peak-plane-normalized axial fluence proxy

Symbol: `F_cap(x,z)`.

For a propagated intensity stack `I(x,y,z)`, pulse energy `E_pulse`, and peak
plane index `z_p`,

`F_cap(x,z) = E_pulse I(x,y=0,z) / [sum_xy I(x,y,z_p) dx dy] / 1e4`.

This preserves the axial ramp that makes a teardrop feature possible. I use it
only for capsule/teardrop morphology, because the Stage 7 plane-normalized
fluence intentionally removes that axial envelope.

Implementation:

- [`_absolute_centerline_fluence_xz`](../Publication_Study/vbb_study/vbb_capsule.py).

### Axial apodization strength

Symbol: `a`.

The notebook sweep uses a bounded proxy gain

`G(z; a) = [peak(z)/max_z peak(z)]^(-a)`,

clipped to a finite range. `a=0` is the unshaped teardrop-like axial profile;
larger `a` boosts weak z planes as a stand-in for radial amplitude apodization
where outer input radii feed the far Bessel zone.

Implementation:

- [`apply_axial_flatness_proxy`](../Publication_Study/vbb_study/vbb_capsule.py).

### Threshold radius trace

Symbol: `r_th(z)`.

For each axial plane, `r_th(z)` is the largest `|x|` on the centerline where
`F_cap(x,z) >= F_th,N`. If no point is above threshold, the trace is `NaN`.

Implementation:

- [`capsule_shape_metrics`](../Publication_Study/vbb_study/vbb_capsule.py).

### Feature length

Symbol: `L_feat`.

`L_feat = z_last - z_first`, where `z_first` and `z_last` are the first and
last sampled axial positions with finite positive `r_th(z)`.

Units: um.

Implementation:

- Metric key `feature_length_um` from
  [`capsule_shape_metrics`](../Publication_Study/vbb_study/vbb_capsule.py).

### Mean diameter and diameter variation

Symbols: `D_mean`, `CV_D`.

`D_mean = mean_z 2 r_th(z)` over above-threshold z planes, and
`CV_D = std_z[2 r_th(z)] / mean_z[2 r_th(z)]`.

Units: `D_mean` in um; `CV_D` dimensionless.

Implementation:

- Metric keys `mean_diameter_um` and `diameter_cv` from
  [`capsule_shape_metrics`](../Publication_Study/vbb_study/vbb_capsule.py).

### Sidewall straightness and taper angle

Symbols: `S_wall`, `alpha_taper`.

I fit a straight line to `r_th(z)` in units of `um/um`; the absolute slope gives

`alpha_taper = atan(|dr_th/dz|)`.

The bounded straightness score is

`S_wall = 1 / [1 + 6 CV_D + |dr_th/dz|]`.

Units: `alpha_taper` in degrees; `S_wall` dimensionless.

Implementation:

- Metric keys `sidewall_straightness` and `taper_angle_deg` from
  [`capsule_shape_metrics`](../Publication_Study/vbb_study/vbb_capsule.py).

### End-cap roundness and top-bottom asymmetry

Symbols: `R_cap`, `A_tb`.

The start and end radii are means over the first and last 15 percent of valid
z samples. Top-bottom asymmetry is

`A_tb = |r_start - r_end| / mean_z r_th(z)`.

The current roundness proxy is

`R_cap = clip[1 - 0.5(r_start+r_end)/mean_z r_th(z), 0, 1]`.

Implementation:

- Metric keys `endcap_roundness` and `top_bottom_asymmetry` from
  [`capsule_shape_metrics`](../Publication_Study/vbb_study/vbb_capsule.py).

### Capsule index

Symbol: `C_capsule`.

Notebook 09 reports both the contour-only score and the combined design score.
The contour-only score is

`C_contour = 0.55/[1+8 CV_D] + 0.30 S_wall + 0.15/[1+4 A_tb]`,

clipped to `[0,1]`. The axial flatness score is

`S_axial = 1 / [1 + std_z peak(z) / mean_z peak(z)]`.

The displayed capsule index is

`C_capsule = clip(0.25 C_contour + 0.75 S_axial, 0, 1)`.

I weight axial flatness strongly because the physical teardrop-to-capsule
transition is controlled first by the z-envelope; the contour score remains
reported separately as `contour_capsule_index`.

Implementation:

- Metric keys `contour_capsule_index`, `axial_flatness_score`,
  `axial_peak_cv`, `capsule_index`, and `teardrop_index` from
  [`simulate_capsule_case`](../Publication_Study/vbb_study/vbb_capsule.py).

## Discrete N-Fold Beam Metrics

These metrics are used by
[`vbb_discrete`](../Publication_Study/vbb_study/vbb_discrete.py) and notebook
10. The field model is a finite set of plane waves on the Bessel cone,

`U_N(x,y) = N^(-1/2) sum_n exp[i k_r(x cos a_n + y sin a_n) + i phi_n]`,

with `a_n = 2 pi n/N + a0`.

Important label: this construction is the **discrete lattice / kaleidoscope**
family. It tiles the transverse plane and is not the localized polygonal vortex
ring defined in the next section.

### Azimuthal FFT rotational order

Symbol: `m_peak`.

At a selected analysis radius `r_a`, I sample `I(r_a,phi)` and compute the
real FFT of the mean-subtracted angular profile. The peak nonzero harmonic is
`m_peak`.

The radius is not hidden: `best_symmetry_metrics` scans a finite annulus and
chooses the radius with the strongest expected order-N component, then reports
it as `analysis_radius_um`. This avoids declaring a pattern "not N-fold" just
because one circular contour falls on a node of that harmonic.

Implementation:

- [`angular_profile`](../Publication_Study/vbb_study/vbb_discrete.py).
- [`symmetry_metrics`](../Publication_Study/vbb_study/vbb_discrete.py).
- [`best_symmetry_metrics`](../Publication_Study/vbb_study/vbb_discrete.py).

### Order-N fidelity

Symbol: `Q_N`.

Let `A_m` be the magnitude of angular FFT harmonic `m`. Then

`Q_N = A_N / [max_{m != N} A_m + A_N + EPS]`.

`Q_N=1` means the expected order is the only angular harmonic on the selected
contour; lower values mean other orders compete with it.

Implementation:

- Metric key `order_N_fidelity` from
  [`symmetry_metrics`](../Publication_Study/vbb_study/vbb_discrete.py).

### Azimuthal contrast

Symbol: `V_phi`.

`V_phi = [max_phi I(r_a,phi) - min_phi I(r_a,phi)] /
[max_phi I(r_a,phi) + min_phi I(r_a,phi) + EPS]`.

Implementation:

- Metric key `azimuthal_contrast` from
  [`symmetry_metrics`](../Publication_Study/vbb_study/vbb_discrete.py).

### Vertex, flat-to-flat, and lattice-spacing proxies

Symbols: `r_v`, `r_f`, `d_lat`.

The vertex radius is the selected analysis contour `r_a`. The flat-to-flat
radius proxy is

`r_f = r_a cos(pi/N)`.

The lattice-spacing proxy used in the summary table is

`d_lat = 2 pi/k_r`.

Units: um.

Implementation:

- Metric keys `vertex_radius_um`, `flat_to_flat_radius_um`,
  `analysis_radius_um`, and `lattice_spacing_um` from
  [`run_pattern_suite`](../Publication_Study/vbb_study/vbb_discrete.py).

### Symmetry stability along z

Symbols: `sigma_Q`, `sigma_V`.

For a propagated stack, `per_z_symmetry` measures `Q_N(z)` and `V_phi(z)` at
the chosen analysis radius. The summary table reports

`sigma_Q = std_z Q_N(z)` and `sigma_V = std_z V_phi(z)`.

Implementation:

- Metric keys `symmetry_stability_std` and `contrast_stability_std` from
  [`run_pattern_suite`](../Publication_Study/vbb_study/vbb_discrete.py).

### Threshold polygon metrics

Symbols: `A_th,N`, `U_vertex-edge`.

At the peak plane, the discrete-beam material proxy thresholds the plane
fluence. The area is

`A_th,N = count[F(x,y) >= F_th,N] dx dy`.

The vertex-edge uniformity proxy divides the threshold mask into `N` angular
sectors, computes the sector mean fluence, and reports

`U_vertex-edge = 1 / [1 + std(sector means)/mean(sector means)]`.

Implementation:

- Metric keys `threshold_area_um2`, `vertex_edge_fluence_uniformity`, and
  `sector_fluence_J_cm2` from
  [`threshold_polygon_metrics`](../Publication_Study/vbb_study/vbb_discrete.py).

### Continuous-N Bessel limit

Symbol: `epsilon_N`.

For increasing `N`, I compare the normalized discrete intensity to the
continuous `J_0(k_r r)^2` Bessel-Gauss radial target:

`epsilon_N = rms(I_N_norm - I_J0_norm) / rms(I_J0_norm)`.

The notebook uses this as a trend check; it should decrease as the finite set
fills the cone more densely.

Implementation:

- Metric key `continuous_N_bessel_l2_error` from
  [`continuous_limit_error`](../Publication_Study/vbb_study/vbb_discrete.py).

## Localized Polygonal Vortex-Ring Metrics

These metrics are used by
[`vbb_polygonal`](../Publication_Study/vbb_study/vbb_polygonal.py). The field is
built from a continuous angular spectrum on the Bessel k-ring, not from a finite
set of plane-wave deltas. For a hexagonal vortex ring the SLM phase is

`phi_SLM(r,phi) = phi_axicon(r) + l phi + Theta_hex(phi)`.

The target contour is the regular polygon radius

`r_N(phi) = R_flat / cos(wrap_N(phi-orientation))`,

where `wrap_N` returns the angle relative to the centre of one polygon side in
`[-pi/N, pi/N)`.

Implementation:

- [`PolygonalVortexConfig`](../Publication_Study/vbb_study/vbb_polygonal.py).
- [`polygon_radius`](../Publication_Study/vbb_study/vbb_polygonal.py).
- [`analytic_caustic_phase_table`](../Publication_Study/vbb_study/vbb_polygonal.py).
- [`refined_polygonal_field`](../Publication_Study/vbb_study/vbb_polygonal.py).

### Single-contour localisation

Symbols: `C_count`, `f_largest`, `eta_local`.

I threshold the normalized transverse intensity at `threshold_fraction`
(default 0.35) and count connected components. A localized ring should have one
dominant closed contour:

`C_count = 1` and `f_largest > 0.98`.

The localisation fraction is

`eta_local = sum_{r <= r_surround} I / sum_all I`,

where `r_surround = 1.75 r_corner + 3 w_ring`. This catches the old
kaleidoscope lattice because much of its energy repeats outside the first
surround.

Implementation:

- Metric keys `component_count`, `largest_component_fraction`,
  `single_closed_contour_pass`, `localization_fraction`, and
  `localization_pass` from
  [`polygonal_ring_metrics`](../Publication_Study/vbb_study/vbb_polygonal.py).

### Absence of lattice periodicity

Symbol: `P_lattice`.

I compute the normalized autocorrelation of the transverse intensity and report
the largest off-centre peak outside `2.2 r_corner`:

`P_lattice = max_{rho >= 2.2 r_corner} autocorr(I)(rho)`.

The localized ring passes when this side peak is small; the discrete
kaleidoscope reference fails because it has repeated unit cells.

Implementation:

- Metric keys `lattice_autocorr_side_peak` and
  `no_lattice_periodicity_pass` from
  [`polygonal_ring_metrics`](../Publication_Study/vbb_study/vbb_polygonal.py).

### Dark core and OAM

Symbols: `D_null`, `l_meas`.

The core-null depth is

`D_null = I(0,0) / max_contour I`.

The measured charge is the phase winding around a loop inside the ring:

`l_meas = Delta unwrap[arg E(r_loop,phi)] / 2pi`.

Implementation:

- Metric keys `core_null_depth`, `dark_core_pass`, `phase_winding`,
  `oam_charge_error`, and `oam_pass` from
  [`polygonal_ring_metrics`](../Publication_Study/vbb_study/vbb_polygonal.py).

### Hexagonal ring symmetry and edge/corner fluence

Symbols: `Q_6`, `U_edge`, `F_corner/F_edge`.

I sample the intensity on the requested polygon contour. The order-N contour
fidelity is the same bounded FFT ratio used elsewhere:

`Q_N = A_N / [max_{m != N} A_m + A_N + EPS]`.

The edge uniformity is

`U_edge = 1 / [1 + std(I_contour)/mean(I_contour)]`.

The corner/edge ratio compares mean fluence near corners with mean fluence near
side centres.

Implementation:

- Metric keys `contour_order_fidelity`, `sixfold_ring_pass`,
  `edge_uniformity`, and `corner_to_edge_fluence_ratio` from
  [`polygonal_ring_metrics`](../Publication_Study/vbb_study/vbb_polygonal.py)
  and
  [`material_hex_ring_metrics`](../Publication_Study/vbb_study/vbb_polygonal.py).

### Polygonal-ring z stability

For propagated volumes I compute the same localisation, component-count,
contour-order, and dark-core metrics at each z plane. The useful polygonal zone
is the sampled span over which the single-contour, localisation, dark-core, and
symmetry checks stay within the chosen tolerances. The checkpoint CSV reports
the per-z values directly rather than hiding the degradation point.

Implementation:

- [`propagation_stability`](../Publication_Study/vbb_study/vbb_polygonal.py).

## Polarized Optical-Train Metrics

These metrics are used by
[`vbb_polarized_train`](../Publication_Study/vbb_study/vbb_polarized_train.py).
They belong to the upgraded-bench branch with a real spatially varying
polarization optic and a physical axicon. They are not claims about the current
co-aligned SLM-only Case-1 setup.

### Axicon-exit sixfold contrast

Symbols: `C_6,exit`, `Q_6,exit`.

I sample the transverse intensity on the designed ring radius immediately after
the physical-axicon Fresnel split and before vectorial propagation. The angular
contrast is

`C_6,exit = [P95(I_ring(phi)) - P5(I_ring(phi))] / P95(I_ring(phi))`.

The order-6 fidelity is the Fourier amplitude at angular order six divided by
the total non-DC angular Fourier amplitude:

`Q_6,exit = A_6 / [sum_{m>=1} A_m + EPS]`.

The matched-index mechanism gate compares these metrics for the real axicon and
for `n_axicon = n_medium`. I use the exit-plane value because it isolates the
Fresnel conversion; the full vector propagation can still redistribute a
segmented vector field after the `k.E=0` projection.

Implementation:

- Metric keys `angular_contrast`, `order_fidelity`, and `sixfold_visible` from
  [`sixfold_ring_metrics`](../Publication_Study/vbb_study/vbb_polarized_train.py).
- Decision keys `vanish_ratio`, `order_ratio`, `verdict`, and `default_path`
  from
  [`run_hexagon_mechanism_gate`](../Publication_Study/vbb_study/vbb_polarized_train.py).

### Full-vector propagation checks

Symbols: `epsilon_kE`, `eta_Ez`, `delta_P`.

The vectorial angular-spectrum propagator projects each Fourier component onto
the plane perpendicular to its wave vector. The transversality residual is

`epsilon_kE = rms(kx Ex + ky Ey + kz Ez) / [k rms(|E|)]`.

The longitudinal-field fraction is

`eta_Ez = integral |Ez|^2 dxdy / integral (|Ex|^2 + |Ey|^2 + |Ez|^2) dxdy`.

The free-space power drift is

`delta_P = [max_z P(z) - min_z P(z)] / P(0)`.

I band-limit to propagating spatial frequencies before this projection because
evanescent components from sharp sector boundaries are not transported by the
real axicon/objective train and would make a free-space conservation check
meaningless.

Implementation:

- Metric keys `k_dot_e_rms`, `ez_power_fraction`, `power_drift_rel`,
  `propagated_angular_contrast`, and `propagated_order_fidelity` from
  [`vector_angular_spectrum_propagate`](../Publication_Study/vbb_study/vbb_polarized_train.py)
  and
  [`run_polarized_train`](../Publication_Study/vbb_study/vbb_polarized_train.py).

### Physical-axicon Fresnel split

Symbols: `T_p`, `T_s`, `C_F`.

The physical axicon decomposes the local transverse field into radial/p-like
and azimuthal/s-like components and applies electric-field transmission
coefficients `T_p` and `T_s`. I report the relative amplitude contrast as

`C_F = | |T_p| - |T_s| | / [0.5(|T_p| + |T_s|) + EPS]`.

When `n_axicon = n_medium`, both coefficients are exactly one by construction;
that is the diagnostic switch that removes the s/p Fresnel mechanism.

Implementation:

- Metric keys `tp_abs`, `ts_abs`, and `fresnel_amplitude_contrast` from
  [`physical_axicon_vector_field`](../Publication_Study/vbb_study/vbb_polarized_train.py).

## Engine Metric Key Glossary

Every key below is currently emitted by `bt.run_case(...)[ "metrics" ]`.

| Key | Meaning | Formula or source | Implementation |
| --- | --- | --- | --- |
| `NA` | Objective numerical aperture | `config.objective.NA` | [run_case](../Publication_Study/bessel_twin_core.py:1821) |
| `beam_radius_on_slm_mm` | Gaussian beam radius at SLM | `laser.beam_radius_on_slm_m/mm` | [run_case](../Publication_Study/bessel_twin_core.py:1821) |
| `bessel_zone_um` | Canonical axial zone length | `zone_end_um-zone_start_um` from FWHM of `peak(z)` | [bessel_zone_metrics](../Publication_Study/bessel_twin_core.py:1473) |
| `bessel_region_um` | Stricter stable Bessel region | Contiguous region where peak trace, fixed bucket power, and radius-stability criteria all hold | [bessel_region_metrics](../Publication_Study/bessel_twin_core.py) |
| `bessel_region_start_um` | Start of stable Bessel region | First sampled z in the contiguous stable-region mask | [bessel_region_metrics](../Publication_Study/bessel_twin_core.py) |
| `bessel_region_end_um` | End of stable Bessel region | Last sampled z in the contiguous stable-region mask | [bessel_region_metrics](../Publication_Study/bessel_twin_core.py) |
| `feature_power_zone_um` | Ring/core fixed-bucket power zone | Contiguous span where fixed bucket power is at least 50% of max | [bessel_region_metrics](../Publication_Study/bessel_twin_core.py) |
| `radius_stability_zone_um` | Radius-stability span | Contiguous span where ring/core radius drift is within 15% | [bessel_region_metrics](../Publication_Study/bessel_twin_core.py) |
| `blaze_period_px` | Carrier blaze period | `config.slm.blaze_period_px` | [run_case](../Publication_Study/bessel_twin_core.py:1821) |
| `case_id` | Case label | `case_id` argument | [run_case](../Publication_Study/bessel_twin_core.py:1821) |
| `core_or_ring_peak_fluence_J_cm2` | Peak fluence in core or annulus | `max F` inside core mask for `l=0`, annular HWHM mask for `l>0` | [fluence_metrics](../Publication_Study/bessel_twin_core.py:1536) |
| `core_radius_um` | Core HWHM radius or vortex inner half-max boundary | `core_radius_m/um`; HWHM for `l=0`, `r_half_inner` for `l>0` | [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) |
| `device_downsample` | Device-grid downsample factor | `config.grid.device_downsample` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `device_grid_label` | Device-grid status | `"exact"` if downsample is 1 else `"downsampled"` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `effective_pulses` | Effective pulses for incubation | Scan: `rep_rate*feature_width/scan_speed`; static: `n_static_pulses`; clipped at 1 | [modification_proxy_metrics](../Publication_Study/bessel_twin_core.py:1566) |
| `ell` | Topological charge | `design.ell` | [extract_vortex_safe_metrics](../Publication_Study/bessel_twin_core.py:1596) |
| `feature_diameter_um` | Diameter of measured feature radius | Current code: `2*feature_radius_m/um` | [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) |
| `fill_factor` | SLM fill factor | `config.slm.fill_factor` | [run_case](../Publication_Study/bessel_twin_core.py:1821) |
| `first_order_selected_fraction` | Fourier power retained in selected diffraction order | `sum(|A_selected|^2)/sum(|A|^2)`; ideal path is 1 | [isolate_first_order](../Publication_Study/bessel_twin_core.py:777) |
| `focal_dx_um` | Focal-plane pixel size estimate | `lambda0*f_eff/(N*pupil_dx)/um` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `focal_kt_nyquist_over_kr` | Focal transverse-frequency margin | `(pi/focal_dx)/k_r` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `focal_samples_per_radial_period` | Samples per Bessel radial period | `(2*pi/k_r)/focal_dx` | [sampling_report](../Publication_Study/bessel_twin_core.py) |
| `focal_sampling_label` | Focal sampling QA | `"pass"` if margin `>1.5`, else `"marginal"` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `axial_dz_um` | Axial sample spacing | Median spacing of the generated axial scan | [sampling_report](../Publication_Study/bessel_twin_core.py) |
| `axial_scan_end_um` | End of default axial scan | Last z from `axial_scan_values` | [sampling_report](../Publication_Study/bessel_twin_core.py) |
| `axial_sampling_label` | Axial sampling QA | Marginal when dz is coarse relative to requested target length | [sampling_report](../Publication_Study/bessel_twin_core.py) |
| `gamma_slm_deg` | Holographic axicon angle | `atan(k_r,slm/[k0(n_axicon-n_holo)])` in degrees | [compute_design_from_targets](../Publication_Study/bessel_twin_core.py:457) |
| `hardware_reachable` | Lab feasibility boolean | Energy, charge, NA, depth, length, diameter, and laser-limit guard | [_hardware_reachable](../Publication_Study/bessel_twin_core.py:1807) |
| `incubated_threshold_J_cm2` | Multi-pulse threshold proxy | `F_th,1*N_eff^(S-1)` | [MaterialConfig](../Publication_Study/bessel_twin_core.py:141) |
| `k_medium_m_inv` | Medium wavenumber | `k0*n_medium` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `kr_sample_m_inv` | Sample transverse wavevector | `2*2.405/D_target` in current inverse design | [compute_design_from_targets](../Publication_Study/bessel_twin_core.py:457) |
| `line_proxy_threshold_area_um2` | XZ area above line proxy threshold | `count(F_line>=F_th)*dx*dz/um^2` | [modification_proxy_metrics](../Publication_Study/bessel_twin_core.py:1566) |
| `line_proxy_threshold_length_um` | Axial span above line proxy threshold | `max(z_mask)-min(z_mask)` in um | [modification_proxy_metrics](../Publication_Study/bessel_twin_core.py:1566) |
| `line_proxy_threshold_width_um` | Transverse span above line proxy threshold | `max(x_mask)-min(x_mask)` in um | [modification_proxy_metrics](../Publication_Study/bessel_twin_core.py:1566) |
| `magnification_to_sample` | SLM-to-sample radial scale | `w0_sample/beam_radius_on_slm` | [compute_design_from_targets](../Publication_Study/bessel_twin_core.py:457) |
| `material` | Material label | `config.material.name` | [run_case](../Publication_Study/bessel_twin_core.py:1821) |
| `onaxis_to_peak_ratio` | On-axis peak relative to transverse peak trace | `max_z I(0,0,z)/(max_z max_xy I+EPS)` | [extract_vortex_safe_metrics](../Publication_Study/bessel_twin_core.py:1596) |
| `output_dx_at_peak_um` | Output-grid pixel size at peak plane | `output_dx_m[peak_index]/um` | [extract_vortex_safe_metrics](../Publication_Study/bessel_twin_core.py:1596) |
| `output_dx_max_um` | Maximum output-grid pixel size | `nanmax(output_dx_m)/um` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `output_dx_min_um` | Minimum output-grid pixel size | `nanmin(output_dx_m)/um` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `path` | Simulation path | `"ideal"` or `"realistic"` run argument | [run_case](../Publication_Study/bessel_twin_core.py:1821) |
| `peak_fluence_J_cm2` | Maximum plane fluence | `max F(x,y)` at selected peak plane | [fluence_metrics](../Publication_Study/bessel_twin_core.py:1536) |
| `peak_in_plane` | Maximum axial peak-in-plane value | `max_z max_xy I(x,y,z)` | [extract_vortex_safe_metrics](../Publication_Study/bessel_twin_core.py:1596) |
| `peak_onaxis` | Maximum on-axis axial intensity | `max_z I(0,0,z)` | [extract_vortex_safe_metrics](../Publication_Study/bessel_twin_core.py:1596) |
| `phase_bits` | SLM phase quantization bits | `config.slm.phase_bits` | [run_case](../Publication_Study/bessel_twin_core.py:1821) |
| `phase_frequency_lpmm` | Hologram radial plus carrier frequency | `(abs(k_r,slm)/(2*pi)+carrier)/1e3` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `phase_sampling_label` | SLM phase sampling QA | fail if phase frequency exceeds Nyquist, marginal if >80% | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `plane_fluence_integral_J` | Energy reconstructed from plane fluence | `sum(F)*1e4*dx^2`; should equal sample pulse energy | [fluence_metrics](../Publication_Study/bessel_twin_core.py:1536) |
| `propagation_method` | Propagator used | `config.propagation.method` or volume method | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `propagation_power_drift_fraction` | Relative power drift over z | `(max P(z)-min P(z))/(mean P(z)+EPS)` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `pulse_energy_at_sample_uJ` | Pulse energy after throughput | `EnergyBudget.pulse_energy_at_sample_J/uJ` | [EnergyBudget](../Publication_Study/bessel_twin_core.py:179) |
| `pupil_N` | Propagation grid size | `config.grid.N` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `pupil_dx_um` | Device/pupil sampling pitch | `slm.pixel_pitch_m*device_downsample/um` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `pupil_nyquist_lpmm` | Pupil Nyquist frequency | `1/(2*pupil_dx)/1e3` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `pupil_window_mm` | Pupil simulation window | `N*pupil_dx/mm` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `qa_status` | Overall sampling QA | fail if any fail; marginal if any marginal or downsampled; else pass | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `ring_radius_um` | Measured vortex ring radius | `ring_radius_m/um` from radial peak at selected plane; 0 for `l=0` | [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) |
| `ring_width_um` | Measured annular FWHM width | `(r_half_outer_m-r_half_inner_m)/um` | [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) |
| `sas_bandlimit_retained_fraction_min` | Minimum SAS bandlimit support fraction | `min(count(W)/W.size)` over SAS planes | [scalable_angular_spectrum_propagate](../Publication_Study/bessel_twin_core.py:1035) |
| `sas_output_magnification_at_peak` | SAS output-grid scale at peak | `output_magnification[peak_index]` | [extract_vortex_safe_metrics](../Publication_Study/bessel_twin_core.py:1596) |
| `sas_retained_power_fraction_at_peak` | Cropped-window SAS retained power at peak | `retained_power_fraction[peak_index]` | [extract_vortex_safe_metrics](../Publication_Study/bessel_twin_core.py:1596) |
| `sas_retained_power_fraction_mean` | Mean retained SAS power fraction | `mean(retained_power_fraction)` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `sas_retained_power_fraction_min` | Minimum retained SAS power fraction | `min(retained_power_fraction)` | [sampling_report](../Publication_Study/bessel_twin_core.py:1653) |
| `sas_z_limit_min_um` | Minimum SAS reference z-limit | `min(z_limit_m)/um` over SAS planes | [sas_validity_report](../Publication_Study/bessel_twin_core.py:995) |
| `sas_z_over_limit_max` | Worst SAS distance/limit ratio | `max(abs(z)/z_limit)` over SAS planes | [sas_validity_report](../Publication_Study/bessel_twin_core.py:995) |
| `side_lobe_peak_fluence_J_cm2` | Peak fluence outside exclusion radius | `max F` where `R>=f_excl*r_feature` | [fluence_metrics](../Publication_Study/bessel_twin_core.py:1536) |
| `side_to_core_peak_ratio` | Side-lobe peak divided by core/ring peak | `side_lobe_peak_fluence/(core_or_ring_peak_fluence+EPS)` | [fluence_metrics](../Publication_Study/bessel_twin_core.py:1536) |
| `study` | Study label | `"single_case"` in `run_case`, overridden by sweep helpers | [run_case](../Publication_Study/bessel_twin_core.py:1821) |
| `target_bessel_length_um` | Requested Bessel length | `design.target_bessel_length_m/um` | [compute_design_from_targets](../Publication_Study/bessel_twin_core.py:457) |
| `target_core_diameter_um` | Requested equivalent core diameter | `design.target_core_diameter_m/um` | [compute_design_from_targets](../Publication_Study/bessel_twin_core.py:457) |
| `write_depth_um` | Material interface/write depth | `config.material.write_depth_m/um` | [run_case](../Publication_Study/bessel_twin_core.py:1821) |
| `zone_capped` | Zone touches axial scan boundary | `True` if FWHM segment reaches first or last z sample | [bessel_zone_metrics](../Publication_Study/bessel_twin_core.py:1473) |
| `zone_end_um` | End of canonical Bessel zone | Interpolated high-z half-max crossing | [bessel_zone_metrics](../Publication_Study/bessel_twin_core.py:1473) |
| `zone_start_um` | Start of canonical Bessel zone | Interpolated low-z half-max crossing | [bessel_zone_metrics](../Publication_Study/bessel_twin_core.py:1473) |

## Radial Metric Keys

`extract_radial_metrics(...)` also returns arrays used by plots and Stage 2
metrics:

| Key | Meaning | Formula/source | Implementation |
| --- | --- | --- | --- |
| `r_profile_m` | Radial bin centers | Mean radius of radial bins | [radial_profile](../Publication_Study/bessel_twin_core.py:1395) |
| `radial_profile_norm` | Normalized radial profile | `Ibar(r)/max Ibar` | [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) |
| `radial_profile_smooth` | Smoothed normalized radial profile | Gaussian-filtered normalized profile when SciPy is available | [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) |
| `feature_radius_m` | Current feature radius | `2.405/k_r` for `l=0`; `r_ring` for `l>0` | [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) |
| `ring_radius_m` | Vortex ring radius | `0` for `l=0`; radial peak for `l>0` | [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) |
| `core_radius_m` | Core HWHM radius or vortex inner half-max boundary | HWHM for `l=0`, `r_half_inner_m` for `l>0` | [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) |
| `diameter_m` | Feature diameter | `2*feature_radius_m` | [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) |
| `ring_width_m` | Ring or central-lobe FWHM width | `r_half_outer_m-r_half_inner_m` | [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) |
| `r_half_inner_m` | Inner half-max radius | First lower-radius crossing below half peak | [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) |
| `r_half_outer_m` | Outer half-max radius | First higher-radius crossing below half peak | [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417) |

## TODO(Stage 2): Code/Glossary Reconciliation

- Expose the design first-zero radius (`2.405/k_r`) as an explicit reported key
  when needed, instead of overloading `core_radius_m`.
- Thread the new per-z ring radius, ring width, ring power, encircled energy,
  and dark-core contrast arrays into the publication tables/figures.
- Add canonical fixed-annulus ring power and ring energy metrics. Keep local
  annular power as a separate morphology quantity.
- Rename or alias `side_to_core_peak_ratio` to
  `side_lobe_to_feature_peak_ratio` because the denominator is a ring for
  vortex beams.
- Add central-bucket dark-core contrast instead of relying only on
  `onaxis_to_peak_ratio`.
- Make the private resampler used by the SAS validation notebook public or move
  it into `vbb_study.vbb_validation`.
- Keep `line_fluence_proxy_xz` visibly labelled as a proxy everywhere; do not
  call it deposited energy or absolute modification volume.
- Add unit tests for every derived metric before changing notebook figures.
