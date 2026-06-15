# 02 Validation

The Stage 3 validation suite lives in
[`vbb_study.vbb_validation`](../Publication_Study/vbb_study/vbb_validation.py). It returns a tidy
dataframe with a `pass` column and writes the current CSV/figure outputs under
`outputs/stage3_validation/`.

Run:

```python
from vbb_study import vbb_validation

df = vbb_validation.run_validation_suite(output_dir="outputs/stage3_validation")
```

Current checks:

- BL-ASM discrete power conservation.
- Gaussian waist growth against the analytic free-space Gaussian law.
- Bessel-Gauss ring-radius invariance and peak half-maximum break relative to
  geometric `z_max`.
- Measured Bessel-zone scaling against Eq. 5 over several `k_r, w0` pairs.
- Ring radius against the first zero of `J_l'` across `ell` and `k_r`.
- SAS self-checks plus the notebook-04 SAS-vs-BL-ASM intensity comparison.

Current caveats:

- The FWHM peak zone is systematically shorter than Eq. 5 geometric `z_max` for
  the finite Gaussian aperture. The suite treats that as a scaling validation,
  not an exact equality check.
- SAS can lose edge power when the scaled output is cropped back to the central
  comparison window; the retained-power fraction is reported in the table.

Current figure:

![SAS versus BL-ASM validation](../outputs/stage3_validation/03_validation_sas_vs_bl_asm.png)
