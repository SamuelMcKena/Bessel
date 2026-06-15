# 00 Theory

This note is the physics spine of the study. I write it from the ideal field
outward to the lab hologram because that is also how the code should be read:
first define the Bessel-Gauss target, then ask what SLM phase and propagation
model produce it, then decide which observables are honest for vortex beams.

Primary paper reference: Baliyan and Nishchal, Journal of Optics 25, 095702
(2023), DOI `10.1088/2040-8986/ace919`.

## 1. The Durnin Ideal: A Cone Of Plane Waves

Durnin's non-diffracting Bessel beam starts from a monochromatic scalar field
whose transverse spatial spectrum lies on a ring. Each plane-wave component has
the same transverse wavevector magnitude `k_r` and longitudinal component
`k_z`, so

`k^2 = k_r^2 + k_z^2`, with `k = 2*pi*n/lambda0`.

The inverse transform of a perfect spectral ring is a Bessel function:

`E_l(r, phi, z) = A J_l(k_r r) exp(i l phi) exp(i k_z z)`.

The price of perfect non-diffraction is infinite energy. The study therefore
uses a finite-aperture Bessel-Gauss beam: I keep the Bessel phase and radial
structure, but multiply by a Gaussian aperture. The implementation entry point
is [build_sample_field_ideal](../Publication_Study/bessel_twin_core.py:1295), which constructs
the sample-plane scalar field used by the ideal path.

## 2. Scalar Bessel-Gauss Field, Paper Eq. 1

Baliyan and Nishchal's scalar Bessel-Gauss mode is, up to normalization,

`E_l(r, phi, z) proportional J_l(k_r r) exp(i k_z z) exp(i l phi) exp(-r^2/w0^2)`.

The order `l` is the topological charge. The phase factor `exp(i l phi)` gives
an azimuthal phase winding of `2*pi*l`; for `l != 0` the origin is a phase
singularity and the on-axis intensity is not a meaningful "core peak".

Implemented in:

- [build_sample_field_ideal](../Publication_Study/bessel_twin_core.py:1295): constructs
  `J_l(k_r r) exp(i l phi) exp(-r^2/w0^2)` at the sample.
- [compute_design_from_targets](../Publication_Study/bessel_twin_core.py:457): converts target
  core diameter and Bessel length into `k_r`, `w0`, and SLM cone angle.
- [scalar_bessel.bessel_gauss_field](../Publication_Study/vbb_study/equations/scalar_bessel.py:54):
  the compact formula-level implementation of paper eq. 1.

Current inverse design sets

`k_r = 2*2.405/D_target`

so the `l=0` first-zero diameter is `D_target`. For vortex beams this is an
equivalent `l=0` design diameter, while the annular peak radius is set by the
first extremum of `J_l`.

![Normalised Bessel radial profiles](assets/00_theory_bessel_radial_profiles.png)

The dashed vertical lines mark the first radial-intensity maxima for `l>0`,
which occur where `J_l'(rho)=0`; the dotted line marks the first zero of `J_0`
at `rho approximately 2.405`.

## 3. Axicon Transmission And Cone Angle, Paper Eq. 3

A physical axicon gives a radius-dependent phase delay. In the holographic SLM
version, the scalar axicon transmission is written in the paper as

`t(r) = exp[-i k (n_a - 1) r tan(gamma)]`.

The transverse wavevector is therefore approximately

`k_r = k (n_a - n_m) tan(gamma)`, and for small angles
`sin(theta) approximately (n_a - n_m) gamma approximately k_r/k`.

Implemented in:

- [compute_kr](../Publication_Study/bessel_twin_core.py:451): returns
  `k0*(n_axicon - n_medium)*tan(gamma)`.
- [compute_design_from_targets](../Publication_Study/bessel_twin_core.py:457): solves the inverse
  problem by choosing an SLM cone angle `gamma_slm` that maps the desired
  sample `k_r` through the optical magnification.
- [scalar_bessel.transverse_wavevector_from_axicon](../Publication_Study/vbb_study/equations/scalar_bessel.py:30):
  the formula-level axicon-to-`k_r` relation.

The code uses `k0 = 2*pi/lambda0` in the hologram phase and `k_medium =
n_material*k0` in the sample design. That split is intentional: the SLM phase is
encoded in the hologram medium, while the sample Bessel cone propagates in the
material.

## 4. Combined Axicon Plus SPP Hologram, Paper Eqs. 2 And 6

The SLM encodes a wrapped phase `beta(x, y)`. Paper Eq. 2 treats the hologram as
`H = exp[i beta(x, y)]`. For the combined axicon and spiral phase plate, paper
Eq. 6 is

`t(r, phi) = exp[-i k (n_a - 1) r tan(gamma)] exp(i l phi)`.

In this study the continuous phase is therefore

`beta(r, phi) = -k0 (n_a - n_holo) r tan(gamma_slm) + l phi + carrier + correction`.

Implemented in:

- [_continuous_phase](../Publication_Study/bessel_twin_core.py:616): builds the axicon, SPP,
  optional carrier blaze, and optional interface correction phase.
- [render_device_hologram](../Publication_Study/bessel_twin_core.py:651): wraps and quantizes
  the phase for device-style grayscale output.
- [build_realistic_slm_field](../Publication_Study/bessel_twin_core.py:728): applies active
  aperture, fill factor, quantization, and Gaussian illumination before first
  order isolation.
- [holography.combined_axicon_spp_phase_rad](../Publication_Study/vbb_study/equations/holography.py:47):
  the categorized formula implementation of the eq. 6 phase.

