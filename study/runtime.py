"""Exercise the lifecycle answer and check the CLI command against a local server."""
import asyncio, json, os, subprocess, tempfile
from pathlib import Path
from field.run_local import run
from field.agents.factory import make_worker
from contextlib import redirect_stdout
from io import StringIO

async def check():
    cli=os.environ.get('TEMPORAL_BIN','temporal')
    probes=[]
    def factory(client, queue, cls):
        if not probes:
            args=['task-queue','describe','--task-queue','invoices','--task-queue-type','activity']
            out=subprocess.run([cli,*args],capture_output=True,text=True,timeout=10)
            probes.append(dict(command='temporal '+' '.join(args),exit=out.returncode))
            if out.returncode:raise RuntimeError(out.stderr[:400])
        return make_worker(client,queue,cls)
    buf=StringIO()
    with redirect_stdout(buf):await run(factory)
    r=json.loads(buf.getvalue())
    r['probe']=probes[0]
    print(json.dumps(r,indent=2))
if __name__=='__main__':asyncio.run(check())
