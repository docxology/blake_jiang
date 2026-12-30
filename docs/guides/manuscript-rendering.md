# Manuscript rendering — blake_jiang

The canonical manuscript lives in `docs/manuscript/`:

- `config.yaml` — paper title, subtitle, development version, author, publication
  metadata, and the ordered `files` list of the 12 sections
- `references.bib` — bibliography
- the 12 ordered sections from `00_abstract.md` through `99_references.md`
- `preamble.md` — LaTeX preamble declarations
- `figures/` — figure registry notes; generated light PNGs live under
  `output/figures/`

The working title page gives the essay's writing date and identifies the
development copy. Use the [historical citation](versioning-and-releases.md#historical-citations)
for the original Zenodo paper.

## Standard offline render

The repository-standard renderer validates that every section listed in
`files` exists, is non-empty, and contains no unresolved placeholders
(`{{token}}` or `<<TOKEN>>`), then writes Markdown and HTML plus a
deterministic SHA-256 manifest under the ignored `output/manuscript/` directory:

```bash
uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript --check
```

`--check` verifies that sources and rendered outputs match
`output/manuscript/render_manifest.json`. Rendered output is regenerable and
never hand-edited.

## Pinned Template publication render

The published PDF/HTML recipe uses the pinned `docxology/template` checkout
and the seven generated light figures; see
[../development.md](../development.md) for exact commands. The historical
May 12, 2026 version 1 PDF at
`blake_jiang_DAF_v1_05-12-2026.pdf` remains the published artifact.
