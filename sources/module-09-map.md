# Module 9: Brownian motion source and construction ledger

Root is temporarily authoring this module while the Polymer worker is idle.
All five complete selected normalized caption texts, L36–40, were read
sequentially on 2026-11-30 before drafting. Raw selected tracks, hashes, video
IDs and durations remain in source-manifest.json. No video was downloaded.

## Calibration

Read module 1 and module 8 end to end, including the middle text recovered after
a truncated tool response. Extracted calibration text is in the root
_coordination folder. They contain respectively 3,891 and 4,689 whitespace
words in a text extraction including math and navigation labels. These are
diagnostics, not quotas. Preserve their running problem, explicit model/units,
derivational hinge steps, numerical evidence, integrated primary support,
limitations and reasoned solutions. Use the existing direct-HTML renderer and
exact-TeX Markdown exporter, not a new template or publishing system.

## Source coverage

| Source interval | Actual topic/example | Planned teaching work and qualification |
|---|---|---|
| L36 00:24–06:04 | Equilibrium motion versus mean flow; molecules/fluid packet and block | Tracking case distinguishes microscopic agitation, drift and a measured lag |
| L36 06:05–14:05 | Equipartition; 1 cm and 1 micron water-density cubes; Brown's observation | Per-coordinate thermal speed, corrected micron mass and square-root units; speed cannot be multiplied by an arbitrarily long lag |
| L36 14:06–20:47 | Diffusion at equilibrium, deterministic molecular description versus random effective description | Zero mean current does not eliminate self diffusion; classical elimination of bath degrees of freedom; no fixed timeless MD size limit |
| L36 20:48–24:33 | Centered auto/cross correlations; coin toss versus temporal dependence | Covariance definitions; a random process need not have independent samples |
| L36 24:34–32:50 | Stationarity, time origin, even autocorrelation and claimed even cross correlation | Prove general Cij(-t)=Cji(t); time-reversal parity and no odd background needed for further symmetry; no visual board audit |
| L37 00:24–11:33 | Symmetry qualification, reversibility, steady pipe flow and thermodynamic arrow | Stationarity versus detailed balance; stationary rotating OU counterexample; statistical path reversal is not literal time travel |
| L37 11:34–16:31 | Displacement covariance from centered observables | General symmetrized identity, finite stationary variances and scalar special case |
| L37 16:32–26:08 | Derivative/velocity correlations and second derivatives | Mean-square differentiability, minus chain-rule sign, scalar displacement relation and nonstationary free position |
| L38 00:24–05:20 | Integral displacement relation; X/Y or position/dipole examples | Double-integral identity and correct cross symmetrization |
| L38 05:21–16:19 | One solute in solvent, Stokes drag, decaying deterministic velocity | Continuum no-slip low-Re assumptions, friction units, inertial relaxation tau=m/zeta |
| L38 16:20–25:27 | Thermal-force addition, zero mean, short correlation, delta and integrating factor | White noise as generalized process; amplitude units; justified separation of timescales rather than universal size threshold |
| L39 00:24–13:40 | Integrating factor, lower limit minus infinity, double integral and A=2zeta kBT | Explicit transient and stationary solutions; no condition that remote-past equilibrium velocity equals zero |
| L39 13:41–19:10 | Fluctuation dissipation, high/low viscosity, Gaussian closure and Brownian dynamics | Distinguish force-noise amplitude, fixed velocity variance and decreasing D; Gaussian/Markov assumptions separate from FDT |
| L39 19:11–33:28 | Einstein relation program, two integration orders and absolute-lag velocity covariance | Min(t,tprime) domain derivation gives exp(-abs(t-tprime)/tau), not a sign chosen by desire for decay |
| L40 00:24–11:51 | MSD integral, long-time extension, 2dDt, ballistic comparison/anomalous diffusion | Exact finite-time crossover; nonuniform short inner-integral limit; drift subtraction and transport-inference cautions |
| L40 11:52–19:51 | Bead motion versus one effective polymer body, spring forces and external field | Internal forces do not forbid equilibrium; translation and conformation differ; prepare Rouse module without claiming L41 reading |
| L40 19:52–26:04 | Potential force, overdamped limit, random velocity, harmonic spring example | Minus restoring sign, SDE interpretation and equilibrium Boltzmann density; external conservative potential can support equilibrium |

