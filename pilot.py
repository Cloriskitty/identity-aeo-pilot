"""Generate a matched panel and summarize manually reviewed, public AI answers."""
import argparse
import csv
from pathlib import Path
from urllib.parse import urlparse

ENGINES = ('ChatGPT', 'Claude', 'Gemini', 'Perplexity')
QUESTIONS = {
    'Q1': 'When should a fintech request a new ID instead of a selfie for account recovery?',
    'Q2': 'Which providers can compare a returning user’s selfie with a previously verified ID?',
    'Q3': 'What should a fraud team check before using selfie reverification for a high-risk transaction?',
    'Q4': 'How does Socure distinguish first-time ID verification from returning-user reverification?'
}
FIELDS = 'wave engine question repeat prompt date model status mentioned supported correct cited_url evidence other_providers reviewer notes'.split()


def panel(wave):
    for engine in ENGINES:
        for q, prompt in QUESTIONS.items():
            for repeat in range(1, 4):
                yield dict(wave=wave, engine=engine, question=q, repeat=repeat,
                           prompt=prompt, status='pending')


def generate(path, wave):
    with open(path, 'x', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(panel(wave))


def summarize(path):
    with open(path, encoding='utf-8-sig', newline='') as file:
        rows = list(csv.DictReader(file))
    if len(rows) != 48 or len({r['wave'] for r in rows}) != 1:
        raise ValueError('Expected one complete 48-row template. Keep failed and pending rows.')
    for row, expected in zip(rows, panel(rows[0]['wave'])):
        for key in ('engine', 'question', 'repeat', 'prompt'):
            if row[key] != str(expected[key]):
                raise ValueError('Panel changed. Restore original order, prompts and run IDs.')
        if row['status'] not in ('ok', 'failed', 'pending'):
            raise ValueError('Use ok, failed or pending')
        if row['status'] != 'ok':
            continue
        if any(row[k] not in ('0', '1') for k in ('mentioned', 'supported', 'correct')):
            raise ValueError('Reviewed answers need three binary labels')
        if any(not row[k].strip() for k in ('reviewer', 'date', 'model')):
            raise ValueError('Review metadata missing')
        link = urlparse(row['cited_url'])
        if row['supported'] == '1' and (row['mentioned'] != '1' or not row['evidence'].strip()
                or link.scheme not in ('http', 'https') or not link.hostname):
            raise ValueError('A supported citation requires a mention, URL and verified evidence')
    lines = ['# ' + rows[0]['wave'], '',
             '| Engine | Panel | Reviewed | Failed | Pending | Mentions | Supported citations | Correct |',
             '|---|---|---:|---:|---:|---:|---:|---:|']
    for engine in ENGINES:
        for brand in (False, True):
            group = [r for r in rows if r['engine'] == engine and (r['question'] == 'Q4') == brand]
            valid = [r for r in group if r['status'] == 'ok']
            n = len(valid)
            counts = [str(sum(r['status'] == s for r in group)) for s in ('ok', 'failed', 'pending')]
            rates = [f"{sum(int(r[k]) for r in valid)}/{n}" if n else '—'
                     for k in ('mentioned', 'supported', 'correct')]
            lines.append('| ' + ' | '.join([engine, 'Branded' if brand else 'Unbranded'] + counts + rates) + ' |')
    return '\n'.join(lines)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['generate', 'report'])
    parser.add_argument('file', type=Path)
    parser.add_argument('--wave', default='baseline')
    args = parser.parse_args()
    if args.action == 'generate':
        generate(args.file, args.wave)
    else:
        print(summarize(args.file))
