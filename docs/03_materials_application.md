# Stage 7 Materials-Application Proxy

This document records the simulation-side material proxy used by
[`vbb_study.vbb_materials`](../Publication_Study/vbb_study/vbb_materials.py). I am deliberately
keeping the language modest: these numbers predict where a scalar fluence model
crosses a planning threshold. They are not a calibrated ablation, melt, void, or
refractive-index-change law for Cr:ZnSe, fused silica, or any other material.

## Energy Budget

The input pulse energy is propagated through the same multiplicative budget used
by the publication diagnostics:

`E_sample = E_in T_preSLM R_SLM eta_1 T_relay T_focus T_surface T_user`.

Implementation:

- [`EnergyBudget.pulse_energy_at_sample_J`](../Publication_Study/bessel_twin_core.py:207) is the
  source of truth for `E_sample`.
- [`energy_budget_dataframe`](../Publication_Study/publication_diagnostics.py:217)
  expands the same factors into a per-stage table for notebooks and CSV output.
- [`build_shortlist_design_table`](../Publication_Study/vbb_study/vbb_materials.py) records both
  `input_energy_uJ` and `pulse_energy_at_sample_uJ` so every feature metric can
  be traced back to an energy assumption.

## Plane Fluence

For one simulated transverse plane with non-negative scalar intensity `I(x,y)`,
I normalize the plane to the pulse energy at the sample:

`F(x,y) = E_sample max(I,0) / [sum_xy max(I,0) dx dy] / 10^4`.

`F` is in `J/cm^2`; the `10^4` converts `J/m^2` to `J/cm^2`.

Implementation:

- [`vbb_materials.fluence_from_intensity`](../Publication_Study/vbb_study/vbb_materials.py).
- Legacy-compatible implementation:
  [`bt.fluence_from_intensity`](../Publication_Study/bessel_twin_core.py:1513).

For Stage 7 axial threshold geometry, I apply the same two-dimensional
normalization to every propagated z plane:

`F_z(x,y) = E_sample max(I_z,0) / [sum_xy max(I_z,0) dx dy] / 10^4`.

The XZ threshold figure then shows the `y=0` centerline of this plane-normalized
stack. I use this instead of the older line proxy when comparing to a material
threshold, because it has the same units and normalization as the XY threshold
contour.

## Incubated Threshold

The current planning threshold uses a power-law incubation proxy:

`N_eff = rep_rate * feature_width / scan_speed` for scan writing,

`N_eff = n_static_pulses` for static exposure,

`F_th,N = F_th,1 N_eff^(S - 1)`,

where `F_th,1` is the single-pulse threshold and `S` is the incubation exponent.

Implementation:

- [`MaterialConfig.effective_pulses`](../Publication_Study/bessel_twin_core.py:169).
- [`MaterialConfig.incubated_threshold_J_cm2`](../Publication_Study/bessel_twin_core.py:174).
- [`vbb_materials.incubated_threshold_J_cm2`](../Publication_Study/vbb_study/vbb_materials.py).

Default values are planning placeholders until measured calibration exists.

## Feature Geometry

### XY threshold contour

The modified transverse region is the set

`M_xy = {(x,y): F(x,y) >= F_th,N}`.

From that mask I report:

- `xy_threshold_area_um2`: `count(M_xy) dx^2 / um^2`.
- `xy_threshold_equivalent_diameter_um`: `2 sqrt(area/pi) / um`.
- `xy_threshold_min_radius_um`, `xy_threshold_max_radius_um`: radial bounds of
  the thresholded pixels.

For `ell > 0`, I also measure the annular feature from the azimuthally averaged
fluence profile. The inner and outer wall radii are the local threshold
crossings around the expected Bessel ring, and

`annular_wall_thickness_um = (r_outer - r_inner) / um`,

`annular_modified_ring_radius_um = (r_outer + r_inner) / (2 um)`.

### Azimuthal ring uniformity

For the thresholded ring band, I split the annulus into angular sectors and
compute the coefficient of variation of sector-mean fluence:

`CV_phi = std_phi(mean F_sector) / mean_phi(mean F_sector)`.

The bounded uniformity score is

`azimuthal_uniformity = 1 / (1 + CV_phi)`.

A value near 1 means the simulated annulus is azimuthally even; lower values
flag petal-like or hardware-induced modulation.

### Axial extent and Bessel-zone comparison

The above-threshold axial feature is measured from the centerline XZ slice of
the plane-normalized fluence stack:

`M_xz = {(x,z): F_z(x,y=0) >= F_th,N}`.

I report:

- `xz_threshold_length_um`: axial span of `M_xz`.
- `xz_threshold_width_um`: transverse span of `M_xz`.
- `xz_threshold_area_um2`: mask area in the displayed XZ plane.
- `written_feature_to_bessel_zone_ratio`: `xz_threshold_length_um /
  bessel_zone_um`, where `bessel_zone_um` remains the Stage 1 FWHM
  peak-in-plane Bessel zone.

If the ratio is greater than one, I read it as “the fluence threshold is easier
to satisfy than the stricter optical Bessel-zone definition,” not as proof of a
uniform material feature.

### TGV taper proxy

For each z column in `M_xz`, I take the largest absolute transverse coordinate
above threshold:

`r_feature(z) = max |x| where F_z(x,0) >= F_th,N`.

The through-feature taper proxy is

`tgv_taper_fraction = [max_z r_feature(z) - min_z r_feature(z)] /
mean_z r_feature(z)`.

This is a one-dimensional centerline proxy. A real TGV model would need
calibrated absorption, incubation, plasma shielding, heat accumulation, and
possibly vectorial focal fields.

### Symmetric weld/modification uniformity

For scalar Stage 7 tables I use two symmetry signals:

- `azimuthal_uniformity` for ring-like depressed-cladding cases.
- `tgv_taper_fraction` for through-feature radial stability.

Stage 5 vector metrics should be checked alongside these numbers before making
claims about polarization-sensitive writing.

## Design Table

[`build_shortlist_design_table`](../Publication_Study/vbb_study/vbb_materials.py) simulates each
shortlist target, records the optical design, adds feature-geometry proxies, and
keeps the existing hardware feasibility fields:

- `gamma_slm_deg`, `input_energy_uJ`, and `pulse_energy_at_sample_uJ`.
- `ring_radius_um`, `ring_width_um`, and `bessel_zone_um`.
- `xy_threshold_equivalent_diameter_um`, `annular_wall_thickness_um`,
  `xz_threshold_length_um`, `tgv_taper_fraction`, and
  `azimuthal_uniformity`.
- `hardware_reachable` and `qa_status`.

The table also includes blank calibration columns:

- `measured_feature_diameter_um`.
- `measured_feature_length_um`.
- `measured_ring_wall_thickness_um`.
- `measured_uniformity_note`.
- `microscope_image_path`.

Those blanks are intentional. They are where measured microscopy or profilometry
data should be joined later, so we do not accidentally present an uncalibrated
simulation proxy as a material law.

## Legacy Line Proxy

The older helper
[`line_fluence_proxy_xz`](../Publication_Study/bessel_twin_core.py:1521) normalizes each XZ column
with `sum_x I dx`. I keep the equivalent
[`vbb_materials.line_fluence_proxy_xz`](../Publication_Study/vbb_study/vbb_materials.py) for
continuity and labelled trend plots, but I do not use it for the absolute
Stage 7 threshold extent because its magnitude is not comparable to the
two-dimensional `J/cm^2` threshold.
