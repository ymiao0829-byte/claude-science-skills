"""Helpers for the house scientific-figure specification."""
import matplotlib
import matplotlib.pyplot as plt

FONT_STACK = ("Arial", "Helvetica", "Liberation Sans", "DejaVu Sans")
FONT_MIN_PT = 6.0
FONT_MAX_PT = 14.0
LINE_MIN_PT = 0.25
LINE_MAX_PT = 1.5
AXIS_MIN_PT = 0.5
AXIS_MAX_PT = 1.5
WIDTH_MIN_CM = 12.0
WIDTH_MAX_CM = 17.0
DPI_BY_KIND = (("color", 300), ("gray", 600), ("line", 1200))
CM_PER_INCH = 2.54


def sci_required_dpi(kind):
    for key, dpi in DPI_BY_KIND:
        if key == kind:
            return dpi
    raise ValueError("kind must be one of 'color', 'gray', 'line'")


def apply_sci_figure_style(base_font=8.0, axis_width=0.8, line_width=1.0):
    """Set rcParams to the house spec. Call once before creating figures."""
    import matplotlib.font_manager as fm
    installed = {f.name for f in fm.fontManager.ttflist}
    chain = [f for f in FONT_STACK if f in installed] or list(FONT_STACK)
    if "Arial" not in installed:
        print("WARNING: Arial not installed; falling back to " + chain[0]
              + ". Install Arial before the final export.")
    base_font = min(max(float(base_font), FONT_MIN_PT), FONT_MAX_PT)
    axis_width = min(max(float(axis_width), AXIS_MIN_PT), AXIS_MAX_PT)
    line_width = min(max(float(line_width), LINE_MIN_PT), LINE_MAX_PT)
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": chain,
        "font.size": base_font,
        "axes.titlesize": min(base_font + 1.0, FONT_MAX_PT),
        "axes.labelsize": base_font,
        "xtick.labelsize": max(base_font - 1.0, FONT_MIN_PT),
        "ytick.labelsize": max(base_font - 1.0, FONT_MIN_PT),
        "legend.fontsize": max(base_font - 1.0, FONT_MIN_PT),
        "axes.linewidth": axis_width,
        "axes.edgecolor": "black",
        "xtick.major.width": axis_width,
        "ytick.major.width": axis_width,
        "xtick.minor.width": max(axis_width * 0.75, LINE_MIN_PT),
        "ytick.minor.width": max(axis_width * 0.75, LINE_MIN_PT),
        "xtick.color": "black",
        "ytick.color": "black",
        "lines.linewidth": line_width,
        "patch.linewidth": min(max(axis_width, LINE_MIN_PT), LINE_MAX_PT),
        "grid.linewidth": LINE_MIN_PT,
        "figure.facecolor": "white",
        "savefig.facecolor": "white",
        "savefig.transparent": False,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
    })
    return {"font": chain[0], "base_font_pt": base_font,
            "axis_width_pt": axis_width, "line_width_pt": line_width}


def sci_figure_size(width_cm=17.0, aspect=0.618):
    """Return (width_in, height_in); width is clamped to 12-17 cm."""
    w = float(width_cm)
    if w < WIDTH_MIN_CM or w > WIDTH_MAX_CM:
        print("WARNING: width " + format(w, ".1f") + " cm is outside "
              + format(WIDTH_MIN_CM, ".0f") + "-" + format(WIDTH_MAX_CM, ".0f")
              + " cm; clamping.")
        w = min(max(w, WIDTH_MIN_CM), WIDTH_MAX_CM)
    return (w / CM_PER_INCH, w * float(aspect) / CM_PER_INCH)


def check_sci_figure(fig, verbose=True):
    """Report spec violations for a live figure. Returns a dict of lists."""
    rep = {"font_size": [], "line_width": [], "axis": [], "size": []}
    w_in, h_in = fig.get_size_inches()
    w_cm = w_in * CM_PER_INCH
    if w_cm < WIDTH_MIN_CM - 0.05 or w_cm > WIDTH_MAX_CM + 0.05:
        rep["size"].append("figure width " + format(w_cm, ".2f")
                           + " cm outside 12-17 cm")
    for t in fig.findobj(match=matplotlib.text.Text):
        if not t.get_text().strip():
            continue
        pt = t.get_fontsize()
        if pt < FONT_MIN_PT - 1e-6 or pt > FONT_MAX_PT + 1e-6:
            rep["font_size"].append(format(pt, ".1f") + " pt: "
                                    + t.get_text()[:40])
    for ln in fig.findobj(match=matplotlib.lines.Line2D):
        lw = ln.get_linewidth()
        if ln.get_linestyle() == "None" or lw == 0:
            continue
        if lw < LINE_MIN_PT - 1e-6 or lw > LINE_MAX_PT + 1e-6:
            rep["line_width"].append(format(lw, ".2f") + " pt: "
                                     + str(ln.get_label())[:40])
    for ax in fig.get_axes():
        for side, sp in ax.spines.items():
            if not sp.get_visible():
                continue
            lw = sp.get_linewidth()
            if lw < AXIS_MIN_PT - 1e-6 or lw > AXIS_MAX_PT + 1e-6:
                rep["axis"].append("spine " + side + " width "
                                   + format(lw, ".2f") + " pt")
            rgba = matplotlib.colors.to_rgba(sp.get_edgecolor())
            if max(rgba[:3]) > 0.01:
                rep["axis"].append("spine " + side + " is not black")
    rep["font_size"] = sorted(set(rep["font_size"]))
    rep["line_width"] = sorted(set(rep["line_width"]))
    rep["axis"] = sorted(set(rep["axis"]))
    if verbose:
        n = sum(len(v) for v in rep.values())
        print("spec check: " + ("PASS" if n == 0 else str(n) + " violation(s)"))
        for k, v in rep.items():
            for item in v:
                print("  [" + k + "] " + item)
    return rep


