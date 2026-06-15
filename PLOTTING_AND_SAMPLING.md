# Plotting And Sampling Guardrails

These rules prevent limits-regime figures from looking like valid physics when
the case is actually outside the numerical or device-valid operating region.

## Validity Stamping

- Every comparison panel must carry the validity state for the exact simulated
  case, not only the nominal regime.
- If sampling validity fails, phase sampling is marginal/fail, first-order
  geometry fails, or first-order selected fraction is far below a usable order,
  stamp the panel with `OUT OF VALIDITY`.
- The stamp must include the reason, such as `first_order_geometry_invalid`,
  `low_first_order_fraction`, `phase_sampling_marginal`, or a Nyquist violation.
- Invalid panels may still be plotted for diagnosis, but they must not be
  visually presented as peer cases beside valid panels.

## Display Honesty

- Do not per-panel-normalise and gamma-stretch XZ/XY heatmaps in method or
  validity comparisons. That makes weak noise floors look like strong beams.
- Use a shared linear intensity scale across all heatmaps in a comparison
  figure. A robust shared upper bound such as the maximum 99.5th percentile
  across panels is acceptable when stated in the figure/caption.
- If gamma display is used for a single diagnostic image, state it explicitly
  and do not use it to compare valid cases against invalid or near-empty fields.
- Axial traces should remain raw-normalised traces, not display-transformed
  heatmap values.

## Limits-Regime Axial Sampling

- Limits-regime journey/sample notebooks must use finer axial sampling than the
  general quick-look default.
- Target `sample_axial_dz_um <= 5 um` for limits figures unless there is a
  documented reason to relax it.
- Record `sample_axial_dz_um` in the summary table and figure check table.

## Labels

- Every length axis must state unit and plane/medium, for example
  `z [um from surface; air <0, sample >0]`.
- Surface and target write depth markers must be labelled or explained in the
  figure.
