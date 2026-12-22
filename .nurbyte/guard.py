"""Compatibility entry point for repository Git helpers."""
from pathlib import Path
from runpy import run_path

_shared_guard = Path(__file__).resolve().parents[2] / ".nurbyte/shared/guard.py"
_exports = run_path(str(_shared_guard))
assignment = _exports["assignment"]
git = _exports["git"]
fail = _exports["fail"]
sensitive = _exports["strict_sensitive"] if Path(__file__).resolve().parents[1].name != "docflow" else _exports["sensitive"]
if __name__ == "__main__":
    _exports["main"]()
