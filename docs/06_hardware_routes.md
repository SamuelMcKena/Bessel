# Hardware Routes

## Vector Route Status

The current laboratory vector case is not a claim of full true radial or
azimuthal vector-beam generation. It is a limited current-lab SOP-encoded
approximation unless additional polarisation-conversion or independent-axis
hardware is introduced.

Current lab Case 1:
- two phase-only SLMs;
- shared director axis;
- no waveplates in the current bench model;
- H shaped by the SLM program;
- V kept as a fixed reference.

Therefore current Case 1 is labelled:
- `hardware_status = current_lab_realizable`;
- `vector_model = current_lab_case1_sop_encoded`;
- `generation_method = two_slm_same_axis_sop`;
- `lab_realizable = True`;
- `simulation_only = False`;
- `uses_two_slm = True`;
- `uses_shared_director_axis = True`;
- `uses_waveplates = False`.

Ideal radial/azimuthal vector Bessel beams remain useful reference targets, but
their `hardware_status` is `future_hardware_required` or `simulation_only`
under the current bench assumptions.

Routes that can support true radial/azimuthal vector beams require additional
hardware such as:
- `qplate_or_vector_mode_converter`;
- `waveplate_chain`;
- `interferometric_combiner`;
- `independent_polarisation_axis_modulation`.

Paper-replica Baliyan-Nishchal Jones-chain simulations remain
`simulation_only` unless the corresponding waveplate/combiner hardware route is
explicitly present and modelled.

## Stage 8 Advanced Beam Routes

Hexagonal, polygonal, hollow-outline, and discrete N-fold rows use the Stage 8
advanced schema:

- `phase_only_slm` or `holographic_phase_mask` rows may be
  `current_lab_realizable` only when the phase-only route is the tested optical
  command.
- `complex_amplitude_proxy` and `amplitude_phase_target` rows are labelled
  `future_hardware_required` or `simulation_only` unless a tested phase-only
  encoding route is provided.
- `discrete_superposition` rows are finite plane-wave optical simulations, not
  material-writing claims.

A hexagonal or polygonal focal-plane pattern is not automatically a
propagation-stable Bessel-like beam. Propagation stability must be measured
with z-dependent metrics such as accepted depth, symmetry retention, outline
fidelity, core suppression, and side-lobe contamination.

Phase-only SLM compatibility is not assumed for complex-amplitude polygonal
targets. If complex amplitude is required, the case is labelled
future_hardware_required or simulation_only unless a tested encoding route is
provided.
