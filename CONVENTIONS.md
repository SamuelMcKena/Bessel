# PHAROS + SLM Bessel Twin Conventions

This file is the reconciliation record for the three code lineages now merged
into the root-level `bessel_twin_core.py` toolkit. It is intentionally written
before the new kernel so later code has one clear convention to obey.

## Coordinate, Unit, And FFT Conventions

- SI units are used internally: metres, seconds, joules, hertz, radians.
  Notebook tables and figures display `nm`, `um`, `mm`, `uJ`, and `J/cm^2`.
- Cartesian arrays use NumPy `meshgrid(..., indexing="xy")`; axis 1 is `x`,
  axis 0 is `y`. `origin="lower"` is used for physical plots.
- The optical field convention is scalar complex amplitude `U(x,y)`.
  Intensity-like arrays are `abs(U)**2`.
- Centered FFTs are the only Fourier convention:
  `fft2c(U) = fftshift(fft2(ifftshift(U)))` and
  `ifft2c(A) = fftshift(ifft2(ifftshift(A)))`.
- Frequency grids from `np.fft.fftfreq(N, d=dx)` are in cycles/m.
  Angular spatial frequencies are `kx = 2*pi*FX`, `ky = 2*pi*FY`.
- Positive propagation uses `U(z) = IFFT{FFT[U(0)] * exp(i*kz*z)}`.

## Phase And Axicon Conventions

- A phase-only SLM multiplies the incident field by `exp(i*phi)`.
- Wrapped phases live in `[0, 2*pi)`.
- Quantisation rounds the wrapped phase to `2**bits` levels and wraps the
  level index modulo `2**bits`.
- The shaping phase is
  `phi = -kr*r + ell*theta + blaze + zernike_or_interface_correction`.
- The selected axicon definition is
  `kr = k0 * (n_axicon - n_medium) * tan(gamma)`.
  This keeps the finite-angle tangent form from the legacy and Elite lineages.
- `ell != 0` is vortex-aware: the on-axis intensity is not used as the primary
  writing-zone metric. Peak-in-plane, radial ring, and annular metrics are used.
- The optional modified-Bessel signum mask adds a pi flip where
  `J_abs(ell)(kr*r) < 0`; it is a deliberate option, not the default.

## Propagation Convention

- The one propagation engine is medium-aware band-limited angular spectrum
  propagation following the Matsushima-Shimobaba transfer-function limit unless
  `PropagationConfig.method = "sas"` is selected explicitly.
- Vacuum wavelength is stored as `lambda0`; the medium wavenumber is
  `k = n*k0`, with `k0 = 2*pi/lambda0`.
- `kz = sqrt((n*k0)^2 - kx^2 - ky^2)`. Evanescent terms can be kept as
  decaying complex exponentials or suppressed; the default keeps them stable.
- The older GPT heuristic that scaled a rectangular clip by `N*dx^2/lambda`
  is not used for production propagation. It is superseded by the per-z
  band-limited ASM mask and by explicit QA flags.
- The scalable angular spectrum method uses the medium wavelength
  `lambda0/n`, a fixed pad factor of 2 by default, and reports its native
  scaled output pixel size per propagation distance. Volume XZ traces are
  resampled onto a common central line for comparison, while per-plane SAS
  metadata records the native grid and retained-window power fraction.

## SLM Plane, Relay, Objective, And Sample Plane

- The device hologram is rendered at the physical HOLOEYE-like device grid:
  1920 x 1080 pixels, 8 um pitch, 8-bit phase, 0.93 fill factor by default.
- The realistic simulation path starts from the same phase pattern as the PNG:
  axicon + vortex + optional signum flip + blaze + derived interface correction.
- Device realism is applied before sample propagation: pixel sampling,
  quantisation, fill-factor amplitude mask, active aperture, finite Gaussian
  illumination, and first-order isolation.
- First-order isolation is performed in the SLM Fourier plane around the blaze
  carrier. Re-centering removes the carrier after the selected order is isolated.
- The objective is modelled as an ideal scalar lens by a single FFT from the
  pupil to the focal grid. Focal-plane spacing is
  `dx_f = lambda0 * f_eff / (N * dx_pupil)`.
- The relay magnification from inverse design controls the relationship between
  the sample target and the SLM axicon strength. The high-fidelity path still
  uses the device/pupil field; the fast analytic path is labelled idealised.

## Material And Interface Convention

- Cr:ZnSe is the primary material: default refractive index `n = 2.44` at
  1029-1030 nm for planning. Fused silica remains available as a cross-check.
- The planar air-to-crystal interface aberration is applied in the objective
  pupil as
  `W = k0 * depth * (n2*cos(theta2) - n1*cos(theta1))`, with piston removed.
- `sin(theta1) = NA*rho/n1` for an air objective, and Snell's law gives
  `n1*sin(theta1) = n2*sin(theta2)`.
- SLM pre-correction is the conjugate phase `-W`, added before wrapping and
  quantisation. Low-order Zernike defocus and spherical coefficients are fitted
  reports of this physical phase, not independent tuning knobs.

## Energy, Fluence, And Material Proxy Convention

- The energy budget is preserved from the PHAROS lineage:
  input pulse energy -> pre-SLM transmission -> SLM reflectivity ->
  first-order efficiency -> relay -> focusing -> sample surface -> sample pulse.
- XY fluence metrics are energy-conserving: each plane is normalised so
  `sum(F_xy) * dx * dy = pulse_energy_at_sample`.
- The XZ line fluence is explicitly named `line_fluence_proxy_xz`. It is useful
  for comparing axial trends, but it is not a 3D energy-conserving fluence map.
- Incubation uses the planning law `F_th(N) = F_th(1) * N^(S - 1)`.
- The model is scalar and planning/trend grade. Vectorial high-NA propagation
  and calibrated nonlinear ionisation/material-response models are deferred.

## Reconciled Discrepancies

| Topic | GPT lineage | Elite lineage | Legacy lineage | Chosen convention |
| --- | --- | --- | --- | --- |
| Sample field | Analytic `kr_sample` beam | Device field through lens | Mostly SLM-plane scalar scans | Realistic device-to-sample path is primary; analytic path kept and labelled |
| ASM bandlimit | Heuristic clip scaling | Matsushima-Shimobaba per-z limit | Later v4 used per-z limit | Use medium-aware Matsushima-Shimobaba BL-ASM everywhere |
| Material | Fused silica proxy default | Cr:ZnSe with interface | Mostly air/glass scalar references | Cr:ZnSe default; fused silica cross-check |
| Interface | Not present | Physical air-to-Cr:ZnSe pupil phase | Not central | Physical interface phase plus derived conjugate SLM correction |
| Vortex metrics | Mixed core/side masks | Peak-in-plane and ring | Mature ring and zone metrics | Vortex-aware radial/ring plus peak-in-plane metrics |
| Fill factor | Uniform sqrt(fill) proxy | Binary fill mask | Anti-aliased fill in v4 | Anti-aliased fill mask when sampled; uniform proxy only for summaries |
| Quantisation | Wrapped 8-bit phase | Wrapped device phase | Wrapped `2**bits` phase | Rounded wrapped phase to `2**bits` levels |
| Output layout | Nested toolkit outputs | Notebook local outputs | Notebook-specific figures | Root `outputs/csv`, `outputs/figures`, `outputs/holograms`, `outputs/json` |
| Fluence | XY plus line XZ proxy | Peak planning estimate | Metric/proxy oriented | Energy-conserving XY; XZ line proxy labelled |
| Deferred physics | Material proxy | Hooks stated | Vector/Jones helpers exist | Keep scalar core; leave explicit hooks for material/modes |
