# Module 10: Rouse dynamics source and construction ledger

ROOT owns module10 (L41–45), including its chapter, lab, figures and shared
registry integration, until explicitly handed back. The course worker is idle
and has been told its next source block is L46 onward. Preserve all others' edits.

## Reading completed, 2026-11-30

All selected captions L41–45 were read sequentially and in full, through each
closing thanks. No source beyond L45 has been read by root. Exact IDs:
L41 TE2xajN1DiA (1368s), L42 xEJIbC2u9cM (1680s), L43 7hCvyGuigDg
(1403s), L44 aE6J3Q0jRYA (1918s), L45 of3y4OlrFIU (1831s).
Raw provenance remains in source-manifest.json and sources/normalized/.

| Source interval | Major source material | Required development/qualification |
|---|---|---|
| L41 00:24–07:03 | Bead-spring energies, two interior springs, one at each end | Global spring energy counts each edge once; derive forces and endpoint rows |
| L41 07:03–10:39 | Overdamped bead balances, independent random forcing | Vector/component covariance with bead and spatial deltas; units and bath assumptions |
| L41 10:40–18:29 | Discrete differences, contour limit, free-end boundary trick | Exact finite endpoint dynamics is not zero endpoint force; natural Neumann condition from continuum energy variation |
| L41 18:30–22:06 | Stochastic heat equation and contour-dependent noise; modal objective | Scalar contour coordinate versus 3D space; continuum approximation and high-mode cutoff |
| L42 00:24–09:30 | Mode projection, basis, modal friction/stiffness, integrating time derivative | Fix coordinate convention; a complete invertible representation is needed, not any single ODE solution |
| L42 09:31–20:20 | Two integrations by parts and boundary terms | Show both boundary terms and eigenfunction Neumann condition explicitly |
| L42 20:21–27:17 | Cos/sin eigenfunction, allowed p, normalization1/N | Keep p=0 as physical translation rather than discard as trivial; normalization changes coefficients, not physical dynamics |
| L43 00:24–05:19 | Modal rate ratio and apparent coefficient freedom | Rate invariant under common equation scaling; FDT fixes friction for the declared modal coordinate |
| L43 05:20–18:21 | Double integral of force covariance, spatial/contour deltas, cosine products | Orthogonality factors N for0 and N/2 otherwise; force-noise normalization |
| L43 18:22–22:42 | zeta0=N zeta, zetap=2N zeta and completed ODEs | Derive coefficients and distinguish zero/nonzero modes |
| L44 00:24–08:51 | Gaussian spring3kBT/b²; mode covariance and relaxation | Preserve b² in modal stiffness; stationary covariance versus displacement covariance |
| L44 08:52–17:57 | Inverse cosine transform and verification | Orthogonality and completeness, finite B modes versus continuum infinite basis |
| L44 17:58–25:28 | Center-of-mass0 mode and D~N^-1 | Exact B=N+1 bead count versus continuum N; summation cancellation and regime |
| L44 25:29–31:16 | End-to-end vector, odd modes, first-mode dominance | Vector not magnitude; all odd modes at short times; p1 dominates long-time tail, amplitude8/pi² |
| L45 00:24–12:11 | Higher modes and N/p subchain interpretation | Global cosine modes are not disjoint independent subchains; subchain endpoints project onto many modes |
| L45 12:12–17:00 | Static/dynamic exponents, Rouse limits, Zimm motivation, melt/solution claims | Equilibrium alone does not fix dynamic exponents; free-draining versus unscreened HI; unentangled melt and semidilute scale qualifications |
| L45 17:01–23:18 | Many beads, force-generated solvent flows, fish analogy | Mobility couples velocity to forces; reciprocal solvent-mediated coupling |
| L45 23:19–29:50 | Corrected velocity-force relation, free-draining diagonal mobility, Stokes objective | Intrachain interactions survive dilution of separate chains; noise must match full mobility; defer L46 derivation |

These are caption topic intervals, not confirmation of displayed board formulas.
Independent reconstruction must not be attributed as a visually demonstrated
lecturer error.

## Primary research actually inspected

