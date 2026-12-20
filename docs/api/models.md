# Research models

These module paths apply when running Python from the project checkout.
The [methodology](../methodology.md) explains how the manuscript interprets
the model. The numerical outputs are illustrative.

## Quotations and convergence

[`src.quotations`](../../src/quotations.py) exposes:

- `SPEAKERS`, the tuple of accepted speaker names.
- `Quotation(quotation_id, speaker, text, source, theme, timestamp="")`, an
  immutable attribution record. Unknown speakers and blank IDs or text
  raise `ValueError`.
- `QuotationRegistry(entries=())`, an immutable collection. `by_speaker`
  matches an accepted name exactly. `by_theme` trims and folds the query to
  lowercase. They return tuples and raise `ValueError` for an unsupported
  speaker or blank theme, respectively. `by_id` returns the first exact
  match or raises `KeyError`. `themes()` returns distinct labels in first
  appearance order, and `count()` returns the entry count.
- `build_registry()`, the curated registry used by the study.
  [Quotation provenance](../quotation_provenance.md) gives the source details.

[`src.convergence`](../../src/convergence.py) defines the immutable
`ConvergenceNode` record. Its constructor accepts `node_id`, `name`, `jiang_quote_id`, `blake_quote_id`,
`friedman_quote_id`, `formal_counterpart`, and `commentary`. The ID must be
between 1 and 12, and every string field must be nonblank.
`build_nodes()` returns the canonical 12 nodes in study order.
`validate_nodes_against_registry(nodes, registry)` returns `None` and raises
`KeyError` if any reference is missing. `summarize_nodes(nodes)` returns
`node_count`, `names`, and `formal_counterparts`.
`default_convergence_model()` constructs and validates the `(nodes, registry)`
pair.

## Fourfold model and precision metrics

[`src.fourfold`](../../src/fourfold.py) defines `Zoa`, an immutable record
with nonblank `name`, `faculty`, `active_inference_role`,
`pathology_when_dominant`, and `pathology_when_silent` fields.
`four_zoas()` returns the four canonical records.
`coordination_matrix()` maps six pair keys to descriptions, with one key per pair.
`fourfold_to_active_inference_table()` returns one dictionary per Zoa,
using `zoa` for the name field.

[`src.generative_model`](../../src/generative_model.py) accepts a
`PrecisionAllocation(prior_precision, sensory_precision, affective_precision,
imaginative_precision)`. Channels must be finite and nonnegative, with
at least one positive. `total()` returns the sum. `as_distribution()` divides each channel by that
sum in constructor order. A normalized result requires a finite sum. The
constructor checks individual values, so very large finite channels can
overflow when added.

| Function | Result |
| --- | --- |
| `newtons_sleep_metric(alloc)` | Prior precision divided by the total of the other channels. Returns positive infinity if those channels are zero. |
| `fourfold_balance(alloc)` | Shannon entropy in nats, omitting shares at or below `1e-12`. |
| `cleansed_doors_score(alloc)` | Entropy normalized by `log(4)` and weighted by the non-prior share. |
| `is_newtons_sleep(alloc, threshold=1.0)` | True when the ratio exceeds the threshold. Rejects a negative threshold. |
| `canonical_regimes()` | Allocations keyed by `newtons_sleep`, `twofold_generation`, `threefold_beulah`, and `fourfold_eden`. |
| `regime_report()` | Rows with `regime`, `newtons_sleep_metric`, `fourfold_balance_nats`, `cleansed_doors_score`, and `is_newtons_sleep`. The three metrics are rounded to four decimal places. |

## Gaussian updates

The same module defines `GaussianBelief(mean, precision)`. Both arguments
must be finite, and precision must be strictly positive. `variance` is a
read-only property equal to the reciprocal of precision.

| Function | Result |
| --- | --- |
| `gaussian_kl(q, p)` | Directed divergence from `q` to `p`. |
| `precision_weighted_posterior(prior, evidence)` | Updated Gaussian with summed precision and a precision-weighted mean. |
| `variational_free_energy(q, prior, evidence)` | Expected negative log likelihood under `q` plus divergence from `q` to the prior. |
| `prior_dominance_index(prior, evidence)` | Prior precision divided by evidence precision. |
| `simulate_belief_trajectory(prior, evidence, steps=8)` | List starting with the prior followed by one update per step. Pass an integer of at least one. |
| `multi_agent_consensus(agents, weights=None)` | Gaussian pooling of at least one belief. Omitted weights are all one. Supplied weights must align with the beliefs, be finite and nonnegative, and yield finite, strictly positive pooled precision. |

## Manuscript data

[`src.manuscript.ManuscriptBuilder()`](../../src/manuscript.py) loads the
validated nodes and quotation registry. `generate_injection_data()` returns
a JSON-serializable dictionary used by the [analysis command](commands-and-rendering.md).
It includes `node_count`, `quotation_count`, `speakers`, `theme_count`,
`node_names`, `fourfold_rows`, and `regimes`, plus the Newton's Sleep and
Cleansed Doors scores for the `fourfold_eden` and `newtons_sleep` regimes.
The scalar keys are `newtons_sleep_metric_at_sleep`,
`newtons_sleep_metric_at_eden`, `cleansed_doors_score_at_eden`, and
`cleansed_doors_score_at_sleep`. All four are rounded to four decimal places.
