from __future__ import annotations

import re
import uuid
from pathlib import Path

import pytest


@pytest.fixture
def tmp_path(request) -> Path:
    """Workspace-local tmp_path replacement for restricted Windows temp ACLs."""

    root = Path("Publication_Study") / "outputs" / "pytest_tmp"
    root.mkdir(parents=True, exist_ok=True)
    stem = re.sub(r"[^A-Za-z0-9_.-]+", "_", request.node.name).strip("_") or "test"
    path = root / f"{stem}_{uuid.uuid4().hex[:8]}"
    path.mkdir(parents=True, exist_ok=False)
    return path
