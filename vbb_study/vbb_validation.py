"""Compatibility wrapper for Publication_Study.vbb_study.vbb_validation.

The real Stage 8 source lives under Publication_Study/vbb_study so the
publication workflow is visible from the notebook folder. This file only keeps
older root-level imports working.
"""

from Publication_Study.vbb_study.vbb_validation import *  # noqa: F401,F403
