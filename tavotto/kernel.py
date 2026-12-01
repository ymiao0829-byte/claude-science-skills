"""Check that a figure folder is openable and editable in Tavotto."""
import os
import re

BANNED_CALLS = (
    "apply_sci_figure_style", "sci_figure_size", "save_sci_figure",
    "check_sci_figure", "apply_figure_style", "focal_palette",
    "bar_with_points", "strip_with_median", "end_of_line_labels",
    "apply_nature_style", "nature_bar", "nature_box", "nature_sig",
    "nature_palette", "nature_group_table", "nature_cmap",
)
ALLOWED_ROOTS = ("pathlib", "matplotlib", "numpy", "pandas", "math", "json", "csv")


def tavotto_check_package(folder, script=None):
    """Verify a figure folder can be opened and hand-edited in Tavotto.

    Returns {"ok": bool, "files": {...}, "problems": [...]}.
    Mechanical only - it cannot tell you whether the numbers are right.
    """
    problems = []
    if not os.path.isdir(folder):
        return {"ok": False, "files": {},
                "problems": ["directory does not exist: %s" % folder]}

    names = sorted(os.listdir(folder))
    py = [n for n in names if n.endswith(".py")]
    out = [n for n in names if n.endswith((".pdf", ".svg", ".png", ".tif", ".tiff"))]
    csv = [n for n in names if n.endswith(".csv")]

    if script is None:
        script = py[0] if len(py) == 1 else None
    if not py:
        problems.append("no .py script - Tavotto has nothing to open")
    elif len(py) > 1 and script is None:
        problems.append("%d scripts found (%s) - pass script=" % (len(py), ", ".join(py)))
    if not out:
        problems.append("no rendered output file")
    if not csv:
        problems.append("no data CSV beside the script")

    if script:
        src = open(os.path.join(folder, script), encoding="utf-8").read()
        for bad in BANNED_CALLS:
            if re.search(r"\b%s\s*\(" % re.escape(bad), src):
                problems.append("rule 2: calls kernel helper %s() - inline it" % bad)
        for mod in re.findall(r"^\s*(?:from|import)\s+([A-Za-z_][\w.]*)", src, re.M):
            if mod.split(".")[0] not in ALLOWED_ROOTS:
                problems.append("rule 1: non-standalone import: %s" % mod)
        for lit in re.findall(r'["\'](/[^"\'\n]{3,})["\']', src):
            if not lit.startswith("/dev/"):
                problems.append("rule 3: absolute path in source: %s" % lit)
        if "Path(__file__).resolve().parent" not in src:
            problems.append("rule 3: does not resolve data from HERE = Path(__file__)...")
        if not re.search(r"^def build\(", src, re.M):
            problems.append("rule 5: no top-level build() function")
        elif not re.search(r"^\s+return fig", src, re.M):
            problems.append("rule 5: build() does not return the figure")
        if '__name__ == "__main__"' not in src and "__name__ == '__main__'" not in src:
            problems.append("rule 5: no __main__ block that writes the output")
        if "pdf.fonttype" not in src:
            problems.append("rule 6: does not set pdf.fonttype = 42")

    return {"ok": not problems,
            "files": {"script": py, "output": out, "csv": csv},
            "problems": problems}
