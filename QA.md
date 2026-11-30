# Completed course: all 60 lectures

Current status (2026-11-30): the review statements and the 3,127-formula count
in the next two paragraphs and in "Exercise top-up" predate the separate AI
scientific review. The current state is in "Separate scientific review,
2026-11-30" and "Publication packaging, 2026-11-30" below: separate AI
scientific review, 3,159 rendered formulas, 123 worked solutions.

All 60 selected caption tracks were read in full by the corresponding module
author. Sixteen substantive modules are authored in HTML and mirrored in
Markdown, with 3,127 formulas, 123 worked solutions, 23 computed figures and
16 executable labs. Coverage and provenance: coverage.json, source-manifest.json,
and sources/module-01-map.md through module-16-map.md.

Review is caption-grounded assistant self-review with independently reconstructed
mathematics and numerical checks. It is not comprehensive audiovisual review or
independent specialist review. Primary-paper access ranges from selected full
text/pages to abstracts; exact boundaries and failed accesses are recorded in
each module ledger. Captions do not establish exact board notation or justify
accusing a speaker of an error. Model approximations, asymptotic scalings,
empirical exponents and original teaching extensions are distinguished.

## Exercise top-up, 2026-11-30

Module 1 (chapters/01-populations.html) had five solved exercises; modules 2–16
have 6–9. Added exercise 6, "Count the states, then weight them" (L1 18:15–18:42,
L1 33:59–39:34, L3 03:52–05:12). It derives the Gibbs entropy of the weighted
three-state torsion, S1/kB = ln z + beta<U>, and proves the Jensen bound
S <= kB ln Omega. Per torsion at beta*Delta = 0/1/2: 1.098612/0.975328/0.665573;
for q = 100: 109.86/97.53/66.56 kB. labs/populations.py now asserts these values.
Module 1: 6 solutions, 140 formulas (was 92). Course: 123 solutions, 3,127 formulas.

Checks: python labs/populations.py passes. python scripts/build_reader.py: only
chapters/01-populations.md changed; status.json, index.html and
source-manifest.json are byte-identical. HTML/Markdown TeX order parity 140/140.
python scripts/validate.py --chapter 01-populations --report
module-01-exercise-topup-validation.json: exit 0, all 7 static checks exit 0,
0 prose advisories, 0 TeX issues; offline 1440/390 px: 140 formulas, 0 math
errors, no overflow or failed/remote requests, solution and copy controls work.
qa/final-course-receipt.json and qa/final-source-content-audit.json still record
122 solutions; they are dated receipts and were not regenerated. status.json
stays complete; review remains assistant self-review.

## Separate scientific review, 2026-11-30

Separate AI scientific editorial pass; not human expert certification or formal
verification. Report: qa/review-scientific-2026-11-30.md. Hashes:
qa/review-hashes.json. It supersedes the review-type and formula-count
statements above. Five reviewer agents that did not write the course read all 16
chapters and labs in full; the coordinating editor checked every repair.
25 defects repaired: S1 1 (04:53 gyration cross term), S2 20, S3 4 (S2 includes
four lab checks that restated their own definitions, in solvent_scaling,
structure_monte_carlo, thermodynamics and entanglements). No final equation,
exercise answer or lab threshold was wrong. Formulas now 3,159; solutions 123.
Checks: all 16 labs exit 0 in fresh processes, 12 lab receipts byte-identical;
build_reader.py changed 11 mirrors only; TeX parity 16/16; validate.py on the
11 changed chapters (qa/review-scientific-2026-11-30-validation.json) exit 0,
77 static checks exit 0, 1440/390 px clean; check_math_layout.py 22/22 pass
(qa/review-scientific-2026-11-30-math-layout.txt). status.json review_type is
separate_ai_scientific_review. build_reader.py now carries review_type and
limitations over. Caption checking was selective; spans are listed in the report.

## Publication packaging, 2026-11-30

The course folder was packaged as a standalone public GitHub Pages repository
(local commit; push by the coordinating session). No scientific content changed.
Every changed reviewed file is rebound in qa/review-hashes.json: the reviewed
digest stays as `reviewed_sha256`, `sha256` is the new digest, and
`post_review_change` states the change. A rebind script asserted for each file
that the new bytes equal the reviewed bytes plus exactly the stated edits.

