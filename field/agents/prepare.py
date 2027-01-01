"""Fetch the three official destination pages and reject drift."""
import hashlib
import json
import os
from pathlib import Path
from urllib.request import urlopen

cache = Path(os.environ['LAB_CACHE'])
cache.mkdir(exist_ok=True, parents=True)
data = json.loads((Path(__file__).parent.parent / 'routes.json').read_text())
for url, info in data['pages'].items():
    if url.endswith('.md'):
        with urlopen(url, timeout=25) as r:
            content = r.read()
        if hashlib.sha256(content).hexdigest() != info['sha256']:
            raise RuntimeError('Source changed. Refresh and version the snapshot first: ' + url)
        (cache / url.split('temporal.io/')[1].replace('/', '_')).write_bytes(content)
