# Figure Audit

Stage C writes corrected figures to `Publication_Study/outputs/figures/stage_c`
and leaves older folders intact for provenance.

## Keep / Rebuild

- `stage_c_air_axial_trace_ell0_core3_L150.png`: new C0 diagnostic. Shows the
  corrected air axial trace, measured FWHM plateau, focus/peak plane, and
  resolved surface hand-off plane.
- `stage_c_train_holographic.png`: new C1 per-stage train visualiser for the
  holographic method, ideal vs lab, amplitude and cyclic phase.
- `stage_c_train_physical.png`: new C1 per-stage train visualiser for the
  physical axicon method, including SLM2 residual RMS before/after flattening.
- `stage_c_sampling_qa_limits.png`: rebuilt from the real Stage-B/C validity
  map. The limits grid now has a mixed valid/invalid envelope instead of a flat
  placeholder.
- `NB_full_journey_limits_holographic.png`: Stage-E limits figure regenerated
  with shared linear heatmap scaling and visible out-of-validity stamps. The lab
  holographic limits case is diagnostic only because first-order geometry fails
  and the selected first-order fraction is `1.64e-04`.
- `stage_c_stable_bessel_region_heatmap.png`: rebuilt with numeric x-axis tick
  labels and surface-plane units; replaces the corrupt stable-region axis.
- `stage_c_lab_comparison_panel.png`: kept concept, rebuilt as an air beam
  ideal-vs-lab comparison with matched x-y and x-z panels.
- `stage_c_interface_depth_sample_study.png`: kept concept, explicitly marked
  as a sample-side figure because interface aberration belongs after the
  `SurfaceField` hand-off.
- `stage_c_oat_tornado.png`: kept concept, rebuilt as a beam-study sensitivity
  tornado. SLM phase/fill/blaze knobs are method-specific and are N/A for the
  physical axicon comparison.
- `stage_c_polarization_quiver_ring.png`: rebuilt with a dense regular grid
  thresholded to the bright ring ROI.

## Retire / Replace

- Old `03_sweep_stable_bessel_region_heatmap.png`: replace with
  `stage_c_stable_bessel_region_heatmap.png` because the old x-axis label string
  was corrupt.
- Old sampling-capability/QA images from pre-B outputs: replace with
  `stage_c_sampling_qa_limits.png` because the old map did not use the real
  per-cell validity report.
- Figures that present the SLM-encoded axicon as the only generator: retire in
  favor of the holographic/physical split visualisers and method-comparison
  notebook.
- Any interface-correction figure shown as part of the beam study: retire or
  relabel as sample-side. The corrected sample-side replacement is
  `stage_c_interface_depth_sample_study.png`.

## Notebook Entrypoints

- `Publication_Study/NB_holographic_axicon.ipynb`: holographic method, general
  and limits regimes, visualiser and QA figure calls, ideal-vs-lab table.
- `Publication_Study/NB_physical_axicon.ipynb`: physical method, general and
  limits regimes, SLM2 residual table, visualiser and QA figure calls.
- `Publication_Study/NB_axicon_method_comparison.ipynb`: holographic vs physical
  comparison table and matched visual outputs.

Notebook execution through `jupyter nbconvert` was blocked in this sandbox by a
Windows permission error while Jupyter was creating its kernel connection file.
The same notebook code paths were executed directly by the Stage-C generation
scripts, and the generated figures/CSVs are present.