- Rouse1953, J.Chem.Phys.21,1272–1280, DOI10.1063/1.1699180. Verified publisher
  metadata/abstract and parsed original-scan text for opening assumptions,
  Gaussian submolecule coarse graining, and model setup (printed1272–1274).
  The original title explicitly refers to dilute solutions; do not rewrite
  history as a model invented only for melts. Full paper was not read.
- Zimm1956, J.Chem.Phys.24,269–278, DOI10.1063/1.1742462. Read original abstract
  and introductory/model equations on printed269–270 via web PDF parser,
  including N+1 beads, Gaussian spring3kBT/b², hydrodynamic coupling and path
  Laplacian endpoint rows. The hosting filename wrongly says1953; printed
  publication and DOI establish1956. Do not propagate the filename's year.
- Local downloads from the UC host failed certificate expiry; errors are
  honestly retained in research/rouse-primary-downloads.json. No PDF was
  saved, no TLS bypass attempted. The inspected original-text pages were
  available through the web tool; no full/local-PDF access is claimed.
- These papers support provenance/model assumptions; all calculations below
  are independently derived from the stated finite and continuum models.
- Kremer/Grest1990 DOI10.1063/1.458541: author-institution LANL abstract
  inspected, reporting short-chain Rouse versus longer-chain reptation in its
  bead-spring melt model. No full-paper reading claimed.
- Ahlrichs/Everaers/Duenweg2001 DOI10.1103/PhysRevE.64.040501: publisher and
  author-preprint abstracts inspected, describing semidilute Zimm-to-Rouse
  crossover in length AND time. This supports a bounded model-regime
  qualification; no general experimental law or full-paper reading claimed.

## Mathematical blueprint to preserve across compaction

Use B=N+1 beads indexed i=0,...,B-1 and N springs, spring constant k in N/m,
per-bead friction zeta in kg/s. U=(k/2)sum_edges|r_(i+1)-r_i|²; Gaussian
spring parameter b²=3kBT/k. Path Laplacian L has endpoint diagonal1, interior2,
offdiagonal-1. dr=-(k/zeta)Lr dt+sqrt(2kBT/zeta)dW per coordinate.

Exact finite modes:
u0(i)=1/sqrt(B); up(i)=sqrt(2/B)cos[p*pi*(i+1/2)/B] for p=1,...,B-1.
lambda_p=4sin²[p*pi/(2B)]. Qp=sum_i up(i)ri is orthonormal; Q0=sqrt(B)Rcm.
Source-style Xp=(1/B)sum_i ri cos[p*pi*(i+1/2)/B]:
X0=Rcm, Qp=sqrt(2B)Xp for p>0, inverse ri=X0+2sum_p>0 Xp cos.
zeta0=Bzeta,k0=0; zetap=2Bzeta,kp=2Bk lambda_p for p>0;
tau_p=zeta/(k lambda_p); coordinate equilibrium VarXp=kBT/kp.
Zero mode diffuses and has no finite stationary position variance.

Continuum contour n in[0,N]: U=(k/2)integral|r'|²dn, force k r'',
natural free-end r'=0 obtained from boundary variation, not exact finite
end-force cancellation. Xp=(1/N)integral r cos(p*pi*n/N)dn.
Two integrations by parts give Laplacian eigenvalue-(p*pi/N)².
Noise <Ralpha(n,t)Rbeta(m,s)>=2zeta kBT delta_ab delta(n-m)delta(t-s).
Cosine norm N at0 and N/2 otherwise gives zeta0=Nzeta,zetap=2Nzeta.
kp=2k*pi²*p²/N=6pi²kBT*p²/(Nb²); tau_p=tau1/p² with
tau1=zeta*N²*b²/(3pi²kBT). Infinite mathematical basis needs a physical
short-contour/high-mode cutoff; a finite B-bead chain has B modes only.

