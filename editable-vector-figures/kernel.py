import matplotlib as mpl

def set_editable_vector():
    """Make SVG/PDF text editable (real text objects, not outlined paths)."""
    mpl.rcParams["svg.fonttype"] = "none"
    mpl.rcParams["pdf.fonttype"] = 42
    mpl.rcParams["ps.fonttype"] = 42

def save_vec(fig, stem):
    """Save <stem>.svg and <stem>.pdf as editable vectors. Returns filenames."""
    set_editable_vector()
    svg, pdf = f"{stem}.svg", f"{stem}.pdf"
    fig.savefig(svg, bbox_inches="tight")
    fig.savefig(pdf, bbox_inches="tight")
    return svg, pdf

def verify_editable(stem):
    """Return count of <text> elements in <stem>.svg (>0 => text is editable)."""
    with open(f"{stem}.svg", encoding="utf-8") as fh:
        return fh.read().count("<text")
