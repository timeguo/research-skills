"""Helpers for the plotting-results skill.

use_style()       apply the MATLAB-like style
red_shades(n)     n reds from light to dark, for a sweep over one quantity
sweep_colorbar()  colorbar that replaces the legend for long sweeps
check_figure()    report broken figure rules
save_figure()     save a PNG with the caption below, and a PDF without it
"""
import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.cm import ScalarMappable
from matplotlib.collections import PathCollection
from matplotlib.colors import LinearSegmentedColormap, LogNorm, Normalize, to_rgb
from matplotlib.ticker import FixedFormatter

STYLE = Path(__file__).resolve().parent.parent / "matlab.mplstyle"

MAX_SERIES = 3       # figure rule: 1 to 3 series per graph
MAX_SWEEP_LINES = 6  # beyond this, neighboring reds are hard to tell apart in a legend
MAX_GRAPHS = 4       # figure rule: at most 4 graphs (sets of axes) per figure

# The lightest red is still visible on white; the darkest is still visibly red.
REDS = LinearSegmentedColormap.from_list("sweep_reds", ["#F9A8A0", "#E03127", "#5E0008"])


def use_style():
    plt.style.use(str(STYLE))


def red_shades(n):
    """Return n shades of red, light to dark. Assign darker shades to larger values."""
    if n < 1:
        raise ValueError(f"red_shades needs at least 1 value, got {n}")
    return [REDS(0.5)] if n == 1 else [REDS(p) for p in np.linspace(0, 1, n)]


def sweep_colorbar(fig, ax, values, label, log=False):
    """Add a red colorbar. Returns a function that maps a value to its color."""
    norm = (LogNorm if log else Normalize)(min(values), max(values))
    mappable = ScalarMappable(norm=norm, cmap=REDS)
    fig.colorbar(mappable, ax=ax, label=label)
    return lambda value: REDS(norm(value))


def _is_colorbar(ax):
    return ax.get_label() == "<colorbar>"


def _has_unit(label):
    return any(a in label and b in label.split(a, 1)[1] for a, b in ("()", "[]"))


def _is_category_axis(axis):
    formatter = axis.get_major_formatter()
    return isinstance(formatter, FixedFormatter) or type(formatter).__name__ == "StrCategoryFormatter"


def _unlabelled(ax):
    """Count data drawn without a legend label. Matplotlib gives these '_child' or '_container'."""
    lines = [x for x in ax.lines if str(x.get_label()).startswith("_child")]
    points = [x for x in ax.collections
              if isinstance(x, PathCollection) and str(x.get_label()).startswith("_child")]
    bars = [x for x in ax.containers if str(x.get_label()).startswith("_container")]
    return len(lines) + len(points) + len(bars)


def check_figure(fig, sweep=False, max_graphs=MAX_GRAPHS):
    """Print every broken rule and return them as a list. An empty list means none were found."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    problems = []
    axes = [ax for ax in fig.axes if not _is_colorbar(ax) and ax.get_visible()]
    has_colorbar = any(_is_colorbar(ax) for ax in fig.axes)

    if len(axes) > max_graphs:
        problems.append(f"{len(axes)} graphs in the figure; the limit is {max_graphs}")

    for i, ax in enumerate(axes, 1):
        where = f"Graph {i}: "
        title = ax.get_title().strip()
        if not title:
            problems.append(where + "no title; add a short claim")
        elif ax.title.get_window_extent(renderer).width > fig.bbox.width / _columns(ax):
            problems.append(where + "title is wider than the graph; shorten it")

        for name, axis in (("x", ax.xaxis), ("y", ax.yaxis)):
            label = axis.get_label_text().strip()
            if not label:
                problems.append(where + f"no {name}-axis label")
            elif not _has_unit(label) and not _is_category_axis(axis):
                problems.append(where + f"{name}-axis label '{label}' has no unit; "
                                        "use '(unitless)' if there is none")

        for text in [ax.title, ax.xaxis.label, ax.yaxis.label,
                     *ax.get_xticklabels(), *ax.get_yticklabels()]:
            if text.get_text() and to_rgb(text.get_color()) != (0.0, 0.0, 0.0):
                problems.append(where + f"text '{text.get_text()}' is not black")

        if ax.texts:
            problems.append(where + f"{len(ax.texts)} annotation(s); move them to the caption")

        if sweep and has_colorbar:
            continue  # the colorbar replaces the legend and the line limit

        count = len(ax.get_legend_handles_labels()[0])
        hidden = _unlabelled(ax)
        if hidden:
            problems.append(where + f"{hidden} series without a label; add label=, "
                                    "or label a reference line '_ref'")
        limit = MAX_SWEEP_LINES if sweep else MAX_SERIES
        if count + hidden > limit:
            fix = "use sweep_colorbar or fewer values" if sweep else "split the graph"
            problems.append(where + f"{count + hidden} series; the limit is {limit}, so {fix}")
        if ax.get_legend() is None and not fig.legends:
            problems.append(where + "no legend; call ax.legend()")

    print("\n".join("PROBLEM: " + p for p in problems) if problems else
          "OK: no rule broken. Now view the saved image.")
    return problems


def _columns(ax):
    spec = ax.get_subplotspec()
    return spec.get_gridspec().ncols if spec else 1


def save_figure(fig, path, caption):
    """Save <path>.pdf without the caption and <path>.png with the caption below the figure."""
    if not caption or not caption.strip():
        raise ValueError("Every figure needs a caption: what is plotted, the conditions, "
                         "and what to notice.")
    base = Path(path)
    if base.suffix in {".png", ".pdf"}:
        base = base.with_suffix("")
    base.parent.mkdir(parents=True, exist_ok=True)
    pdf, png = Path(f"{base}.pdf"), Path(f"{base}.png")

    fig.savefig(pdf, bbox_inches="tight")

    size = 10
    # A sans-serif character is about half as wide as its point size; 72 points = 1 inch.
    characters = int(fig.get_figwidth() * 72 / (size * 0.5))
    text = fig.text(0.02, -0.03, textwrap.fill(" ".join(caption.split()), characters),
                    ha="left", va="top", fontsize=size, color="black")
    fig.savefig(png, bbox_inches="tight")
    text.remove()
    print(f"Saved {png} (with caption) and {pdf} (for LaTeX)")
    return png, pdf
