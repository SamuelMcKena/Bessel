# Hexagon Mechanism Diagnostic

This note records the decision gate for the upgraded polarized optical train. I
run the same segmented radial/azimuthal field through the same physical-axicon
model twice: once with the axicon index contrast present, and once with
`n_axicon = n_medium` so the local s/p Fresnel split is removed. The contrast
and order-fidelity values below are measured at the axicon exit, before the
vectorial ASM propagation step; propagation is still run afterward with
`k.E = 0` and `Ez` retained.

## Result

Verdict: **vectorial_fresnel_axicon**.

Default simulation path: **full_vector_jones_fresnel_axicon**.

| case | exit angular contrast | exit order-6 fidelity | propagated angular contrast | core null | k dot E rms | Ez power fraction |
|---|---:|---:|---:|---:|---:|---:|
| index-contrast axicon | 0.105495 | 0.354906 | 0.452867 | 1.34575e-30 | 2.26995e-17 | 0.0157117 |
| matched-index axicon | 0.0067875 | 1.64079e-15 | 0.405777 | 1.49768e-30 | 2.25509e-17 | 0.0158064 |

The matched-index / index-contrast angular-contrast ratio is
**0.0643394**, and the order-fidelity ratio is
**4.62316e-15**.

## Interpretation

Uniform HWP/QWP elements in this simulator are global Jones matrices: they can
prepare a polarization state, but they cannot create azimuthal or sectored
structure. The sectored structure is created only by a spatially varying optic,
either a segmented waveplate or a q-plate/S-waveplate. The physical axicon then
decomposes the field into local p and s components and applies different
Fresnel transmission coefficients.

Because the Fresnel-converted sixfold modulation at the axicon exit collapses
when `n_axicon = n_medium`, I treat the segmented-vector hexagon as a vectorial
Fresnel-axicon effect. The propagated matched-index row still has nonzero
angular redistribution from the segmented vector field and the transverse
projection; I do not use that as permission to simplify the bench model. The
study therefore keeps the full vector Jones plus physical-axicon path, projects
the field so `k.E = 0`, retains `Ez`, and does not replace this branch with a
scalar holographic approximation.

## Guardrail

The co-aligned phase-only SLM-only bench remains the Case-1 model from
`vbb_vector.py`: it cannot create radial/azimuthal or segmented vector beams by
software rotation alone. The upgraded path here becomes reachable only after a
real spatially varying polarization element is present.

## Composable Train Layer

The implementation now also exposes an ordered pipeline API in
`vbb_polarized_train.py`. The elements are explicit dataclasses:
`SLMPhaseElement`, `SLMConjugateElement`, `FreeSpacePropagationElement`,
`LinearPolarizerElement`, `HWPElement`, `QWPElement`,
`SegmentedWaveplateElement`, `QPlateElement`, `PhysicalAxiconElement`, and
`FourierRelayFilterElement`. Ideal and lab-realistic behavior are selected by
the same `realism` flag for the whole train so ideal-vs-lab comparisons use the
same element order and differ only by losses, alignment/retardance errors,
seams, central q-plate defects, finite filters, and finite-efficiency relay
terms.

## Named Presets

The runnable presets are:

- `segmented_vector_hexagon`: input polarizer, six-sector segmented
  radial/azimuthal waveplate by default, physical axicon, then 4f filter.
- `qplate_radial`: input polarizer, q-plate/S-waveplate radial conversion,
  physical axicon, then 4f filter.
- `qplate_azimuthal`: input polarizer, q-plate/S-waveplate azimuthal
  conversion, physical axicon, then 4f filter.
- `scalar_vortex_bessel`: SLM vortex plus axicon phase only, with no
  spatial-polarization element, for the scalar baseline comparison.

All preset parameters live in `PresetTrainConfig`: polarizer angle, q,
sector-pair count or explicit sector fast-axis angles, sector orientation,
axicon index/angle/aperture, Fourier-filter radius, scalar SLM charge and
axicon radial wave-vector, optional two-SLM conjugate prefix, and axicon/4f
ordering.
