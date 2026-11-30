"""Check the rendered offline reader at desktop and mobile widths with Playwright Chromium."""
import argparse
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
TEX = re.compile(r'\$\$[\s\S]*?\$\$|(?<!\$)\$(?!\$)[^$]*?\$(?!\$)')
# Layout measurement ported from the reference edition's check_math_layout.py.
MEASURE_LAYOUT = """
() => {
    const formulas = [...document.querySelectorAll('mjx-container')];
    const boxes = new Map();
    for (const formula of formulas) {
        const inline = formula.getAttribute('display') !== 'true';
        boxes.set(formula, inline);
        const wrapper = formula.parentElement.closest(
            'span.math, .inline-math, .math-inline, .equation, .math-display, .math-scroll'
        );
        if (wrapper) boxes.set(wrapper, inline);
    }
    let unhiddenInlineScrollers = 0, wideInline = 0, wideDisplay = 0, blockedOverflow = 0;
    for (const [box, inline] of boxes) {
        if (!box.clientWidth) continue;
        const style = getComputedStyle(box);
        const scrolls = ['auto', 'scroll'].includes(style.overflowX);
        const hidden = style.scrollbarWidth === 'none'
            || getComputedStyle(box, '::-webkit-scrollbar').display === 'none';
        const scrollsVertically = ['auto', 'scroll'].includes(style.overflowY);
        if (inline && !hidden && (scrolls || scrollsVertically)) unhiddenInlineScrollers++;
        if (box.scrollWidth - box.clientWidth <= 1) continue;
        const outer = box.parentElement.closest('.equation, .math-display, .math-scroll, span.math, .inline-math, .math-inline');
        if (style.overflowX === 'visible' && boxes.has(outer)) continue;
        if (inline) wideInline++; else wideDisplay++;
        const original = box.scrollLeft;
        box.scrollLeft = 24;
        if (box.scrollLeft === original) box.scrollLeft = -24;
        if (!scrolls || box.scrollLeft === original) blockedOverflow++;
        box.scrollLeft = original;
    }
    const unpannableFigures = [...document.querySelectorAll('figure')].filter(f => {
        if (f.scrollWidth <= f.clientWidth + 1) return false;
        f.scrollLeft = 100;
        const pans = f.scrollLeft > 0;
        f.scrollLeft = 0;
        return !pans;
    }).length;
    return {
        rendered: formulas.length,
        mathErrors: document.querySelectorAll('mjx-merror, [data-mjx-error]').length,
        unhiddenInlineScrollers, wideInline, wideDisplay, blockedOverflow, unpannableFigures,
        brokenImages: [...document.images].filter(i => !i.complete || !i.naturalWidth).length,
        pageOverflow: document.documentElement.scrollWidth > innerWidth + 1,
    };
}
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chrome', help='Optional Chromium or Edge executable path')
    args = parser.parse_args()
    pages = [ROOT / 'index.html', ROOT / 'source-map.html'] + sorted((ROOT / 'chapters').glob('*.html'))
    base = ROOT.as_uri() + '/'
    short = lambda url: url.replace(base, '')
    failures, rows = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=args.chrome)
        for width, height in ((1440, 1000), (390, 844)):
            context = browser.new_context(viewport=dict(width=width, height=height),
                                          color_scheme='dark')
            remote = []

            def block(route):
                remote.append(route.request.url)
                route.abort()

            context.route(re.compile(r'^(https?|wss?)://'), block)
            for path in pages:
                name = path.relative_to(ROOT).as_posix()
                errors, failed = [], []
                remote.clear()
                page = context.new_page()
                page.on('pageerror', lambda e: errors.append(str(e)))
                page.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
                page.on('requestfailed', lambda r: failed.append(r.url))
                page.goto(path.as_uri(), wait_until='load')
                page.evaluate('async () => { if (window.MathJax?.startup?.promise) '
                              'await MathJax.startup.promise; await document.fonts.ready; }')
                row = page.evaluate(MEASURE_LAYOUT)
                expected_tex = len(TEX.findall(path.read_text('utf-8'))) if name.startswith('chapters/') else 0
                row.update(page=name, width=width, texSegments=expected_tex)
                if name.startswith('chapters/'):
                    summary = page.locator('details summary').first
                    summary.click()
                    row['solutionOpens'] = page.locator('details').first.get_attribute('open') is not None
                    page.locator('.copybtn').first.click()
                    try:
                        page.wait_for_function("() => document.querySelector('.copybtn')"
                                               "?.innerText === 'Copied!'", timeout=3000)
                        row['copyFeedback'] = True
                    except Exception:
                        row['copyFeedback'] = False
                row.update(consoleErrors=[e.replace(base, '') for e in errors],
                           failedLocalRequests=[short(u) for u in failed if u.startswith('file:')],
                           remoteRequests=list(remote))
                problems = [k for k in ('mathErrors', 'blockedOverflow', 'unhiddenInlineScrollers',
                                        'unpannableFigures', 'brokenImages', 'pageOverflow',
                                        'consoleErrors', 'failedLocalRequests', 'remoteRequests')
                            if row[k]]
                if expected_tex and not row['rendered']:
                    problems.append('mathematics absent')
                if row.get('solutionOpens') is False or row.get('copyFeedback') is False:
                    problems.append('solution or copy control failed')
                if problems:
                    failures.append(dict(page=name, width=width, problems=problems))
                rows.append(row)
                page.close()
            context.close()
        browser.close()
    desktop = [r for r in rows if r['width'] == 1440]
    report = dict(status='passed' if not failures else 'failed', context='offline file reader',
                  pages=len(pages), page_viewport_checks=len(rows),
                  rendered_formulas_desktop=sum(r['rendered'] for r in desktop),
                  failures=failures, results=rows,
                  scope='Rendering and interaction checks; not a check of mathematical correctness.')
    out = ROOT / 'validation' / 'browser.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(json.dumps({k: report[k] for k in ('status', 'pages', 'page_viewport_checks',
                                             'rendered_formulas_desktop', 'failures')}, indent=1))
    return bool(failures)


if __name__ == '__main__':
    raise SystemExit(main())
