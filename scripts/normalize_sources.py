"""Normalize selected captions; preserve every raw source and its checksum."""
import hashlib
import html
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent


def seconds(value):
    parts = value.replace(',', '.').split(':')
    return sum(float(part) * 60**i for i, part in enumerate(reversed(parts)))


def parse(path):
    if path.suffix == '.vtt':
        raw = path.read_text(encoding='utf-8-sig')
        cues = []
        for block in re.split(r'\n\s*\n', raw.replace('\r\n', '\n')):
            match = re.search(r'([\d:.]+) --> ([\d:.]+)[^\n]*\n(.*)', block, re.S)
            if match:
                text = html.unescape(re.sub('<[^>]+>', '', match[3]))
                cues.append({'start': seconds(match[1]), 'end': seconds(match[2]),
                             'text': ' '.join(text.split())})
        return cues
    data = json.loads(path.read_text(encoding='utf-8'))
    cues = []
    for event in data.get('events', []):
        text = ''.join(part.get('utf8', '') for part in event.get('segs', []))
        text = ' '.join(html.unescape(text).split())
        if text:
            start = event.get('tStartMs', 0) / 1000
            end = start + event.get('dDurationMs', 0) / 1000
            cues.append({'start': start, 'end': end, 'text': text})
    return cues


def clock(value):
    return f'{int(value)//60:02d}:{int(value)%60:02d}'


def main():
    source = json.loads((BASE / 'sources/acquisition-manifest.json').read_text(encoding='utf-8'))
    dest = BASE / 'sources/normalized'
    dest.mkdir(exist_ok=True)
    records = []
    for record in source['lectures']:
        path = BASE / record['caption_path']
        cues = parse(path)
        number = record['lecture_number']
        info_path = path.parent / f'{number:02d}_{record["video_id"]}.info.json'
        info = json.loads(info_path.read_text(encoding='utf-8')) if info_path.exists() else {}
        selected = record.get('selected_track', '')
        manual = any(f'.{key}.' in selected for key in info.get('subtitles', {}))
        kind = ('official_nptel_authorship_unspecified' if path.suffix == '.vtt'
                else 'uploader_provided' if manual else 'generated')
        updated = dict(record, caption_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                       caption_class=kind, upload_date=info.get('upload_date'),
                       cue_count=len(cues), first_cue=cues[0]['start'],
                       last_cue=cues[-1]['end'],
                       endpoint_fraction=round(cues[-1]['end']/record['duration'], 5),
                       normalized_path=f'sources/normalized/lecture-{number:02d}.json',
                       notes_status='pending')
        (dest / f'lecture-{number:02d}.json').write_text(
            json.dumps(cues, ensure_ascii=False, indent=2), encoding='utf-8')
        transcript = '\n'.join(f'[{clock(c["start"])}] {c["text"]}' for c in cues)
        (dest / f'lecture-{number:02d}.txt').write_text(transcript, encoding='utf-8')
        records.append(updated)
    manifest = {'title': 'Introduction to Polymer Physics',
                'lecturer': 'Prateek Kumar Jha', 'institution': 'IIT Roorkee',
                'course_url': 'https://nptel.ac.in/courses/103107139',
                'playlist_url': 'https://www.youtube.com/playlist?list=PLLy_2iUCG87BM3eWtXbgu4PXY23l2YLIS',
                'lecture_count': 60, 'lectures': records,
                'caption_note': 'Uploader-provided does not establish human authorship. Endpoint coverage does not establish accurate or complete transcription.'}
    (BASE / 'source-manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'normalized':len(records), 'classes':{key:sum(r['caption_class']==key for r in records) for key in sorted({r['caption_class'] for r in records})}}))


if __name__ == '__main__':
    main()
