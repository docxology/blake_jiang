# Getting started — blake_jiang

Blake, Jiang, and the Architecture of Intelligence is a Python analysis and
manuscript pipeline triangulating Jiang Xueqin's AI lecture, William Blake's
Single Vision, and Active Inference.

## Setup and checks

From the repository root with [uv](https://docs.astral.sh/uv/) installed:

```bash
uv sync --locked --extra dev
uv run --no-sync python -m scripts.analyze
uv run --no-sync python -m scripts.generate_figures
uv run --no-sync python -m scripts.validate_manuscript
uv run --no-sync pytest tests/
uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript --check
```

The native commands write analysis data to `output/data/` and figures to
`output/figures/`. Inspect [../verification.md](../verification.md) for what
each check proves, [../development.md](../development.md) for the pinned
Template PDF/HTML render, and
[../repository-standard.md](../repository-standard.md) for the repository
contract.
