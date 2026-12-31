"""Generate publication figures for the Buffon needle paper.

All curves come from closed-form expressions in the paper, so every plot is a
faithful picture of a theorem rather than a Monte Carlo artifact.

Figures produced:
  plot_phase.png       Section 3.7: variance-to-mean phase transition at r*
  plot_aniso.png       Section 3.9: anisotropic bias vs cos-2 amplitude
  plot_dart.png        Section 3.9.1: locked-orientation bias and the magic angle
  plot_offset.png      Section 3.8: offset-family error, O(N^-2) vs O(N^-4)

Fixed seed, one command:  python make_paper_figures.py
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({
    'font.family': 'serif',
    'font.size': 10,
    'axes.labelsize': 11,
    'axes.titlesize': 11,
    'legend.fontsize': 9,
    'figure.dpi': 180,
    'savefig.bbox': 'tight',
})

# Colour-blind safe palette (Okabe-Ito)
BLUE, ORANGE, GREEN, RED, PURPLE = '#0072B2', '#E69F00', '#009E73', '#D55E00', '#CC79A7'


def R_of_r(r, npts=400_001):
    """R(r) = E[{r sin theta}(1 - {r sin theta})], theta uniform on [0,pi)."""
    if np.isscalar(r):
        th = np.linspace(0, np.pi, npts)
        u = np.mod(r * np.sin(th), 1.0)
        return np.trapezoid(u * (1 - u), th) / np.pi
    return np.array([R_of_r(float(rr), 200_001) for rr in r])


def fig_phase():
    """Section 3.7: Var/Mean ratio crosses 1 exactly once at r* ~= 6.44."""
    r = np.linspace(0.2, 14, 500)
    rs = np.array([R_of_r(float(rr)) for rr in r])
    # Lemma 3.7: Var(X) = R(r) + r^2 * Var(sin theta), Var(sin theta) = 1/2 - 4/pi^2.
    # E[X] = 2r/pi for every r.  Hence Var/Mean = pi/(2r) * [R(r) + r^2 (1/2 - 4/pi^2)].
    var_sin = 0.5 - 4 / np.pi**2
    ratio = (np.pi / (2 * r)) * (rs + r**2 * var_sin)
    mask = r > 1.0

    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.plot(r[mask], ratio[mask], color=BLUE, lw=2, label=r'exact $\mathrm{Var}(X)/\mathbb{E}[X]$')
    ax.axhline(1.0, color=GREEN, ls='--', lw=1.5, label='Poisson value $=1$')
    # locate crossing
    rc = r[mask][np.argmin(np.abs(ratio[mask] - 1.0))]
    ax.axvline(rc, color=RED, ls=':', lw=1.5)
    ax.scatter([rc], [1.0], color=RED, zorder=5, s=28)
    ax.annotate(rf'$r_*\approx{rc:.2f}$', xy=(rc, 1.0), xytext=(rc + 0.6, 0.86),
                color=RED, arrowprops=dict(arrowstyle='->', color=RED, lw=1))
    ax.set_xlabel(r'needle ratio $r=L/d$')
    ax.set_ylabel(r'dispersion $\mathrm{Var}(X)/\mathbb{E}[X]$')
    ax.set_title('Over-dispersion phase transition of the crossing count')
    ax.legend(loc='upper left', frameon=False)
    ax.grid(alpha=0.25)
    fig.savefig('plot_phase.png')
    plt.close(fig)
    print(f'plot_phase.png   r* = {rc:.4f}')


def fig_aniso():
    """Section 3.9: relative bias vs cos(2theta) amplitude, theory only."""
    c = np.linspace(-0.10, 0.10, 300)
    mu = 2 / np.pi - (4 / np.pi) * c / 3.0     #Lemma 3.18, first harmonic
    bias = (2 / np.pi) / mu - 1.0
    mu2 = 2 / np.pi - (4 / np.pi) * c / 3.0 - (4 / np.pi) * (0.4 * c) / 15.0
    bias2 = (2 / np.pi) / mu2 - 1.0

    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.plot(c, 100 * bias, color=BLUE, lw=2, label=r'$\cos 2\theta$ only')
    ax.plot(c, 100 * bias2, color=ORANGE, lw=1.8, ls='--', label=r'$\cos2\theta+0.4\cos4\theta$')
    ax.axhline(0, color='0.4', lw=0.8)
    ax.axvline(0, color='0.4', lw=0.8)
    ax.set_xlabel(r'first even cosine moment $c=\mathbb{E}[\cos 2\theta]$')
    ax.set_ylabel(r'relative bias of $\hat\pi$  (%)')
    ax.set_title('Even harmonics alone drive the anisotropic bias')
    ax.legend(loc='upper left', frameon=False)
    ax.grid(alpha=0.25)
    fig.savefig('plot_aniso.png')
    plt.close(fig)
    print('plot_aniso.png')


def fig_dart():
    """Section 3.9.1: locked orientation, pi_hat = 2/|sin alpha|."""
    a = np.linspace(5, 90, 500)
    pi_hat = 2 / np.sin(np.deg2rad(a))
    astar = np.rad2deg(np.arcsin(2 / np.pi))

    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.plot(a, pi_hat, color=BLUE, lw=2, label=r'$\hat\pi=2/|\sin\alpha|$')
    ax.axhline(np.pi, color=GREEN, ls='--', lw=1.5, label=r'true $\pi$')
    ax.axvline(astar, color=RED, ls=':', lw=1.5)
    ax.scatter([astar], [np.pi], color=RED, zorder=5, s=32)
    ax.annotate(rf'$\alpha^*=\arcsin(2/\pi)\approx{astar:.2f}^\circ$' + '\n' +
                r'$m(\alpha^*)=\pi/2$',
                xy=(astar, np.pi), xytext=(astar + 8, 9), color=RED,
                arrowprops=dict(arrowstyle='->', color=RED, lw=1))
    ax.set_yscale('log')
    ax.set_ylim(1.5, 30)
    ax.set_xlabel(r'locked angle $\alpha$  (degrees)')
    ax.set_ylabel(r'estimator $\hat\pi$  (log scale)')
    ax.set_title('Dart throwing: only one unbiased angle exists')
    ax.legend(loc='upper right', frameon=False)
    ax.grid(alpha=0.25, which='both')
    fig.savefig('plot_dart.png')
    plt.close(fig)
    print(f'plot_dart.png    alpha* = {astar:.4f} deg')


def fig_offset():
    """Section 3.8: stratified grid error, midpoint O(N^-2) vs Gauss O(N^-4)."""
    N = np.array([8, 12, 16, 24, 32, 48, 64, 96, 128], dtype=float)
    err_mid = np.abs(N * np.sin(np.pi / N) - np.pi)
    dstar = 0.5 * (1 + 1 / np.sqrt(3))
    err_gauss = np.abs(N * np.sin(np.pi / N) / np.cos(np.pi * (2 * dstar - 1) / N) - np.pi)

    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.loglog(N, err_mid, 'o-', color=ORANGE, lw=1.8, label=r'midpoint $\delta=1/2$: $O(N^{-2})$')
    ax.loglog(N, err_gauss, 's-', color=BLUE, lw=1.8, label=r'Gauss $\delta_\pm$: $O(N^{-4})$')
    ax.loglog(N, np.pi**3 / (6 * N**2), color='0.5', ls=':', lw=1.2, label=r'$\pi^3/(6N^2)$')
    ax.set_xlabel(r'number of angular strata $N$')
    ax.set_ylabel(r'$|\hat\pi-\pi|$')
    ax.set_title('Archimedes midpoint is not the optimal design')
    ax.legend(loc='lower left', frameon=False)
    ax.grid(alpha=0.25, which='both')
    fig.savefig('plot_offset.png')
    plt.close(fig)
    print('plot_offset.png')


if __name__ == '__main__':
    fig_phase()
    fig_aniso()
    fig_dart()
    fig_offset()
    print('all figures written')
