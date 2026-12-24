"""Validation for the canonical manuscript sources and generated figures.

The manuscript under ``docs/manuscript`` is the repository's primary
deliverable. This module provides deterministic, filesystem-backed checks
that every citation key resolves to ``references.bib``, every relative link
and image points at a real file, and every embedded figure is one of the
known light-theme render outputs.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from .viz import FIGURE_NAMES

_CITATION_GROUP_RE = re.compile(r"\[([^\[\]]*@[^\[\]]*)\]")
_CITATION_KEY_RE = re.compile(r"@([A-Za-z0-9_][A-Za-z0-9_:.\-]*)")
_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
_BIB_ENTRY_RE = re.compile(r"@[A-Za-z]+\s*\{\s*([^,\s]+)\s*,")
_URL_SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.\-]*:")


@dataclass(frozen=True)
class ValidationIssue:
    """A single manuscript validation failure."""

    source: Path
    message: str


@dataclass(frozen=True)
class ValidationReport:
    """Result of validating every Markdown file in the manuscript tree."""

    files: tuple[Path, ...]
    issues: tuple[ValidationIssue, ...]
    citation_count: int

    @property
    def ok(self) -> bool:
        """Whether the manuscript passed every check."""
        return not self.issues

    def format(self) -> str:
        """Render a human-readable summary for logs and CI output."""
        lines = [
            f"Validated {len(self.files)} manuscript files, "
            f"{self.citation_count} citation references."
        ]
        if self.issues:
            lines.append(f"{len(self.issues)} issue(s) found:")
            lines.extend(
                f"  - {issue.source}: {issue.message}" for issue in self.issues
            )
        else:
            lines.append("Manuscript validation passed.")
        return "\n".join(lines)


def bibtex_keys(bib_path: Path) -> frozenset[str]:
    """Return the set of citation keys defined in a BibTeX file."""
    return frozenset(_BIB_ENTRY_RE.findall(bib_path.read_text(encoding="utf-8")))


def citation_keys(text: str) -> tuple[str, ...]:
    """Extract every ``@key`` citation referenced in Markdown text."""
    keys: list[str] = []
    for group in _CITATION_GROUP_RE.findall(text):
        for part in group.split(";"):
            part = part.strip()
            if not part.startswith("@"):
                continue
            match = _CITATION_KEY_RE.match(part)
            if match:
                keys.append(match.group(1))
    return tuple(keys)


def local_link_targets(text: str) -> tuple[str, ...]:
    """Return relative link and image targets that refer to local files."""
    targets: list[str] = []
    for target in _LINK_RE.findall(text):
        if target.startswith("#") or _URL_SCHEME_RE.match(target):
            continue
        targets.append(target.split("#", 1)[0])
    return tuple(targets)


def _figure_base_name(stem: str) -> str:
    return stem[: -len("_light")] if stem.endswith("_light") else stem


def validate_manuscript(
    manuscript_dir: Path,
    *,
    figures_dir: Path | None = None,
    expected_figures: Iterable[str] = FIGURE_NAMES,
) -> ValidationReport:
    """Validate citations, links, and figure references in the manuscript.

    ``figures_dir`` overrides the directory in which generated figures are
    expected. When supplied, every referenced figure must already exist there
    (the CI job generates figures before calling this function); when omitted,
    the link target is resolved relative to the source file as usual.
    """
    manuscript_dir = manuscript_dir.resolve()
    bib_path = manuscript_dir / "references.bib"
    if not bib_path.is_file():
        issue = ValidationIssue(bib_path, "missing references.bib")
        return ValidationReport((), (issue,), 0)

    known_keys = bibtex_keys(bib_path)
    expected = frozenset(expected_figures)
    # AGENTS.md is contributor guidance and contains illustrative citation
    # examples (for instance ``[@key]``) that are not part of the manuscript.
    files = tuple(
        sorted(
            path
            for path in manuscript_dir.glob("*.md")
            if path.name != "AGENTS.md"
        )
    )
    issues: list[ValidationIssue] = []
    citation_total = 0

    for md_path in files:
        text = md_path.read_text(encoding="utf-8")

        keys = citation_keys(text)
        citation_total += len(keys)
        for key in keys:
            if key not in known_keys:
                issues.append(
                    ValidationIssue(md_path, f"undefined citation key: @{key}")
                )

        for target in local_link_targets(text):
            resolved = (md_path.parent / target).resolve()
            is_figure = resolved.suffix.lower() == ".png" and "figures" in resolved.parts

            if is_figure:
                base = _figure_base_name(resolved.stem)
                if base not in expected:
                    issues.append(
                        ValidationIssue(
                            md_path, f"unknown figure reference: {target}"
                        )
                    )
                elif figures_dir is not None:
                    generated = (figures_dir / f"{base}_light.png").resolve()
                    if not generated.is_file():
                        issues.append(
                            ValidationIssue(
                                md_path,
                                f"missing generated figure: {generated}",
                            )
                        )
                    continue

            if not resolved.exists():
                issues.append(
                    ValidationIssue(md_path, f"broken relative link: {target}")
                )

    return ValidationReport(files, tuple(issues), citation_total)
