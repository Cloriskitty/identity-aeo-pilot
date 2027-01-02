"""Bounded reader for the follow-up. Only public paths and digests are logged."""
from pathlib import Path
import json, hashlib, os, sys
base=Path(__file__).resolve().parent
graph=json.loads((base.parent/'field/routes.json').read_text())['links']
worker='/develop/python/workers/run-worker-process.md'
cloud='/develop/python/workers/serverless-workers/cloud-run.md'
queue='/cli/command-reference/task-queue.md'
pages=[worker,cloud,queue,'/serverless-workers/cloud-run.md','/task-queue.md','/cli/setup-cli.md','/develop/python/workers.md','/develop/python/workers/serverless-workers.md']
cache=Path(os.environ.get('LAB_CACHE','/tmp/clo-temporal-v2'))
def local(p): return cache/p.lstrip('/').replace('/','_')
def digest(b): return hashlib.sha256(b).hexdigest()
def links(arm):
    return sorted(graph['/llms.txt']+{'base':[],'shortcut':[worker],'paired':[worker,cloud],'repair':[worker,cloud,queue]}[arm])
if __name__=='__main__':
    sid,p=sys.argv[1:]
    config=json.loads((base/'plan.json').read_text())
    arm=config['sessions'][sid]
    log=cache/(sid+'.jsonl')
    rows=[json.loads(l) for l in log.read_text().splitlines()] if log.exists() else []
    if len(rows)>=config['budget']:sys.exit('Reader budget exhausted')
    g={**graph,'/llms.txt':links(arm)}
    allowed={'/llms.txt'}
    for row in rows:
        if row['miss'] is False:allowed.update(g.get(row['path'],[]))
    miss=False
    if p not in allowed: body='Not linked from visited pages.';miss=True
    elif p in g:body='\n'.join(sorted(g[p]))
    elif p in pages:
        data=local(p).read_bytes()
        if digest(data)!=config['hashes'][p]:sys.exit('Document drift')
        body=data.decode()
    else: body='Outside snapshot.';miss=True
    with log.open('a') as f:print(json.dumps(dict(path=p,bytes=len(body.encode()),miss=miss)),file=f)
    print(body)
