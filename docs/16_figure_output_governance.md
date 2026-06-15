# Stage 8.6 Figure Output Governance

Date: 2026-06-10

Scope: bridge stage only. This stage resolves the Stage 8.5 publication-facing
Red blocker by adding a figure/output registry, caption/caveat gate, and visual
QA table. It does not start final publication export cleanup, does not add new
physics, and does not rewrite core models.

## Status

Publication-readiness blocker: resolved at the governance layer.

Final publication/export cleanup may proceed only through the Stage 8.6
registry gate. The gate blocks unknown, legacy, exploratory, diagnostic, and
rejected outputs unless they are explicitly promoted with a new registry entry
and the required caveat/caption review.

## Machine-Readable Outputs

Stage 8.6 writes two governed CSVs under
`Publication_Study/outputs/csv/publication_exports/`:

- `figure_output_registry.csv`
- `figure_visual_quality_audit.csv`

The source module is:

- `Publication_Study/vbb_study/publication/figure_registry.py`

The caption/caveat policy module is:

- `Publication_Study/vbb_study/publication/captions.py`

Compatibility shims also exist under the root `vbb_study/publication/` package.

## Registry Status Meanings

| status | meaning | final export behavior |
|---|---|---|
| `final_export_allowed` | Safe to use later for final report/paper export if the registry caveat and QA labels remain visible. | Allowed by `assert_export_allowed`. |
| `diagnostic_allowed` | Useful for research, debugging, route review, or group discussion. | Blocked from final export by default. |
| `exploratory_only` | Development-only output. | Blocked. |
| `legacy_quarantined` | Old/stale/compatibility output retained for traceability. | Blocked. |
| `rejected` | Misplaced, misleading, stale, unknown, or explicitly unsafe for publication use. | Blocked. |

No files were deleted. Legacy handling is by registry quarantine rather than
aggressive filesystem moves.

## Current Final-Export-Allowed Families

The allow-list is deliberately narrow and mostly table-first.

| family | status | required caveat |
|---|---|---|
| Stage 8.6 governance registry and visual QA CSVs | final allowed | Governance artifact; exports must pass the registry gate. |
| Scalar publication-preset summary and preset-comparison CSVs | final allowed | Fail/marginal propagation-power labels must remain visible. |
| Scalar validation and SAS self-check CSVs | final allowed | Numerical tolerance, retained-power, and resampling caveats remain visible. |
| Current Stage C lab-realism CSVs | final allowed | Optical lab-realism model with explicit hardware route and plane labels. |
| Stage D through-sample summary CSV | final allowed | Planar scalar through-sample/interface model caveats. |
| Stage E full source-to-sample summary CSV | final allowed | Route, plane, and propagation-model caveats. |
| Canonical vector `vector_*.csv` rows | final allowed | Case 1 is a limited SOP-encoded approximation. |
| Canonical materials `material_*.csv` rows | final allowed | Planning proxy only unless calibrated evidence exists. |
| Canonical capsule CSV rows | final allowed | Application-planning geometry proxy, not weld success. |
| Canonical Stage 8 advanced CSV rows | final allowed | Focal-plane patterns are not automatically propagation-stable. |
| Selected scalar publication figures | final allowed | Normalization, units, QA labels, and power labels must remain visible. |
| Selected Stage C/D/E lab-realism figures | final allowed | Route, plane, model-level, and interface caveats required. |
| Canonical vector figure folder | final allowed | Case-1/vector-route caveat required. |
| Future canonical `figures/capsule/*.png` family | final allowed | Proxy caveat required. |

Important: old capsule figures in `figures/stage9_capsule/` remain diagnostic
until regenerated or copied through a governed canonical capsule figure path.

## Diagnostic-Allowed Families

These can be used for review, debugging, lab planning, or reviewer
conversation, but not silently in final exports:

- Scalar detailed fast-preset diagnostics and plane montages.
- Non-allow-listed `figures/publication_study/*.png` files.
- Non-allow-listed `csv/publication_study/*.csv` compatibility and atlas files.
- Stage 9 capsule figures under `figures/stage9_capsule/`.
- Interface-correction figures and corrected-vs-uncorrected diagnostic CSVs.
- Polarized-train route diagnostics.
- Holograms and SLM mask exports unless separately allow-listed.
- JSON metadata and caption manifests.
- Old Stage G validation output root.
- Output manifests and notebook-check diagnostics.

## Legacy-Quarantined Families

These are retained for traceability only:

- `figures/stage_f/`
- `csv/stage_f/`
- `csv/stage9_capsule/`
- `figures/stage_h*/`
- `csv/stage_h*/`
- `figures/stage10_discrete/`
- `csv/stage10_discrete/`
- `figures/polygonal_hex_ring/`
- `csv/polygonal_hex_ring/`
- `figures/hex_outline/`
- `csv/hex_outline/`
- Old Stage 7 materials output root.
- `archive/old_outputs/`

These paths must not be used silently in final publication exports.

## Rejected Families

Rejected families include:

- Misplaced PNG or PNG sidecar files under `outputs/csv/publication_study/`.
- Pytest/runtime artifacts under `outputs/pytest*`.
- Any unknown path not matched by the registry.

Unknown paths are treated as rejected until a registry entry is added.

## Caption And Caveat Gate

The caption helper returns:

- `caption_text`
- `caveat_text`
- `export_allowed`
- `warning_level`

Standard caveats are enforced for:

- scalar fast preset;
- scalar publication preset;
- lab realism;
- interface correction;
- vector current-lab Case 1;
- materials proxy;
- capsule proxy;
- advanced hex/polygonal/discrete;
- validation;
- governance artifacts;
- diagnostic/legacy/rejected outputs.

Example usage:

```python
from vbb_study.publication import captions

gate = captions.caption_gate(
    "advanced_hex_polygonal_discrete",
    focal_plane_only=True,
)
print(gate.caveat_text)
```

## Final-Export Gate Usage

Future publication-export code should call:

```python
from vbb_study.publication import figure_registry

item = figure_registry.assert_export_allowed(path)
```

If the path is diagnostic, legacy, rejected, exploratory, or unknown, the call
raises `PublicationExportGateError`.

Do not bypass this gate in final report or paper export code.

## Visual QA Table

`figure_visual_quality_audit.csv` records:

- output family;
- stage and notebook source;
- final/diagnostic/legacy flags;
- pixelation status;
- interpolation status;
- unit and colorbar label status;
- QA label visibility;
- caveat presence;
- source run/schema fields where known;
- recommended action.

This table is an audit and gating artifact. It is not a substitute for visual
review at manuscript column width.

## Stage 8.6 Decision

The Stage 8.5 Red publication-readiness blocker is resolved as a governance
blocker because:

- legacy and diagnostic outputs are now machine-classified;
- final-export-allowed families are explicitly allow-listed;
- unknown paths are blocked by default;
- standard caveats are available through a reusable caption helper;
- the visual QA table makes remaining figure-review work explicit;
- tests enforce registry and caption-gate behavior.

Remaining work for final publication cleanup:

1. Use only `final_export_allowed` families.
2. Regenerate or promote any desired legacy figure through a new registry entry.
3. Keep fail/marginal QA labels visible.
4. Keep proxy, hardware-route, and interface-correction caveats visible.
5. Perform final visual review at manuscript size.

## Quick-Look Notebook

The quick-look notebook remains the recommended next implementation after this
governance bridge, but it was intentionally not implemented in Stage 8.6.
