"""Root compatibility shim for Publication_Study.vbb_study."""
from importlib import import_module as _import_module
_pkg = _import_module("Publication_Study.vbb_study")
globals().update(_pkg.__dict__)
__path__ = _pkg.__path__
