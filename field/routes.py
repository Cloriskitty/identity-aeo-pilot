"""Audit explicit links in fixed route candidates. No generated answers."""
from datetime import datetime, timezone
from hashlib import sha256
from html.parser import HTMLParser
import json
import re
from urllib.request import urlopen
from urllib.parse import urljoin, urlsplit

BASE = 'https://docs.temporal.io'
TASKS = {
    'Start server and inspect UI': ('/cli', '/command-reference', '/server',
                                    ['temporal server start-dev', 'http://localhost:8233']),
    'Run Python Worker': ('/develop/python', '/workers', '/run-worker-process',
                          ['Worker(', 'await worker.run()']),
    'Find Cloud signup': ('/cloud', '', '/get-started',
                          ['https://temporal.io/get-cloud', 'https://aws.amazon.com/marketplace/'])
}


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.urls.add(dict(attrs).get('href') or '')


def paths(path, text):
    if path.endswith('.txt'):
        urls = re.findall(r'\]\((https://docs.temporal.io/[^)]+)\)', text)
    else:
        parser = Links()
        parser.feed(text)
        urls = parser.urls
    return {urlsplit(urljoin(BASE + path, u)).path for u in urls
            if urlsplit(urljoin(BASE + path, u)).netloc == 'docs.temporal.io'}


def audit():
    cache = {}
    results = []
    def fetch(path):
        if path not in cache:
            with urlopen(BASE + path, timeout=25) as r:
                cache[path] = r.read()
        return cache[path].decode()

    for task, (section, sub, leaf, markers) in TASKS.items():
        target = section + sub + leaf
        for arm, route in [
            ('HTML', ['/', section] + ([section + sub] if sub else []) + [target]),
            ('Index', ['/llms.txt', section + '/llms.txt', target + '.md'])
        ]:
            if arm == 'HTML' and sub and target in paths(section, fetch(section)):
                route.remove(section + sub)
            for src, dest in zip(route, route[1:]):
                if dest not in paths(src, fetch(src)):
                    raise ValueError(f'Missing edge {src} -> {dest}')
            text = fetch(target + '.md')
            if not all(m in text for m in markers):
                raise ValueError(f'Missing evidence at {target}')
            # Same Markdown reader for both arms after link discovery.
            pages = route[:-1] + [target + '.md']
            results.append(dict(task=task, arm=arm, route=route, reads=len(pages),
                                bytes=sum(len(cache[p]) for p in pages), markers=markers))
    return dict(utc=datetime.now(timezone.utc).isoformat(), routes=results,
                links={p: sorted(paths(p, b.decode())) for p, b in cache.items() if not p.endswith(".md")},
                pages={BASE+p: dict(bytes=len(b), sha256=sha256(b).hexdigest())
                       for p, b in cache.items()})


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2))
