# Fair Comparison Audit

The ideal and lab-realistic paths instantiate the same ordered element list on the same numerical grid. The only allowed differences are the per-element realism toggles documented below. The code asserts this with `assert_same_train_and_grid(...)` before any delta row is accepted.

The linear-analyzer measurement model reports `S0`, `S1`, `S2`, and `psi = 0.5 atan2(S2,S1)`. `S3` and ellipticity/`chi` are field-only diagnostics unless a QWP analyzer is explicitly included; the current preset delta table therefore marks `S3_lab_observable = False` for vector cases.

## segmented_vector_hexagon

Grid signature: `{"dx_m": 1.8e-07, "shape": [320, 320], "x_max_m": 2.8709999999999998e-05, "x_min_m": -2.8709999999999998e-05}`

| index | element | ideal settings | lab-realistic settings |
|---:|---|---|---|
| 0 | `LinearPolarizerElement` | nominal element parameters; no added loss/error | same element present; finite extinction <= 1e+04, transmission x 0.965 |
| 1 | `SegmentedWaveplateElement` | nominal element parameters; no added loss/error | same element present; seam width 0.0209 rad, seam loss 0.18, angular misregistration 0.014 rad |
| 2 | `PhysicalAxiconElement` | nominal element parameters; no added loss/error | same element present; angle + 0.25 deg, AR loss 0.025, tip rounding 0.4 um |
| 3 | `FourierRelayFilterElement` | nominal element parameters; no added loss/error | same element present; relay transmission x 0.92, first-order efficiency x 0.72, soft filter edge 0.08 radius |

## qplate_radial

Grid signature: `{"dx_m": 1.8e-07, "shape": [320, 320], "x_max_m": 2.8709999999999998e-05, "x_min_m": -2.8709999999999998e-05}`

| index | element | ideal settings | lab-realistic settings |
|---:|---|---|---|
| 0 | `LinearPolarizerElement` | nominal element parameters; no added loss/error | same element present; finite extinction <= 1e+04, transmission x 0.965 |
| 1 | `QPlateElement` | nominal element parameters; no added loss/error | same element present; retardance + 0.035 rad, central defect 0.85 um, conversion 0.94 |
| 2 | `PhysicalAxiconElement` | nominal element parameters; no added loss/error | same element present; angle + 0.25 deg, AR loss 0.025, tip rounding 0.4 um |
| 3 | `FourierRelayFilterElement` | nominal element parameters; no added loss/error | same element present; relay transmission x 0.92, first-order efficiency x 0.72, soft filter edge 0.08 radius |

## qplate_azimuthal

Grid signature: `{"dx_m": 1.8e-07, "shape": [320, 320], "x_max_m": 2.8709999999999998e-05, "x_min_m": -2.8709999999999998e-05}`

| index | element | ideal settings | lab-realistic settings |
|---:|---|---|---|
| 0 | `LinearPolarizerElement` | nominal element parameters; no added loss/error | same element present; finite extinction <= 1e+04, transmission x 0.965 |
| 1 | `QPlateElement` | nominal element parameters; no added loss/error | same element present; retardance + 0.035 rad, central defect 0.85 um, conversion 0.94 |
| 2 | `PhysicalAxiconElement` | nominal element parameters; no added loss/error | same element present; angle + 0.25 deg, AR loss 0.025, tip rounding 0.4 um |
| 3 | `FourierRelayFilterElement` | nominal element parameters; no added loss/error | same element present; relay transmission x 0.92, first-order efficiency x 0.72, soft filter edge 0.08 radius |

## scalar_vortex_bessel

Grid signature: `{"dx_m": 1.8e-07, "shape": [320, 320], "x_max_m": 2.8709999999999998e-05, "x_min_m": -2.8709999999999998e-05}`

| index | element | ideal settings | lab-realistic settings |
|---:|---|---|---|
| 0 | `SLMPhaseElement` | nominal element parameters; no added loss/error | same element present; same phase function; quantized to 8 bits for SLM phase elements |
| 1 | `FourierRelayFilterElement` | nominal element parameters; no added loss/error | same element present; relay transmission x 0.92, first-order efficiency x 0.72, soft filter edge 0.08 radius |

