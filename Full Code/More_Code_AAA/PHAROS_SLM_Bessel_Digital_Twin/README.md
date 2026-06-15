# PHAROS SLM Bessel Digital Twin

This package contains a lab-facing Jupyter notebook workflow for PHAROS + phase-only SLM Bessel/vortex-Bessel beam planning.

## Files

- `00_PHAROS_SLM_Bessel_Digital_Twin.ipynb` — main notebook for one target design, SLM mask generation, first-order filtering, sample-plane propagation, fluence scaling, and material-threshold proxy.
- `01_Sweeps_Calibration_and_Experiment_Planning.ipynb` — parameter sweeps for topological charge, target core diameter, Bessel length, and pulse energy.
- `pharos_bessel_lab.py` — shared helper module used by both notebooks.
- `requirements.txt` — minimal Python packages.
- `masks/`, `figures/`, `outputs/` — output folders.

## Important assumptions

- Laser defaults are based on the lab note: PHAROS PH2, 1029 nm, 260 fs–15 ps, max 400 µJ, 25–1000 kHz, 4 mm collimated circular beam.
- SLM defaults assume an 8 µm pitch, 1920×1080 phase-only LCoS-style device and a 20-pixel blaze period. Edit these if your exact SLM differs.
- The notebook uses a two-scale model:
  1. SLM plane for hologram, pixel pitch, blaze grating, first-order Fourier filtering, and PNG export.
  2. Sample plane for high-resolution propagation and material-threshold proxy.
- The material model is a planning proxy, not a validated nonlinear fused-silica solver.

## Run order

Open `00_PHAROS_SLM_Bessel_Digital_Twin.ipynb`, run top-to-bottom, then adjust the target and energy cells.
