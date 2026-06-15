# 04 Actual Lab Vector Case 1

This note records the hardware constraint I now treat as non-negotiable in the
vector stage.

## Confirmed Bench

The current bench has two phase-only SLMs with the same director axis, all fold
mirrors in-plane, and no waveplates. There is no optical element that creates a
second independently shaped polarization axis.

Therefore the lab-realizable vector/SOP class is:

`E = H_shaped(x,y) xhat + V_ref yhat`

where the H component carries the SLM phase program and V is a fixed reference.
The scalar vortex-Bessel program remains fully valid when the shaped component
is cleaned with a polarizer.

The current laboratory vector case is not a claim of full true radial or
azimuthal vector-beam generation. It is a limited current-lab SOP-encoded
approximation unless additional polarisation-conversion or independent-axis
hardware is introduced.

Ideal radial/azimuthal vector Bessel beams remain useful reference targets, but
their hardware status is future-hardware-required or simulation-only under the
current bench assumptions.

## What The Code Allows

- `vbb_vector.build_actual_lab_vector_case(..., target="achievable_sop",
  future_element="none")` builds the actual Case-1 prediction.
- The lab observable set is `S0`, `S1`, `S2`, and `psi`; `S3` and `chi` are
  internal field diagnostics only because measuring them needs a QWP analyzer.
- Method A is phase-only. Method B is a computed complex-amplitude/off-axis CGH
  proxy and reports an encoded-power fraction for the fluence budget.
- The measured-vs-predicted harness accepts only lab-realizable Case-1 outputs.

## What The Code Refuses

Radial and azimuthal CVBs are not reachable on the current bench. With
`future_element="none"`, a radial/azimuthal request is returned as
`lab_realizable=False` and `comparison_included=False` rather than being plotted
as a lab result.

The forward-looking branch is explicit:

- `future_element="qplate"`
- `future_element="periscope"`
- `future_element="waveplate"`

Those branches can synthesize radial/azimuthal analyzer predictions and export
CGHs, but every result is tagged simulation-only and excluded from the lab
measured-vs-predicted harness.
