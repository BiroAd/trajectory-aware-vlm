"""
Thesis figure: structure of the auxiliary decoder (block diagram, no data needed).

Drawn at print size so the labels stay readable at \\textwidth. Green: modules; yellow: tokens and queries; purple
dashed: auxiliary outputs. The labels use Arial; without it matplotlib falls back to another font.

  python scripts/visualization/plot_aux_decoder.py --out-dir $NAVSIM_EXP_ROOT/thesis_figures/aux_decoder
Writes <out-dir>/aux_decoder.{pdf,png} (thesis: figures/aux_decoder.pdf).
"""
import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, Rectangle  # noqa: E402

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("--out-dir", type=Path, required=True)
args = parser.parse_args()

STYLE = {
    "mod": dict(facecolor="#d5e8d4", edgecolor="#82b366", linestyle="-"),
    "tok": dict(facecolor="#fff2cc", edgecolor="#d6b656", linestyle="-"),
    "aux": dict(facecolor="#e1d5e7", edgecolor="#9673a6", linestyle=(0, (4, 2.5))),
}
W, H = 1.36, 0.40  # box size in inches
COL = {1: 0.70, 2: 2.30, 3: 3.95, 4: 5.50}  # column centres
ROW = {"top": 2.15, "mid": 1.30, "bot": 0.45}  # row centres

plt.rcParams.update({"font.family": "Arial", "font.size": 8})
fig = plt.figure(figsize=(6.2, 2.85))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 6.2)
ax.set_ylim(-0.03, 2.82)
ax.axis("off")

# decoder layer container, drawn first so the boxes sit on top of it
ax.add_patch(Rectangle((COL[2] - W / 2 - 0.13, ROW["bot"] - H / 2 - 0.13), W + 0.26, ROW["top"] - ROW["bot"] + H + 0.50,
                       facecolor="white", edgecolor="#999999", linewidth=0.8))
ax.text(COL[2], ROW["top"] + H / 2 + 0.17, "Decoder Layer (×2)", ha="center", va="center", color="#333333")

boxes = {}


def box(name, label, col, row, kind):
    x, y = COL[col], ROW[row]
    ax.add_patch(Rectangle((x - W / 2, y - H / 2), W, H, linewidth=0.8, **STYLE[kind]))
    ax.text(x, y, label, ha="center", va="center", color="black")
    boxes[name] = (x, y)


def arrow(a, b, side_a, side_b):
    """side: 'l', 'r', 't', 'b' = which edge of the box the arrow leaves / enters."""
    offset = {"l": (-W / 2, 0), "r": (W / 2, 0), "t": (0, H / 2), "b": (0, -H / 2)}
    (xa, ya), (xb, yb) = boxes[a], boxes[b]
    start = (xa + offset[side_a][0], ya + offset[side_a][1])
    end = (xb + offset[side_b][0], yb + offset[side_b][1])
    style = "arc3,rad=0" if side_a in "lr" and side_b in "lr" and abs(ya - yb) < 1e-6 else "angle,angleA=0,angleB=90,rad=4"
    if side_a in "tb" and side_b in "tb":
        style = "arc3,rad=0"
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=7, linewidth=0.8, color="#333333",
                                 connectionstyle=style, shrinkA=0, shrinkB=0))


box("its", "Image Token States", 1, "top", "tok")
box("proj", "Input Projection", 1, "mid", "mod")
box("bq", "BEV Grid Queries", 1, "bot", "tok")
box("sa", "Self-Attention", 2, "bot", "mod")
box("ca", "Cross-Attention", 2, "mid", "mod")
box("mlp", "MLP", 2, "top", "mod")
box("grid", "Reshape to BEV Grid", 3, "top", "mod")
box("up", "Upsampling Blocks (×3)", 3, "mid", "mod")
box("sem", "BEV Semantics", 4, "top", "aux")
box("da", "Drivable Area", 4, "mid", "aux")
box("lh", "Lane Heading", 4, "bot", "aux")

arrow("its", "proj", "b", "t")
arrow("proj", "ca", "r", "l")
arrow("bq", "sa", "r", "l")
arrow("sa", "ca", "t", "b")
arrow("ca", "mlp", "t", "b")
arrow("mlp", "grid", "r", "l")
arrow("grid", "up", "b", "t")
arrow("up", "da", "r", "l")
# fan-out from the upsampling block to the top and bottom outputs: right, then up/down into the box's left edge
for target in ("sem", "lh"):
    (xa, ya), (xb, yb) = boxes["up"], boxes[target]
    xm = (xa + W / 2 + xb - W / 2) / 2
    ax.plot([xa + W / 2, xm, xm], [ya, ya, yb], color="#333333", linewidth=0.8, solid_capstyle="butt")
    ax.add_patch(FancyArrowPatch((xm, yb), (xb - W / 2, yb), arrowstyle="-|>", mutation_scale=7, linewidth=0.8,
                                 color="#333333", shrinkA=0, shrinkB=0))

args.out_dir.mkdir(parents=True, exist_ok=True)
fig.savefig(args.out_dir / "aux_decoder.pdf", facecolor="white")
fig.savefig(args.out_dir / "aux_decoder.png", dpi=400, facecolor="white")
print("saved", args.out_dir / "aux_decoder.pdf")
