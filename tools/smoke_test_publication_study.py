"""Fast reproducibility smoke test for Publication_Study.

Default checks are safe for a fresh checkout: imports, bootstrap paths,
canonical docs, source files, and ordered notebooks. Pass `--run-validation` to
also execute `vbb_validation.run_validation_suite(save=False)`.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
PUBLICATION_ROOT = REPO_ROOT / "Publication_Study"
for candidate in (REPO_ROOT, PUBLICATION_ROOT):
    candidate_text = str(candidate)
    if candidate_text not in sys.path:
        sys.path.insert(0, candidate_text)


def _print_missing(report: dict[str, list[str]]) -> None:
    for label, items in report.items():
        if items:
            print(f"[smoke] {label}:")
            for item in items:
                print(f"  {item}")


def run_smoke(*, run_validation: bool = False) -> int:
    import bessel_twin_core as bt
    from Publication_Study import run_publication_study
    from vbb_study import setup_study, study_taxonomy

    paths = setup_study.bootstrap(REPO_ROOT, apply_plot_style=False)
    expected_docs = paths["publication"] / "docs"
    if paths["docs"] != expected_docs:
        print(f"[smoke] docs path mismatch: {paths['docs']} != {expected_docs}")
        return 1

    report = setup_study.validate_workspace(paths, strict=False)
    if any(report.values()):
        _print_missing(report)
        return 1

    if run_publication_study.ORDERED_NOTEBOOKS != setup_study.REQUIRED_NOTEBOOKS:
        print("[smoke] runner notebook order differs from setup_study.REQUIRED_NOTEBOOKS")
        return 1

    metadata = study_taxonomy.StudyCaseMetadata(
        beam_family="vortex_bessel",
        model_level="scalar_paraxial",
        generation_method="holographic_slm",
        hardware_status="lab_proxy",
        material_model_status="not_applicable",
        qa_status="smoke_checked",
        stage="smoke",
    )
    errors = study_taxonomy.validate_metadata(metadata)
    if errors:
        print(f"[smoke] taxonomy validation failed: {errors}")
        return 1

    if not hasattr(bt, "compute_design_from_targets"):
        print("[smoke] active bessel_twin_core import does not expose compute_design_from_targets")
        return 1

    if run_validation:
        from vbb_study import vbb_validation

        df = vbb_validation.run_validation_suite(output_dir=paths["outputs"] / "smoke_validation", save=False)
        if df.empty:
            print("[smoke] validation suite returned no rows")
            return 1
        print(f"[smoke] validation rows: {len(df)}")

    print("[smoke] Publication_Study workspace OK")
    print(f"[smoke] docs: {paths['docs']}")
    print(f"[smoke] notebooks: {len(run_publication_study.ORDERED_NOTEBOOKS)}")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Smoke-test Publication_Study reproducibility plumbing.")
    parser.add_argument("--run-validation", action="store_true", help="Also run the validation suite without saving.")
    args = parser.parse_args()
    raise SystemExit(run_smoke(run_validation=args.run_validation))


if __name__ == "__main__":
    main()
