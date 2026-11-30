# Module 7 source, derivation, and review ledger

Full selected captions for lectures 26–30 were read sequentially before drafting.
All five selected tracks are uploader-provided English JSON3, with human authorship
unknown. Paths, hashes, duration, raw cues, normalized JSON and timestamped text are
retained in source-manifest.json and sources/.

| Caption span | Source topic/example | Notes section | Independent treatment and qualifications |
|---|---|---|---|
| L26 00:24–05:43 | MD versus MC, simulation box, Newton's law, force from energy | 1 | Negative gradient sign, initial momenta as well as positions, physical/reduced time units |
| L26 05:50–07:52 | Force changes within a step and numerical time-step error | 1 | Velocity-Verlet update, oscillator stability and energy tests, finite-step versus exact conservation |
| L26 07:53–12:09 | Static/dynamic observables, MC clock, MD equilibration, parallel/large-move tradeoffs | 1,2 | Fixed-energy versus canonical moment counterexample; ensemble equivalence requires limits; coarse-grained dynamics not automatically physical; algorithm-specific parallelism |
| L26 12:10–16:19 | Four thermodynamic potentials and conjugate variables | 3 | Fundamental differential first; particle versus mole units; missing work coordinates stated |
| L26 16:19–20:28 | Gibbs–Duhem and differential relations | 3 | Euler homogeneity derivation, mixture sum, extensivity conditions and boundary effects |
| L26 20:33–25:15 | Natural variables and controlled thermodynamic conditions | 3 | Joint state dependence; natural variables not a universal prohibition on other invertible coordinate choices |
| L26 25:16–29:47 | NPT, NVT, NVE, grand-canonical ensemble; density versus pressure examples | 2,3 | Ensemble weights/fluctuations and amount scale; no incorrect liquid-water density copied |
| L26 29:47–31:56 | Thermostats, barostats, MC versus MD, LAMMPS | 2 | MC targets need move/measure changes rather than MD thermostat; official software integration/thermostat documentation verified |
| L27 00:24–07:19 | From single chains to bulk binary solutions; Gibbs phase rule; composition and G=A+pV | 4 | Nonreacting assumptions, phase variables versus amount, homogeneous versus total state |
| L27 07:19–11:43 | Partial specific volumes, composition dependence, volume sum | 4 | Partial molecular volume response, Euler volume identity; not geometrical electron-cloud volume; positivity/additivity additional assumptions |
| L27 11:43–18:44 | Constant volumes/incompressibility, homogeneous scaling, free energy per volume | 4 | Scale counts AND volume; restricted A family; incompressibility does not prohibit volume change on adding matter |
| L27 18:48–27:36 | Mixing/separation containers, volume/composition balance, Gibbs inequality and pV cancellation | 5 | Fixed temperature/pressure, additive volume; chord criterion; interface and kinetic limits |
| L28 00:24–06:26 | Mixed/separated free energies and composition balance | 5 | Correct weighted average and volume fractions; conserved overall composition |
| L28 06:29–17:02 | Chord geometry, upward/downward curvature and second derivative | 5 | Standard convex/concave definitions fixed by inequalities; local stability distinct from global convex envelope |
| L28 17:03–21:26 | Semipermeable membrane, pure solvent reservoir, holding osmotic pressure | 6 | Selective solvent constraint and pressure difference defined |
| L28 21:28–25:01 | Hypothetical membrane and smoke spreading analogy | 6 | Qualitative diffusion analogy not a mechanical osmometer; pressure magnitude not kinetic mixing rate |
| L28 25:06–33:09 | Total free energy of two chambers, membrane volume work, chain-rule osmotic relation | 6 | Correct negative derivative sign, fixed solute count and total volume; f(0) reference retained; ideal limit and slope check |
| L29 00:24–04:53 | Species chemical potential definitions and reduced Gibbs energy | 7 | Fixed T,p,other count; full volume and composition chain rule; particle/mole convention |
| L29 05:03–12:15 | Derivation of solute and solvent chemical potentials | 7 | Whole bracket multiplied by species volume, minus sign for solvent composition derivative; Euler and Gibbs–Duhem checks |
| L29 12:18–16:18 | Solvent chemical potential and osmotic-pressure connection | 7 | Same-pressure pure-solvent reference; pressure-difference compensation; no bulk pressure 'wins' criterion |
| L29 16:20–24:14 | Chemical-potential gradients, favorable mixing, solute/solvent countertransport | 7,9 | Exchange chemical potential under incompressibility; mobility convention and conserved gradient flow |
| L29 24:15–28:12 | Negative curvature, reversed derivatives, phase-equilibrium outlook | 8,9 | Local instability versus metastability; kinetic extension with calibrated coefficients explicitly separate |
| L30 00:24–05:38 | Species equilibrium, osmotic equilibrium, driving-force interpretation | 8 | Equal T,p plus both species chemical potentials; osmotic equality not independent extra condition |
| L30 05:40–12:53 | Algebra yielding equal slopes and chord relation | 8 | Derive exact common-tangent equations, exclude trivial equal-composition solution |
| L30 13:01–18:25 | Graphical common tangent and coexistence compositions | 8,10 | Supporting line must give lower convex envelope; positive-curvature metastable points can separate |
| L30 18:26–21:10 | Fully opposite-curvature graph and complete demixing | 8 | Strictly concave closed interval gives endpoint convex hull; realistic endpoint entropy and admissible domain matter |
| L30 21:12–27:01 | Inflection points, unstable/metastable intervals, small versus finite disturbances | 8–10 | Quantified quartic example, lever rule and finite interface/nucleation qualification; binodal/spinodal phase-diagram names follow in L31 |

