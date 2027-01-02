# Repository standard compliance — blake_jiang

This repository follows the docxology public-repository standard described in
`docxology/template_docxology_public` (`compliance_profile.yaml`, version 0.2.0).

## Status

- Required layout: `docs/`, `docs/manuscript/`, `docs/api/`, `docs/guides/`, `tests/`, `.github/workflows/`.
- Release metadata: `README.md`, `LICENSE`, `CITATION.cff`, `CHANGELOG.md`, `AGENTS.md`, `CONTRIBUTING.md`, package manifest.
- Verification: see [verification.md](verification.md).
- Deviations/notes: see the open issues and release records in this repository.

## Project verification

Maintained Python packages require Python 3.14 or newer. Check 3.14 and 3.15 with the
locked dependencies. Use current stable uv, review resolver changes and document any
compatibility holds. Review nested manifests, interpreter pins and CI together.

The package tests require 90% source coverage. Run the analysis, generate the figures and validate the manuscript before checking the distribution in a clean environment.

Run the API drift check, render the manuscript and verify its manifest from the repository root.

```bash
python scripts/check_api_docs.py
python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript --check
```

### Public Sidecar

This owned public project opts into the minimal Sidecar under the exact name
`blake_jiang`. Keep only `manifest.toml` and `.sidecar-lock.toml` in `.docxology/`, as
plain UTF-8 files with LF endings and mode 100644. Verify the identity, visibility and
default branch before adopting this option elsewhere. Omit the opt-in for private or
richer installations.
