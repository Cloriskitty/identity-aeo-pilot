"""Read-only verification of the bundled execution and navigation records."""
import json
from pathlib import Path

folder = Path(__file__).parent


def verify():
    for arm in 'XYZ':
        rows = [json.loads(s) for s in (folder / f'reader-{arm}.jsonl').read_text().splitlines()]
        assert len(rows) <= 9
        assert rows[0]['path'] == ('/' if arm == 'X' else '/llms.txt')
        reached = {row['path'].removesuffix('.md') for row in rows if not row['miss']}
        assert {'/cli/command-reference/server', '/develop/python/workers/run-worker-process',
                '/cloud/get-started'} <= reached
        report = json.loads((folder / f'{arm}.json').read_text())
        assert report['grpc'] and report['ui']['namespace'] == 'default'
        assert len(report['trials']) == 3
        for trial in report['trials']:
            assert trial['paused_status'] == 'RUNNING'
            assert 'workflow_execution_signaled_event_attributes' in trial['paused_history']
            assert trial['history'][-1] == 'workflow_execution_completed_event_attributes'
            assert trial['result'] == 'approved:' + trial['workflow_id']
        print(arm, len(rows), sum(r['miss'] for r in rows), sum(r['bytes'] for r in rows))


if __name__ == '__main__':
    verify()
