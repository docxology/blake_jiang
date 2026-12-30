# AGENTS.md — `blake_jiang`

## Directory Overview

This directory houses the `blake_jiang` research project: a multi-section scholarly manuscript synthesizing William Blake's prophetic critique of single vision, Professor Jiang Xueqin's contemporary speculative critique of AI, and Daniel Ari Friedman's two Zenodo publications grounding Blake in Active Inference and American pragmatism. The project follows the repository's Two-Layer Architecture, Thin Orchestrator Pattern, and Zero-Mock Testing Policy.

## Architecture Rules

### 1. Layering

- **Logging** uses the repository's [standalone logger factory](infrastructure/core/logging/utils.py), which implements the Template logging interface with the standard library. Third-party dependencies are declared in [`pyproject.toml`](pyproject.toml).
- **Domain logic** lives in `src/`:
  - `convergence.py` — the twelve-node convergence analysis between Jiang and Friedman/Blake.
  - `quotations.py` — authoritative quotation registry with timestamps and sources.
  - `generative_model.py` — Active-Inference-style metrics: prior dominance, precision allocation, fourfold balance.
  - `fourfold.py` — Four Zoas as factorized generative-model factors.
  - `manuscript.py` — manuscript injection data builder.
  - `manuscript_validation.py` — citation, link, and figure-reference checks for the canonical manuscript.
  - `viz/` — programmatic figure engine.
- **Tests** live in `tests/` (zero-mock, real I/O, real numerical computation).
- **Orchestration** lives in `scripts/` (thin, importing from `src/`).

### 2. Thin Orchestrators

`scripts/analyze.py`, `scripts/generate_figures.py`, and `scripts/validate_manuscript.py` MUST NOT contain analytical logic. They import from `src.*` and write serialized outputs or exit codes.

### 3. Zero-Mock Testing

All tests in `tests/test_*.py` operate without mocking. Mathematical models, manuscript file integrity, quotation registry consistency, and figure renderers are asserted against real outputs.

## Directory Structure

```
blake_jiang/
├── src/
│   ├── __init__.py
│   ├── convergence.py        Twelve-node convergence model
│   ├── quotations.py         Jiang / Blake / Friedman quotation registry
│   ├── generative_model.py   Precision dynamics, Newton's Sleep metric
│   ├── fourfold.py           Four-Zoas factorized model
│   ├── manuscript.py         Injection-data builder
│   ├── manuscript_validation.py  Citation, link, and figure-reference checks
│   └── viz/                  Programmatic figure engine
├── tests/                    Zero-mock test suite (>=90 % cov target)
├── scripts/                  analyze.py + generate_figures.py + validate_manuscript.py
├── docs/                      Maintained guides and scholarly notes
│   └── manuscript/            12 ordered Markdown sections + config + bib
├── output/                   Disposable working outputs (created on demand)
└── blake_jiang_DAF_v1_05-12-2026.pdf   Rendered manuscript PDF (v1, 2026-05-12)
```

## Maintenance

- Keep secrets out of tracked files. Never force-push or move existing tags.
- Never bypass failing checks. Never edit generated artifacts by hand.
- Follow the [release guide](docs/guides/versioning-and-releases.md) when
  changing working versions. Preserve the historical PDF and its DOI.

## Execution

Standalone (this repository checked out on its own; run from the repository root):

```bash
uv sync --locked --extra dev
uv run --no-sync python -m scripts.analyze
uv run --no-sync python -m scripts.generate_figures
uv run --no-sync python -m scripts.validate_manuscript
uv run --no-sync pytest tests/ --cov=src --cov-fail-under=90
```

Use the [development guide](docs/development.md) to render the canonical
manuscript with the pinned external Template checkout.
