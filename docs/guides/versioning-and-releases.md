# Versioning and releases — blake_jiang

`blake_jiang` uses Semantic Versioning. The current version is `1.0.0`, and it
must agree in:

- `pyproject.toml` → `[project].version`
- `src/viz/__init__.py` → `__version__`
- `CITATION.cff` → `version`
- newest released heading in `CHANGELOG.md`

Run the consistency check with:

```bash
uv run --no-sync python scripts/check_versioning.py
```

## Release checklist

1. Regenerate analysis data, figures, and the standard manuscript render;
   run the tests and validation commands in [../verification.md](../verification.md).
2. Update `CHANGELOG.md` under a new released heading and add
   `docs/releases/v<version>.md` with validation evidence.
3. Tag and publish only with maintainer authorization. Never move or delete
   tags, published PDFs, or minted DOIs; the Zenodo DOI
   `10.5281/zenodo.20144984` identifies the historical v1 release.
