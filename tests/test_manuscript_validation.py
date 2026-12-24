"""Tests for manuscript citation, link, and figure validation."""

from __future__ import annotations

from pathlib import Path

import pytest

from projects.blake_jiang.src import viz
from projects.blake_jiang.src.manuscript_validation import (
    bibtex_keys,
    citation_keys,
    validate_manuscript,
)
from projects.blake_jiang.scripts import validate_manuscript as validate_script

_REPO_ROOT = Path(__file__).resolve().parent.parent


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@pytest.fixture
def manuscript_tree(tmp_path: Path) -> Path:
    manuscript_dir = tmp_path / "docs" / "manuscript"
    _write(
        manuscript_dir / "references.bib",
        "@book{known_key,\n  title = {Known}\n}\n",
    )
    _write(
        manuscript_dir / "00_abstract.md",
        "Cited [@known_key] and [@known_key, p. 4].\n",
    )
    return manuscript_dir


def test_bibtex_keys_extracts_entry_keys(manuscript_tree: Path) -> None:
    assert bibtex_keys(manuscript_tree / "references.bib") == {"known_key"}


def test_citation_keys_handles_multiple_keys_and_locators() -> None:
    keys = citation_keys("See [@one; @two, p. 3] and [@three].")
    assert keys == ("one", "two", "three")


def test_repository_manuscript_passes_validation(tmp_path: Path) -> None:
    figures_dir = tmp_path / "figures"
    figures_dir.mkdir()
    for name in viz.FIGURE_NAMES:
        (figures_dir / f"{name}_light.png").write_bytes(b"")

    report = validate_manuscript(
        _REPO_ROOT / "docs" / "manuscript", figures_dir=figures_dir
    )

    assert report.ok, report.format()
    assert report.citation_count > 0


def test_undefined_citation_key_is_reported(manuscript_tree: Path) -> None:
    _write(
        manuscript_tree / "01_intro.md",
        "Broken [@missing_key].\n",
    )

    report = validate_manuscript(manuscript_tree)

    assert not report.ok
    assert any("missing_key" in issue.message for issue in report.issues)


def test_broken_relative_link_is_reported(manuscript_tree: Path) -> None:
    _write(
        manuscript_tree / "01_intro.md",
        "See [the guide](../missing.md).\n",
    )

    report = validate_manuscript(manuscript_tree)

    assert not report.ok
    assert any("broken relative link" in issue.message for issue in report.issues)


def test_unknown_figure_reference_is_reported(manuscript_tree: Path) -> None:
    _write(
        manuscript_tree / "01_intro.md",
        "![Mystery](../../output/figures/mystery_light.png)\n",
    )

    report = validate_manuscript(manuscript_tree)

    assert not report.ok
    assert any("unknown figure reference" in issue.message for issue in report.issues)


def test_missing_generated_figure_is_reported(
    manuscript_tree: Path, tmp_path: Path
) -> None:
    _write(
        manuscript_tree / "01_intro.md",
        "![Timeline](../../output/figures/timeline_light.png)\n",
    )
    empty_figures = tmp_path / "empty_figures"
    empty_figures.mkdir()

    report = validate_manuscript(
        manuscript_tree, figures_dir=empty_figures
    )

    assert not report.ok
    assert any("missing generated figure" in issue.message for issue in report.issues)


def test_script_returns_zero_for_valid_manuscript(
    manuscript_tree: Path, tmp_path: Path
) -> None:
    figures_dir = tmp_path / "figures"
    figures_dir.mkdir()

    assert validate_script.main(manuscript_tree, figures_dir) == 0


def test_script_returns_nonzero_for_invalid_manuscript(
    manuscript_tree: Path, tmp_path: Path
) -> None:
    _write(manuscript_tree / "01_intro.md", "Broken [@missing_key].\n")
    figures_dir = tmp_path / "figures"
    figures_dir.mkdir()

    assert validate_script.main(manuscript_tree, figures_dir) == 1


def test_script_exposes_cli_arguments() -> None:
    args = validate_script._parse_args(
        ["--manuscript-dir", "docs/manuscript", "--figures-dir", "output/figures"]
    )
    assert args.manuscript_dir == Path("docs/manuscript")
    assert args.figures_dir == Path("output/figures")