- Line endings: 110 public text files had CRLF endings (Python text writes on
  Windows). All were converted to LF before any digest was computed, to match
  `.gitattributes` (`* text=auto eol=lf`) and the Linux CI. The review report
  changed by line endings only; its digest and every `report_sha256` are
  rebound. scripts/build_reader.py now writes with `newline='\n'` and reads
  status.json as UTF-8, so Windows and Linux rebuilds give identical bytes.
- Standalone MathJax: chapters loaded ../../assets/mathjax/tex-svg.js from the
  parent collection folder, which does not exist in the repository. MathJax
  3.2.2 tex-svg.js, its LICENSE and the autoloaded boldsymbol extension (27
  uses of \boldsymbol) were copied unchanged from the collection into
  assets/mathjax-tex-svg.js, assets/mathjax-LICENSE and
  assets/input/tex/extensions/boldsymbol.js. All 16 chapter script tags now
  use ../assets/mathjax-tex-svg.js. Chapter HTML is the authored source (the
  builder writes only the mirrors, index, status and manifest), so the HTML
  edit is the fix that a rebuild keeps.
- Links that left the course folder: the 9 chapter links to ../../index.html
  ("All six courses" in 05–08 and 12; "All courses" in 13–16) were removed.
  index-template.html replaces the collection-catalog link with in-page links,
  drops the HANDOFF.md link and the 60 transcript links (build_reader.py), and
  states the independent-edition disclaimer.
