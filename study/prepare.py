"""Fetch the eight public documents into a fresh LAB_CACHE."""
from urllib.request import urlopen
from .reader import base,cache,local,json,digest
cache.mkdir(exist_ok=True,parents=True)
for path,expected in json.loads((base/'plan.json').read_text())['hashes'].items():
    with urlopen('https://docs.temporal.io'+path,timeout=20) as response:
        body=response.read()
    if digest(body)!=expected:raise RuntimeError('Document drift: '+path)
    local(path).write_bytes(body)
