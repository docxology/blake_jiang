# Verification guide — blake_jiang

Run the repository checks from a clean checkout:

```bash
uv sync --locked --extra dev
uv run --no-sync python scripts/check_versioning.py
uv run --no-sync python -m scripts.validate_manuscript
uv run --no-sync pytest tests/ --cov=src --cov-report=term-missing --cov-fail-under=90
uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript --check
```

Record both the exact command and observed outcome in the PR or release note.
See [docs/verification.md](../verification.md) for the maintained verification
record.
