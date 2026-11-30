"""Computed dark-mode figures for the declared Brownian teaching models."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE/'labs'))
from brownian_motion import msd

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
        legend = ax.legend(fontsize=9, facecolor=BG, edgecolor="#7e8d96")
        for text in legend.get_texts():
            text.set_color(FG)
    for extension in ("svg", "png"):
        fig.savefig(BASE/'figures'/f"{name}.{extension}", dpi=150)
    plt.close(fig)


receipt = json.loads((BASE/'qa/brownian-motion-lab.json').read_text())
t = np.geomspace(.01, 100, 400)
fig, axes = panel()
axes[0].loglog(t, msd(t), color=TEAL, label="Exact inertial MSD")
axes[0].loglog(t, t*t, "--", color=ORANGE, alpha=.75, label="Ballistic limit")
axes[0].loglog(t, 2*t, ":", color="#bfa6d6", label="Diffusive limit")
points = receipt["endpoint_ensembles"]
axes[0].errorbar([p["lag_over_tau"] for p in points],
                 [p["estimated_msd"] for p in points],
                 yerr=[3*p["msd_standard_error"] for p in points],
                 fmt="o", ms=3, color="#e1e5e7", label="Exact Gaussian ensembles")
axes[0].set(xlabel="Lag / inertial relaxation time", ylabel="MSD / (D tau)",
            title="One coordinate; equilibrium initial velocity", ylim=(8e-5, 400))
axes[1].semilogx(t, msd(t)/(2*t), color=TEAL, label="Through-origin MSD / (2 D t)")
axes[1].semilogx(t, -np.expm1(-t), "--", color=ORANGE, label="Local slope / (2 D)")
axes[1].axhline(1, color=FG, lw=.7)
axes[1].set(xlabel="Lag / inertial relaxation time", ylabel="Ratio to asymptotic D",
            title="The fitting rule changes the finite-lag bias", ylim=(0, 1.07))
save(fig, "brownian-crossover")

fig, axes = panel()
t = np.linspace(-np.pi, np.pi, 301)
axes[0].plot(t, np.sin(t), color=TEAL, label="Position–velocity")
axes[0].plot(t, -np.sin(t), "--", color=ORANGE, label="Velocity–position")
axes[0].axhline(0, color=FG, lw=.6)
axes[0].set(xlabel="Oscillator phase (omega t)", ylabel="Cross-covariance / (kBT / m omega)",
            title="Equilibrium cross-correlations can be odd")
t = np.linspace(0, 5, 200)
axes[1].plot(t, 2*(1-np.exp(-t)), color=TEAL, label="Exact trapped MSD")
h = .5
times = np.arange(0, 5.01, h)
axes[1].plot(times, 2/(1-h/2)*(1-(1-h)**(times/h)), "o--",
             ms=3, color=ORANGE, label="Stationary Euler chain; h = tau / 2")
axes[1].axhline(2, color=TEAL, alpha=.45)
axes[1].set(xlabel="Lag / trap relaxation time", ylabel="MSD / equilibrium position variance",
            title="Confinement and timestep bias are distinct")
save(fig, "brownian-trap-symmetry")
print("Saved two computed SVG/PNG Brownian-model figures.")
