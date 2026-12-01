---
name: tavotto
description: "Ship every figure as a file the user can open and hand-edit in Tavotto (tavotto.com, local matplotlib GUI editor): a SELF-CONTAINED .py that redraws the figure, plus the data CSV it reads, alongside the rendered output. Load whenever producing a figure the user will adjust by hand, or when they say Tavotto, 交付包, or ask for the plotting script. Visual/journal rules live in sci-figure-requirement and nature-figure; this skill only governs making the output editable."
---

# Tavotto-editable figure output

Tavotto is a local matplotlib GUI editor. It opens a **plotting script**, runs
it, and lets the user drag/restyle the resulting matplotlib objects. Each edit
is stored in a sidecar beside the figure — the `.py` is never rewritten — so
re-running the script on new data re-applies the edits.

So a figure is only hand-editable if the script that draws it **runs standalone
on the user's machine**. That is all this skill governs.

## Ship three things

```
fig1_h_ratio_boxplot.py     # the script Tavotto opens
fig1_h_data.csv             # the data it reads
fig1_h_ratio_boxplot.pdf    # the rendered output
```

Keep them in one folder with a shared stem. Add a `_stats.csv` when the script
annotates p-values or fitted numbers it did not compute itself.

## Rules the script must satisfy

1. **Imports only `pathlib`, `numpy`, `pandas`, `matplotlib`.** Nothing from
   the project, nothing from the sandbox.
2. **No kernel helpers.** `apply_sci_figure_style()`, `sci_figure_size()`,
   `save_sci_figure()`, `check_sci_figure()`, `apply_figure_style()`,
   `panel_letter()`, `nature_box()` and friends do not exist on the user's
   machine. Inline the equivalent rcParams into the script's own
   `apply_style()`, and define its own `panel_letter()`.
3. **No absolute paths.** Resolve data from the script's own directory:
   ```python
   HERE = Path(__file__).resolve().parent
   DATA = HERE / "fig1_h_data.csv"
   ```
4. **No notebook state.** Every value the figure needs is either in the CSV or
   a literal in the script.
5. **`build()` returns the figure; only `__main__` writes it.** Tavotto calls
   the drawing code without wanting a file written.
   ```python
   def build():
       ...
       return fig

   if __name__ == "__main__":
       build().savefig(OUT)
       print("wrote", OUT)
   ```
6. **`pdf.fonttype = 42`** (and `svg.fonttype = "none"`) so text stays real
   text, not outlines.

Use the loaded skills' helpers to *check* the figure in session
(`check_sci_figure(fig)`); never to *build* the delivered one.

## Keep it editable, not just runnable

Group the script so one change touches one place — a `# ---- palette` block
near the top and a `# ---- layout` block for geometry. The user edits colours
and spacing far more often than anything else.

## Before handing over

```python
tavotto_check_package("/path/to/folder")   # kernel.py — mechanical check
```

It verifies the three files are present and the script satisfies rules 1-6. It
cannot verify the numbers are right — re-derive those from source yourself.

`save_artifacts` rejects absolute host paths: copy the files into the workspace
first, then save the `.py`, the CSV(s) and the rendered output together.
