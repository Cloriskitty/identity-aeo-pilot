"""Run against a fresh, loopback-only Temporal development server."""
import asyncio
import json
import os
import socket
import subprocess
import time
import urllib.request
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path
from uuid import uuid4

from temporalio import workflow
from temporalio.client import Client
from temporalio.worker import Worker


@workflow.defn
class Approval:
    @workflow.init
    def __init__(self, item: str):
        self.item = item
        self.ready = False

    @workflow.run
    async def run(self, item: str) -> str:
        await workflow.wait_condition(lambda: self.ready)
        return 'approved:' + self.item

    @workflow.signal
    def approve(self):
        self.ready = True

    @workflow.query
    def pending(self) -> str:
        return self.item


def default_worker(client, queue, workflow_cls):
    return Worker(client, task_queue=queue, workflows=[workflow_cls])


async def trial(client, number, factory=default_worker):
    uid = uuid4().hex
    start = time.monotonic()
    async with factory(client, uid, Approval):
        handle = await client.start_workflow(Approval.run, uid, id=uid, task_queue=uid)
        if await handle.query(Approval.pending) != uid:
            raise RuntimeError('unexpected state')
    # No worker polling this queue when the signal arrives.
    await handle.signal(Approval.approve)
    await asyncio.sleep(1)
    stopped = await handle.fetch_history()
    paused = [e.WhichOneof('attributes') for e in stopped.events]
    if ('workflow_execution_signaled_event_attributes' not in paused or
            (await handle.describe()).status.name != 'RUNNING'):
        raise RuntimeError('expected an open execution with a recorded signal')
    resume = time.monotonic()
    async with factory(client, uid, Approval):
        result = await handle.result()
    resumed_ms = round(1000 * (time.monotonic() - resume), 1)
    history = await handle.fetch_history()
    names = [event.WhichOneof('attributes') for event in history.events]
    if result != 'approved:' + uid or 'workflow_execution_signaled_event_attributes' not in names:
        raise RuntimeError('signal or result missing')
    return dict(trial=number, workflow_id=uid, run_id=handle.first_execution_run_id,
                paused_history=paused, paused_status='RUNNING', resume_ms=resumed_ms,
                seconds=round(time.monotonic()-start, 3), result=result, history=names)


async def run(factory=default_worker):
    cli = os.environ.get('TEMPORAL_BIN', 'temporal')
    report = dict(utc=datetime.now(timezone.utc).isoformat(),
                  cli=subprocess.check_output([cli, '--version'], text=True).strip(),
                  sdk=version('temporalio'), trials=[])
    for port in (7233, 8233):
        with socket.socket() as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            sock.bind(('127.0.0.1', port))
    process = subprocess.Popen([cli, 'server', 'start-dev', '--ip', '127.0.0.1',
                                '--ui-ip', '127.0.0.1'], stdout=subprocess.DEVNULL)
    try:
        for _ in range(80):
            if process.poll() is not None:
                raise RuntimeError('server exited')
            try:
                with urllib.request.urlopen('http://127.0.0.1:8233/', timeout=1) as resp:
                    body = resp.read()
                    if resp.status == 200 and resp.headers.get_content_type() == 'text/html' and body:
                        report['ui'] = dict(status=resp.status, bytes=len(body))
                        with urllib.request.urlopen('http://127.0.0.1:8233/api/v1/namespaces', timeout=2) as api:
                            names = [ns['namespaceInfo']['name'] for ns in json.load(api)['namespaces']]
                        if 'default' in names:
                            report['ui']['namespace'] = 'default'
                            break
            except OSError:
                pass
            await asyncio.sleep(.25)
        else:
            raise RuntimeError('UI unavailable')
        client = await Client.connect('127.0.0.1:7233')
        report['grpc'] = await client.service_client.check_health()
        if not report['grpc']:
            raise RuntimeError('gRPC unhealthy')
        for number in range(1, 4):
            report['trials'].append(await asyncio.wait_for(trial(client, number, factory), 30))
        print(json.dumps(report, indent=2))
    finally:
        process.terminate()
        try:
            process.wait(timeout=8)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


if __name__ == '__main__':
    asyncio.run(run())
