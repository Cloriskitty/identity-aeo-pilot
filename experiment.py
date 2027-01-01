"""Offline heading retrieval and independent synthetic event replay."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).parent / 'lab'
DATA = json.loads((ROOT / 'panel.json').read_text())
EVIDENCE = json.loads((ROOT / 'evidence.json').read_text())
STEPS = ('visit', 'evaluate', 'intent', 'complete')


def tokens(text):
    return set(re.findall('[a-z0-9]+', text.lower())) - set(
        'a an the do i for is to with of can how what which where who through'.split())


def retrieve(query, edits):
    def score(card):
        return len(tokens(query) & tokens(edits.get(card[0], card[1])))
    best = max(DATA['cards'], key=score)
    return best if score(best) else None


def grade(answer, expected):
    # Each fixed answer has one manually assigned claim ID.
    visible = bool(answer and 'temporal' in answer[2].lower())
    correct = (answer[0] if answer else None) == expected
    supported = bool(answer and EVIDENCE.get(answer[0], [None])[0] == answer[3] and any(
        (answer[0], answer[2], answer[3]) == (c[0], c[2], c[3])
        for c in DATA['cards']))
    return visible, supported, correct


def funnel(events):
    sessions = {}
    for sid, event, *ref in events:
        if event == 'visit' and sid not in sessions:
            sessions[sid] = [urlsplit(ref[0]).hostname in
                             {'chatgpt.com', 'www.perplexity.ai'}, 1]
        elif sid in sessions:
            depth = sessions[sid][1]
            if depth < len(STEPS) and event == STEPS[depth]:
                sessions[sid][1] += 1
    return [sum(ai and depth > i for ai, depth in sessions.values())
            for i in range(len(STEPS))]


def report():
    out = ['# Can a developer find the right next step?', '',
           'Offline retrieval • Temporal documentation sample • 01 Jan 2027 UTC', '',
           'Only two CLI headings change. The answer text and source links stay fixed.', '',
           '| Measure | Original headings | Revised headings |',
           '|---|---:|---:|']
    questions = DATA['questions']
    waves = [[retrieve(q, edits) for _, q, _ in questions]
             for edits in ({}, DATA['headings'])]
    for label, metric in [('Unbranded discovery mentions', 0),
                          ('Supported citations / answers returned', 1),
                          ('Correct decisions / prompts', 2)]:
        cells = []
        for wave in waves:
            values = [grade(a, key)[metric] for (stage, _, key), a in zip(questions, wave)
                      if (metric != 0 or stage == 'Discover') and (metric != 1 or a)]
            cells.append(f'{sum(values)}/{len(values)}')
        out.append('| ' + ' | '.join([label] + cells) + ' |')
    out += ['', '✓ matches target · × misses target · — abstains. Click a claim to inspect its source.',
            '', '| Stage | Question | Target | Before | After |', '|---|---|---|---|---|']
    for (stage, q, key), before, after in zip(questions, *waves):
        def cell(a):
            mark = '✓' if grade(a, key)[2] else '×'
            return mark + (f" [{a[0]}]({DATA['sources'][a[3]]})" if a else ' —')
        out.append(f"| {stage} | {q} | {key or 'abstain'} | {cell(before)} | {cell(after)} |")
    out += ['', '## Answer key and evidence', '']
    for key, title, body, source in DATA['cards']:
        out.append(f"- **{key}** · [{title}]({DATA['sources'][source]}) — {body}")
    counts = funnel(json.loads((ROOT / 'events.json').read_text()))
    out += ['', '## Synthetic AI referrals only', '',
            ' → '.join(f'**{n}** {step}' for n, step in zip(counts, STEPS)), '',
            'Mock completion per referred session: ' +
            (f'{counts[-1]}/{counts[0]}' if counts[0] else '—'),
            '', 'No production traffic, account creation or live assistant answers. '
            '[Method, search observations and engineering brief](brief.md)']
    out.insert(4, '![Correct decisions by stage](stages.svg)\n')
    return '\n'.join(out) + '\n'


def chart():
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 238">',
           '<rect width="780" height="238" rx="14" fill="#102437"/>',
           '<g font-family="Arial,sans-serif" fill="white" font-size="17">',
           '<text x="28" y="36" font-weight="bold">Correct decisions by stage</text>',
           '<text x="490" y="36" fill="#b0c4de">Before</text>',
           '<text x="600" y="36" fill="#55e4bb">After edit</text>']
    for i, stage in enumerate(['Discover', 'Evaluate', 'Intent']):
        group = [(q, k) for st, q, k in DATA['questions'] if st == stage]
        y = 73 + 56*i
        svg.append(f'<text x="28" y="{y+10}">{stage}</text>')
        for edits, color in [({}, '#b0c4de'), (DATA['headings'], '#55e4bb')]:
            hits = sum(grade(retrieve(q, edits), k)[2] for q, k in group)
            w = round(510*hits/len(group))
            svg.append(f'<rect x="155" y="{y-10}" width="{w}" height="11" rx="4" fill="{color}"/>')
            svg.append(f'<text x="{165+w}" y="{y}" fill="{color}">{hits}/{len(group)}</text>')
            y += 20
    return '\n'.join(svg + ['</g></svg>']) + '\n'


if __name__ == '__main__':
    (ROOT / 'stages.svg').write_text(chart())
    (ROOT / 'report.md').write_text(report())
