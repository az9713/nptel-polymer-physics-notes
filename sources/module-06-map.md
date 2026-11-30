# Module 6 source, derivation, and review ledger

All five full selected captions for lectures21–25 were read sequentially before
drafting. They are uploader-provided English JSON3; human authorship is unknown.
Track paths/checksums and durations are retained in source-manifest.json.

| Source span | Lecture topic/example | Notes section | Independent qualifications/extensions |
|---|---|---|---|
| L21 00:24–05:10 | Structure, ideal gas arrangements, entropy | 1 | g dimensionless versus shell probability; precise conditional density |
| L21 05:10–12:44 | Water local neighbors, crystal repeating arrangement, cubic axial/diagonal distances | 1 | No fixed universal H-bond count; directional local bonds compatible with bulk isotropy; radial crystal average loses direction |
| L21 12:45–23:45 | Entropy, heating, continuous/discontinuous changes, free energy | 1 | Fixed-P Gibbs versus fixed-V Helmholtz; ordinary melting absorbs heat; within-phase structural change not automatically phase transition; zero-point motion |
| L21 23:51–31:49 | Pair function in gases/liquids/crystals, peaks and broadening | 1,3 | Normalize g, coordination integral, self term, finite ideal-gas convention; short-range order not full structure |
| L21 31:50–38:39 | Intermediate material examples including gel; observation/macroscopy/microscopy/scattering; Fourier connection | 1,2,6 | Static g does not quantify unique gel solidity; diffraction-limited microscopy; inverse correlation vs unique reconstruction |
| L22 00:24–06:36 | Waves, wavevectors, incident/scattered transfer, planes | 2 | q is transfer not amount of intensity; elastic geometry and units; consistent sign convention |
| L22 06:36–14:24 | Bragg planes, path difference2d sinθ, order, wavelength/resolution | 2 | Detector angle2θ, orderm, candidate spacings vs basis intensities, multiple-scattering limit |
| L22 14:34–18:26 | Structure function, normalization by particle count or volume | 3 | Full amplitude double sum, identical contrast assumption, forward/Bragg coherent exceptions to extensive argument |
| L22 18:26–24:23 | Density delta sum, homogeneous average, periodic solid density, density correlation | 3 | No extra division byV; pinned versus translated crystal ensemble; self/distinct decomposition |
| L22 24:23–29:58 | Fourier transform of density correlation to intensity | 3 | Explicit transform/inverse convention; S=1+rho FT(g−1), self and forward background separate |
| L22 30:04–31:46 | Inverse problem and simulation outlook | 6 | Formal Fourier inverse possible; finite-window/noise/phase/angular ambiguities prevent unique reconstruction |
| L23 00:24–07:53 | Pair density, self subtraction, infinitesimal volume | 3 | Removing same index not prohibiting distinct point-particle coincidence; pair density vs conditional density vs dimensionlessg |
| L23 07:53–12:51 | Translation invariance, isotropy, structure factor relation | 3,4 | Independent symmetry assumptions; bulk versus single-chain normalization |
| L23 12:51–22:40 | Mass fractal, shell derivative, spatial and scattering powers, theta/good/poor examples and scale limits | 4,5 | Intrachain density units, df<3 window, exact Gaussian Debye extension, compact sphere counterexample to q^-3 extrapolation |
| L23 22:40–28:39 | Theory versus simulation, representative box, MC/MD classes | 7,12 | Relaxes closure only within chosen model; finite-size/ensemble limits; no physical MC clock |
| L23 28:39–33:58 | Bead springs, equilibrium length, pair sums/self/adjacent exclusions | 7 | Zero-rest-vector Gaussian vs radial-rest-length model; n nodes/n−1bonds; count unordered pairs once |
| L23 33:58–40:12 | LJ attraction/core, sigma, epsilon, minimum | 7 | Differentiate force; potential sign not force sign; steep soft core not literal hard sphere |
| L23 40:12–46:14 | Initial conformation, bead proposal, energy difference, acceptance, convergence | 8,9 | Sample ensemble not energy minimum; higher-energy configurations legitimate; checks require slow observables |
| L24 00:24–10:28 | MC recap and detailed balance flux | 8 | Kernel property imposed from start; realized equilibrium flux equality; sufficient not necessary; ergodicity |
| L24 10:28–20:56 | Proposal/acceptance factorization, symmetric trials, Boltzmann ratio and Metropolis | 8 | General Hastings ratio, normalizer cancels, reverse support, exact asymmetric test |
| L24 21:06–25:37 | Random bead and Cartesian displacement construction | 8 | Symmetric cubic proposal need not be exactly isotropic; fixed nonuniform selection can be valid |
| L24 25:37–30:02 | Large/small displacement tradeoff,40–60% heuristic | 9,12 | Optimize information/work for observable, not universal target; pilot tuning then fixed production |
| L25 00:24–07:47 | Equilibration, production, fluctuating equilibrium, Rg example | 9 | Rg mean not zero; endpoint vector mean can vanish; initial-state bias separate; rejected states retained |
| L25 07:48–11:30 | Slow observables, spaced samples, decorrelation | 9 | Correlated stationary mean unbiased; derive variance and effective count; thinning optional, uncertainty necessary |
| L25 11:32–13:39 | Pair computational expense | 10 | FullO(n²), local changeO(n)/trial, sweep counts explicit; test local delta against full energy |
| L25 13:40–20:54 | LJcutoff2.5sigma, truncation/shift, lists, Coulomb limitation | 10 | Pair energy relativekBT dependsT; collective tail; shift changes model; energy continuity versus force; neighbor search still needed |
| L25 20:56–24:29 | Wall boundaries and literal confinement | 11 | Intended bulk vs confined target; no false reflecting wall |
| L25 24:32–30:03 | Periodic replicas and crossings, bulk approximation, MDoutlook | 11 | Exact replicas not independent samples; finite-box artifacts; minimum-image cutoff; unwrap chain for size |

