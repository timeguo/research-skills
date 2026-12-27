---
name: plotting-results
description: Creates simple, readable research figures in matplotlib using line, scatter, and bar plots, default MATLAB colors, minimal text, and explanatory captions. Use for any plot, chart, graph, or figure of experimental or simulated data, including figures for reports and papers. Use this instead of the dataviz skill.
---

# Plotting results

Each figure makes one point that the reader sees at a glance. Do not use the dataviz skill.

## Workflow

```
- [ ] 1. Write the point of the figure as one sentence
- [ ] 2. Choose the plot type
- [ ] 3. Plot with the style file and helpers
- [ ] 4. Run check_figure and fix every problem
- [ ] 5. View the saved PNG and fix what looks wrong
```

If step 1 needs two sentences, make two figures.

## Rules

**Plot type.** Use the simplest one that shows the point. Use another type only if none of these fits, and tell the user why.

| Data | Plot |
|---|---|
| A quantity that changes continuously | Line |
| Relationship between two measured quantities | Scatter |
| Comparison across categories | Bar, with the axis starting at zero |

**Amount of data**
- 1 to 3 data series per graph.
- Exception: a sweep over values of one quantity may have up to 6 lines. Beyond 6, use a colorbar instead of a legend, or plot fewer values.
- At most 4 graphs (sets of axes) per figure, unless the user asks for more.

**Color**
- Different series: default MATLAB colors, in order. The style file sets them.
- Diverging values: blue (`color="C0"`) for negative, red (`color="C6"`) for positive.
- When mixing plot types on one graph, set `color="C0"`, `color="C1"`, and so on. Otherwise matplotlib gives the first series of each type the same color.
- A sweep over one quantity: shades of red from `red_shades()`, darker for larger values.

**Text**
- All text is black.
- Title: a short claim, such as "Larger batches reduce loss variance", not "Loss vs. batch size".
- Axis labels: with units, such as "Time (s)", or with "(unitless)" or "(a.u.)". Category axes need no unit.
- Legend: always, even for one series. Name its entries in plain words, not variable names.
- Nothing else on the graph. Annotations, text boxes, and statistics go in the caption.

**Caption.** It goes below the figure and has two to four sentences: what is plotted, the conditions, what error bars or bands mean, and what the reader should notice.

**Honesty.** Show uncertainty when it is available, and say what it represents. State any smoothing, excluded data, or cut axis in the caption.

## Code

Requires `matplotlib` and `numpy`.

```python
import sys
sys.path.insert(0, "${CLAUDE_SKILL_DIR}/scripts")
from plot_helpers import use_style, red_shades, sweep_colorbar, check_figure, save_figure
import matplotlib.pyplot as plt

use_style()
fig, ax = plt.subplots()
ax.plot(t, loss_small, label="Batch size 32")
ax.plot(t, loss_large, label="Batch size 256")
ax.set(xlabel="Training step (thousands)", ylabel="Validation loss (unitless)",
       title="Larger batches reach a lower loss")
ax.legend()

check_figure(fig)
save_figure(fig, "figures/batch_size", caption="Validation loss during training for two batch sizes. ...")
```

For a sweep:

```python
for value, color in zip(values, red_shades(len(values))):
    ax.plot(x, y[value], color=color, label=f"{value} K")
check_figure(fig, sweep=True)
```

- `check_figure` prints each broken rule. Fix them and run it again until it prints `OK`. If the user asked for an exception, keep it and tell them which rule it breaks.
- `save_figure` writes a PNG with the caption underneath, for viewing alone, and a PDF without it, for LaTeX, where the caption belongs in `\caption{}`.
- Draw reference lines, such as a theoretical limit, in black dashes. Give them a label starting with `_ref` and explain them in the caption.

If the project plots in MATLAB, follow the same rules with MATLAB's default color order and a white background.

## Look at the result

The checker cannot judge meaning. View the PNG: Is the point visible within a few seconds? Does the data support the title? Does anything overlap? Is it readable at print size?
