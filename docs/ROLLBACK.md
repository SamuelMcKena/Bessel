# Rollback Point

Created: 2026-05-31T17:20:53

## Method

`git` was not available in this shell (`Get-Command git` failed), so the rollback point is a timestamped zip archive.

Archive path:

`C:\PhD\Code\Publication_Study\backups\pre_refactor_baseline_20260531_172040.zip`

Archive validation:

- Exists: yes
- Entries: 1038
- Contains `docs/ROLLBACK.md`: yes
- Contains `outputs/baseline_reference_metrics.json`: yes

## One-command Return Path

To restore this baseline in place from PowerShell:

```powershell
Expand-Archive -LiteralPath "C:\PhD\Code\Publication_Study\backups\pre_refactor_baseline_20260531_172040.zip" -DestinationPath "C:\PhD\Code" -Force
```

Safer inspection restore:

```powershell
Expand-Archive -LiteralPath "C:\PhD\Code\Publication_Study\backups\pre_refactor_baseline_20260531_172040.zip" -DestinationPath "C:\PhD\Code_restore_pre_refactor_baseline" -Force
```

## Baseline Validation

- Stage A checkpoint re-read: holographic path reported bit-for-bit unchanged.
- Current holographic/default metrics match the pre-A shortlist CSV for `ell0_core3_L150` and `ell3_core3_L150` on `ring_radius_um`, `core_radius_um`, `bessel_zone_um`, `peak_fluence_J_cm2`, and `side_to_core_peak_ratio` with abs diff <= `1e-9`.
- Full test suite at freeze point: `53 passed` using `C:\PhD\.venv2\Scripts\python.exe -m pytest -q -p no:cacheprovider`.
- Reference metrics: `C:\PhD\Code\outputs\baseline_reference_metrics.json`.

## Archive Scope

The archive contains the active source, docs, tests, publication study files, and the baseline reference JSON. It excludes virtualenvs, pycache, pytest temp/cache directories, and historical `Publication_Study/backups` folders.
