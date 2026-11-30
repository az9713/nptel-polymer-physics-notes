"""Computed Oseen/preaverage and finite constant-mobility diagnostics."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE/'labs'))
from zimm_hydrodynamics import preaverage

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                     "svg.fonttype": "none", "text.color": "#e1e5e7",
                     "axes.labelcolor": "#e1e5e7", "axes.titlecolor": "#e1e5e7"})
BG, FG, TEAL, ORANGE = "#1d272d", "#e1e5e7", "#99cec7", "#dfa96e"


def panel():
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.1), layout="constrained")
    fig.set_facecolor(BG)
    for ax in axes:
        ax.set_facecolor(BG)
        ax.tick_params(colors=FG)
        for spine in ax.spines.values():
            spine.set_color("#7e8d96")
    return fig, axes


def save(fig, name):
    for ax in fig.axes[:2]:
        if ax.get_legend_handles_labels()[0]:
            leg = ax.legend(fontsize=9, facecolor=BG, edgecolor="#7e8d96")
            for text in leg.get_texts():
                text.set_color(FG)
    for extension in ("svg", "png"):
        fig.savefig(BASE/'figures'/f"{name}.{extension}", dpi=150)
    plt.close(fig)


fig, axes = panel()
theta = np.linspace(0, np.pi, 200)
axes[0].plot(theta*180/np.pi, 1+np.cos(theta)**2, color=TEAL, label="Response along force")
axes[0].axhline(4/3, color=ORANGE, ls="--", label="Isotropic angular average")
axes[0].set(xlabel="Angle between separation and force (degrees)",
            ylabel="Mobility along force * (8 pi eta r)",
            title="A point-force response is anisotropic")
s = np.geomspace(1, 128, 150)
axes[1].loglog(s, s**-.5, color=TEAL, label="Gaussian preaverage")
axes[1].set(xlabel="Contour separation s", ylabel="Scalar mobility h(s) / C",
            title="Distinct beads remain coupled after averaging")
save(fig, "zimm-kernel")

fig, axes = panel()
system = preaverage(32)
M = system["cosine_mobility"][:10, :10]
normalized = M/np.sqrt(np.outer(np.diag(M), np.diag(M)))
np.fill_diagonal(normalized, 0)
limit = max(.06, np.max(abs(normalized)))
im = axes[0].imshow(normalized, cmap="coolwarm", vmin=-limit, vmax=limit, origin="lower")
axes[0].set(xlabel="Cosine mode q", ylabel="Cosine mode p",
            title="Off-diagonal normalized mobility (B = 32)")
bar = fig.colorbar(im, ax=axes[0], shrink=.8)
bar.ax.tick_params(colors=FG)
counts = np.array([2, 4, 8, 16, 32, 64, 128])
systems = [preaverage(int(b)) for b in counts]
C = systems[0]["C"]
scale = 8*C/3
axes[1].semilogx(counts, [p["D_short"]*np.sqrt(b)/scale for b, p in zip(counts, systems)],
                "o-", color=TEAL, label="Short-time projection")
axes[1].semilogx(counts, [p["D_long"]*np.sqrt(b)/scale for b, p in zip(counts, systems)],
                "s--", color=ORANGE, label="Exact long-time coefficient")
axes[1].axhline(1, color=FG, ls=":", label="Nominal projected bulk scale")
axes[1].set(xlabel="Number of beads B", ylabel="D sqrt(B) / (8 C kBT / 3)",
            title="A common exponent leaves a finite difference")
save(fig, "zimm-modes-diffusion")
print("Saved two computed Zimm SVG/PNG figures.")
