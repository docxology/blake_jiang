# Verification — blake_jiang

Run these checks from a clean checkout at the commit under review:

```bash
uv sync --locked --extra dev
uv run --no-sync python scripts/check_versioning.py
uv run --no-sync python -m scripts.analyze
uv run --no-sync python -m scripts.generate_figures
uv run --no-sync python -m scripts.validate_manuscript
uv run --no-sync pytest tests/ --cov=src --cov-report=term-missing --cov-fail-under=90
uv run --no-sync python scripts/check_api_docs.py
uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript --check
```

| Surface | Verified by |
| --- | --- |
| Tests | `uv run --no-sync pytest tests/ --cov=src --cov-report=term-missing --cov-fail-under=90` |
| Version consistency | `uv run --no-sync python scripts/check_versioning.py` (package version, `src/viz.__version__`, `CITATION.cff`, first numbered changelog heading) |
| Development and publication history | [Version tests](../tests/test_versioning.py) compare the package, lock, CodeMeta, citation and working manuscript and check the original publication references |
| Analysis and figures | `scripts.analyze`, `scripts.generate_figures`, and `scripts.validate_manuscript` |
| API docs | `uv run --no-sync python scripts/check_api_docs.py` checks `docs/api/index.md` mentions the public package modules |
| Manuscript sources | sections listed in `docs/manuscript/config.yaml` exist, are non-empty, and contain no unresolved placeholders |
| Manuscript rendering | `scripts/render_manuscript.py` writes Markdown/HTML plus the deterministic SHA-256 `output/manuscript/render_manifest.json`; `--check` verifies sources and outputs match the manifest |
| Documentation | `docs/` pages and local links resolve; `scripts.validate_manuscript` checks manuscript links |
| CI | `.github/workflows/ci.yml` runs the test matrix, analysis, figure generation, manuscript validation, version check, standard render/check, and the pinned Template PDF/HTML render |

## Expected results

- All test modules in `tests/` pass with the 90% coverage gate.
- The analysis writes `output/data/manuscript_injection.json`; figure generation writes 14 PNGs in `output/figures/`; manuscript validation exits 0.
- `scripts/check_versioning.py`, `scripts/check_api_docs.py`, the standard render commands, and `render_manuscript.py --check` all exit 0.
- The historical version 1 PDF at `blake_jiang_DAF_v1_05-12-2026.pdf` is unchanged; `output/manuscript/` is regenerable and ignored by Git.

Record exact command output when changing results, figures, or manuscript claims.

## Public repository metadata

Run `python -m pytest -q tests/test_public_metadata.py` in the development
environment. The test reads both TOML files in `.docxology/`. The manifest
uses the public repository name for both identifiers and leaves attribution
empty. The plain lock has no recipients or sealed files. Review any new
fields or files for public disclosure before extending these checks.
