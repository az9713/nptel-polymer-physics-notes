"""Compute the figures from the mathematical models, rather than sketch data."""
from pathlib import Path

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

BASE = Path(__file__).resolve().parent.parent


def population_figure():
    masses = np.array([10000., 90000.])
    number = np.array([0.5, 0.5])
    mass = number * masses / np.dot(number, masses)
    assert np.allclose(mass, [0.1, 0.9])
    colors = ['#91c9c1', '#dfa96e']
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11,
                         'svg.fonttype': 'none'})
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.3), layout='constrained')
    fig.set_facecolor('#1d272d')
    for ax, values, title in zip(axes, [number, mass],
                                 ['Select a chain by number',
                                  'Select material by mass']):
        ax.set_facecolor('#1d272d')
        ax.bar([0, 1], values, width=0.55, color=colors)
        ax.set_xticks([0, 1], ['10', '90'])
        ax.set_xlabel('Molar mass (kg/mol)', color='#e1e5e7')
        ax.set_ylim(0, 1.12)
        ax.set_yticks([0, .5, 1], ['0', '0.5', '1'])
        ax.set_ylabel('Fraction', color='#e1e5e7')
        ax.set_title(title, color='#e1e5e7', fontsize=11, pad=12)
        ax.tick_params(colors='#e1e5e7')
        for spine in ax.spines.values():
            spine.set_color('#7e8d96')
        for x, y in enumerate(values):
            ax.text(x, y + .035, f'{y:.1f}', color='#e1e5e7', ha='center')
    dest = BASE / 'figures'
    dest.mkdir(exist_ok=True)
    fig.savefig(dest / '01-population-weighting.svg')
    fig.savefig(dest / '01-population-weighting.png', dpi=150)
    plt.close(fig)
    print('Number fractions:', number.tolist(), 'Mass fractions:', mass.tolist())


def correlation_figure():
    import sys
    sys.path.insert(0, str(BASE / 'labs'))
    from random_walks import closed_second_moment

    counts = np.unique(np.geomspace(1, 10000, 300).astype(int))
    fig, ax = plt.subplots(figsize=(7.8, 4), layout='constrained')
    fig.set_facecolor('#1d272d')
    ax.set_facecolor('#1d272d')
    cases = [(0, '#91c9c1', 'Independent: c = 0'),
             (1 / 3, '#dfa96e', 'Non-reversing square lattice: c = 1/3'),
             (.9, '#9fbbe0', 'Strong directional memory: c = 0.9')]
    for correlation, color, label in cases:
        values = np.array([closed_second_moment(int(m), correlation)
                           / m for m in counts])
        ax.plot(counts, values, color=color, label=label, lw=2)
        ax.axhline((1 + correlation) / (1 - correlation), color=color,
                   ls='--', alpha=.65, lw=1)
    ax.set_xscale('log')
    ax.set_xlabel('Number of segments m', color='#e1e5e7')
    ax.set_ylabel('Mean squared size / (m b-squared)', color='#e1e5e7')
    ax.tick_params(colors='#e1e5e7')
    ax.set_ylim(0, 20.5)
    ax.legend(facecolor='#1d272d', edgecolor='#7e8d96', labelcolor='#e1e5e7',
              fontsize=9, loc='center right')
    for spine in ax.spines.values():
        spine.set_color('#7e8d96')
    dest = BASE / 'figures'
    fig.savefig(dest / '02-correlation-crossover.svg')
    fig.savefig(dest / '02-correlation-crossover.png', dpi=150)
    plt.close(fig)
    print('At m=10, c=.9 exact ratio:', closed_second_moment(10, .9) / 10,
          'asymptotic ratio:', 19.)


