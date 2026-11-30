"""Render course navigation and Markdown mirrors of directly authored HTML."""
import html
import json
import re
from pathlib import Path

import markdown
from bs4 import BeautifulSoup
from markdownify import markdownify

BASE = Path(__file__).resolve().parent.parent


def export_markdown(soup):
    math_blocks = []

    def protect(match):
        token = f'POLYMERMATHPLACEHOLDER{len(math_blocks):05d}END'
        math_blocks.append(html.unescape(match[0]))
        return token

    body = str(soup.body)
    protected = re.sub(r'\$\$[\s\S]*?\$\$|(?<!\$)\$(?!\$)[^$]*?\$(?!\$)',
                       protect, body)
    result = markdownify(protected, heading_style='ATX')
    for number, original in enumerate(math_blocks):
        token = f'POLYMERMATHPLACEHOLDER{number:05d}END'
        assert result.count(token) == 1
        result = result.replace(token, original)
    return result


def build_source_map(manifest):
    """Render the module ledgers as one HTML page with timestamp links (2026-11-30)."""
    videos = {r['lecture_number']: r for r in manifest['lectures']}

    def link(match):
        n, minutes, seconds = int(match[1]), int(match[2]), int(match[3])
        if n not in videos:
            return match[0]
        url = f'{videos[n]["video_url"]}&t={minutes * 60 + seconds}s'
        return f'[{match[0]}]({url})'

    coverage = json.loads((BASE / 'coverage.json').read_text(encoding='utf-8'))
    sections = []
    for module in coverage:
        number = f'{module["module"]:02d}'
        ledger = (BASE / module['source_map']).read_text(encoding='utf-8')
        ledger = re.sub(r'\bL(\d{1,2}) (\d{1,2}):(\d{2})\b', link, ledger)
        body = markdown.markdown(ledger, extensions=['tables'])
        for level in (3, 2, 1):
            body = body.replace(f'<h{level}>', f'<h{level + 2}>').replace(f'</h{level}>', f'</h{level + 2}>')
        body = body.replace('<table>', '<div class="tablewrap"><table>').replace('</table>', '</table></div>')
        rows = ''.join(
            f'<li><a href="{videos[n]["video_url"]}">{html.escape(videos[n]["title"])}</a>'
            f' ({videos[n]["duration"] // 60}:{videos[n]["duration"] % 60:02d})</li>'
            for n in module['lectures'])
        sections.append(
            f'<section id="module-{number}"><h2>Module {module["module"]} · '
            f'<a href="{module["reader"]}">{html.escape(module["title"])}</a></h2>\n'
            f'<p class="small">Source reading: {html.escape(module["source_read"])}.</p><ul>{rows}</ul>\n{body}</section>')
    page = (BASE / 'source-map-template.html').read_text(encoding='utf-8')
    page = page.replace('<!--SECTIONS-->', '\n'.join(sections))
    (BASE / 'source-map.html').write_text(page, encoding='utf-8', newline='\n')


def main():
    plan = json.loads((BASE / 'course-plan.json').read_text(encoding='utf-8'))
    manifest = json.loads((BASE / 'source-manifest.json').read_text(encoding='utf-8'))
    status_path = BASE / 'status.json'
    old = json.loads(status_path.read_text(encoding='utf-8')) if status_path.exists() else {}
    reviewed = set(old.get('reviewed_lectures', []))
    drafted = []
    module_rows = []
    mapping = {}
    for module in plan:
        path = BASE / 'chapters' / (module['slug'] + '.html')
        numbers = module['lectures']
        label = f'{numbers[0]}–{numbers[-1]}' if len(numbers) > 1 else str(numbers[0])
        title = html.escape(module['title'])
        if path.exists():
            drafted.extend(numbers)
            soup = BeautifulSoup(path.read_text(encoding='utf-8'), 'html.parser')
            for tag in soup.select('head,nav,script,button'):
                tag.decompose()
            markdown = export_markdown(soup)
            path.with_suffix('.md').write_text(markdown, encoding='utf-8', newline='\n')
            link = f'chapters/{module["slug"]}.html'
            title = f'<a href="{link}">{title}</a>'
            state = 'Reviewed' if set(numbers) <= reviewed else 'Draft'
            for number in numbers:
                mapping[number] = link
        else:
            state = 'Sources acquired; notes pending'
        module_rows.append(f'<tr><td>{module["id"]}</td><td>{title}</td><td>{label}</td><td>{state}</td></tr>')
    assert sorted(n for m in plan for n in m['lectures']) == list(range(1, 61))
    lecture_rows = []
    for record in manifest['lectures']:
        n = record['lecture_number']
        label = f'<a href="{mapping[n]}">Module notes</a>' if n in mapping else '<span class="pending">Notes pending</span>'
        duration = record['duration']
        lecture_rows.append(f'<tr><td>{n:02d}</td><td><a href="{record["video_url"]}">{html.escape(record["title"])}</a></td><td>{duration//60}:{duration%60:02d}</td><td>{label}</td></tr>')
        record['notes_status'] = 'reviewed' if n in reviewed else 'drafted' if n in drafted else 'pending'
        if n in reviewed:
            record['source_content_review'] = 'Full selected caption read by the module author; separate AI scientific review (qa/review-scientific-2026-11-30.md); not full audiovisual or human expert review.'
            record['status'] = 'acquired_caption_content_reviewed'
    template = (BASE / 'index-template.html').read_text(encoding='utf-8')
    template = template.replace('<!--MODULES-->', '\n'.join(module_rows))
    template = template.replace('<!--LECTURES-->', '\n'.join(lecture_rows))
    template = template.replace('<!--DRAFTED-->', str(len(drafted))).replace('<!--REVIEWED-->', str(len(reviewed)))
    build_source_map(manifest)
    (BASE / 'index.html').write_text(template, encoding='utf-8', newline='\n')
    state = {'title':manifest['title'], 'lecture_count':60, 'acquired_count':60,
             'drafted_lectures':sorted(drafted), 'reviewed_lectures':sorted(reviewed),
             'reader':'index.html', 'status':'complete' if len(reviewed)==60 else 'in_progress',
             'review_type':old.get('review_type','assistant_self_review'),
             'limitations':old.get('limitations') if len(reviewed)==60 and old.get('limitations') else
                           ([] if len(reviewed)==60 else ['Only listed authored modules are notes; remaining entries have source records only.'])+
                           ['Caption-based assistant review; no full audiovisual or independent specialist review.',
                            'Primary-source access and numerical-model limits are stated in each module ledger.']}
    # review_type/limitations are carried over so a rebuild keeps a recorded review (2026-11-30).
    (BASE / 'status.json').write_text(json.dumps(state, indent=2), encoding='utf-8', newline='\n')
    (BASE / 'source-manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8', newline='\n')
    print(json.dumps({'drafted':len(drafted), 'reviewed':len(reviewed)}))


if __name__ == '__main__':
    main()