Intervals record caption topic spans. The captions omit many displayed formulas.
All reconstructed equations are independently derived and checked; no formula
defect is attributed to the lecturer or slide without visual evidence.

## Primary evidence and access boundaries

- Kubo (1966), Rep. Prog. Phys.29,255–284,
  DOI10.1088/0034-4885/29/1/306. Original author review read in a third-party course-reader copy
  (link withheld; published version: https://doi.org/10.1088/0034-4885/29/1/306).
  Selected sections2–3 (printed257–260), abstract/generalized-memory discussion,
  and matrix-symmetry discussion9.18–9.22 on printed275 were read. Page275 was
  visually inspected locally to verify parity factors and magnetic-field
  reversal. This is not a full-paper reading. It supports the scope of the
  Langevin idealization and the parity qualification, not our invented examples.
- Einstein1905 first Brownian paper in Cowper's1926 English translation,
  Dover1956 reprint scan. Downloaded from
  https://portlandphysics.me/downloads/Einstein1905.pdf. Visually inspected
  printed10–13 and16–17 (PDF pages6,7,9): drift/osmotic balance, Stokes mobility,
  diffusion coefficient and Gaussian displacement/RMS. Do not call this scan
  the1905 German facsimile. No verbatim extract is needed in the chapter.
- Download sizes and SHA256 values: research/brownian-primary-downloads.json.
  Selected rendered PDF pages and extracted text are retained for evidence;
  these images are primary-document pages, not lecture video frames.
- Casimir1945 publisher metadata was verified, but full text required access.
  It is not relied on for a derivation; the inspected Kubo parity formula and
  our explicit oscillator calculation provide the actual support.

## Original teaching constructions planned

Tracking/localization case; corrected cube dimensional bookkeeping; equilibrium
oscillator odd cross correlation; stationary rotating-OU nonequilibrium example;
exact finite-time inertial MSD; trap/restoring-sign and sampling bias; exact
joint velocity/displacement Gaussian sampler with independent quadrature and
ensemble checks; microscopic-speed versus camera-lag numerical example;
fully worked assumption, derivation, computation and experiment exercises.

## Completed checkpoint

Module 9 is authored and assistant-self-reviewed: 4,494 extracted words, nine
fully worked exercises, two computed SVG/PNG figures, and the executable lab.
The lab passed seven deterministic covariance/MSD quadratures, seven separate
120,000-member exact endpoint ensembles, oscillator parity and stationary-current
checks, trap variance recurrences, chain translation cancellation and SI examples.
See qa/brownian-motion-lab.json; ensemble checks use six analytic standard errors,
not deterministic floating-point tolerances.

Seven scoped static validators and four offline desktop/mobile reader/chapter
cases passed in qa/module-09-validation.json. Each chapter viewport typeset244
MathJax expressions, with zero errors or page overflow. Two additional rigorous
math-layout cases passed: no visible inline scrollbars or blocked sideways
scrolling. The wide figures pan on mobile. Both computed PNGs and the mobile
viewport at the joint-sampler equations/code were visually inspected. Actual
13 heading timestamp/video links span all five sources and pass their bounds;
see qa/module-09-content-receipt.json. Quantitative exemplar comparisons are in
qa/module-09-parity.json. Global TeX/control-byte check passed79 pairs at this
checkpoint, with zero mismatches or invalid controls, including this module.

This is assistant self-review, with selected primary-document inspection, not
full audiovisual or independent expert review. No video was downloaded.
L36–40 can now enter the reviewed coverage. L41 onward has not been read by root
in this completed module and must remain outside its source-reading claim.

Review status update (30 November 2026): a separate AI scientific review followed the
assistant self-review described above; see ../qa/review-scientific-2026-11-30.md.
It is not human expert certification or a full audiovisual review.