All spans are caption-based topic intervals. Equations were independently derived
where caption shorthand was ambiguous; no audiovisual determination of speaker
or blackboard errors is claimed.

## Original teaching and mathematical work

Observation/sampler validation case; shell-normalized conditional probability;
free-energy ensemble conditions; wavevector triangle; density self/distinct split;
forward-mode qualification; explicit S(g−1) Fourier normalization; finite-node
Gaussian and continuous Debye derivations; mass-fractal window; uniform-sphere
Porod counterexample; formal inverse versus phase/conformation ambiguity;
LJ force and radial measure; general proposal-ratio proof; exact rejected-state
and asymmetric-proposal counterexamples; autocorrelation variance derivation;
local energy cost/sweep distinction; bulk LJ tail integral; minimum-image and
unwrapping example; exact homometric point-set proof; one computed two-panel
figure; nine worked exercises.

## Verified primary sources and authoritative model documentation

Verified2026-11-30:

- Metropolis, A.W.Rosenbluth, M.N.Rosenbluth, A.H.Teller, E.Teller(1953),
  J.Chem.Phys.21,1087–1092, DOI10.1063/1.1699114. Publisher record/abstract
  inspected; original scanned PDF retrieved through University of Buenos Aires.
  PDF text extraction unavailable, so no inaccessible exact wording quoted.
  Used for original sampling-method provenance; balance proof shown directly.
- Hastings(1970), Biometrika57,97–109, DOI10.1093/biomet/57.1.97. Original13-page
  PDF at probability.ca inspected, especially §§2.1–2.4: stationary distribution,
  reversibility, proposal ratio, correlated error/block grouping, nonuniform or
  sequential coordinate updates. Detailed balance sufficient rather than necessary.
- IUCr, “Introduction to the calculation of structure factors” teaching pamphlet,
  Bragg equation5 and geometry. Authoritative crystallographic geometry reference.
- SasView official mono_gauss_coil documentation, viewed6.2.0, Debye equation and
  long-chain Gaussian domain; primary implementation/documentation checked against
  independent derivation. Debye1947 bibliographic reference retained there, but
  no uninspected original paper claim introduced here.
- SasView official sphere documentation, viewed6.2.0, uniform-sphere amplitude,
  contrast and volume normalization. Independently integrated formula used for
  sharp-interface counterexample. No arbitrary compact-globuleq^-3 law asserted.

## Numerical and review evidence

labs/structure_monte_carlo.py and qa/structure-monte-carlo-lab.json retain exact
checks, seeds, burn/production sizes, numerical mean/errors and diagnostics.
The harmonic MCMC target is a bounded calibration problem, not a full interacting
polymer production run. Effective sample counts are finite-run estimates and
may vary with seed/estimator. The figure is analytic continuum model evaluation,
not experimental data. SeeQA.md for browser/static/math and export parity.

No full audiovisual or independent specialist review claimed. Raw captions and
all technical evidence retained. No videos downloaded or published.