The carrier blaze is not part of the ideal Baliyan formula; it is a lab
selection tool for separating diffraction orders.

## 5. Propagation: Angular Spectrum, Fresnel Limit, BL-ASM, And SAS

Once a complex field `U(x, y, 0)` is defined, free-space or homogeneous-medium
propagation follows from the angular spectrum:

`A(fx, fy, 0) = FFT{U(x, y, 0)}`,

`A(fx, fy, z) = A(fx, fy, 0) exp[i k_z z]`,

where

`k_z = sqrt(k^2 - (2*pi*fx)^2 - (2*pi*fy)^2)`.

For paraxial propagation the square root can be expanded to the Fresnel phase,
but the Bessel cone and finite sampling make the full angular-spectrum form the
cleaner default. The code uses a band-limited angular spectrum method because a
finite FFT grid otherwise aliases high-angle components after propagation.

Implemented in:

- [angular_spectrum_propagate_bl](../Publication_Study/bessel_twin_core.py:914): one BL-ASM
  propagation step.
- [make_bl_asm_propagator](../Publication_Study/bessel_twin_core.py:931): caches the input FFT
  for repeated z planes.
- [bandlimit_mask_matsushima](../Publication_Study/bessel_twin_core.py:899): applies the
  Matsushima-Shimobaba rectangular transfer-function bandlimit.
- [propagate_volume](../Publication_Study/bessel_twin_core.py:1199): builds XY and XZ diagnostics
  through an axial stack.

BL-ASM keeps the same transverse sampling at every plane. That is convenient
for near-focus comparisons but becomes restrictive when the propagated field
expands or when a scaled output grid is more faithful. The SAS path uses a
scaled-output angular-spectrum method and reports its z-limit and output
sampling.

Implemented in:

- [sas_validity_report](../Publication_Study/bessel_twin_core.py:995): reports output sampling,
  z-limit, margin, and validity.
- [scalable_angular_spectrum_propagate](../Publication_Study/bessel_twin_core.py:1035): NumPy SAS
  propagation with optional precompensation bandlimit and scaled output grid.

## 6. Non-Diffracting Length, Paper Eq. 5

A finite Bessel-Gauss beam remains approximately Bessel-like until the conical
rays supported by the aperture run out. Paper Eq. 5 gives

`z_max = w0 / (k_r/k) = k w0 / k_r = 2*pi*n*w0/(lambda0 k_r)`.

Implemented in:

- [analytic_references](../Publication_Study/bessel_twin_core.py:500): reports
  `zmax_baliyan_um`.
- [compute_design_from_targets](../Publication_Study/bessel_twin_core.py:457): rearranges this
  relation to choose `w0_sample = L_target*k_r/k_medium`.
- [scalar_bessel.non_diffracting_length_m](../Publication_Study/vbb_study/equations/scalar_bessel.py:134):
  the compact eq. 5 implementation used for future cross-checks.

This `z_max` is a design reference, not the measured Bessel zone. The measured
zone in this study is defined from simulated axial observables in
[docs/01_conventions.md](01_conventions.md).

## 7. Ring Radius And The First Zero Of `J_l'`

For `l>0`, the central point is dark and the physically relevant feature is the
main annulus. The azimuthally averaged intensity is approximately

`I_l(r) proportional J_l(k_r r)^2 exp(-2 r^2/w0^2)`.

Ignoring the slowly varying Gaussian envelope near the first ring, extrema of
the Bessel part occur where

`d[J_l(rho)^2]/d rho = 2 J_l(rho) J_l'(rho) = 0`.

The main ring peak is the first nonzero extremum, so

`r_ring approximately alpha_l,1 / k_r`,

where `alpha_l,1` is the first zero of `J_l'`. The current code uses this
analytic value for design references and uses the simulated azimuthal average
for measured metrics.

Implemented in:

- [compute_design_from_targets](../Publication_Study/bessel_twin_core.py:457): stores
  `vortex_main_ring_radius_m` from `scipy.special.jnp_zeros`.
- [extract_radial_metrics](../Publication_Study/bessel_twin_core.py:1417): measures the ring from
  the simulated radial profile at the selected plane.
- [scalar_bessel.ring_radius_from_jprime_zero_m](../Publication_Study/vbb_study/equations/scalar_bessel.py:111):
  the formula helper for the first-`J_l'` ring reference.

## 8. OAM And Topological Charge

The phase `exp(i l phi)` means a loop around the origin accumulates phase
`2*pi*l`. In scalar optics that is the orbital angular momentum/topological
charge of the vortex mode. In the simulations, `ell` enters at two places:

- The sample field phase and Bessel order in
  [build_sample_field_ideal](../Publication_Study/bessel_twin_core.py:1295).
- The SPP term in [_continuous_phase](../Publication_Study/bessel_twin_core.py:616).

The sign of `ell` reverses the phase winding. Most scalar intensity metrics
depend on `abs(ell)`, while phase and vector observables retain the sign.

## 9. Forward Reference: Scalar To Vector Beams

Baliyan and Nishchal construct vector modes by combining two scalar components
with controlled phase and polarization transformations. The active study path
now uses [vbb_vector](../Publication_Study/vbb_study/vbb_vector.py:1) for the
Jones pipeline and [vector_jones](../Publication_Study/vbb_study/equations/vector_jones.py:1)
for the formula-level matrices and Stokes relations.

The convention note records the corrected Stokes ellipse relations:
`tan(2 psi)=S2/S1` for orientation and `sin(2 chi)=S3/S0` for ellipticity. The
paper's printed `sin(2 psi)=S3/S0` is treated as a notation error, not a formula
to implement.
