# Module 15 — entanglements source/construction ledger

Selected L54 7lckKO6QG9A (2009 s) and L55 8g-85sgmncY (1702 s) read
sequentially in full, 2026-11-30. Caption intervals are topical evidence rather
than visual confirmation of displayed formulas. Raw captions and metadata retained.

| Interval | Source material | Development and qualification |
|---|---|---|
| L54 00:24–06:50 | Mode ODE solution, convolution, relaxation modulus | Integrating factor, causal history, vector/stress factor2, finite cutoff |
| L54 06:52–08:21 | Integral of modulus and Rouse viscosity linear in N | Exact finite B eigenvalue sum and bead/chain concentration convention |
| L54 08:21–10:36 | Missing entanglements, concentration, equilibrium/dynamics | Overlap distinct from entanglement; low-rate linear response still entangled; equilibrium diffusion remains dynamic |
| L54 10:36–17:56 | Noodle/cable analogies, uncrossability, contour motion, viscosity3.4 | Configuration paths versus static random walks; empirical effective slope versus ideal cubic asymptote |
| L54 17:57–19:19 | Static versus flowing behavior | Gaussian melt statics may coexist with strongly altered diffusion; rings/architecture qualifications |
| L54 19:19–24:59 | Pseudo-network, junction creation/death and lifetimes | Explicit cohort-balance example, stationary count does not retain old stress |
| L54 25:05–29:58 | Slip-link rings and sliding, link positions/counts | Virtual constraints, creation/sliding/deletion rules; not literal rings |
| L54 29:59–32:47 | Tube and reptation overview | Shared motivation but distinct mathematical models |
| L55 00:24–08:49 | Tube renewal, short-time wiggling versus long-scale motion | Tube is transient and coarse grained; memory loss is not mass destruction |
| L55 08:49–11:02 | Primitive path and long-time representation | Shortening subject to topology, not unconstrained straight chord |
| L55 11:02–15:52 | Constant L, curvilinear diffusion, ideal primitive path and tangent correlations | Defined scales and Gaussian span relation for contour separations beyond a |
| L55 16:00–20:24 | Span matching, L=Nb²/a, Z=L/a, relaxation and diffusion discussion | Molecular contour differs from primitive contour; scaling derivation explicitly changes equilibrium self-diffusion |
| L55 20:25–21:24 | Entanglement molecular weight | Definition-dependent Ne/Me and primary protocol evidence |
| L55 21:24–23:55 | Primitive-length fluctuations and energy outline | Declared harmonic illustration, no reconstruction of unseen coefficients |
| L55 23:55–27:40 | Branching and failure of simple reptation; theoretical wrapup | Arm/branch constraints and routes; rheometry next |

## Added derivations and verified primary evidence

Finite Rouse eigenvalue/viscosity relation; coil-overlap exponents with stated
concentration definitions; explicit transient-network cohort example;
curvilinear/center-of-mass diffusion distinction; tube scaling; absorbing-interval
old-memory sine series and independent first-passage integral; harmonic length
fluctuation example; eight complete worked solutions.

- Likhtman/McLeish2002, Macromolecules35,6332–6343, DOI10.1021/ma0200219.
  Original abstract inspected through the author institution's York record:
  https://pure.york.ac.uk/portal/en/publications/quantitative-theory-for-linear-dynamics-of-linear-entangled-polym/.
  Supports combined contour fluctuations, constraint release, longitudinal modes
  and stated differences in comparisons across chemistries. Full model not
  implemented or claimed read.
- Everaers2011 preprint1111.4895, related PRE86,022801 (2012), original abstract
  inspected at https://arxiv.org/abs/1111.4895. Supports definition/protocol
  distinction in Ne and qualified network analogy, not a universal factor2.
- de Gennes1971 original title/publisher metadata surfaced. Full paper not
  inspected and no quantitative formula attributed to unseen original text.

Lab entanglements.py independently compares finite-difference absorbing diffusion
with the odd sine expansion and Poisson mean exit time. Largest sampled survival
error4.89e-5; mean lifetime0.822458 versus exact0.822467 in declared units. Other
checks verify finite Rouse sum, scaling and cohort memory. Receipt retained in
qa/entanglements-lab.json. Figure is a computed model comparison, not measured
data. Browser/math/export checks are recorded in integrated QA.
