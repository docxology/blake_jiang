# Setup and quickstart — blake_jiang

Install the locked development environment from the repository root with
[uv](https://docs.astral.sh/uv/) and run the native pipeline:

```bash
uv sync --locked --extra dev
uv run --no-sync python -m scripts.analyze
uv run --no-sync python -m scripts.generate_figures
uv run --no-sync python -m scripts.validate_manuscript
uv run --no-sync pytest tests/ --cov=src --cov-report=term-missing --cov-fail-under=90
```

See [../development.md](../development.md) for the pinned manuscript PDF/HTML
render and [docs/verification.md](../verification.md) for the full validation
record.
