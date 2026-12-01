---
name: sci-figure-requirement
description: "House figure specification for journal submission: Arial 6-14pt, line widths 0.25-1.5pt, black axes 0.5-1.5pt, 12-17 cm width, 300/600/1200 dpi by image class, PDF while drafting and TIFF only on final sign-off, no JPG, title under 15 words. Load before rendering any figure that will go into a manuscript, submission package, or slide for a supervisor, and when exporting, resizing, or re-saving an existing figure to meet publisher requirements."
---

# Scientific figure requirements (house standard)

Apply these five rules to every figure built for a manuscript or submission.
`kernel.py` is auto-loaded with this skill — call `apply_sci_figure_style()`
before plotting and `save_sci_figure(...)` instead of `fig.savefig(...)`.

## 1. Resolution and colour mode

| Image class | Minimum dpi | Colour mode |
|---|---|---|
| Colour image | 300 | RGB |
| Black-and-white line art | 1200 | bitmap/1-bit or pure black on white |
| Greyscale image | 600 | 8-bit grey |

Pass the class as `kind="color" | "line" | "gray"`; the dpi follows from it.
Never submit CMYK unless the journal asks — the house default is RGB.

## 2. Fonts and lines

- Arial everywhere, including tick labels, panel letters, and text inside the
  plot. `apply_sci_figure_style()` sets a fallback chain
  (Arial -> Helvetica -> Liberation Sans -> DejaVu Sans) and warns if Arial is
  not installed; fix the font rather than shipping a substitute.
- Font size **6-14 pt**. Below 6 pt is unreadable after reduction; above 14 pt
  is out of scale with body text. Panel letters at the top of the range, tick
  labels at the bottom.
- Data line width **0.25-1.5 pt**.
- Axis lines **black**, width **0.5-1.5 pt**.

## 3. File format

- **While drafting: PDF.** This is the default and stays the default until the
  user says the figure is final ("最终定版" or an explicit equivalent).
- **On final sign-off only: TIFF** (LZW-compressed), alongside the PDF.
- **Never JPG.** Lossy compression leaves artefacts around text and thin lines.

`save_sci_figure(fig, "fig1", kind="color")` writes `fig1.pdf`.
`save_sci_figure(fig, "fig1", kind="color", final=True)` writes `fig1.pdf`
and `fig1.tiff`.

## 4. Content

- Figure title: concise, **under 15 words**.
- Legend: spell out every symbol, colour, abbreviation, error bar, and n.
  A reader should not need the Methods to decode the panel.
- Insets must be sharp and noise-free; do not upscale a low-resolution crop.

## 5. Size and proportion

- Width **12-17 cm** (single ~8.5 cm is below the house floor; use 12 cm as the
  narrow case and 17 cm as full width).
- Preserve the aspect ratio. Never stretch or squeeze to fill a slot — resize
  both dimensions together, or re-render at the target width.
- `sci_figure_size(width_cm=17, aspect=0.618)` returns the inch tuple for
  `plt.subplots(figsize=...)`.

## Workflow

1. `apply_sci_figure_style()` - once per kernel, before creating figures.
2. `fig, ax = plt.subplots(figsize=sci_figure_size(17, 0.6))`.
3. Plot. Keep every text element inside 6-14 pt.
4. `report = check_sci_figure(fig)` - lists violations (font size, line width,
   non-black or out-of-range axis lines, width outside 12-17 cm). Fix what it
   reports before saving.
5. `save_sci_figure(fig, "fig1", kind="color")` - PDF while drafting; add
   `final=True` only after the user signs the figure off.
6. `save_artifacts` the returned paths.

## Checking a figure you did not build

For an existing raster file, `inspect_image_spec(path)` reports pixel size,
dpi tag, colour mode, and the physical width those imply, so you can tell
whether it already meets rules 1 and 5 or must be re-rendered from source.
Re-saving a low-dpi raster at a higher dpi does not add information - go back
to the plotting code.
