# Analysis and figure production

Run these commands from the project root after completing the
[development setup](../development.md).

| Command | Python entry point | Default output |
| --- | --- | --- |
| `uv run python -m scripts.analyze` | [`scripts.analyze.main(output_dir=None)`](../../scripts/analyze.py) | `output/data/manuscript_injection.json` |
| `uv run python -m scripts.generate_figures` | [`scripts.generate_figures.main(output_dir=None)`](../../scripts/generate_figures.py) | 14 PNGs in `output/figures/` |
| `uv run python -m scripts.validate_manuscript` | [`scripts.validate_manuscript.main(manuscript_dir=None, figures_dir=None)`](../../scripts/validate_manuscript.py) | Validation summary on stdout; exit code 0 on success, 1 on failure |

All three functions accept `pathlib.Path` arguments when overriding the
default directories programmatically. The analysis and figure commands create
their output directory as needed and print the absolute paths they write. The
analysis returns one path. Figure generation returns a list in render order,
with light then dark for each figure. The validation command returns a process
exit code. The module commands use their defaults and offer no command-line
directory option.

## Individual figures

[The `src.viz` package](../../src/viz/__init__.py) exports
`render_triangulation`, `render_convergence_graph`, `render_fourfold_model`,
`render_precision_dynamics`, `render_precision_phase`, `render_timeline`, and
`render_markov_blanket`. Each accepts `(output_path: Path, dark: bool = False)`,
writes one image, and returns `None`. Pass an explicit suffix such as `.png`.
Both command variants use the same basename as the renderer after removing
`render_`, followed by `_light.png` or `_dark.png`.

The shared [internal render helpers](../../src/viz/core.py) apply Matplotlib
style and save figures. `apply_style(fig, ax, dark=False)` changes the current
Matplotlib style and the figure and axes backgrounds.
`save_and_close(output_path, dark=False, fig=None, **savefig_kwargs)` creates
parent directories, saves the supplied or current figure with 200 DPI and a
tight bounding box by default, and closes it after saving.

[The pinned Template procedure](../development.md#render-the-manuscript)
reads the light figures from the same checkout and renders the PDF and HTML.
