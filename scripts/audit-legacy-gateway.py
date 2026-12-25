#!/usr/bin/env python3
"""Verify the legacy gateway and corresponding official URLs."""
import concurrent.futures
import urllib.request
import json

OLD = 'https://migi-macati.github.io/casa-hacienda-makati'
NEW = 'https://casahaciendamakati.github.io'
def read(url):
    with urllib.request.urlopen(url, timeout=30) as res:
        assert res.status == 200, url
        return res.read().decode('utf-8')
paths = ['/'] + [r['url'] for r in json.loads(read(NEW + '/search-index.json'))]
paths = sorted(set(paths))
assert len(paths) >= 16, paths
def verify(route):
    body = read(OLD + route)
    dest = NEW + route
    assert ('<link rel="canonical" href="' + dest + '">') in body, route
    assert ('content="0; url=' + dest + '"') in body, route
    assert ('href="' + dest + '"') in body, route
    assert '<title>' in read(dest), dest
    return route
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    print('Verified legacy routes:', list(pool.map(verify, paths)))
