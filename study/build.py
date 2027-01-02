"""Bundle local evidence for a static, offline viewer."""
from .reader import base,graph,links,json
plan=json.loads((base/'plan.json').read_text())
grades=json.loads((base/'grades.json').read_text())
runs={}
for sid,arm in plan['sessions'].items():
    rows=[json.loads(x) for x in (base/'logs'/f'{sid}.jsonl').read_text().splitlines()]
    assert 0<len(rows)<=plan['budget']
    assert rows[0]['path']=='/llms.txt'
    assert len(grades[sid])==3
    runs[sid]=dict(arm=arm,rows=rows,grades=grades[sid])
data=dict(graph=graph,roots={a:links(a) for a in set(plan['sessions'].values())},runs=runs,
          runtime=json.loads((base/'runtime.json').read_text()))
(base.parent/'docs/data.js').write_text('const lab='+json.dumps(data,sort_keys=True)+';\n')
