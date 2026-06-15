# Build notes

Created from the uploaded codebase as a cleaner lab-facing workflow.

## What was added

- Main digital-twin notebook with PHAROS 1029 nm defaults.
- Parameter-sweep/calibration notebook.
- Reusable helper module for SLM mask generation, first-order selection, sample-plane propagation, fluence scaling, and threshold metrics.
- Full-size 1920×1080 SLM PNG export with metadata JSON.

## Validation performed here

- `pharos_bessel_lab.py` compiles successfully.
- Core helper smoke test ran successfully:
  - generated target design from 3 µm / 150 µm / ell=5,
  - built SLM hologram,
  - isolated first diffraction order,
  - ran a reduced sample-plane propagation case,
  - exported a PNG/JSON mask.

## Caution

Full notebook execution with embedded plotting was not completed in this container because the notebook client timed out while rendering/executing the complete visual workflow. The computational kernel functions themselves were smoke-tested separately. On your machine, run the notebooks top-to-bottom using the fast defaults first, then increase grid sizes.
