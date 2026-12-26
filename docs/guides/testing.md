# Testing — blake_jiang

Tests live under `tests/` and run with:

```bash
uv sync --locked --extra dev
uv run --no-sync pytest tests/ --cov=src --cov-report=term-missing --cov-fail-under=90
```

Tests are zero-mock, using real numerical computation, real manuscript files,
and temporary directories for generated figures. `conftest.py` maps
`projects.blake_jiang.{src,tests,scripts}` onto the standalone repository
layout. CI in `.github/workflows/ci.yml` runs the suite on Python
3.11–3.15, then runs analysis, figure generation, manuscript validation,
version checking, API index checking, and the standard manuscript render/check.
