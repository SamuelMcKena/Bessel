# Plane And Unit Convention

Stage 0.5 makes length-bearing quantities explicit about both unit and plane.
The publication targets remain focused-sample-plane quantities; pre-objective
and free-space hardware quantities remain millimetre-scale quantities.

## Planes

- `surface`: focused air-side sample-surface plane. The Stage-B beam study
  reports its headline core/ring radii, Bessel-zone lengths, profiles, and
  surface fluence in microns on this plane, before any n=2.44 propagation.
- `sample`: in-medium writing plane inside the material. Write depth,
  interface aberration, surface Fresnel loss, material thresholds, and
  through-sample propagation live here.
- `slm`: SLM/device plane. Beam radius on SLM, SLM pixel pitch, and SLM-phase
  spatial frequencies live here.
- `pupil`: objective pupil / pre-objective aperture plane. Objective aperture
  radii and pupil-interface phase maps live here.
- `free_space`: pre-objective propagation hardware, including inter-SLM
  spacing and physical axicon aperture metadata.

The code helper is `Publication_Study/vbb_study/vbb_planes.py`.
`Length(value, unit, plane)` carries the unit and plane next to the number, and
`ObjectiveMap` is the only documented conversion between pre-objective
transverse scales and the focused surface/sample transverse scale.

## ObjectiveMap

`ObjectiveMap.demag` is:

```text
demag = sample-plane transverse size / pre-objective transverse size
```

For the frozen Stage-0 in-sample `fast` Cr:ZnSe case:

```text
target core diameter D = 3.0 um, sample plane
target Bessel length L = 150.0 um, sample plane
lambda0 = 1029 nm
n_sample = 2.44
k_medium = 2*pi*n_sample/lambda0 = 14,898,903.935391827 1/m
k_r_sample = 2*2.405/D = 1,603,333.3333333333 1/m
w0_sample = L*k_r_sample/k_medium = 16.142127034506252 um
w_slm = 2.0 mm
demag = w0_sample/w_slm = 0.008071063517253126
```

The default objective aperture is documented separately from this effective
relay demag:

```text
pupil radius = f_eff * NA / n_immersion
             = 4.0 mm * 0.45 / 1.0
             = 1.8 mm
```

If `RelayConfig.magnification_to_sample` is set, `objective_map_from_config`
uses that value as the real objective/relay demag. Otherwise Stage C derives
the map from the objective and relay metadata:

```text
demag_optics = objective.f_eff_m / relay.effective_relay_f_m
             = 4.0 mm / 495.59763610450985 mm
             = 0.008071063517253126
source       = objective_f_eff_over_effective_relay_f
```

This value is independent of the sample refractive index. Stage B's air value
`0.019693394982097625` was the target-matched waist ratio and is now retained
only as an audit entry:

```text
k_air = 2*pi/lambda0 = 6,106,108.170242552 1/m
k_r_surface = 2*2.405/D = 1,603,333.3333333333 1/m
w0_surface_air = L*k_r_surface/k_air = 39.38678996419525 um
w_slm = 2.0 mm
demag_waist_audit = w0_surface_air/w_slm = 0.019693394982097625
```

The waist audit is useful for inverse-design bookkeeping, but it is not the
ObjectiveMap. The ObjectiveMap label and value now match the optical derivation.

Spatial frequencies convert inversely to lengths:

```text
k_pre = k_sample * demag
k_sample = k_pre / demag
```

## Audited Sites

- `bessel_twin_core.compute_design_from_targets`: replaced the bare
  `w0_sample / beam_radius_on_slm` scale factor and direct `M * kr_sample`
  conversion with `ObjectiveMap.sample_to_pre_spatial_frequency_m_inv`.
- `bessel_twin_core.objective_map_from_config`: added a single entry point for
  config-level pre-objective to sample conversion, including explicit
  `RelayConfig.magnification_to_sample` handling.
- `bessel_twin_core.headline_length_tags` and
  `vbb_planes.headline_lengths`: JSON-friendly plane tags now mark target
  core/zone and `surface_z` as `surface`; write depth remains `sample`; SLM,
  pupil, inter-SLM distance, and physical axicon aperture keep their pre-
  objective planes.
- `bessel_twin_core.config_summary`: now reports `objective_map_demag` and
  `objective_map_source` next to the legacy `magnification_to_sample`.
- Active Python figure helpers in `bessel_twin_core.py`,
  `publication_diagnostics.py`, `interface_correction_diagnosis.py`,
  `run_polygonal_hex_ring_checkpoint.py`, and `Publication_Study/vbb_study/*`
  now label axes with both unit and plane, e.g. `x [um, sample plane]` and
  `x [mm, SLM plane]`.
- Stage-A physical axicon metadata was audited. `inter_slm_z_m` and
  `axicon_aperture_radius_m` remain legacy meter-valued config fields for
  behavior stability, but `headline_lengths` reports them as
  `free_space`/`mm`.
- Stage B adds `vbb_studies.SurfaceField` as the air-side hand-off. The beam
  study is air-only (`medium_before=1.0`) and carries no Cr:ZnSe index or
  interface phase. Stage D implements `vbb_sample_study.run_through_sample` as
  the sample-side consumer: z is measured from the surface inside the medium,
  `n=2.44` is enabled there, and the interface correction is applied as a
  phase-only angular-spectrum correction.
- Stage E adds the full-journey view. Its stitched z-axis is measured from the
  surface: air/focused beam coordinates are negative z, the Cr:ZnSe sample is
  positive z, and the target write depth is reported inside the positive-z
  sample region.
- Stage C fixes the beam-study axial scan. The air scan is no longer
  `surface - span -> surface`; it first makes a coarse axial pass, estimates the
  FWHM plateau, then scans both sides of that measured zone. The default surface
  placement is `zone_center`, so the `SurfaceField` lies inside the plateau and
  is not the endpoint of the scan.

Reference kernels, backup folders, and historical notebooks are not edited in
this stage. Future notebook refreshes should inherit the plane-aware labels from
the active Python plotting helpers.
