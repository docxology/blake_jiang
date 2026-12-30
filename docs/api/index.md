# API index — `blake_jiang`

For the development version, see the [changelog](../../CHANGELOG.md).
Detailed signatures and behavior live in
[models.md](models.md) and [commands-and-rendering.md](commands-and-rendering.md).

## Research models (`src/`)

| Module | Public surface |
| --- | --- |
| [`src.quotations`](../../src/quotations.py) | `SPEAKERS`, `Quotation`, `QuotationRegistry`, `build_registry()` — timestamped quotation registry |
| [`src.convergence`](../../src/convergence.py) | `ConvergenceNode`, `build_nodes()`, `validate_nodes_against_registry()`, `summarize_nodes()`, `default_convergence_model()` — twelve-node convergence model |
| [`src.fourfold`](../../src/fourfold.py) | `Zoa`, `four_zoas()`, `coordination_matrix()`, `fourfold_to_active_inference_table()` — Four Zoas mapping |
| [`src.generative_model`](../../src/generative_model.py) | `PrecisionAllocation`, `newtons_sleep_metric()`, `fourfold_balance()`, `cleansed_doors_score()`, `is_newtons_sleep()`, `canonical_regimes()`, `regime_report()`, Gaussian belief update functions |
| [`src.manuscript`](../../src/manuscript.py) | `ManuscriptBuilder.generate_injection_data()` — JSON-serializable analysis inputs |
| [`src.manuscript_validation`](../../src/manuscript_validation.py) | Citation, relative-link, and figure-reference validation for `docs/manuscript/` |
| [`src.viz`](../../src/viz/__init__.py) | `FIGURE_NAMES` and renderers `render_triangulation`, `render_convergence_graph`, `render_fourfold_model`, `render_precision_dynamics`, `render_precision_phase`, `render_timeline`, `render_markov_blanket` |

## Commands and scripts

| Entry point | Purpose |
| --- | --- |
| `python -m scripts.analyze` | Write `output/data/manuscript_injection.json` |
| `python -m scripts.generate_figures` | Render 14 light/dark PNGs under `output/figures/` |
| `python -m scripts.validate_manuscript` | Validate manuscript citations, links, and figures |
| [`scripts/render_manuscript.py`](../../scripts/render_manuscript.py) | Validate/render the standard manuscript surface offline and verify its manifest |
| [`scripts/check_versioning.py`](../../scripts/check_versioning.py) | Check version consistency across metadata files |
| [`scripts/check_api_docs.py`](../../scripts/check_api_docs.py) | Verify `docs/api/index.md` covers public package modules |
| [`infrastructure.core.logging.utils`](../../infrastructure/core/logging/utils.py) | `get_logger(name=None)` standard-library logger factory |
