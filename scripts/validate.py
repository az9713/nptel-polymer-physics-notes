"""Static checks plus one combined offline browser session for authored pages."""
import argparse
import functools
import http.server
import json
import subprocess
import sys
import threading
from pathlib import Path

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

BASE = Path(__file__).resolve().parent.parent
ROOT = BASE.parent
CHECKS = Path.home() / '.agents/skills/rigorous-explainer/scripts'


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chapter', action='append', help='Authored HTML stem to validate; repeat for a batch.')
    parser.add_argument('--report', default='validation.json', help='QA receipt filename.')
    args = parser.parse_args()
    out = BASE / 'qa'
    out.mkdir(exist_ok=True)
    report = {'review_type':json.loads((BASE/'status.json').read_text(encoding='utf-8'))['review_type'], 'static':[], 'browser':[],
              'scope':'Mechanical checks do not establish scientific completeness.'}
    pages = sorted((BASE / 'chapters').glob('*.html'))
    if args.chapter:
        requested = set(args.chapter)
        pages = [page for page in pages if page.stem in requested]
        assert {page.stem for page in pages} == requested, 'Unknown requested chapter'
    report_path = out / args.report
    for page in pages:
        for name in ['checktex.py', 'checklt.py', 'check_links.py', 'check_svg.py',
                     'check_prose.py', 'check_proofs.py', 'check_code.py']:
            process = subprocess.run([sys.executable, str(CHECKS/name), str(page)],
                                     capture_output=True, text=True,
                                     encoding='utf-8', errors='replace', timeout=60)
            report['static'].append({'page':page.name,'check':name,
                                     'exit':process.returncode,
                                     'output':process.stdout+process.stderr})
    for page in [BASE/'index.html'] + pages:
        soup = BeautifulSoup(page.read_text(encoding='utf-8'), 'html.parser')
        ids = [tag['id'] for tag in soup.select('[id]')]
        assert len(ids) == len(set(ids)), f'Duplicate ID: {page}'
        for tag in soup.select('a[href],img[src],script[src],link[href]'):
            ref = tag.get('href') or tag.get('src')
            if ref.startswith(('http:', 'https:', 'data:', '#')):
                continue
            assert (page.parent/ref.split('#')[0]).exists(), f'{page}: {ref}'
    report_path.write_text(json.dumps(report,indent=2),encoding='utf-8')
    handler = functools.partial(QuietHandler,directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(('127.0.0.1',0),handler)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    origin = f'http://127.0.0.1:{server.server_port}/'
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel='msedge')
        for source in [BASE/'index.html'] + pages:
            for width in [1440,390]:
                page = browser.new_page(viewport={'width':width,'height':900})
                failed, remote, errors = [], [], []

                def route_request(route):
                    if route.request.url.startswith((origin,'data:','blob:')):
                        route.continue_()
                    else:
                        remote.append(route.request.url)
                        route.abort()

                page.route('**/*',route_request)
                page.on('pageerror',lambda error:errors.append(str(error)))
                page.on('requestfailed',lambda request:failed.append(request.url))
                page.goto(origin+source.relative_to(ROOT).as_posix(),wait_until='networkidle')
                page.evaluate('async () => { if(window.MathJax?.startup?.promise) await MathJax.startup.promise; await document.fonts.ready; }')
                result = page.evaluate('''() => ({
                    pageWidth:document.documentElement.scrollWidth,
                    math:document.querySelectorAll('mjx-container').length,
                    mathErrors:document.querySelectorAll('mjx-merror,[data-mjx-error]').length,
                    brokenImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).length,
                    figureScrolling:[...document.querySelectorAll('figure')].map(f=>{
                        const wide=f.scrollWidth>f.clientWidth+1;
                        f.scrollLeft=100;
                        const pans=f.scrollLeft>0;
                        f.scrollLeft=0;
                        return {wide,pans};
                    }),
                    background:getComputedStyle(document.body).backgroundColor
                })''')
                result.update(page=source.relative_to(BASE).as_posix(),width=width,
                              errors=errors,failedRequests=failed,remoteRequests=remote)
                result['overflow'] = result['pageWidth'] > width+1
                if source.parent.name == 'chapters':
                    page.locator('details').first.locator('summary').click()
                    result['solutionOpens'] = page.locator('details').first.get_attribute('open') is not None
                    page.locator('.copybtn').first.click()
                    # Clipboard writes complete asynchronously after the click.
                    page.wait_for_function(
                        "() => document.querySelector('.copybtn')?.innerText === 'Copied!'",
                        timeout=3000)
                    result['copyFeedback'] = page.locator('.copybtn').first.inner_text()=='Copied!'
                page.screenshot(path=str(out/f'{source.stem}-{width}.png'),full_page=True)
                page.screenshot(path=str(out/f'{source.stem}-{width}-viewport.png'))
                report['browser'].append(result)
                report_path.write_text(json.dumps(report,indent=2),encoding='utf-8')
                page.close()
        browser.close()
    server.shutdown()
    hard_static = [x for x in report['static'] if x['exit']]
    bad_browser = [x for x in report['browser'] if x['overflow'] or x['mathErrors']
                   or x['brokenImages'] or x['errors'] or x['failedRequests']
                   or x.get('solutionOpens') is False or x.get('copyFeedback') is False]
    bad_figures = [x for x in report['browser']
                   if any(f['wide'] and not f['pans'] for f in x['figureScrolling'])]
    print(json.dumps({'static_failures':hard_static,'browser':report['browser']},indent=2))
    raise SystemExit(bool(hard_static or bad_browser or bad_figures))


if __name__ == '__main__':
    main()
