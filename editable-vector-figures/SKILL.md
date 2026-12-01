---
name: editable-vector-figures
description: Export matplotlib figures as editable vector graphics (SVG + PDF) with real, editable text objects for Illustrator/Inkscape. Use whenever saving publication figures the user will hand-edit — sets svg.fonttype='none' and pdf.fonttype=42 so text stays as real text elements (not outlined paths), saves both formats, and verifies editability. Default figure-export standard for this user.
---

# Editable Vector Figures

House standard for saving publication figures so a designer can open them in
Illustrator / Inkscape and edit the text (change wording, font, size, colour).

## Why this exists

matplotlib's default `svg.fonttype='path'` converts every glyph to an outline
(a `<path>`), so SVG text becomes uneditable curves. PDF has the analogous
issue. The fix is set once per kernel:

- `svg.fonttype='none'` — SVG keeps real `<text>` elements
- `pdf.fonttype=42` — PDF embeds TrueType fonts (selectable, editable), not paths

## Output policy (this user)

- Save **SVG + PDF only** (both vector). **Never generate a PNG at all** —
  not as a deliverable, not as a "quick preview", not as an intermediate
  file. Skip any `fig.savefig(..., '.png')` call entirely; view the SVG/PDF
  directly (e.g. `read_file` or `host.view_image`) if a visual check is needed.
- Every deliverable figure runs the editable-text settings before saving.
- Only save `.svg` + `.pdf` via `save_artifacts` — do not include a `.png`
  in the same call even if one exists in the workspace from earlier iteration.

## Usage

The sidecar `kernel.py` auto-loads when this skill is loaded. It provides:

- `set_editable_vector()` — applies the rcParams. Call once after any
  `apply_figure_style(...)` (figure-style resets rcParams, so re-assert after it).
- `save_vec(fig, stem)` — saves `<stem>.svg` and `<stem>.pdf` with
  `bbox_inches='tight'`. Returns the two filenames.
- `verify_editable(stem)` — greps the SVG for `<text>` elements; returns the
  count. >0 means text is editable. Use as a self-check before `save_artifacts`.

Typical flow in a `python` cell:

```python
apply_figure_style(sizes=(8,7,6))   # figure-style, if used
set_editable_vector()               # re-assert editable-text settings
fig, ax = plt.subplots()
ax.plot(...)
save_vec(fig, 'my_figure')          # -> my_figure.svg, my_figure.pdf
print(verify_editable('my_figure')) # -> e.g. 37  (editable <text> count)
```

Then `save_artifacts(['my_figure.svg','my_figure.pdf'], language='python')`.

## Notes

- Keep the geometric label-overlap self-check (render-then-verify) separate —
  this skill is only about text editability + vector output format.
- If a figure legitimately has zero text (pure image), `verify_editable`
  returns 0; that's fine, just confirm it's expected.
