"""Share images (og/<guide>.png) for every guide, in each guide's own look.

The split design from the home image: a light half and a dark half, the guide's name across both,
half inverted like the logo, its lightest style bottom left and darkest bottom right, and its style count.
Colours and fonts are read from the built guide pages, so a theme change carries over on the next run.

  python3 tools/og.py            # every guide
  python3 tools/og.py rock punk  # just these
"""
import html, http.server, json, pathlib, re, subprocess, sys, tempfile, threading

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from build import PAGES  # noqa: E402

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

# the name across the image: short, the way people say it
SHORT = {'eastasia': 'China & Korea', 'rnb': 'R&B', 'eurosong': 'European song', 'dance': 'UK dance', 'hiphop': 'Hip hop',
         'soul': 'Soul', 'country': 'Country', 'blues': 'Blues', 'african': 'Africa', 'indian': 'India', 'seasia': 'SE Asia',
         'mideast': 'Middle East', 'japan': 'Japan', 'brazil': 'Brazil', 'celtic': 'Celtic', 'indie': 'Indie', 'pacific': 'Pacific',
         'balkans': 'Balkans', 'film': 'Film & TV', 'house': 'House', 'ambient': 'Ambient', 'videogame': 'Video game',
         'christmas': 'Christmas', 'metal': 'Metal', 'prog': 'Prog', 'goth': 'Goth', 'punk': 'Punk', 'trance': 'Trance',
         'opera': 'Opera', 'lounge': 'Lounge', 'funk': 'Funk', 'techno': 'Techno', 'caribbean': 'Caribbean', 'andes': 'Andes',
         'flamenco': 'Flamenco', 'rock': 'Rock', 'jazz': 'Jazz', 'reggae': 'Reggae', 'classical': 'Classical',
         'electronic': 'Electronic', 'latin': 'Latin', 'pop': 'Pop'}

LOGO = ('<svg viewBox="5 9.5 54 46" style="position:absolute;left:545px;top:40px;width:110px;{clip}"><path d="M11 33a21 21 0 0 1 42 0" '
        'fill="none" stroke="#F3F1EB" stroke-width="3.5" stroke-linecap="round"/><rect x="7" y="28" width="7.5" height="14" rx="3.75" '
        'fill="#F3F1EB"/><rect x="49.5" y="28" width="7.5" height="14" rx="3.75" fill="#F3F1EB"/><circle cx="32" cy="35" r="17" '
        'fill="#0D0D0F" stroke="#F3F1EB" stroke-width="3.5"/><path d="{half}" fill="#F3F1EB"/></svg>')

EXTRACT = """<!doctype html><meta charset=utf-8><pre id=out></pre><script>
const names=%s,out={};
const one=n=>new Promise(res=>{const f=document.createElement('iframe');f.style.cssText='position:fixed;left:-3000px;width:1280px;height:800px';
f.src='/'+n+'/';f.onload=()=>setTimeout(()=>{try{const w=f.contentWindow,doc=f.contentDocument;const d=doc.querySelector('.dot');
d&&d.dispatchEvent(new MouseEvent('click',{bubbles:true}));setTimeout(()=>{const pb=doc.querySelector('#pb');
const cs=e=>{if(!e)return null;const c=w.getComputedStyle(e);return{col:c.color,bg:c.backgroundColor,font:c.fontFamily,w:c.fontWeight,tt:c.textTransform,st:c.fontStyle}};
out[n]={title:cs(pb.firstElementChild),span:cs(pb.querySelector('span')),body:cs(doc.body),panel:cs(doc.querySelector('#panel')),
fonts:[...doc.querySelectorAll('link[href*="fonts.googleapis.com/css"]')].map(l=>l.href)};f.remove();res()},300)}catch(e){out[n]={err:String(e)};res()}},700);
document.body.appendChild(f)});
(async()=>{for(let i=0;i<names.length;i+=6)await Promise.all(names.slice(i,i+6).map(one));document.getElementById('out').textContent=JSON.stringify(out)})();
</script>"""


def rgb(s):
    return [float(x) for x in re.findall(r'[\d.]+', s)[:3]]


def lum(c):
    return (.2126 * c[0] + .7152 * c[1] + .0722 * c[2]) / 255


def hexc(c):
    return '#%02X%02X%02X' % tuple(round(x) for x in c)


def contrast(a, b):
    def rl(c):
        c = [x / 255 for x in c]
        c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
        return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    x, y = sorted([rl(a), rl(b)])
    return (y + .05) / (x + .05)


def styles(name):
    rows = re.findall(r"^\['((?:[^'\\]|\\.)+)',\s*[^,]+,\s*([\d.]+)", (ROOT / 'src' / f'{name}.html').read_text(), re.M)
    rows = [(n.replace("\\'", "'"), float(l)) for n, l in rows]
    hi = max(rows, key=lambda r: r[1])
    lo = min(rows, key=lambda r: r[1])
    return len(rows), hi, lo


