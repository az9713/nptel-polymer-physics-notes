# Introduction to Polymer Physics

An independent graduate study edition of **Prateek Kumar Jha's IIT Roorkee / NPTEL course**, organized into **16 chapters covering all 60 numbered lectures**, with **123 solved exercises**, **16 executable Python laboratories**, **23 computed figures** and **3,159 rendered formulas**.

**[Read the textbook](https://az9713.github.io/nptel-polymer-physics-notes/)** · **[Lecture and timestamp map](https://az9713.github.io/nptel-polymer-physics-notes/source-map.html)** · **[Module source ledgers](sources/)** · **[Scientific review report](qa/review-scientific-2026-11-30.md)**

[Source playlist](https://www.youtube.com/playlist?list=PLLy_2iUCG87BM3eWtXbgu4PXY23l2YLIS) · [NPTEL course page](https://nptel.ac.in/courses/103107139)

[![Preview of the dark-mode lecture reader](assets/preview.png)](https://az9713.github.io/nptel-polymer-physics-notes/)

## What the notes add

The recordings supply the topic order. Original exposition adds definitions of each symbol, stated assumptions, derivations, worked numerical examples, limiting cases, executable checks and solved exercises. A timestamp points to related lecture discussion; it does not claim the lecturer presented every added construction. Each module's source ledger records which statements correct the captions, which are teaching extensions, and which primary sources were opened.

The thread runs from a polymer sample as a population of fluctuating chains, through chain statistics, solvent quality, scattering and simulation, to solution thermodynamics, Brownian, Rouse and Zimm dynamics, rubber networks, entanglements and measured viscoelastic response. Model approximations, asymptotic scalings and empirical exponents are kept separate.

| Chapters | Topic | Lectures |
|---|---|---|
| 1–2 | Populations, coarse graining and random walks | 1–6 |
| 3–4 | Semiflexible and Gaussian chains, entropic elasticity and chain size | 7–14 |
| 5–6 | Solvent quality, scaling, shape, scattering and Monte Carlo | 15–25 |
| 7–8 | Molecular dynamics, solution thermodynamics and phase behavior | 26–35 |
| 9–11 | Brownian motion, Rouse modes and Zimm hydrodynamics | 36–47 |
| 12–16 | Continuum mechanics, rubber networks, microscopic stress, entanglements and rheology | 48–60 |

## Source and review limits

The playlist has 61 entries: 60 numbered lectures and one promotional introduction, which is excluded. The chapter authors read the full selected English caption track of every numbered lecture in sequence. Lectures 1–12, 14 and 15 use the official NPTEL English VTT files; the other 46 lectures use the English track supplied with the YouTube upload. The official course metadata links the same VTT file to lectures 12 and 13, and that file covers lecture 12, so lecture 13 uses its YouTube track. Caption labels do not establish human transcription or accuracy. Slides, board equations and audio were not reviewed.

A separate AI scientific review, dated 30 November 2026, was done by five reviewer agents that did not write the course. They read all 16 chapters, their exercises and laboratories, and the module source maps. They found one false statement (an intermediate step), 20 major and 4 minor defects; all 25 were repaired in place. Caption spans were spot-checked, not reread in full. The review report lists 26 cited pages or works that were not opened (each of six IUPAC Gold Book entries counted separately), so the review does not verify them. Two laboratory checks still restate their own definitions (`labs/microscopic_stress.py:67–69` and `labs/entanglements.py:53–58`); no prose claim depends on them. This is not human subject-expert certification, a full audiovisual review or formal verification. File digests of the reviewed chapters, mirrors and laboratories are bound in [qa/review-hashes.json](qa/review-hashes.json); publication packaging changed only line endings, the MathJax path, link targets (the HTML source map, GitHub pages for Markdown records, and two DOI links that replace third-party PDF copies) and a review-status sentence in 12 chapters, as recorded in [QA.md](QA.md).

This is an independent educational publication, **not affiliated with, endorsed by, or an official publication of NPTEL, IIT Roorkee or the lecturer**. Course recordings and cited research belong to their creators. Recordings, captions, transcripts, papers and private working material are not redistributed.

## Read and reproduce locally

Download the repository ZIP, extract it and open `index.html`. Text, figures and mathematical rendering work offline. External recordings and references require a connection. Every chapter links to its section of the lecture and timestamp map and to its Python laboratory.

Laboratories use NumPy and SciPy:

```text
python -m pip install -r requirements.txt
python labs/populations.py
```

Rebuild and verify the public edition (tested with Python 3.13):

```text
python -m pip install -r requirements.txt
python scripts/build_reader.py
python tools/check.py
python -m playwright install chromium
python tools/browser_check.py
```

Chapter HTML is the authored source. `scripts/build_reader.py` regenerates `index.html`, `source-map.html` (from `sources/module-NN-map.md`), `status.json`, `source-manifest.json` and the Markdown mirrors from public files; it does not need captions or transcripts. The figure scripts in `scripts/` produced the included SVG/PNG figures with Matplotlib. `scripts/validate.py` is the authors' validator; it needs private checker scripts and Microsoft Edge, so continuous integration uses `tools/check.py` and `tools/browser_check.py` instead. [Validation records](validation/README.md) describe what each check covers.

GitHub Pages deploys the checked committed tree through GitHub Actions. MathJax is bundled under its [license](assets/mathjax-LICENSE). Prepared 30 November 2026.
