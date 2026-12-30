"""Chronology: Blake (1790s) → Pragmatism (1880s) → Active Inference (2003) → Jiang (2024)."""

from __future__ import annotations

from pathlib import Path

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt

from .core import COLORS, MIN_FONT, apply_style, save_and_close


def render_timeline(output_path: Path, dark: bool = False) -> None:
    """Render the multi-century chronology of the convergence."""
    fig = _figure(dark)
    save_and_close(output_path, dark=dark, fig=fig)


def _figure(dark: bool) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(20, 9), constrained_layout=True)
    apply_style(fig, ax, dark=dark)

    ax.set_title(
        "Chronology: Prophecy · Pragmatism · Active Inference · Contemporary Critique",
        fontsize=22,
        fontweight="bold",
        fontfamily="serif",
        pad=18,
        color="white" if dark else "black",
    )

    ax.axhline(0, color=COLORS["text_muted"], linewidth=2.0, alpha=0.85)

    # Stagger labels above and below each cluster while keeping stems at exact years.
    events = [
        (1789, "Songs of Innocence", COLORS["blake"], 0.55, "right"),
        (1793, "America: A Prophecy", COLORS["blake"], 1.88, "center"),
        (1794, "Songs of Experience\n& Book of Urizen", COLORS["blake"], -1.53, "center"),
        (1797, "Four Zoas (begun)", COLORS["blake"], 1.2, "left"),
        (1804, "Milton · Jerusalem (begun)", COLORS["blake"], -0.85, "left"),
        (1820, "Jerusalem (illuminated)", COLORS["blake"], 0.57, "left"),
        (1878, "Peirce: 'How to Make Our\nIdeas Clear'", COLORS["urizenic_blue"], -1.3, "center"),
        (1907, "James: Pragmatism", COLORS["urizenic_blue"], 1.1, "center"),
        (1925, "Mead: lectures on the\nself & generalized other", COLORS["urizenic_blue"], -0.93, "center"),
        (1929, "Dewey: The Quest for Certainty", COLORS["urizenic_blue"], 1.78, "center"),
        (2005, "Friston: Free Energy Principle", COLORS["eden"], -0.86, "right"),
        (2010, "Active Inference\nprocess theory", COLORS["eden"], 0.54, "right"),
        (2018, "Markov blankets of life", COLORS["eden"], -1.44, "right"),
        (2022, "Parr/Pezzulo/Friston:\nActive Inference textbook", COLORS["eden"], 1.22, "right"),
        (2024, "Jiang: Predictive History\nchannel begins", COLORS["jiang"], -2.03, "center"),
        (2026, "Friedman: Doors of Perception\n+ Before Pragmatism", COLORS["accent"], 1.91, "center"),
    ]

    for year, label, color, height, alignment in events:
        ax.vlines(year, 0, height, color=color, linewidth=2.0, alpha=0.85)
        ax.scatter([year], [height], s=120, color=color, zorder=5, edgecolor="black", linewidth=0.8)
        va = "bottom" if height > 0 else "top"
        offset = 0.12 if height > 0 else -0.12
        ax.text(
            year,
            height + offset,
            label,
            ha=alignment,
            va=va,
            fontsize=MIN_FONT - 1,
            color="black" if not dark else "white",
            bbox=dict(
                facecolor=COLORS["box_fill_dark"] if dark else COLORS["box_fill_light"],
                edgecolor=color,
                boxstyle="round,pad=0.35",
                alpha=0.94,
            ),
        )

    # Keep the year scale outside the stem field, including the dense modern end.
    ax.set_xticks(range(1780, 2031, 20))
    ax.tick_params(
        axis="x",
        labelsize=MIN_FONT - 1,
        colors=COLORS["text_muted"] if dark else COLORS["primary"],
    )
    ax.grid(axis="x", color=COLORS["text_muted"], alpha=0.3, linestyle=":")

    legend_patches = [
        mpatches.Patch(color=COLORS["blake"], label="Blake (1790-1820)"),
        mpatches.Patch(color=COLORS["urizenic_blue"], label="Pragmatism (Peirce, James, Mead, Dewey)"),
        mpatches.Patch(color=COLORS["eden"], label="Active Inference (Friston et al.)"),
        mpatches.Patch(color=COLORS["jiang"], label="Jiang (2024-)"),
        mpatches.Patch(color=COLORS["accent"], label="Friedman Zenodo synthesis (2026)"),
    ]
    ax.legend(
        handles=legend_patches,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.065),
        ncol=5,
        fontsize=MIN_FONT - 1,
        frameon=True,
        facecolor=COLORS["background_light"] if dark else "white",
        edgecolor=COLORS["border"] if dark else "#9ca3af",
        labelcolor=COLORS["text_light"] if dark else "black",
    )

    ax.set_xlim(1760, 2050)
    ax.set_ylim(-2.75, 2.6)
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    return fig
