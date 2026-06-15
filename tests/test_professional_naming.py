from __future__ import annotations

from pathlib import Path


ACTIVE_PATHS = [
    Path("Publication_Study") / "vbb_study" / "publication",
    Path("vbb_study") / "publication",
    Path("Publication_Study") / "config",
    Path("Publication_Study") / "notebooks" / "quicklook",
    Path("Publication_Study") / "docs",
    Path("Publication_Study") / "outputs" / "csv" / "README.md",
    Path("Publication_Study") / "outputs" / "csv" / "publication_exports",
    Path("Publication_Study") / "outputs" / "csv" / "quicklook",
    Path("Publication_Study") / "outputs" / "json" / "quicklook",
    Path("Publication_Study") / "outputs" / "figures" / "quicklook",
]

TEXT_SUFFIXES = {".csv", ".ipynb", ".json", ".jsonl", ".md", ".py", ".txt"}
PROHIBITED_TERMS = [
    "Richard",
    "richard",
    "supervisor",
    "Supervisor",
    "supervisor_facing",
    "richard_phase",
    "supervisor_study",
]


def _iter_active_files() -> list[Path]:
    files: list[Path] = []
    for root in ACTIVE_PATHS:
        if not root.exists():
            continue
        if root.is_file():
            files.append(root)
        else:
            files.extend(path for path in root.rglob("*") if path.is_file())
    return files


def test_active_stage87_and_publication_names_are_professional() -> None:
    failures: list[str] = []
    for path in _iter_active_files():
        path_text = path.as_posix()
        for term in PROHIBITED_TERMS:
            if term in path_text:
                failures.append(f"{path_text}: prohibited term in path: {term}")
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for term in PROHIBITED_TERMS:
            if term in text:
                failures.append(f"{path_text}: prohibited term in content: {term}")
    assert not failures, "\n".join(failures[:50])