def page(name, title, t):
    body, panel, ti, sp = rgb(t['body']['bg']), rgb(t['panel']['bg']), rgb(t['title']['col']), rgb(t['span']['col'])
    if lum(body) > .5:            # a light guide (rock): the page is the light half, its ink the dark half
        light, dark = body, rgb(t['body']['col'])
    else:                          # a dark guide: the page is the dark half, the card (or its headline) the light half
        dark = body
        light = panel if lum(panel) > .5 else ti
    acc = sp
    # the accent must read on each half; otherwise that half uses its own ink
    acc_l = acc if contrast(acc, light) >= 2.6 else dark
    acc_d = acc if contrast(acc, dark) >= 2.6 else light
    tag_ink = '#141414' if lum(acc) > .55 else '#FBF8F1'
    fam = t['title']['font']
    cap = t['span']['font']
    fonts = ''.join(f'<link href="{html.escape(f)}" rel="stylesheet">' for f in t['fonts'])
    fonts += '<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">'
    n, hi, lo = styles(name)
    word = SHORT.get(name, title)
    up = t['title']['tt'] == 'uppercase'
    e = html.escape
    big = (f"font-family:{e(fam)};font-weight:{t['title']['w']};font-style:{t['title']['st']};"
           f"{'text-transform:uppercase;' if up else ''}line-height:.95;text-align:center;white-space:nowrap")
    half = lambda clip, col: (f'<div style="position:absolute;inset:0;clip-path:{clip};color:{col}"><div class="big" '
                              f'style="{big}">{e(word)}</div></div>')
    return f"""<!doctype html><meta charset=utf-8>{fonts}
<style>*{{margin:0;box-sizing:border-box}}html,body{{width:1200px;height:630px;overflow:hidden}}
.cap{{position:absolute;font-family:{cap};font-weight:700;font-size:19px;letter-spacing:.16em;text-transform:uppercase;white-space:nowrap}}
.big{{position:absolute;left:60px;right:60px;top:135px;height:330px;display:flex;align-items:center;justify-content:center}}
.grain{{position:absolute;inset:0;pointer-events:none;opacity:.25;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}}</style>
<body style="position:relative;display:grid;grid-template-columns:1fr 1fr"><div style="background:{hexc(light)}"></div><div style="background:{hexc(dark)}"></div>
{half('inset(0 50% 0 0)', hexc(dark))}{half('inset(0 0 0 50%)', hexc(light))}
{LOGO.format(clip='clip-path:inset(0 50% 0 0);filter:invert(1)', half='M32 18a17 17 0 0 0 0 34z')}
{LOGO.format(clip='clip-path:inset(0 0 0 50%)', half='M32 18a17 17 0 0 1 0 34z')}
<div class="cap fit" style="left:48px;top:52px;color:{hexc(dark)};opacity:.7">Light or dark?</div>
<div class="cap fit" style="right:48px;top:52px;color:{hexc(light)};opacity:.7">A field guide to {e(title.lower() if name not in ('rnb',) else title)}</div>
<div class="cap fit" style="left:48px;bottom:52px;color:{hexc(dark)}">{e(hi[0])} <span style="color:{hexc(acc_l)}">{hi[1]:.1f}</span></div>
<div class="cap fit" style="right:48px;bottom:52px;color:{hexc(light)}">{e(lo[0])} <span style="color:{hexc(acc_d)}">{lo[1]:.1f}</span></div>
<div style="position:absolute;left:50%;bottom:44px;transform:translateX(-50%);background:{hexc(acc)};color:{tag_ink};font-family:{e(fam)};font-weight:{t['title']['w']};font-size:26px;letter-spacing:.04em;padding:6px 16px 4px;box-shadow:5px 5px 0 {hexc(dark) if lum(acc) > .3 else hexc(light)};white-space:nowrap;text-transform:uppercase">{n} styles</div>
<div class="grain"></div>
<script>document.fonts.ready.then(()=>{{
for(const b of document.querySelectorAll('.big')){{let s=330;b.style.fontSize=s+'px';b.style.whiteSpace='nowrap';
while(s>90&&(b.scrollWidth>b.clientWidth+1))b.style.fontSize=(s-=4)+'px';
if(s<170&&b.textContent.includes(' ')){{b.style.whiteSpace='normal';s=300;b.style.fontSize=s+'px';
while(s>90&&(b.scrollWidth>b.clientWidth+1||b.scrollHeight>b.clientHeight+1))b.style.fontSize=(s-=4)+'px'}}}}
for(const c of document.querySelectorAll('.fit')){{const m=c.style.top?470:520;let s=19;while(s>11&&c.offsetWidth>m)c.style.fontSize=(s-=1)+'px';if(c.offsetWidth>m)c.style.letterSpacing='.1em'}}
}})</script></body>"""


def serve():
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k):
            super().__init__(*a, directory=str(ROOT), **k)

        def log_message(s, *a):
            pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def main(only):
    pages = [(n, t) for n, t, _ in PAGES if not only or n in only]
    srv = serve()
    port = srv.server_address[1]
    tmp = pathlib.Path(tempfile.mkdtemp())
    (ROOT / '__og_extract.html').write_text(EXTRACT % json.dumps([n for n, _ in pages]))
    try:
        dom = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--mute-audio', '--virtual-time-budget=60000', '--dump-dom',
                              f'http://127.0.0.1:{port}/__og_extract.html'], capture_output=True, text=True, timeout=300).stdout
    finally:
        (ROOT / '__og_extract.html').unlink()
    themes = json.loads(html.unescape(re.search(r'<pre id="out">(.*?)</pre>', dom, re.S).group(1)))
    for n, title in pages:
        t = themes.get(n)
        if not t or 'err' in t or not t.get('title') or not t.get('span'):
            print('skip', n, t and t.get('err'))
            continue
        f = tmp / f'{n}.html'
        f.write_text(page(n, title, t))
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--mute-audio', '--window-size=1200,630',
                        '--virtual-time-budget=6000', f'--screenshot={ROOT / "og" / f"{n}.png"}', f.as_uri()],
                       capture_output=True, timeout=120)
        print('og', n)
    srv.shutdown()


if __name__ == '__main__':
    main(set(sys.argv[1:]))
