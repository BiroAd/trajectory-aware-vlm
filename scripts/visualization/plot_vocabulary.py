"""
Thesis figure: the trajectory vocabulary (16,384-entry codebook; needs no dataset).

(a) a random sample of 600 entries, coloured by the distance travelled in 4 s;
(b) one entry and its 32 nearest neighbours (mean distance over the 8 poses), to show how close the entries are.
Ego frame: x forward, y left. The lateral position is on the horizontal axis (left = left).

  python scripts/visualization/plot_vocabulary.py --out-dir $NAVSIM_EXP_ROOT/thesis_figures/vocabulary
Writes <out-dir>/trajectory_vocabulary.{pdf,png} (thesis: figures/trajectory_vocabulary.pdf).
"""
import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, Normalize  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

CODEBOOK = Path(__file__).resolve().parents[2] / "navsim/agents/vision_llm_lora/codebook/16384_8step.npy"

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("--codebook", type=Path, default=CODEBOOK)
parser.add_argument("--out-dir", type=Path, required=True)
args = parser.parse_args()

cb = np.load(args.codebook)[:, :, :2]  # (K, 8, 2): x, y at 0.5 ... 4.0 s
K = cb.shape[0]
traj = np.concatenate([np.zeros((K, 1, 2)), cb], axis=1)  # start at the ego origin
dist = np.linalg.norm(np.diff(traj, axis=1), axis=2).sum(1)  # path length in 4 s

INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
ramp = ["#b7d3f6", "#86b6ef", "#5598e7", "#2a78d6", "#1c5cab", "#104281", "#0d366b"]
cmap = LinearSegmentedColormap.from_list("blue_seq", ramp)
norm = Normalize(vmin=0, vmax=np.percentile(dist, 99))

plt.rcParams.update({
    "font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
    "ytick.color": INK2, "axes.linewidth": 0.6, "font.family": "serif",
})
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.3, 3.6), gridspec_kw={"width_ratios": [1.25, 1]})


def ego(ax):
    # ego vehicle outline; the trajectory origin is the rear axle, ~1 m from the rear bumper
    ax.add_patch(Rectangle((-0.95, -1.0), 1.9, 4.8, facecolor="#e4e3df", edgecolor=INK2, linewidth=0.6,
                           zorder=1))


def style(ax):
    ax.set_aspect("equal")
    ax.grid(True, color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel("lateral position [m]")


# (a) random sample, longest drawn last so short ones are not hidden
rng = np.random.default_rng(0)
idx = rng.choice(K, 600, replace=False)
idx = idx[np.argsort(dist[idx])]
for i in idx:
    ax1.plot(-traj[i, :, 1], traj[i, :, 0], color=cmap(norm(dist[i])), linewidth=0.6, alpha=0.9,
             solid_capstyle="round")
ego(ax1)
style(ax1)
ax1.set_ylabel("longitudinal position [m]")
ax1.set_title("(a) 600 of the 16,384 entries", fontsize=9, color=INK)
sm = plt.cm.ScalarMappable(norm=norm, cmap=cmap)
cbar = fig.colorbar(sm, ax=ax1, fraction=0.05, pad=0.03)
cbar.set_label("distance travelled in 4 s [m]", color=INK)
cbar.outline.set_linewidth(0.4)
cbar.ax.tick_params(colors=INK2, width=0.4)

# (b) one entry and its nearest neighbours (mean distance over the 8 poses)
ref = np.argmin(np.linalg.norm(cb[:, -1] - np.array([24.0, 3.0]), axis=1))
ade = np.linalg.norm(cb - cb[ref], axis=2).mean(1)
nn = np.argsort(ade)[1:33]
for i in nn:
    ax2.plot(-traj[i, :, 1], traj[i, :, 0], color="#86b6ef", linewidth=0.7, solid_capstyle="round")
ax2.plot(-traj[ref, :, 1], traj[ref, :, 0], color="#0d366b", linewidth=2.0, solid_capstyle="round",
         marker="o", markersize=3.2, markevery=range(1, 9))
ego(ax2)
style(ax2)
ax2.set_xlim(-8, 7)
ax2.set_title("(b) one entry and its\n32 nearest neighbours", fontsize=9, color=INK)
ax2.text(0.97, 0.97, f"all within\n{ade[nn].max():.2f} m on\naverage", transform=ax2.transAxes,
         ha="right", va="top", fontsize=8, color=INK2)

fig.tight_layout()
args.out_dir.mkdir(parents=True, exist_ok=True)
for ext in ("pdf", "png"):
    fig.savefig(args.out_dir / f"trajectory_vocabulary.{ext}", dpi=300, bbox_inches="tight", facecolor="white")
print("ref entry", ref, "end", cb[ref, -1], "nn mean dist max", ade[nn].max(), "dist p99", np.percentile(dist, 99))
