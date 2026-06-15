# PhD Modular Lab

This folder is a clean working layer on top of your current codebase. It does not replace the old notebooks. Instead, it keeps the validated scalar kernel where it already lives, then adds a thinner notebook workflow for experimentation.

Contents:

- `research_lab_shared.py`
  - loads the current scalar kernel from `Full Code`
  - adds a small optics-train API with editable sequences
  - lifts the current vector helpers out of the notebook into reusable functions
  - adds an idealized pulse-accumulation material model for exploratory studies
- `01_scalar_lab.ipynb`
  - scalar reference cases and parameter sweeps with fewer notebook-side moving parts
- `02_vector_lab.ipynb`
  - vector beam construction using the same scalar baseline plus reusable Jones optics helpers
- `03_optical_train_lab.ipynb`
  - editable lens, aperture, ND-filter, sample, and camera chains
- `04_material_response_lab.ipynb`
  - idealized 2D and 3D material-modification studies driven by a scalar propagation result

Important limitation:

The material notebook is explicitly an idealized research model. It is useful for trend studies, screening hypotheses, and planning comparisons against experiment, but it is not a validated high-fidelity nonlinear fused-silica solver yet. If you later want a publishable predictive model, the clean extension point is already there, but you will still need calibration and probably a stronger physical model for ionization, plasma, heat flow, stress, and cumulative structural change.
