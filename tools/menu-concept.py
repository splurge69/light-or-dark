"""Data for the menu concept at /concepts/menu/: groups, guides, instruments and the artist index."""
import json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R))
import build
t = (R / 'menu' / 'index.html').read_text()
IX = json.JSONDecoder().raw_decode(t[t.index('const IX=') + 9:])[0]
by = {e[0]: e for e in IX}
rows = {n: int(c) for n, c in re.findall(r'class="card t-(\w+)".*?class="go">(\d+) styles', t)}
light = lambda n: round(sum(r[2] for r in by[n][3]) / max(1, len(by[n][3])), 1)
groups = [{'k': s.lower(), 't': l, 'g': sorted(({'k': n, 't': by[n][1], 'n': rows[n], 'l': light(n)} for n in ns), key=lambda g: -g['l'])}
          for l, s, ns in build.MENU_GROUPS]
groups.sort(key=lambda g: -sum(x['l'] for x in g['g']) / len(g['g']))  # shaded light to dark, so listed that way
for g in groups:
    if g['k'] == 'misc': g['t'] = 'Film, games and Christmas'
def names(p):
    s = (R / 'concepts' / p / 'index.html').read_text()
    s = s[s.index('const D=['):]; s = s[:re.search(r'\n(?:const|let|var|function|</script)\b', s).start()]
    return [m[1] for m in re.findall(r"""(?m)^\[(['"])(.*?)\1,""", s)]
pl = {p: names(p) for p, _, _ in build.PLAYERS}
arts = {a for e in IX for s in e[3] for a in s[4]} | {a for v in pl.values() for a in v}
out = {'groups': groups, 'ix': [[e[0], e[1], [[s[0], s[2], s[4]] for s in e[3]]] for e in IX], 'pl': pl, 'arts': len(arts)}
(R / 'concepts' / 'menu' / 'data.js').write_text('window.DATA=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')))
print({k: (len(v), v[:3]) for k, v in pl.items()}, len(arts), [(g['t'], len(g['g'])) for g in groups])
