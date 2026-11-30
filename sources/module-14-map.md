# Module 14 — microscopic stress source/construction ledger

Selected captions L52 8H8l9m6LhNo (2164 s) and L53 mS4kzehvCus (1772 s)
read sequentially in full, 2026-11-30. Topic intervals are caption-based, not
visual verification of exact board notation. Raw tracks and metadata retained.

| Interval | Source material | Development/qualification |
|---|---|---|
| L52 00:08–08:14 | Continuum cut versus solute particles; solvent implicit; momentum crossing | Explicit force convention, kinetic versus coarse-grained thermal contributions |
| L52 08:14–12:52 | Cross-cut interactions and assumptions | Same-side action–reaction cancellation; pair/locality restrictions |
| L52 12:52–17:49 | Below/above indices and step functions | Full height-dependent traction with area units |
| L52 17:49–23:54 | Homogeneous averaging and integration between particle heights | Statistical homogeneity versus fluctuating instantaneous cuts; finite-box integration |
| L52 23:54–29:43 | Relabel pairs and combine step functions | Action–reaction and unordered/half-ordered counting; no equal-population premise |
| L52 29:43–35:21 | Force dipole, dyad not dot/cross, ensemble averaging | Fixed force-first tensor convention, sign test, stationarity/ergodicity limit |
| L53 00:24–08:13 | Pair stress recap, Newtonian solvent plus polymer | Consistent thermal/isotropic pressure bookkeeping and explicit solvent assumption |
| L53 08:14–14:12 | Dumbbell crossing plane, spring force and density | Kramers extra stress, equilibrium subtraction, single internal mode |
| L53 14:12–19:56 | Flow-augmented Rouse dynamics and modal stress | Homogeneous flow, normalization, finite internal-mode count, chain/segment density |
| L53 20:02–25:31 | Simple shear velocity, mode x/y covariance and stress | Full covariance dynamics and second-order normal stress |
| L53 25:31–28:52 | Product equation, factor2, weak-flow equilibrium variance, next solution | Itô term, vector versus stress time, integrating-factor solution and model-specific exact shear covariance |

## Independent additions and evidence

The source outlines rather than fully solves modal stress. We supply stochastic
connector subtraction, exact Hookean second-moment closure, upper-convected
stress equation, explicit startup/cessation, equilibrium stress convention and
seven complete worked solutions. They are independent reconstructions.

- Official LAMMPS stress/atom documentation inspected 2026-11-30:
  https://docs.lammps.org/latest/compute_stress_atom.html. Kinetic and virial
  terms, pair/constraint allocations and output dimensions inspected. It is
  implementation documentation, not a claim that this lab ran LAMMPS.
- Dębiec/Süli2023 arXiv2306.16901, title/authors/abstract inspected. Supports
  distinction between formal homogeneous closure and rigorous coupled PDE
  analysis, including center-of-mass diffusion and stated two-dimensional
  closure. No full PDE theorem imported or proved.
  https://arxiv.org/abs/2306.16901
- Alternative Oldroyd-B derivation (publisher title record): indexed
  original text surfaced, publisher403; not relied upon for an attributed full
  derivation. Irving/Kirkwood1950 metadata surfaced but original not inspected;
  no full-paper claim.

Lab microscopic_stress.py checks exact piecewise height integration against
pair virial, ordered-pair factor, startup ODE versus analytic covariance,
independent exact Gaussian transition via Van Loan exponential, Monte Carlo
covariance and cessation factor2. Receipt qa/microscopic-stress-lab.json.
Figures are computed from declared formulas, not experiment. Offline/mobile,
math layout and export parity are recorded with integrated QA.
