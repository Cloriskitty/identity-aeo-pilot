"""Replay official links and Markdown from a local cache, one page per call."""
from pathlib import Path
import os, sys, json

base = Path(__file__).resolve().parent
cache = Path(os.environ['LAB_CACHE'])
arm, path = sys.argv[1:]
assert arm in ('X', 'Y', 'Z')
log = cache / ('reader-' + arm + '.jsonl')
data = json.loads((base.parent / 'routes.json').read_text())
graph = data['links']
if arm == 'Z':
    graph['/llms.txt'].append('/develop/python/workers/run-worker-process.md')
rows = [json.loads(s) for s in log.read_text().splitlines()] if log.exists() else []
if len(rows) >= 9:
    sys.exit('Budget exhausted')
allowed = {'/'} if arm == 'X' else {'/', '/llms.txt'}
for row in rows:
    allowed.update(graph.get(row['path'], []))
targets = {r['route'][-1].removesuffix('.md') for r in data['routes']}
if path not in allowed:
    body = 'Not linked from visited pages.'
elif path in graph:
    body = '\n'.join(sorted(graph[path]))
elif path.removesuffix('.md') in targets:
    body = (cache / (path.removesuffix('.md').strip('/').replace('/', '_')+'.md')).read_text()
else:
    body = 'Outside snapshot.'
with log.open('a') as out:
    print(json.dumps(dict(path=path, bytes=len(body.encode()), miss=body in
                          ('Not linked from visited pages.', 'Outside snapshot.'))), file=out)
print(body)
