"""Regression tests for the figure renderers (real PNG I/O, no mocks)."""

from __future__ import annotations

from itertools import combinations
from math import sqrt
from pathlib import Path

import matplotlib.pyplot as plt
import pytest
from matplotlib.collections import LineCollection, PathCollection
from matplotlib.transforms import Bbox

from projects.blake_jiang.src.viz import (
    convergence_graph,
    fourfold_model,
    precision_phase,
    timeline,
    render_convergence_graph,
    render_fourfold_model,
    render_markov_blanket,
    render_precision_dynamics,
    render_precision_phase,
    render_timeline,
    render_triangulation,
)


_RENDERERS = [
    ("convergence_graph", render_convergence_graph),
    ("fourfold_model", render_fourfold_model),
    ("markov_blanket", render_markov_blanket),
    ("precision_dynamics", render_precision_dynamics),
    ("precision_phase", render_precision_phase),
    ("timeline", render_timeline),
    ("triangulation", render_triangulation),
]


@pytest.mark.parametrize("name,render_fn", _RENDERERS)
def test_render_writes_nonempty_light_png(tmp_path: Path, name: str, render_fn) -> None:
    out = tmp_path / f"{name}_light.png"
    render_fn(out, dark=False)
    assert out.is_file()
    assert out.stat().st_size > 1000


@pytest.mark.parametrize("name,render_fn", _RENDERERS)
def test_render_writes_nonempty_dark_png(tmp_path: Path, name: str, render_fn) -> None:
    out = tmp_path / f"{name}_dark.png"
    render_fn(out, dark=True)
    assert out.is_file()
    assert out.stat().st_size > 1000


def test_renderers_create_parent_dirs(tmp_path: Path) -> None:
    out = tmp_path / "nested" / "sub" / "convergence.png"
    render_convergence_graph(out)
    assert out.is_file()


def _label_boxes(ax, renderer):
    labels = [ax.title, *ax.texts]
    if ax.axison:
        # Locators may also produce ticks beyond the visible range.
        for axis in (ax.xaxis, ax.yaxis):
            low, high = axis.get_view_interval()
            labels.extend(
                tick.label1 for tick in axis.get_major_ticks()
                if low <= tick.get_loc() <= high
            )
        labels.extend([ax.xaxis.label, ax.yaxis.label])
    return {
        text: (text.get_bbox_patch() or text).get_window_extent(renderer)
        for text in labels if text.get_visible() and text.get_text()
    }


def _check_markers(ax, renderer, boxes) -> None:
    for marks in ax.collections:
        if isinstance(marks, LineCollection):
            for segment in marks.get_segments():
                stem = Bbox(marks.get_transform().transform(segment))
                for text, box in boxes.items():
                    assert not box.overlaps(stem), text.get_text()
        if isinstance(marks, PathCollection):
            # Scatter sizes are in square points. Compare in display pixels.
            radius = renderer.points_to_pixels(sqrt(marks.get_sizes()[0]) / 2)
            for x, y in marks.get_offset_transform().transform(marks.get_offsets()):
                for text, box in boxes.items():
                    assert not box.padded(radius).contains(x, y), text.get_text()


@pytest.mark.parametrize("dark", [False, True])
@pytest.mark.parametrize("chart", [timeline, fourfold_model, precision_phase, convergence_graph])
def test_layout_keeps_labels_clear(chart, dark: bool) -> None:
    """Measure real typeset text, label boxes and markers at the export resolution."""
    with plt.rc_context():
        fig = chart._figure(dark)
        try:
            fig.set_dpi(200)
            fig.canvas.draw()
            ax = fig.axes[0]
            renderer = fig.canvas.get_renderer()
            boxes = _label_boxes(ax, renderer)
            _check_markers(ax, renderer, boxes)
            legend = ax.get_legend().get_window_extent(renderer)
            for text, box in boxes.items():
                assert fig.bbox.contains(box.x0, box.y0), text.get_text()
                assert fig.bbox.contains(box.x1, box.y1), text.get_text()
                assert not box.overlaps(legend), text.get_text()
                if text.get_text() == "prior":
                    assert ax.bbox.contains(box.x0, box.y0)
                    assert ax.bbox.contains(box.x1, box.y1)
            for (a, first), (b, second) in combinations(boxes.items(), 2):
                assert not first.overlaps(second), (a.get_text(), b.get_text())

            if chart in (fourfold_model, convergence_graph):
                cards, expected = (4, 2) if chart is fourfold_model else (12, 3)
                assert len(ax.patches) == cards
                for card in ax.patches:
                    bounds = card.get_window_extent(renderer)
                    assert ax.bbox.contains(bounds.x0, bounds.y0)
                    assert ax.bbox.contains(bounds.x1, bounds.y1)
                    assert not bounds.overlaps(legend)
                    contents = [b for b in boxes.values() if bounds.overlaps(b)]
                    assert len(contents) == expected
                    for box in contents:
                        assert bounds.contains(box.x0, box.y0)
                        assert bounds.contains(box.x1, box.y1)
        finally:
            plt.close(fig)