These are real caption topic intervals, not claims of exact board notation or
complete audiovisual verification. Ambiguous expressions were resolved using
explicit definitions and independent derivation without attributing errors to
the speaker.

## Original teaching derivations and computation

Three-test running case; velocity-Verlet update, determinant/trace stability and
forward-Euler energy growth; harmonic-shell versus canonical fourth-moment test;
Legendre and Euler/Gibbs–Duhem derivations; constrained additive-volume reduction;
convex-envelope qualification; osmotic reference/gauge invariance and ideal
chain-number limit; chemical-potential chain rule and consistency checks;
common-tangent support and lever rule; metastability counterexample; gradient
free-energy/positive-mobility dissipation and finite unstable mode window;
two computed figures; numerical lab; nine fully worked exercises.

The quartic is a dimensionless teaching model with a stated energy-density scale,
not a material measurement or a microscopic derivation of polymer interactions.
Its affine tilt deliberately gives a nonzero raw common-tangent slope so that
coexistence cannot be confused with finding minima. The oscillator test isolates
an integrator and ensemble issue; it does not simulate a many-chain fluid.

## Verified primary research and official documentation

Verified 2026-11-30:

- L. Verlet (1967), Physical Review 159,98–103,
  DOI 10.1103/PhysRev.159.98, “Computer Experiments on Classical Fluids. I.
  Thermodynamical Properties of Lennard-Jones Molecules.” Original publisher
  abstract/PDF indexed text inspected. Used for historical fluid-MD connection;
  our velocity-form oscillator calculations are derived/tested independently.
- W.G. Hoover (1985), Physical Review A31,1695–1697,
  DOI 10.1103/PhysRevA.31.1695, “Canonical dynamics: Equilibrium phase-space
  distributions.” Original publisher abstract and indexed original-paper text
  inspected for extended canonical distributions and oscillator illustration.
  Direct three-page PDF at Duke returned no extractable text; no inaccessible
  quotation or universal ergodicity claim made. Matching an invariant measure
  is explicitly distinguished from sufficient exploration.
- J.W. Cahn & J.E. Hilliard (1958), J.Chem.Phys.28,258–267,
  DOI 10.1063/1.1744102, “Free Energy of a Nonuniform System. I. Interfacial
  Free Energy.” Original ten-page PDF inspected, especially section2,
  equations2.1–2.7 and the interfacial construction. Primary use is the gradient
  free-energy connection; the conserved kinetic law/growth-rate calculation is
  an explicit positive-mobility teaching extension, not attributed verbatim to
  the 1958 interfacial paper. Coefficient normalization differs by a factor1/2
  in our definition and is stated.
- LAMMPS official fix_nve and Howto_thermostat documentation, release page
  git information13Nov2026, checked30Nov2026. Velocity-Verlet integration and
  distinction between thermostat fixes that integrate versus only alter
  velocities verified. No software installation or production deployment done.

## Review evidence

Lab: labs/thermodynamics.py; receipt: qa/thermodynamics-lab.json.
Figures: scripts/thermodynamics_figures.py, two SVG/PNG model computations.
Exact derivative/identity checks are independent of the numerical minima;
coexistence uses a distinct-root bracket rather than the diagonal trivial root.
See QA.md and the module-specific QA receipts for static checks, offline browser,
responsive math, screenshots, and exact HTML/Markdown TeX sequence parity.

Review is caption-grounded assistant self-review; no full audiovisual or
independent specialist review. Captions/figures retained. No videos downloaded.

Review status update (30 November 2026): a separate AI scientific review followed the
assistant self-review described above; see ../qa/review-scientific-2026-11-30.md.
It is not human expert certification or a full audiovisual review.