- Stale self-review labels: the index module status is "Reviewed" and its
  summary names the separate review; build_reader.py writes
  `notes_status: reviewed` and a separate-review `source_content_review` into
  source-manifest.json; coverage.json `review` is
  `separate_ai_scientific_review` (16 entries); scripts/validate.py:31 reads
  `review_type` from status.json. The 12 chapters whose footer says "assistant
  self-review" (01, 02, 04–08, 12–16) keep that sentence and gain one sentence
  that states the separate AI scientific review and links the report;
  sources/module-07, -09 and -10-map.md gain a dated status note. This resolves
  the two open items at lines 178–179 of the review report. Dated qa/*.json
  receipts keep the label they were written with.
- Rebound: 16 chapter HTML files (MathJax path; link removal in 9; review
  sentence in 12; TeX segments asserted byte-identical); 12 mirrors
  regenerated by build_reader.py whose only text change is the review sentence;
  4 mirrors (03, 09, 10, 11) and the report changed by line endings only. The
  16 laboratories are unchanged.
- Privacy: scripts/validate.py located its checker scripts by an absolute path
  in the author's home folder; it now uses
  `Path.home() / '.agents/skills/rigorous-explainer/scripts'` (same folder). 27
  qa receipts (15 validator JSON files, 12 math-layout text files) contained
  303 occurrences of the absolute course-folder prefix; the prefix was removed,
  so their paths are repository-relative. .gitignore excludes captions,
  normalized transcripts, sources/research (papers, page images and text), the
  official course page, official lesson map, playlist dump and fetch log,
  acquisition manifest, video-cleanup receipt, HANDOFF.md, the 70 qa
  screenshots and __pycache__.
- New public checks: tools/check.py writes validation/checks.json and
  tools/browser_check.py writes validation/browser.json; see
  validation/README.md. scripts/validate.py is not run in CI because it needs
  private checker scripts and Microsoft Edge.
- Working-folder results before commit: tools/check.py passed (16 labs exit 0,
  123 solutions, 48 review digests match, clean rebuild byte-identical);
  tools/browser_check.py passed 34 page-viewport checks with 3,159 rendered
  formulas, equal to the TeX segments in the pages. Both checks were then run
  in an extracted copy of the commit (`git archive HEAD`, no .git folder and
  no private sources): both passed and reproduced the committed
  validation/checks.json and validation/browser.json byte for byte.

## Publication packaging, second pass, 2026-11-30

Two publication rules were applied before the commit. No scientific content
or citation text changed.

- HTML source map: GitHub Pages serves Markdown as plain text. New
  `build_source_map()` in scripts/build_reader.py renders the 16 module
  ledgers (sources/module-NN-map.md, located through coverage.json) with
  source-map-template.html into source-map.html. Each "L<lecture> mm:ss" span start becomes a YouTube
  timestamp link (297 links; tools/check.py checks each against the lecture
  duration and rebuilds the page byte for byte). Markdown==3.8.2 is pinned.
  The 19 chapter links to ../sources/module-NN-map.md now point to
  ../source-map.html#module-NN. The 7 chapter links to ../QA.md, the 12 links
  to ../qa/review-scientific-2026-11-30.md and the index links to QA.md, the
  review report and validation/README.md now point to
  https://github.com/az9713/nptel-polymer-physics-notes/blob/main/..., which
  GitHub renders. Chapter links to their own Markdown mirror stay.
- Third-party full-text copies: three links pointed to PDF copies that neither
  the publisher, the author nor an open archive hosts. The coordinating
  session kept the public-domain Einstein (1905) translation link, so two
  sources changed. Link targets were
  replaced by DOI links; the citation text is unchanged.
  - chapters/06-structure-monte-carlo.html, Hastings (1970), a copy on
    probability.ca -> https://doi.org/10.1093/biomet/57.1.97.
  - chapters/09-brownian-motion.html, Kubo (1966), two links to a course-reader
    copy on zib.de -> https://doi.org/10.1088/0034-4885/29/1/306.
  - Kept: chapters/09-brownian-motion.html, Einstein (1905) in Cowper's
    translation (public domain), link to portlandphysics.me unchanged. Its
    ledger line ends with a sentence period after the URL; that period is not
    part of any href.
  - sources/module-09-map.md: the Kubo download URL is withheld and the DOI is
    given; the record of what was read is unchanged.
  Both DOIs resolved (HTTP 302 to IOP and OUP) on 2026-11-30.
- Rebound again: all 16 chapter HTML files and all 16 mirrors (mirrors
  regenerated by build_reader.py). A script asserted that each file equals
  its previous committed version with only the listed link targets replaced.
  `post_review_change` in qa/review-hashes.json now also records this pass;
  `reviewed_sha256` still holds the digest from the scientific review.

## Final evidence

- qa/final-course-receipt.json records complete counts and review scope.
- qa/modules-12-16-final.json passes all 35 static checks and 12 offline
  index/chapter cases at 1440/390 px. Copy/solution controls work; no math,
  resource, page-overflow or unpannable-figure failures. Formula counts per new
  module are 160/143/117/130/189 at each width.
- Each new module also passes its separate rigorous responsive-math check,
  qa/12-continuum-math-layout.txt through qa/16-rheology-math-layout.txt.
- Earlier modules retain their checked receipts. Root's final modules09–11
  receipt passes21 static/eight offline cases; module01–08 evidence remains
  in the historical checkpoints below. No subsequent mathematical changes
  were made to those chapters in this completion block.
- qa/final-source-content-audit.json validates every chapter's YouTube ID,
  lecture-label match and timestamp bound, and all60 selected raw caption
  hashes. These mechanical checks complement, rather than prove, content coverage.
- qa/final-integrity.json checks all16 HTML/Markdown formula sequences,
  control bytes, local links/fragments, complete coverage and final index.
- Five new labs pass: continuum, rubber, microscopic_stress, entanglements and
  rheology. Their independent checks include objective finite strain,
  Piola/Cauchy work, conditional network averaging, exact cut-plane virial,
  Gaussian conformation propagation, absorbing diffusion/first passage,
  rheometer torque, cycle dissipation and finite-band identifiability.
- All five new computed figures and five mobile code/exercise viewports were
  visually inspected. Figure16's dense axis ticks were corrected and reinspected.

A recursive video scan found no retained source videos. All acquisition used
captions/metadata, so no downloaded video required deletion. The refreshed
video-cleanup-receipt.json records zero downloads/deletions/remaining videos;
transcripts, metadata and figures are retained. No publication was performed.

The records below are historical checkpoints. Their former pending statements
are superseded by the completed60-lecture scope above.

---

# Historical checked scope: lectures 1-47

Eleven modules have completed source reading, authorship and assistant self-review.
Root completed modules09-11 (Brownian, Rouse, Zimm). Their final editorial counts
are4,494/3,892/3,230 words,26 reasoned exercises total, six computed figures and
three tested mathematical labs. Full selected sources through47 were read by
the corresponding author. L48 onward is being developed by the original worker.

Final root evidence: qa/root-modules-09-11-final.json passed21 static checks and
eight offline reader/chapter cases. All copy and solution interactions pass.
The three chapters typeset244/193/168 formulas per viewport; their separate
rigorous responsive-math checks pass. Figures/mobile viewports were inspected.
qa/module-09/10/11-content-receipt.json record exact source-link bounds and
limits. Global93-pair TeX/control-byte audit passed with no errors.

Module11 lab checks Stokeslet derivatives, Gaussian radial/angular averages,
invalid near-contact mobility, finite positive preaverages and canonical
internal covariance, symmetric relaxation, exact constant-mobility long/short
center diffusion against an independent covariance propagator, and contour
integrals. Its assigned k=3kBT/b-squared makes the static preaverage consistent.
The exact long-time center formula applies only to this constant-mobility
linear model, not a fully fluctuating hydrodynamic simulation.

All formulas were preserved exactly by the final spacing pass. Captioned
material and selected primary sources are distinguished from original teaching
constructions in the maps. No full AV or independent expert review. No video
or active verification process remains in root's completed modules. The earlier
checkpoints below are historical, superseded by this current scope.

---

# Historical checked scope: lectures 1-45

Ten modules are authored and assistant-self-reviewed. Root added module10,
Rouse dynamics (L41-45), after module09 Brownian motion. Module10 contains
3,875 extracted words, nine reasoned exercises, two computed figures and an
exact spectral/ensemble lab. All five complete caption tracks were read.
Selected original Rouse/Zimm text and bounded author/publisher abstracts
support regime qualifications; local PDF downloads failed certificate checks
and no retained PDFs or full-paper reading are claimed for those two papers.

Evidence: qa/rouse-modes-lab.json (five finite chains, independent parameter
rescaling, covariance/matrix-exponential checks, five continuum projections,
three independent 80,000-member endpoint ensembles); qa/module-10-validation.json
(seven static checks, four offline desktop/mobile reader/chapter cases);
qa/module-10-content-receipt.json (nine actual source links, 193 formulas per
viewport and two responsive-math cases). Both figures and mobile code/figure
viewport were inspected. Global 85-pair TeX/control-byte audit passed.

The validator now awaits asynchronous clipboard feedback and treats failed
copy or solution interaction as a failure. A focused rerun passed both widths.
No reader behavior changed. Source map: sources/module-10-map.md.

Consequential boundaries: retain the translation mode, distinguish N springs
from B=N+1 beads, derive continuum free boundaries rather than erase finite
end forces, normalize force/friction/energy together, preserve b-squared units,
separate stationary internal covariance from increments, and restrict first-mode
dominance to its observable/time regime. The friction-independent consistency
ratio is an original teaching diagnostic within the declared model.

L46-60 remain pending. Review is assistant self-review, not full audiovisual
or independent specialist certification. No videos or background QA remain.
Earlier progress records below are historical and superseded by this coverage.

---

# Historical checked scope: lectures 1–40

Nine modules now have completed source reading, authored notes and assistant
self-review. Root added module 09, Brownian motion (L36–40): 4,471 extracted
words, nine reasoned exercises, two computed figures and a tested exact-Gaussian
lab. Full caption sequence and selected original Einstein/Kubo passages were
read; no lecture video was downloaded or fully audited.

New evidence: qa/module-09-validation.json (seven static checks and four offline
1440/390 reader/chapter cases), qa/module-09-content-receipt.json (13 exact source
links and two rigorous responsive-math cases, 244 formulas per viewport),
qa/brownian-motion-lab.json (quadrature and independent endpoint ensembles), and
qa/module-09-parity.json. Both figures and a mobile equation/code viewport were
visually inspected. Global79-pair TeX/control-byte audit passed at this checkpoint.

The source map records consequential qualifications: stationarity does not prove
equilibrium; cross correlations require reversal parity; unbounded free position
is not a finite stationary covariance; white force is a generalized process;
the restoring sign is negative; full-time MSD precedes long-time fitting;
conservative external forces can permit equilibrium; and Euler trap variance
can be biased despite stable trajectories. All examples have stated model limits.

Lectures41–60 remain pending. Review is assistant self-review, not independent
specialist certification or full audiovisual review. Prior checkpoints below are
historical and their smaller coverage totals are superseded by this section.

---

# Polymer Physics quality record

Full-course production is in progress. Source acquisition is complete; completed
notes are counted independently in status.json.

Current checkpoint: lectures 1–35, eight authored and assistant-self-reviewed
modules. Lectures 36–60 remain source-only and pending. Later sections retain
earlier checkpoint evidence in chronological order.

## Sources

- Exact playlist:60 lectures plus a promotional recording, excluded from notes.
- Selected captions: 14 official NPTEL VTTs of unspecified authorship and 46
  uploader-provided English tracks. Uploader provenance does not prove human authorship.
- Raw sources, normalized cue JSON, timestamped text, selected-caption SHA256,
  recording duration, and source provenance retained for every lecture.
- Official L12/L13 metadata links the same Drive VTT. Inspection confirms that
  file covers L12 diffusion. L13 was replaced by its actual uploader English
  track; opening 00:43 introduces radius of gyration. Superseded VTT retained and
  marked unusable for L13 in acquisition/source manifests.
- L47 uploader caption ends at the explicit closing thanks. Auto comparison
  tracks thereafter contain applause/music. Endpoint ratio 0.9699 is therefore
  consistent with an outro; this conclusion is caption-based, not visual review.
- Endpoint ratios alone do not establish caption completeness or accuracy.

## Authored-module checks

Module 1: lectures 1–3 read sequentially, source and correction ledger saved.
The supplier case, discrete conformation model, variance proof, mixture examples,
computed weighting plot, executable checks, and five reasoned solutions are
original teaching constructions. Definitions, assumptions, units, and result
boundaries are explicit. Caption errors are corrected rather than inherited.

Module 1 static checks passed: TeX balance, raw comparisons in math, local
anchors, SVG markup, prose advisories, proof pairing, and Python listing style.
Offline browser checks at 1440/390 px found 92 rendered formulas, zero math error
nodes, no page overflow, no failed resources, working solution disclosure, and
working copy feedback. The separate responsive math gate passed both widths:
no visible inline scrollbars or blocked wide formulas. The mobile viewport and
computed figure were visually inspected. Review is assistant self-review.

Mechanical results are written to qa/validation.json. Check actual MathJax DOM
nodes and responsive layout, not a string count of library CSS. Screenshots
support visual layout review but cannot alone prove correct asynchronous math.

This is assistant self-review, not an independent specialist review. No full
audiovisual verification is claimed. Unauthored modules remain explicitly pending.

## Checkpoint: lectures 1–14

Four substantive modules cover lectures 1–14; lectures 15–60 remain unwritten.
All source transcripts for the covered lectures were read sequentially and their
major topics mapped in sources/module-01-map.md through module-04-map.md.

| Module | Covered lectures | Rendered formulas | Worked solutions | Computed figures |
|---|---|---|---|---|
| Populations/coarse graining | 1–3 | 92 | 5 | 1 |
| Random walks/correlations | 4–6 | 200 | 6 | 1 |
| Semiflexible/Gaussian | 7–10 | 153 | 6 | 2 |
| Elasticity/diffusion/gyration | 11–14 | 189 | 6 | 1 |

Final combined static and offline browser checks passed for all four modules
and the reader at 1440/390px. There were zero actual math errors, failed local
resources, broken images, or page overflow. Copy feedback and solution controls
worked. All wide figures pan within their containers on mobile, preserving label
size. All four modules passed the dedicated responsive-math gate; module 2–4
receipts are retained in qa/*-math-layout.txt. Five generated figures and mobile
viewports were visually inspected.

Each laboratory was executed successfully. Checks include population weighting
and unit invariance, finite versus closed correlation sums, rod/alternating
limits, sampled lattice-chain statistics, numerical WLC integration, probability
normalization and parity, finite-extension inversion, isotropic covariance, and
gyration translation/rotation invariance. For the sampled 40-link ideal chain,
exact mean Rg²/b²=6.829268; the sample gave 6.820157 with estimated standard error
0.027459. This is a numerical check, not empirical validation of a real polymer.

The paragraph-only prose diagnostic excludes TeX and records 3471/2610/2815/2825
words respectively. Equation counts and prose lengths are diagnostic, not quotas.
Later modules must preserve derivational hinges, assumptions, and worked cases,
rather than simply match counts. Markdown export protects exact TeX before
conversion; HTML/Markdown formula-order equality is checked by the root audit.

## Retention and publication

No source video was downloaded. A recursive checkpoint inventory found zero
video files; video-cleanup-receipt.json records the empty deletion/remaining lists.
Retain transcript and source records. At task
completion inspect the course folder for downloaded video extensions and record
cleanup. No public publication, deployment, Git repository, or push was requested.
## Module 5 extension: lectures 15–20

Five modules now cover lectures1–20. Module5 was reviewed against its full selected
caption sequence; see sources/module-05-map.md. Eight worked solutions and two
computed figures extend the prior calibration without using word quotas.

`python labs/solvent_scaling.py` passed square-well radial integration, positive
log-radius minimization, ideal interpolation minimum, large-N good/theta/poor
slopes, tensor translation/rotation invariance, sphere/rod/disk limits, a rotated
rod ensemble test, and finite-node ideal-chain gyration. Saved values include
slopes0.59908135,0.49999999,0.33323014; equal-conformation shape mean0.3947693
(standard error0.0013359), size-fourth-power-weighted mean0.5255678. The minimizer
checks a declared Flory interpolation, not the physical SAW exponent.

All35 static checks passed. Combined offline Edge inspection of index+five modules
at1440px/390px passed with no page overflow, math errors, failed local resources,
or broken images; disclosure/copy controls worked. Module5 renders304 formulas.
Both mobile figures pan within their figure containers. Math-layout checker passed
module5 at both widths (no blocked formula overflow or visible inline scrollbars).
HTML/Markdown sequence parity passed all five pairs exactly. Both new computed
PNG figures and the mobile viewport were visually inspected.

As throughout, review is assistant self-review, not independent or comprehensive
audiovisual review. Videos remain absent; captions, source ledgers, and figures
are retained. At this earlier checkpoint, lectures21–60 were pending authored notes.

## Module 6 extension: lectures 21–25

Full selected captions read and section ledger saved. Nine worked exercises
include an exact homometric point-set counterexample: distinct nontranslated,
nonreflected six-point arrangements have identical pair distances and all-q
intensity. Equal-contrast cosine expansion proves the equality; the lab checks
the distances and wavevector evaluation. It does not assert a connected polymer.

`python labs/structure_monte_carlo.py` passed finite Gaussian/Debye/sphere limits,
the exact finite-node Guinier coefficient, asymmetric-proposal stationarity and
flux, rejected-state residence weighting, local versus full energy differences,
shifted-cutoff continuity, image unwrapping, and seeded harmonic sampling.
Three 240,000-state production runs give harmonic second moments 1.00618,
1.00590, and 0.999812, consistent with exact one and block-based errors. Estimated
effective counts 277, 22,098, and 28,828 demonstrate why acceptance alone is
insufficient. These are finite-run diagnostic estimates, not universal optima.

All 42 static checks and a combined offline Edge session for the index and six
chapters at 1440/390 px passed. After the homometric addition and typographic
spacing corrections, a focused final module6/index session is retained in
qa/module-06-validation.json. Module6 renders 266 formulas with no math errors,
page overflow, missing images, failed resources, or broken disclosure/copy
controls. Figure panning works on mobile. The final math-layout check passed
both widths; see qa/06-structure-monte-carlo-math-layout.txt. The computed figure
and final mobile viewport were inspected. All six HTML/Markdown TeX sequences
match exactly, including underscores.

Current total: 1,204 rendered formulas, 40 worked solutions, eight computed
figures, six executable labs. Counts are diagnostics rather than depth quotas.
At that checkpoint, only lectures 1–25 were completed notes. Review remains assistant self-review,
without comprehensive audiovisual or independent specialist verification.

## Module 7 extension: lectures 26–30

All five full selected captions were read sequentially; module-07-map.md preserves
actual source intervals and distinguishes independently derived extensions.
The module contains 261 rendered formulas, nine fully worked exercises, two
computed figures, and a reproducible numerical lab. It develops MD integration
and ensembles, fundamental thermodynamic differentials, extensivity, constrained
binary-solution free energy, convex envelopes, osmotic pressure, chemical
potentials, common tangents, lever rule, and local versus global stability.

`python labs/thermodynamics.py` passed force/free-energy differentiation,
chemical potentials checked against the full Gibbs energy, Gibbs–Duhem,
osmotic-pressure slope, affine reference invariance, a distinct-endpoint common
tangent, equal chemical/osmotic quantities, lever rule, positive-curvature
metastability, ideal osmotic limit, oscillator integrator energy/stability and
ensemble moments, and a declared gradient-model mode calculation. The numerical
receipt retains all parameters and claims only the stipulated teaching models.

The quartic coexistence endpoints are 0.255051/0.744949; curvature zeros are
0.358579/0.641421. Composition 0.3 has positive curvature 0.24 but can lower free
energy density by 0.0004 through separation. Velocity-Verlet maximum energy
errors 0.0025/0.000625 on step halving show the tested convergence order; the
fixed-shell fourth moment 1.5 differs from the canonical value 3 despite matched
second moments. None of these calculations is a fitted material phase diagram.

All seven focused static checks passed. The offline index/module7 browser
session at 1440 px/390 px passed: no errors, blocked resources, failed images,
page overflow, or broken solution/copy controls. Both mobile figures pan.
The responsive math check passed both widths with no blocked overflow or visible
inline scrollbars; receipt qa/07-thermodynamics-math-layout.txt. Both computed
figures and the mobile viewport were visually inspected. Exact HTML/Markdown
TeX-order parity was rechecked for all seven modules.

Current total: 1,465 rendered formulas, 49 worked solutions, ten computed figures,
seven executable labs. At that checkpoint, lectures 1–30 were completed notes,
and lectures 31–60 were pending.
Review is assistant self-review, not comprehensive audiovisual or independent
specialist review. No videos downloaded or retained; cleanup receipt refreshed.

## Module 8 extension: lectures 31–35

Full selected captions read and source ledger saved. The module derives the
partition/entropy identities, random contact convention, symmetric liquid model,
mean-field chain mixing entropy, finite-polymer and blend critical points,
virial/theta bridge, ternary constrained Hessian, and osmotic inverse limits.
It contains 270 rendered formulas, nine worked exercises, two computed figures,
and an executable lab. The original inspected Flory1942 PDF and extracted text
are retained with the primary-source access record.

`python labs/phase_behavior.py` passed exact 16-site enumeration of 12,870
configurations, finite-population contact mean, partition-function energy and
variance derivatives, Jensen uniform-trial bound, symmetric/asymmetric common
tangents, finite critical derivatives, osmotic series/slope, blend special case,
and coupled ternary instability. At betaJ0.3 the exact finite free energy is
−4.629168kBT versus uniform-trial bound −4.342654kBT. The numerical receipt
distinguishes the finite exact model from thermodynamic-limit mean-field curves.

The ternary counterexample has a constrained Hessian with eigenvalues −8.6 and
13 even though all binary edges are convex. Its equal-volume perturbation is
checked directly; an additional root-assistant algebra check confirmed the
Hessian and physical perturbation direction. This remains assistant review,
not independent specialist review or a claim about a measured formulation.

Final focused static checks all passed. A development TeX-checker false positive
on the command prefix in leftrightarrow was resolved using the equivalent
substitution notation mapsto; actual browser math rendered correctly throughout.
Final offline index/module8 inspection at 1440/390 px found no math errors,
page overflow, missing images, failed requests, or control failures. Both figures
pan on mobile. Responsive math passed both widths; receipts are
qa/module-08-validation.json and qa/08-phase-behavior-math-layout.txt. Both
computed figures and the mobile viewport were visually inspected. Exact
HTML/Markdown formula-order parity rechecked across all eight modules.

Current total: 1,735 rendered formulas, 58 worked solutions, twelve computed
figures, eight executable labs. Lectures 1–35 are completed notes; lectures
36–60 remain source-only and pending. No source videos downloaded or retained.

