"""Thin orchestrator: validate manuscript citations, links, and figures.

Runs the deterministic checks in ``src.manuscript_validation`` against the
canonical Markdown under ``docs/manuscript`` and the generated figures under
``output/figures``. Exits non-zero when any check fails so CI can gate on it.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from infrastructure.core.logging.utils import get_logger

if __package__ and "." in __package__:
    from ..src.manuscript_validation import validate_manuscript
else:
    from src.manuscript_validation import validate_manuscript

logger = get_logger("blake_jiang.validate_manuscript")


def _project_dir() -> Path:
    return Path(__file__).resolve().parent.parent


def main(
    manuscript_dir: Path | None = None,
    figures_dir: Path | None = None,
) -> int:
    """Validate the manuscript and return a process exit code."""
    root = _project_dir()
    target_manuscript = (manuscript_dir or root / "docs" / "manuscript").resolve()
    target_figures = (figures_dir or root / "output" / "figures").resolve()

    report = validate_manuscript(target_manuscript, figures_dir=target_figures)
    print(report.format())

    if not report.ok:
        logger.error(
            "Manuscript validation failed with %d issue(s)", len(report.issues)
        )
        return 1
    return 0


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manuscript-dir", type=Path, default=None)
    parser.add_argument("--figures-dir", type=Path, default=None)
    return parser.parse_args(argv)


if __name__ == "__main__":
    args = _parse_args()
    sys.exit(main(args.manuscript_dir, args.figures_dir))
