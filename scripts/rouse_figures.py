"""Computed finite Rouse modes, correlations and a consistency diagnostic."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE/'labs'))
from rouse_modes import model, end_correlation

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
        ax.grid(alpha=.15)
    return fig, axes


def save(fig, name):
    for ax in fig.axes:
        leg = ax.legend(fontsize=9, facecolor=BG, edgecolor="#7e8d96")
        for text in leg.get_texts():
            text.set_color(FG)
    for extension in ("svg", "png"):
        fig.savefig(BASE/'figures'/f"{name}.{extension}", dpi=150)
    plt.close(fig)


chain = model(33)
fig, axes = panel()
colors = [TEAL, ORANGE, "#bfa6d6", "#b3cf8b"]
for p in range(4):
    axes[0].plot((np.arange(33)+.5)/33, chain["cosine"][:, p],
                 color=colors[p], label=f"p = {p}")
axes[0].set(xlabel="Bead cell position along the contour", ylabel="Cosine basis value",
            title="One global coordinate for each mode")
p = np.arange(1, 33)
relative = chain["eigenvalues"][1]/chain["eigenvalues"][1:]
axes[1].loglog(p, relative, "o-", ms=3, color=TEAL, label="Exact finite chain")
axes[1].loglog(p, 1/p**2, "--", color=ORANGE, label="Continuum relative law")
axes[1].set(xlabel="Mode index p", ylabel="Relaxation time / slowest time",
            title="Low modes agree; the cutoff is different")
save(fig, "rouse-modes")

fig, axes = panel()
t = np.linspace(0, 6, 300)
normalization = np.sum(chain["end_weights"])
axes[0].semilogy(t, end_correlation(chain, t*chain["tau_one"])/normalization,
                 color=TEAL, label="All finite modes")
axes[0].semilogy(t, chain["end_weights"][1]/normalization*np.exp(-t),
                 "--", color=ORANGE, label="First mode, actual amplitude")
axes[0].set(xlabel="Lag / slowest mode time", ylabel="Normalized end-vector covariance",
            title="A late-time fit does not recover all variance")
counts = np.arange(2, 257)
ratios = 1/(2*(counts**2-1)*np.sin(np.pi/(2*counts))**2)
axes[1].semilogx(counts, ratios, color=TEAL, label="Finite-bead prediction")
axes[1].axhline(2/np.pi**2, color=ORANGE, ls="--", label="Continuum 2 / pi squared")
axes[1].set(xlabel="Number of beads B", ylabel="D_cm * tau_1 / Rg squared",
            title="Changing friction cannot change this ratio")
save(fig, "rouse-relaxation")
print("Saved two computed Rouse SVG/PNG figures.")
