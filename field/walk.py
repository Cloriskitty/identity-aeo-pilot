"""Greedy URL-only navigator. Does not receive the target or peek at the graph."""
import json
from pathlib import Path
import re

QUESTIONS = [
    ['CLI server command reference', 'Start server and inspect UI'],
    ['Start local server and open web UI', 'Start server and inspect UI'],
    ['Python workers run worker process', 'Run Python Worker'],
    ['How can Python poll a task queue?', 'Run Python Worker'],
    ['Cloud get started', 'Find Cloud signup'],
    ['Register a hosted account', 'Find Cloud signup'],
]


def words(s):
    return set(re.findall('[a-z]+', s.lower())) - {'md', 'txt', 'llms', 'a', 'and', 'how', 'can'}


def walk(graph, root, query):
    route = [root]
    while len(route) < 4 and route[-1] in graph:
        here = route[-1]
        terms = words(query) - words(here)
        options = {url: len(words(url) & terms) for url in graph[here] if url not in route}
        if not options or max(options.values()) == 0:
            break
        route.append(min(options, key=lambda u: (-options[u], len(u), u)))
    return route


def evaluate(graph, routes):
    rows = []
    for query, task in QUESTIONS:
        for item in routes:
            if item['task'] == task:
                target = item['route'][-1]
                path = walk(graph, item['route'][0], query)
                rows.append(dict(query=query, arm=item['arm'], path=path, target=target,
                                 found=target in path))
    return rows


def candidate(graph):
    """Local counterfactual: promote an existing guide to the top-level index."""
    return {**graph, '/llms.txt': graph['/llms.txt'] +
            ['/develop/python/workers/run-worker-process.md']}


if __name__ == '__main__':
    folder = Path(__file__).parent
    data = json.loads((folder / 'routes.json').read_text())
    rows = evaluate(data['links'], data['routes'])
    for row in evaluate(candidate(data['links']), data['routes']):
        if row['arm'] == 'Index':
            rows.append({**row, 'arm': 'Local patch'})
    print(json.dumps(rows, indent=2))
