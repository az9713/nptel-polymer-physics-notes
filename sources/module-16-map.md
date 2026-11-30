# Module 16 — rheometry source and construction ledger

All selected captions L56–60 read sequentially in full, 2026-11-30:
56 sz4nYm4DjWk (1728 s),57 fTupDZyHDfk (1897 s),58 hQTp9k59KjA (2151 s),
59 yyXTCDRW4pE (1892 s),60 iL4wpdxq1jg (1446 s). Raw tracks, hashes and
normalization provenance retained. Topic intervals are caption-based, not
confirmation of exact board coefficients or speech beyond the selected text.

| Interval | Source topic/example | Developed treatment |
|---|---|---|
| L56 00:24–04:14 | Why experiments, parameters/closures, kitchen examples | Formulation/rate dependence; no universal product classification |
| L56 04:14–12:35 | Stress/rate and stress/strain plots, Newtonian and power-law thinning/thickening | Signed law, K units, apparent versus differential viscosity, limited fit range |
| L56 12:35–14:57 | Yield threshold, Bingham and post-yield variants | Explicit flowing/unyielded branches; plastic slope versus apparent viscosity |
| L56 14:57–19:56 | Elastic/viscoelastic liquid/solid sketches, characterization | Time dependence versus amplitude dependence; long-time plateau; gel qualification |
| L56 19:56–25:38 | Translating plates/weight, controlled force versus displacement/rate | Gap conversion and actual control variables; hanging-weight inertia assumption |
| L56 25:38–28:06 | Travel, liquid confinement, accuracy, rheometer motivation | Practical measurement mechanisms |
| L57 00:24–07:30 | Shaft/motor, fixed/moving plate, sample, temperature/pressure controls/software | Torque integral rather than force/area shortcut; geometry conversion assumptions |
| L57 07:30–11:08 | Concentric cylinder and cone/plate, confinement and trimming | Independent plate/cone/cylinder formulas with units and domain assumptions |
| L57 11:08–15:52 | Step strain, relaxation modulus, superposition | Additivity/scaling and time-translation invariance; amplitude regime |
| L57 15:52–21:36 | General history as sum of strain increments and causal convolution | Full integral and explicit instantaneous viscous term; restricted shear scope |
| L57 21:36–27:04 | History limit, rate startup, viscosity integral, solid distinction | Integrability and stationary-state assumptions, permanent plateau |
| L57 27:04–30:55 | Step protocols versus oscillation, cosine/rate phases, small amplitude | Both steps useful for viscoelastic samples; oscillation convenient not uniquely sufficient |
| L58 00:24–10:44 | Oscillatory convolution, sine/cosine expansion, storage/loss naming | Fixed e^(i omega t) convention; prime not derivative; strain/rate quadratures |
| L58 10:44–17:35 | Complex modulus, ideal liquid/solid limits, ratio | tan delta, single-frequency dominance versus terminal classification, complex viscosity |
| L58 17:35–27:36 | Plateau plus exponential, convergence factor and algebra | Abel limit at fixed omega, explicit G'/G'', solvent and crossover limits |
| L58 27:36–31:47 | Interpretation, nonlinear limits and Maxwell motivation | Spectral fit versus unique mechanism; amplitude/harmonic dependence |
| L58 31:47–35:06 | Molecular to continuum scales, simulation and multiscale bridge | Observable/regime validation; no present-day universal claim that molecular rheology is impossible |
| L59 00:24–07:34 | Spring/dashpot series, strain addition and equal stress | Correct series equalities, common area, derived Maxwell ODE; no summed series stresses |
| L59 07:34–10:32 | eta/g time and solid/liquid observation scales | Relaxation crossover not phase change; permanent solids require added equilibrium spring |
| L59 10:32–17:04 | Step strain expectations, ideal spike versus plateau/relaxation | Distinguish imposed strain from stress; finite instrument rise time |
| L59 17:04–23:52 | Maxwell integration and initial element strain | Explicit gamma_e/gamma_v, rates and stress; stored-energy dissipation |
| L59 23:52–30:52 | Component plots, short/long time and rate-startup outlook | Total fixed strain while internal components redistribute |
| L60 00:24–03:48 | Constant-rate experiment versus step strain | Initial condition sigma0 and different long-time stress |
| L60 03:48–13:23 | Component rates/strains and startup stress | Independent ODE solution; both strains start0, elastic rate starts imposed rate; long-time total shear grows |
| L60 13:23–16:47 | Integral relaxation modulus gives dashpot viscosity, extensions | eta=g lambda exactly in model; generalized Maxwell spectrum |
| L60 16:47–19:05 | Experimental closure and full course recap | Linked static/thermodynamic/dynamic/continuum measurement route |
| L60 19:05–20:14 | Block self-assembly, polyelectrolytes, biopolymers | Clearly labeled next-study directions |
| L60 20:14–23:23 | Books, scaling and industry/research relevance | Verified book identities; ambiguous introductory author not guessed |

## Primary/official sources actually inspected

- TA Instruments TB112 SAOS application note: original manufacturer text on
  amplitude-independent linear regime, quadratures and notation, verified
  2026-11-30. https://www.tainstruments.com/applications-notes/understanding-small-amplitude-oscillatory-shear-tb112/
- Original2018 study/preprint1810.02292, abstract inspected, parameter
  non-identifiability in shear-thinning flow-curve fitting. Its constitutive
  family is distinct from our independently constructed fast-mode example.
  https://arxiv.org/abs/1810.02292
- Book identities/scope checked on Oxford Academic: Doi2013
  https://academic.oup.com/book/32680 and Rubinstein/Colby2003
  https://academic.oup.com/book/54754?login=false. de Gennes1979 checked on
  Cornell publisher https://cornellpress.cornell.edu/book/9780801412035/.
  Doi/Edwards1986 bibliographic identity checked in Edwards institutional list
  https://www.tcm.phy.cam.ac.uk/~mw141/Edwards_pubs_08.pdf. No full-book reading
  claimed. These are study routes, not support for uninspected derivations.

## Added derivations/checks

Parallel-plate torque integral and non-Newtonian rim correction, cone and
Couette conversions, instantaneous solvent bookkeeping, cycle-work proof,
Maxwell creep, finite-window identifiability example and nine complete worked
solutions. Lab rheology.py independently checks radial integration, corrected
power-law stress, ODE versus sinusoidal least squares versus memory transforms,
energy loop, component strain partition and hidden fast modes. Receipt
qa/rheology-lab.json. Computed figure is synthetic model output, no measured
sample implied. Offline/mobile, math-layout and exact export parity receipts
are recorded with final course QA.
