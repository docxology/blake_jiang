# Versioning and releases for blake_jiang

Use calendar versions in `YYYY.MM.DD` form for new development. The first
numbered heading in the [changelog](../../CHANGELOG.md) identifies the
working version. Mark it `(planned)` until release. For another revision
on the same day append a positive number, for example `2026.12.30.1`.

Keep the working version aligned across `pyproject.toml`, `src/viz/__init__.py`,
`CITATION.cff`, `codemeta.json` and `paper.version` in
[config.yaml](../manuscript/config.yaml). The package record in `uv.lock`
uses PEP 440 normalization. Leave publication dates unset and mark the
working manuscript `unreleased`. Run the checks from the repository root.

```bash
uv run --no-sync python scripts/check_versioning.py
uv run --no-sync pytest tests/test_versioning.py -q
```

## Historical citations

- Cite the [May 12, 2026 essay](../../blake_jiang_DAF_v1_05-12-2026.pdf)
  with its original Zenodo v1 DOI [10.5281/zenodo.20144984](https://doi.org/10.5281/zenodo.20144984).
  The [README](../../README.md) includes the bibliographic entry.
- For the software release dated December 25, 2026, see the
  [1.0.0 release record](../releases/v1.0.0.md).

## Release checklist

1. With maintainer authorization, replace the planned heading with a dated
   entry and record the actual software release date in `CITATION.cff` and
   `codemeta.json`. Update manuscript publication fields only for a verified
   publication of that edition.
2. Regenerate analysis data, figures and both manuscript renders. Run the
   [verification commands](../verification.md) and record the results in
   `docs/releases/v<version>.md`.
3. Tag and publish only with maintainer authorization. Never move or delete
   tags, published PDFs or minted DOIs.