def semiflexible_figures():
    import sys
    sys.path.insert(0, str(BASE / 'labs'))
    from semiflexible_gaussian import (coordinate_density, radial_density,
                                      wlc_size_ratio)

    dest = BASE / 'figures'
    ratios = np.geomspace(.001, 1000, 300)
    values = np.array([wlc_size_ratio(float(x)) for x in ratios])
    fig, ax = plt.subplots(figsize=(7.8, 4), layout='constrained')
    fig.set_facecolor('#1d272d')
    ax.set_facecolor('#1d272d')
    ax.semilogx(ratios, values, color='#91c9c1', lw=2.3, label='Exact worm-like result')
    long = ratios[ratios > 3]
    ax.semilogx(long, 2 / long, '--', color='#dfa96e', label='Long-chain limit')
    ax.axhline(1, color='#9fbbe0', ls=':', label='Rod bound')
    ax.set_xlabel('Contour length / persistence length', color='#e1e5e7')
    ax.set_ylabel('Mean squared endpoint size / L-squared', color='#e1e5e7')
    ax.set_ylim(0, 1.08)
    ax.tick_params(colors='#e1e5e7')
    for spine in ax.spines.values():
        spine.set_color('#7e8d96')
    ax.legend(facecolor='#1d272d', edgecolor='#7e8d96', labelcolor='#e1e5e7')
    fig.savefig(dest/'03-wlc-crossover.svg')
    fig.savefig(dest/'03-wlc-crossover.png', dpi=150)
    plt.close(fig)
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.5), layout='constrained')
    fig.set_facecolor('#1d272d')
    for ax in axes:
        ax.set_facecolor('#1d272d')
        ax.tick_params(colors='#e1e5e7')
        ax.set_ylabel('Dimensionless density', color='#e1e5e7')
        for spine in ax.spines.values():
            spine.set_color('#7e8d96')
    x = np.linspace(-2.5, 2.5, 300)
    r = np.linspace(0, 2.5, 300)
    axes[0].plot(x, [coordinate_density(float(v)) for v in x], color='#91c9c1', lw=2)
    axes[0].set_title('One signed coordinate', color='#e1e5e7')
    axes[0].set_xlabel('Coordinate / root-mean-square radius', color='#e1e5e7', fontsize=9)
    axes[1].plot(r, [radial_density(float(v)) for v in r], color='#dfa96e', lw=2)
    axes[1].set_title('Nonnegative radius', color='#e1e5e7')
    axes[1].set_xlabel('Radius / root-mean-square radius', color='#e1e5e7', fontsize=9)
    fig.savefig(dest/'03-coordinate-radial.svg')
    fig.savefig(dest/'03-coordinate-radial.png', dpi=150)
    plt.close(fig)
    print('WLC size ratio at x=1:', wlc_size_ratio(1))
    print('Gaussian radial mode in RMS units:', (2 / 3)**.5)


def extension_figure():
    import sys
    sys.path.insert(0, str(BASE / 'labs'))
    from elasticity_size import inverse_langevin

    fractions = np.linspace(0, .96, 200)
    exact = np.array([inverse_langevin(float(x)) for x in fractions])
    assert exact[-1] > 20
    fig, ax = plt.subplots(figsize=(7.8, 4), layout='constrained')
    fig.set_facecolor('#1d272d')
    ax.set_facecolor('#1d272d')
    ax.plot(fractions, exact, color='#91c9c1', lw=2.2,
            label='Freely jointed inverse Langevin')
    ax.plot(fractions, 3 * fractions, '--', color='#dfa96e', lw=2,
            label='Gaussian small-extension limit')
    ax.set_xlabel('Mean force-axis extension / contour length', color='#e1e5e7')
    ax.set_ylabel('Dimensionless holding force f b / (kB T)', color='#e1e5e7')
    ax.tick_params(colors='#e1e5e7')
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 27)
    for spine in ax.spines.values():
        spine.set_color('#7e8d96')
    ax.legend(facecolor='#1d272d', edgecolor='#7e8d96', labelcolor='#e1e5e7')
    dest = BASE / 'figures'
    fig.savefig(dest/'04-finite-extension.svg')
    fig.savefig(dest/'04-finite-extension.png', dpi=150)
    plt.close(fig)
    print('Dimensionless force at 96 percent extension:', exact[-1])


if __name__ == '__main__':
    population_figure()
    correlation_figure()
    semiflexible_figures()
    extension_figure()
