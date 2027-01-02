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

<!-- generated model signatures -->

## Public model and rendering signatures

### `src/convergence.py`

- `ConvergenceNode`
- `build_nodes()`
- `validate_nodes_against_registry(nodes: tuple[ConvergenceNode, ...], registry: QuotationRegistry)`
- `summarize_nodes(nodes: tuple[ConvergenceNode, ...])`
- `default_convergence_model()`

### `src/fourfold.py`

- `Zoa`
- `four_zoas()`
- `coordination_matrix()`
- `fourfold_to_active_inference_table()`

### `src/generative_model.py`

- `PrecisionAllocation`
- `PrecisionAllocation.total(self)`
- `PrecisionAllocation.as_distribution(self)`
- `newtons_sleep_metric(alloc: PrecisionAllocation)`
- `fourfold_balance(alloc: PrecisionAllocation)`
- `cleansed_doors_score(alloc: PrecisionAllocation)`
- `is_newtons_sleep(alloc: PrecisionAllocation, threshold: float=1.0)`
- `canonical_regimes()`
- `regime_report()`
- `GaussianBelief`
- `GaussianBelief.variance(self)`
- `gaussian_kl(q: GaussianBelief, p: GaussianBelief)`
- `precision_weighted_posterior(prior: GaussianBelief, evidence: GaussianBelief)`
- `variational_free_energy(q: GaussianBelief, prior: GaussianBelief, evidence: GaussianBelief)`
- `prior_dominance_index(prior: GaussianBelief, evidence: GaussianBelief)`
- `simulate_belief_trajectory(prior: GaussianBelief, evidence: GaussianBelief, steps: int=8)`
- `multi_agent_consensus(agents: list[GaussianBelief], weights: list[float] | None=None)`

### `src/manuscript.py`

- `ManuscriptBuilder`
- `ManuscriptBuilder.generate_injection_data(self)`

### `src/manuscript_validation.py`

- `ValidationIssue`
- `ValidationReport`
- `ValidationReport.ok(self)`
- `ValidationReport.format(self)`
- `bibtex_keys(bib_path: Path)`
- `citation_keys(text: str)`
- `local_link_targets(text: str)`
- `validate_manuscript(manuscript_dir: Path, *, figures_dir: Path | None=None, expected_figures: Iterable[str]=FIGURE_NAMES)`

### `src/quotations.py`

- `Quotation`
- `QuotationRegistry`
- `QuotationRegistry.by_speaker(self, speaker: str)`
- `QuotationRegistry.by_theme(self, theme: str)`
- `QuotationRegistry.by_id(self, quotation_id: str)`
- `QuotationRegistry.themes(self)`
- `QuotationRegistry.count(self)`
- `build_registry()`

### `src/viz/convergence_graph.py`

- `render_convergence_graph(output_path: Path, dark: bool=False)`

### `src/viz/core.py`

- `apply_style(fig: plt.Figure, ax: plt.Axes, dark: bool=False)`
- `save_and_close(output_path: Path, dark: bool=False, fig: plt.Figure | None=None, **savefig_kwargs: Any)`

### `src/viz/fourfold_model.py`

- `render_fourfold_model(output_path: Path, dark: bool=False)`

### `src/viz/markov_blanket.py`

- `render_markov_blanket(output_path: Path, dark: bool=False)`

### `src/viz/precision_dynamics.py`

- `render_precision_dynamics(output_path: Path, dark: bool=False)`

### `src/viz/precision_phase.py`

- `render_precision_phase(output_path: Path, dark: bool=False)`

### `src/viz/timeline.py`

- `render_timeline(output_path: Path, dark: bool=False)`

### `src/viz/triangulation.py`

- `render_triangulation(output_path: Path, dark: bool=False)`
