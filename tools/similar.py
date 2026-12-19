#!/usr/bin/env python3
"""The similar-artists cache (D1 table `similar`, filled by /api/similar): who people look up that the guides
place weakly. An artist is weak when they aren't named in any guide and fewer than 3 of their Deezer neighbours are.
Usage: tools/similar.py [rows, default 30]"""
import json, re, subprocess, sys, unicodedata, os
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
def n(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]', '', re.sub(r'^the ', '', s))
known = set()
for g, d in json.load(open('src/artists.json')).items():
    if g != '_help': [known.add(n(a)) for v in d.values() for a in v.get('a', [])]
for d in json.load(open('src/records.json')).values():
    [known.add(n(x['a'])) for v in d.values() for x in v]
out = subprocess.run(['npx', 'wrangler', '--profile', 'personal', 'd1', 'execute', 'lod-events', '--remote', '--json',
                      '--command', 'SELECT q,name,rel,radio,hits FROM similar WHERE id IS NOT NULL ORDER BY hits DESC'],
                     capture_output=True, text=True).stdout
rows = json.loads(out)[0]['results']
weak = []
for r in rows:
    if n(r['name']) in known: continue
    rel, radio = json.loads(r['rel']), json.loads(r['radio'])
    k = sum(n(x) in known for x in rel)
    if k < 3: weak.append((r['hits'], r['name'], k, sum(n(x) in known for x in radio)))
print(f'{len(rows)} artists cached, {len(weak)} placed weakly (not in a guide, under 3 known neighbours)\n')
print('  looks  known similar  known on radio  artist')
for h, name, k, kr in weak[:int(sys.argv[1]) if len(sys.argv) > 1 else 30]:
    print(f'  {h:5}  {k:13}  {kr:14}  {name}')
