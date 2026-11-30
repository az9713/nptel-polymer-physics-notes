"""Check coverage, links, review hashes, laboratories, privacy and a source-free rebuild.

Runs from the public tree only: no captions, transcripts, browser or network access.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
MEDIA = {'.mp4', '.webm', '.mkv', '.mov', '.avi', '.m4v', '.m4a', '.mp3', '.wav',
         '.opus', '.aac', '.flac', '.ogg'}
PRIVATE_SUFFIXES = {'.vtt', '.json3', '.srt', '.pdf', '.xhtml', '.epub', '.log'}
PRIVATE_NAMES = {'HANDOFF.md', 'README.txt', 'playlist.json', 'acquisition-manifest.json',
                 'official-course.html', 'official-lesson-map.json',
                 'video-cleanup-receipt.json'}
PRIVATE_DIRS = ('sources/captions/', 'sources/normalized/', 'sources/research/',
                'qa/screenshots/', 'validation/screenshots/')
# Patterns are assembled from parts so this file does not match itself.
PERSONAL = re.compile('|'.join([r'[A-Za-z]:[\\/]+' + 'Users' + r'[\\/]', '/c/' + 'Users/',
                                'App' + 'Data'] + [re.escape(t) for t in os.environ.get('PRIVATE_TERMS', '').split(',') if t.strip()]), re.I)
TEX = re.compile(r'\$\$[\s\S]*?\$\$|(?<!\$)\$(?!\$)[^$]*?\$(?!\$)')
BINARY = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.ico', '.woff', '.woff2'}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def public_files():
    """Tracked files in a checkout; every file in an extracted archive."""
    if (ROOT / '.git').exists():
        out = subprocess.run(['git', 'ls-files', '-z'], cwd=ROOT, capture_output=True, check=True)
        names = [n for n in out.stdout.decode('utf-8').split('\0') if n]
        if names:
            return names
    return sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
                  if p.is_file() and '.git' not in p.relative_to(ROOT).parts
                  and '__pycache__' not in p.parts)


def relative(text, folder):
    """Remove temporary-folder prefixes from captured output."""
    for form in (str(folder), folder.as_posix(), folder.as_uri()):
        text = text.replace(form, '<tmp>')
    return text


def main():
    failures = []
    plan = json.loads((ROOT / 'course-plan.json').read_text('utf-8'))
    manifest = json.loads((ROOT / 'source-manifest.json').read_text('utf-8'))
    status = json.loads((ROOT / 'status.json').read_text('utf-8'))
    durations = {r['video_id']: r['duration'] for r in manifest['lectures']}

    # Coverage: every numbered lecture belongs to exactly one authored module.
    covered = [n for m in plan for n in m['lectures']]
    if sorted(covered) != list(range(1, 61)):
        failures.append('course-plan.json does not cover lectures 1-60 exactly once')
    if sorted(r['lecture_number'] for r in manifest['lectures']) != list(range(1, 61)):
        failures.append('source-manifest.json does not list lectures 1-60')
    if status.get('status') != 'complete' or sorted(status.get('reviewed_lectures', [])) != list(range(1, 61)):
        failures.append('status.json is not complete for 60 reviewed lectures')
    chapters = []
    for module in plan:
        page = ROOT / 'chapters' / f'{module["slug"]}.html'
        mirror = page.with_suffix('.md')
        for path in (page, mirror):
            if not path.exists():
                failures.append(f'missing {path.relative_to(ROOT).as_posix()}')
        if not page.exists():
            continue
        source = page.read_text('utf-8')
        solutions = len(re.findall(r'<details>\s*<summary>Solution', source))
        if solutions < 6:
            failures.append(f'{page.name}: {solutions} worked solutions, expected at least 6')
        chapters.append(dict(path=page.relative_to(ROOT).as_posix(), lectures=module['lectures'],
                             solutions=solutions, tex_segments=len(TEX.findall(source)),
                             sha256=digest(page)))

    # Reader pages: metadata, unique anchors, local targets and recording timestamps.
    pages = [ROOT / 'index.html', ROOT / 'source-map.html'] + sorted((ROOT / 'chapters').glob('*.html'))
    soups = {p: BeautifulSoup(p.read_text('utf-8'), 'html.parser') for p in pages}
    timestamps, local_links, external = 0, 0, set()
    for path, soup in soups.items():
        name = path.relative_to(ROOT).as_posix()
        if not soup.title or not soup.h1 or not soup.find('meta', attrs={'name': 'viewport'}):
            failures.append(f'{name}: title, h1 or viewport missing')
        ids = Counter(tag['id'] for tag in soup.select('[id]'))
        if any(count > 1 for count in ids.values()):
            failures.append(f'{name}: duplicate ids')
        for tag in soup.select('[href], [src]'):
            value = tag.get('href') or tag.get('src')
            split = urlsplit(value)
            if split.scheme in ('http', 'https'):
                external.add(value)
                if split.netloc.endswith('youtube.com') and 't' in parse_qs(split.query):
                    timestamps += 1
                    seconds = int(parse_qs(split.query)['t'][0].removesuffix('s'))
                    video = parse_qs(split.query).get('v', [''])[0]
                    if video not in durations or not 0 <= seconds <= durations[video]:
                        failures.append(f'{name}: timestamp outside recording {value}')
                continue
            if split.scheme:
                failures.append(f'{name}: unexpected URL scheme {value}')
                continue
            local_links += 1
            target = (path.parent / unquote(split.path)).resolve() if split.path else path
            if not target.is_relative_to(ROOT) or not target.exists():
                failures.append(f'{name}: missing or outside target {value}')
                continue
            if split.fragment and target in soups and not soups[target].find(id=unquote(split.fragment)):
                failures.append(f'{name}: missing anchor {value}')
        if soup.select('[onerror], iframe'):
            failures.append(f'{name}: unexpected embedded handler or iframe')
    markdown = sorted((ROOT / 'chapters').glob('*.md')) + [ROOT / n for n in
                                                          ('README.md', 'WORKFLOW.md', 'validation/README.md')]
    for path in markdown:
        if not path.exists():
            failures.append(f'missing {path.relative_to(ROOT).as_posix()}')
            continue
        for link in re.findall(r'\]\(([^)\s]+)\)', path.read_text('utf-8')):
            split = urlsplit(link)
            if split.scheme or not split.path:
                continue
            local_links += 1
            target = (path.parent / unquote(split.path)).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                failures.append(f'{path.relative_to(ROOT).as_posix()}: broken link {link}')

    # Separate scientific review: every bound file still has its recorded digest.
    receipt = json.loads((ROOT / 'qa/review-hashes.json').read_text('utf-8'))
    report = receipt['report']
    if digest(ROOT / report['path']) != report['sha256']:
        failures.append('review report digest changed')
    bound = {r['path'] for r in receipt['files']}
    expected = {c['path'] for c in chapters} | {c['path'][:-5] + '.md' for c in chapters}
    expected |= {p.relative_to(ROOT).as_posix() for p in (ROOT / 'labs').glob('*.py')}
    if bound != expected:
        failures.append(f'review receipt coverage differs: {sorted(bound ^ expected)}')
    for record in receipt['files']:
        if digest(ROOT / record['path']) != record['sha256']:
            failures.append(f'review digest stale: {record["path"]}')
        if record['report_sha256'] != report['sha256']:
            failures.append(f'review report digest differs in entry {record["path"]}')

    # Public tree: no media, captions, private working files or personal paths.
    files = public_files()
    for name in files:
        path = ROOT / name
        suffix = path.suffix.lower()
        if (suffix in MEDIA or suffix in PRIVATE_SUFFIXES or path.name in PRIVATE_NAMES
                or name.startswith(PRIVATE_DIRS) or '__pycache__' in name):
            failures.append(f'private, source-capture or media file in public tree: {name}')
        if suffix in BINARY or not path.exists():
            continue
        text = path.read_text('utf-8', errors='replace')
        if PERSONAL.search(text):
            failures.append(f'personal path or identifier in {name}')

    with tempfile.TemporaryDirectory(prefix='polymer-check-') as folder:
        clean = Path(folder)
        # Laboratories run in a copy so their receipts never rewrite the checked tree.
        shutil.copytree(ROOT / 'labs', clean / 'labs',
                        ignore=shutil.ignore_patterns('__pycache__'))
        (clean / 'qa').mkdir()
        labs = []
        for lab in sorted((clean / 'labs').glob('*.py')):
            run = subprocess.run([sys.executable, str(lab)], capture_output=True, text=True,
                                 encoding='utf-8', errors='replace', timeout=900, cwd=clean)
            labs.append(dict(path=f'labs/{lab.name}', returncode=run.returncode,
                             stdout_tail=relative(run.stdout[-1500:], clean),
                             stderr_tail=relative(run.stderr[-1500:], clean)))
            if run.returncode:
                failures.append(f'labs/{lab.name}: exit {run.returncode}')

        # Rebuild navigation, mirrors, status and manifest from public inputs only.
        build = clean / 'build'
        inputs = ['scripts/build_reader.py', 'course-plan.json', 'source-manifest.json',
                  'status.json', 'coverage.json', 'index-template.html', 'source-map-template.html']
        inputs += [p.relative_to(ROOT).as_posix() for p in (ROOT / 'chapters').glob('*.html')]
        inputs += [p.relative_to(ROOT).as_posix() for p in (ROOT / 'sources').glob('module-*-map.md')]
        for name in inputs:
            (build / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, build / name)
        run = subprocess.run([sys.executable, str(build / 'scripts/build_reader.py')],
                             capture_output=True, text=True, timeout=300, cwd=build)
        if run.returncode:
            failures.append('clean rebuild failed: ' + relative(run.stderr[-1500:], clean))
        compared = ['index.html', 'source-map.html', 'status.json', 'source-manifest.json']
        compared += [p.relative_to(ROOT).as_posix() for p in sorted((ROOT / 'chapters').glob('*.md'))]
        for name in compared:
            if not (build / name).exists() or digest(build / name) != digest(ROOT / name):
                failures.append(f'clean rebuild differs from committed file: {name}')

    result = dict(status='passed' if not failures else 'failed', failures=failures,
                  lectures=len(covered), modules=len(plan), chapters=chapters,
                  total_solutions=sum(c['solutions'] for c in chapters),
                  total_tex_segments=sum(c['tex_segments'] for c in chapters),
                  laboratories=labs, review_bound_files=len(bound),
                  local_links_checked=local_links, timestamp_links=timestamps,
                  external_links=len(external), public_files_scanned=len(files),
                  clean_rebuild_files=compared,
                  scope=('Mechanical checks of the public tree. They do not establish that every '
                         'scientific statement is correct.'))
    out = ROOT / 'validation' / 'checks.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(json.dumps({k: result[k] for k in ('status', 'modules', 'total_solutions',
                                             'review_bound_files', 'public_files_scanned',
                                             'failures')}, indent=1))
    return bool(failures)


if __name__ == '__main__':
    raise SystemExit(main())