Re=r(N)-r(0)=-4sum_odd Xp in continuum. Its 3D covariance is
(8Nb²/pi²)sum_odd exp(-p²t/tau1)/p²; equal-time sum yieldsNb².
p1 contributes8/pi²~0.81057 of equal-time variance; it dominates only the
long-time tail. Finite Re=-4sum_odd cos[p*pi/(2B)]Xp, equilibrium Re²=Nb².
Subchain displacement froma tob has weights2[cos(p*pi*b/N)-cos(p*pi*a/N)];
it is generally not one isolated p mode.

Exact finite Rg²=(B²-1)b²/(6B). Dcm=kBT/(Bzeta).
Independent consistency ratio:
Dcm*tau1/Rg² = 1/[2(B²-1)sin²(pi/(2B))] ->2/pi².
Define tau1 specifically from end-vector/mode relaxation, not a stress
relaxation time that can introduce another factor2. Ratio cancels friction,
so fitting zeta alone cannot repair an inconsistent size/diffusion/tail dataset.
This ratio is a teaching diagnostic within the model, not a new discovery.

L45 mobility: v_n=sum_m H_nm F_m, diagonalH=delta_nm I/zeta is free-draining.
For a configuration-dependent tensor, consistent thermal noise covariance and
thermal drift are required; no independent bead kicks with arbitrary coupled H.
Diluting different chains does not eliminate intrachain solvent coupling.
Unscreened dilute-chain drag~etaR with R~N^nu suggestsD~N^-nu, whereas Rouse
assumes additive bead friction and D~N^-1. Shared equilibrium does not force
matching exponents. Rouse is useful for unentangled melts/screened regimes;
entanglement and scale-dependent semidilute crossovers are additional physics.

## Planned artifact/test contract

chapters/10-rouse.html/.md, labs/rouse_modes.py,
scripts/rouse_figures.py, figures/rouse-modes and rouse-relaxation SVG/PNG.
Compare finite cosine basis/eigenvalues with numerical eigensolver, direct
force/energy calculations, independent matrix exponentials and equilibrium
covariance. Check projected force FDT, inverse transform, exact static Re/Rg,
finite-versus-continuum spectra, long-time odd-mode truncation, consistency
ratio, exact mode endpoint ensembles and COM diffusion. Add reasoned exercises
on zero mode, endpoint count, normalization, inverse/observables and regime
diagnosis. Use existing scoped validator plus responsive math and figure review.

## Completed checkpoint

Chapter10 is authored and assistant-self-reviewed:3,892 extracted words, nine
reasoned exercises, two computed SVG/PNG figures and an executable exact-mode
lab. Its five finite-chain benchmarks B=2,3,8,33,64 pass force/energy,
orthogonality/eigenvalue, inverse, noise normalization, static size, matrix
exponential and consistency-ratio checks. Parameter rescaling is independently
verified. Five continuum projections and three independent80,000-member
Gaussian endpoint ensembles pass; one-coordinate center diffusion is tested
separately. Actual data and sampling tolerances: qa/rouse-modes-lab.json.

Seven static checks and four offline reader/chapter desktop/mobile cases pass
in qa/module-10-validation.json.193 formulas render at each viewport, with no
math or page-width errors. Two rigorous math-layout cases pass:13/20 wide
inline expressions and0/5 wide displays at1440/390 remain locally scrollable,
without visible inline scrollbars or blocked overflow. Both computed PNGs and
the mobile code/figure viewport were inspected. Nine actual heading
video/timestamp links span all five lectures; qa/module-10-content-receipt.json
records them. Global85-pair TeX/control-byte check passed with zero errors.

The initial desktop clipboard feedback observation raced its asynchronous
write. The shared validator now waits for the feedback and fails if copy or
solution interaction is false; the focused rerun passes both viewports. This
was a test synchronization issue, not a change to the reader's copy behavior.
No background check or video download remains.

Review is model/caption-grounded assistant self-review, not full audiovisual or
independent specialist review. L41–45 can enter reviewed coverage. Root has
not read L46 onward; the original Polymer worker resumes that remaining block
after the parent's explicit slot assignment.

Review status update (30 November 2026): a separate AI scientific review followed the
assistant self-review described above; see ../qa/review-scientific-2026-11-30.md.
It is not human expert certification or a full audiovisual review.