def save_sci_figure(fig, stem, kind="color", final=False, tight=False):
    """Save to PDF (always) plus LZW TIFF when final=True. Never JPG.

    kind: 'color' (300 dpi RGB), 'gray' (600 dpi L), 'line' (1200 dpi bilevel).
    final: set True only after the user has signed the figure off.
    tight: trims whitespace, which SHRINKS the delivered width below
        fig.get_size_inches() - leave False when the 12-17 cm width must hold
        exactly; use fig.set_layout_engine("constrained") for spacing instead.
    """
    dpi = sci_required_dpi(kind)
    stem = str(stem)
    for ext in (".pdf", ".tif", ".tiff", ".png", ".jpg", ".jpeg"):
        if stem.lower().endswith(ext):
            stem = stem[: -len(ext)]
    w_cm = fig.get_size_inches()[0] * CM_PER_INCH
    if w_cm < WIDTH_MIN_CM - 0.05 or w_cm > WIDTH_MAX_CM + 0.05:
        print("WARNING: figure width " + format(w_cm, ".2f")
              + " cm is outside 12-17 cm.")
    kw = {"dpi": dpi, "facecolor": "white", "transparent": False}
    if tight:
        kw["bbox_inches"] = "tight"
        kw["pad_inches"] = 0.02
        print("NOTE: tight=True trims margins, so the saved width is below "
              + format(w_cm, ".2f") + " cm.")
    out = [stem + ".pdf"]
    fig.savefig(out[0], **kw)
    if final:
        tif = stem + ".tiff"
        fig.savefig(tif, pil_kwargs={"compression": "tiff_lzw"}, **kw)
        sci_normalise_tiff(tif, kind=kind, dpi=dpi)
        out.append(tif)
    else:
        print("draft export: PDF only. Pass final=True (after the user signs "
              "the figure off) to also write TIFF.")
    return out


def sci_normalise_tiff(path, kind="color", dpi=None):
    """Force a saved TIFF into the colour mode rule 1 requires."""
    from PIL import Image
    target = {"color": "RGB", "gray": "L", "line": "1"}[kind]
    if dpi is None:
        dpi = sci_required_dpi(kind)
    with Image.open(path) as im:
        if im.mode in ("RGBA", "LA", "P"):
            flat = Image.new("RGB", im.size, "white")
            rgba = im.convert("RGBA")
            flat.paste(rgba, mask=rgba.split()[-1])
        else:
            flat = im.convert("RGB")
        if target == "L":
            flat = flat.convert("L")
        elif target == "1":
            flat = flat.convert("L").point(lambda v: 255 if v > 127 else 0,
                                           mode="1")
        flat.save(path, compression="tiff_lzw", dpi=(dpi, dpi))
    return {"path": str(path), "mode": target, "dpi": dpi}


def inspect_image_spec(path, kind="color"):
    """Report pixel size, dpi tag, mode and implied print width for a raster."""
    from PIL import Image
    with Image.open(path) as im:
        px = im.size
        mode = im.mode
        dpi = im.info.get("dpi", (None, None))
    need = sci_required_dpi(kind)
    dx = dpi[0] if dpi and dpi[0] else None
    rep = {"path": str(path), "pixels": px, "mode": mode, "dpi_tag": dx,
           "required_dpi": need}
    if dx:
        rep["width_cm_at_tagged_dpi"] = round(px[0] / dx * CM_PER_INCH, 2)
    rep["width_cm_at_required_dpi"] = round(px[0] / need * CM_PER_INCH, 2)
    rep["meets_width_at_required_dpi"] = (
        rep["width_cm_at_required_dpi"] >= WIDTH_MIN_CM)
    if mode in ("RGBA", "P", "CMYK"):
        rep["mode_note"] = "convert to RGB (colour), L (grey) or 1 (line art)"
    return rep
