# Validation records

The records report distinct scopes. The two files in this folder come from the checks that run in continuous integration; the files in `../qa/` are the authors' and reviewers' dated records.

## Checks run on the public tree

- `checks.json` (`python tools/check.py`): lecture coverage of the 16-module plan; worked-solution counts; title, heading and viewport metadata; unique anchors; every local `href`/`src` in the reader pages (index, `source-map.html` and the 16 chapters) and every relative link in the Markdown files; recording timestamps within each lecture's duration; review digests in `qa/review-hashes.json`; all 16 laboratories run in a temporary copy (exit codes only, so their receipts in `qa/` are not rewritten); no media, caption, transcript, paper or private working file; no personal path string; and a rebuild of `index.html`, `source-map.html`, `status.json`, `source-manifest.json` and the 16 Markdown mirrors from public inputs into a temporary folder, compared byte for byte with the committed files.
- `browser.json` (`python tools/browser_check.py`): Playwright Chromium loads `index.html`, `source-map.html` and the 16 chapters from local files at 1440 × 1000 and 390 × 844 px in dark mode, with network requests blocked. It records rendered formulas against the TeX segments in each page, MathJax errors, console errors, failed local requests, attempted remote requests, broken images, page overflow, blocked or unhidden equation scrolling, figures that do not pan, and the first solution and copy controls.

## Review records in `../qa/`

- `review-scientific-2026-11-30.md`: the separate AI scientific review: scope, independently rederived results, caption spans checked, references opened and not opened, the 25 located repairs and the remaining limits. It is not human expert approval or formal verification.
- `review-hashes.json`: digests of the 16 chapters, 16 Markdown mirrors and 16 laboratories as reviewed. Files changed by publication packaging on 30 November 2026 keep the reviewed digest as `reviewed_sha256` and state the change in `post_review_change`; see `../QA.md`.
- `review-scientific-2026-11-30-validation.json` and `review-scientific-2026-11-30-math-layout.txt`: validator and responsive-math runs on the 11 chapters the review changed.

## Authoring records in `../qa/`

- `*-lab.json`: numerical receipts written by the 12 laboratories that save results (seeds, tolerances and computed values).
- `validation.json`, `module-*-validation.json`, `modules-12-13-validation.json`, `modules-12-16-final.json`, `root-modules-09-11-final.json`, `module-01-exercise-topup-validation.json`: runs of `scripts/validate.py` (static checks and offline Edge at 1440 and 390 px) at successive checkpoints.
- `*-math-layout.txt`: responsive equation-layout checks.
- `final-course-receipt.json`, `final-integrity.json`, `final-source-content-audit.json`, `parity-metrics.json`, `module-09-parity.json`, `module-*-content-receipt.json`, `root-citation-path-check.json`, `root-editorial-spacing.json`: counts, HTML/Markdown TeX parity, source-hash and timestamp audits, citation-path and spacing checks.
- `../coverage.json`: per-module lectures, source ledger and counts.

## Known differences between records

- Dated receipts written before the separate review carry `review_type: assistant_self_review`. That label was correct when each receipt was written; `status.json`, `coverage.json`, the reader and the source manifest now state the separate AI scientific review.
- `final-course-receipt.json` records 3,079 formulas and 122 worked solutions; `coverage.json` sums to 3,127 formulas and 123 solutions. Both predate the review. The current counts are 3,159 rendered formulas (`browser.json`, equal to the TeX segments in the pages) and 123 worked solutions (`checks.json`).
- The validator receipts and math-layout text files named the authors' absolute working folder. On 30 November 2026 that folder prefix was removed, so the paths are relative to this repository; nothing else in those receipts changed. Their QA screenshots are not published.
- Two laboratory checks restate their own definitions and cannot fail: `labs/microscopic_stress.py:67–69` (cessation curve) and `labs/entanglements.py:53–58` (old plus new population). No prose claim depends on them; they are left as reviewed.

Mechanical checks cannot establish that every mathematical statement is correct. Caption reading cannot certify unseen board or slide content. Numerical agreement in a declared finite model is evidence for that model only.
