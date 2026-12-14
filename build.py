#!/usr/bin/env python3
"""Build the site: src/<page>.html -> <page>/index.html with the shared nav, plus the home page.
Run: python3 build.py"""
import json, re, pathlib, html

ROOT = pathlib.Path(__file__).parent
PAGES = [
    ('dance', 'UK dance', 'From trip hop to happy hardcore: 30 years of British club music.'),
    ('rock', 'Rock', 'From doom metal to surf rock: rock and its children, worldwide.'),
    ('hiphop', 'Hip hop', 'From Memphis rap to Miami bass: old school to drill.'),
]
COLOURS = ['#FFB547', '#FF6FA8', '#5CD3FF', '#B79CFF', '#E3FF4A', '#FF9A4D']


def slug(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower().replace('’', '')).strip('-')


def read_data(src):
    """Pull C (family colours), D (rows) and the X domain out of a page's script."""
    fam = dict(re.findall(r"(\w+):'(#[0-9A-Fa-f]{6})'", re.search(r'const C=\{(.*?)\};', src).group(1)))
    block = re.search(r'const D=\[(.*?)\n\];', src, re.S).group(1)
    rows = []
    for line in block.strip().split('\n'):
        line = line.strip().rstrip(',')
        if not line.startswith('['):
            continue
        cells = json.loads(line.replace("'", '"'))
        rows.append(cells)
    x0, span = map(float, re.search(r'X=b=>Math\.round\(\(b-(\d+)\)/(\d+)\*W\)', src).groups())
    return fam, rows, x0, span


def nav(current):
    links = ''.join(
        f'<a href="../{p}/"{" class=on" if p == current else ""}>{html.escape(t)}</a>' for p, t, _ in PAGES)
    return f'''<nav id="site"><a class="home" href="../">Light or dark?</a><div class="tabs">{links}</div>
<span class="key" title="Genres with a dashed ring still play a simple synth sketch. A recorded loop is on its way."><i></i>Sketch sound, real loop coming</span>
<label class="jump"><span>Jump to</span><select id="jump"><option value="">a genre…</option></select></label></nav>'''


NAV_CSS = '''
.g.todo .dot{outline:1.5px dashed #9A988F;outline-offset:5px}
#site .key{margin-left:auto;display:flex;align-items:center;gap:9px;color:#9A988F;font-size:13px;white-space:nowrap}
#site .key i{width:9px;height:9px;border-radius:50%;background:#55534D;outline:1.5px dashed #9A988F;outline-offset:3px}
#site .key+.jump{margin-left:0}
@media(max-width:820px){#site .key{display:none}#site .key+.jump{margin-left:auto}}
#site{position:fixed;top:0;left:0;right:0;height:52px;z-index:50;display:flex;align-items:center;gap:28px;padding:0 24px;background:rgba(14,14,16,.94);border-bottom:1px solid #26262B;backdrop-filter:blur(6px);font-family:'Space Grotesk',system-ui,sans-serif}
#site a{color:#9A988F;text-decoration:none;font-weight:600;font-size:15px}
#site a:hover,#site a.on{color:#F2F0EA}
#site a.on{box-shadow:inset 0 -2px 0 #E3FF4A;padding-bottom:4px}
#site .home{font-family:'Archivo Black',sans-serif;text-transform:uppercase;color:#E3FF4A;letter-spacing:.02em}
#site .tabs{display:flex;gap:22px}
#site .jump{margin-left:auto;display:flex;align-items:center;gap:8px;color:#9A988F;font-size:14px}
#panel a.sp{display:inline-flex;align-items:center;gap:8px;margin-top:12px;padding:8px 14px;border-radius:20px;background:#1DB954;color:#0E0E10;font-weight:700;font-size:14px;text-decoration:none}
#panel a.sp:hover{background:#3BE477}
#panel a.ar{color:#F2F0EA;text-decoration:underline;text-decoration-color:#55555C;text-underline-offset:3px}
#panel a.ar:hover{text-decoration-color:#1DB954}
#panel .pin{margin-top:10px;font-size:12px;color:#77756E}
#site select{background:#18181B;color:#F2F0EA;border:1px solid #34343A;border-radius:6px;padding:6px 8px;font:inherit;font-size:14px}
body{padding-top:52px}
'''

DRILL_JS = '''
// site: jump list and #genre links
(()=>{const sl=n=>n.toLowerCase().replace(/’/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const jump=document.getElementById('jump');
D.map((r,i)=>[r[0],i]).sort((a,b)=>a[0].localeCompare(b[0])).forEach(([n,i])=>{const o=document.createElement('option');o.value=sl(n);o.textContent=n;jump.appendChild(o)});
const show=h=>{const i=D.findIndex(r=>sl(r[0])===h);if(i<0)return;cur=i;PIN=i;if(sound)start(i);paint();jump.value=h;const el=document.querySelectorAll('.g')[i];if(el)el.focus({preventScroll:true})};
jump.addEventListener('change',()=>{if(jump.value){history.replaceState(null,'','#'+jump.value);show(jump.value)}});
document.getElementById('pts').addEventListener('click',e=>{const b=e.target.closest('.g');if(b){const h=sl(D[+b.dataset.i][0]);history.replaceState(null,'','#'+h);jump.value=h}});
// panel extras: notable artists and Spotify
const sp=(q,kind)=>'https://open.spotify.com/search/'+encodeURIComponent(q)+'/'+kind;
const base=paint;paint=function(){base();if(cur==null)return;const d=D[cur],x=EX[d[0]]||{},pb=$('pb');
  if(PIN!==cur){const h=document.createElement('div');h.className='pin';h.textContent='Click the dot for key artists and Spotify playlists.';pb.append(h);return}
  if(x.a&&x.a.length){const r=document.createElement('div');r.style.cssText='font-size:14px;line-height:1.5;margin-top:6px';const k=document.createElement('span');k.style.color='#9A988F';k.textContent='Key artists ';r.append(k);
    x.a.forEach((n,j)=>{if(j)r.append(', ');const a=document.createElement('a');a.className='ar';a.href=sp(n,'artists');a.target='_blank';a.rel='noopener';a.textContent=n;r.append(a)});pb.append(r)}
  const b=document.createElement('a');b.className='sp';b.href=x.pl||sp(x.q||d[0],'playlists');b.target='_blank';b.rel='noopener';b.textContent=x.pl?'Play the playlist on Spotify':'Find '+d[0]+' playlists on Spotify';pb.append(b);
  const h=document.createElement('div');h.className='pin';h.textContent='Held here. Click the dot again, or empty space, to let go.';pb.append(h)};
$('plot').addEventListener('click',e=>{if(PIN!=null&&!e.target.closest('.g')&&!e.target.closest('#panel')){PIN=null;paint()}});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&PIN!=null){PIN=null;paint()}});
jump.addEventListener('change',()=>{if(jump.value)PIN=cur});
paint();
window.addEventListener('hashchange',()=>show(location.hash.slice(1)));
if(location.hash.length>1)show(location.hash.slice(1));})();
'''


EXTRA = {k: v for k, v in json.loads((ROOT / 'src' / 'artists.json').read_text()).items() if not k.startswith('_')}


# Genres with a recorded 8-bar loop in audio/<slug>.m4a play that file; the rest keep the in-browser synth.
# Loops are made with Codex (gpt-6.3-astra) in ~/Documents/Personal/musicgen-test (run_loop.sh) and copied in by add_loops.sh there.
LOOP_JS = '''
const AUD=new Set(%s),ABUF={},_start=start,_stop=stop;
document.querySelectorAll('#pts .g').forEach(b=>b.classList.toggle('todo',!AUD.has(D[+b.dataset.i][0])));
const slugOf=n=>n.toLowerCase().replace(/\\u2019/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
function getBuf(n){return ABUF[n]||(ABUF[n]=fetch('/audio/'+slugOf(n)+'.m4a').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(a=>ctx.decodeAudioData(a)).catch(e=>{delete ABUF[n];throw e}))}
stop=function(){const L=loop;_stop();if(L&&L.src&&ctx){try{L.src.stop(ctx.currentTime+.15)}catch(e){}}};
start=function(i){const row=D[i];if(!AUD.has(row[0])){_start(i);return}
  if(!ensure())return;stop();
  const bus=ctx.createGain();bus.gain.value=0;bus.connect(ctx.destination);
  const L={row,fx:{},bus,rs:bus,ds:bus,file:1,src:null};loop=L;
  getBuf(row[0]).then(b=>{if(loop!==L)return;
    const s=ctx.createBufferSource();s.buffer=b;s.loop=true;s.loopStart=0;s.loopEnd=Math.min(b.duration,32*60/row[row.length-1]);
    s.connect(bus);const t=ctx.currentTime+.02;s.start(t);bus.gain.setValueAtTime(0,t);bus.gain.linearRampToValueAtTime(.9,t+.04);L.src=s})
  .catch(()=>{if(loop===L){loop=null;bus.disconnect();_start(i)}})};
'''

# Mood: hovering (or holding) a genre sets the time of day. Light genres bring dawn, then full daytime
# (the chart flips to dark ink so it stays readable); dark genres bring a starry night and dim everything
# except a pool of light around the dot. Neutral (today's look) when nothing is hovered or held.
MOOD_CSS = '''
@property --nx{syntax:'<length>';inherits:false;initial-value:800px}
@property --ny{syntax:'<length>';inherits:false;initial-value:600px}
#sky{position:fixed;inset:0;z-index:0;pointer-events:none}
#sky div{position:absolute;inset:0;opacity:0;transition:opacity .9s ease}
#dawn{background:radial-gradient(ellipse 90% 60% at 50% 108%,rgba(255,170,90,.75),rgba(214,96,110,.35) 45%,transparent 75%),linear-gradient(#1b1830,#3a2a3e 60%,#6b3f45)}
#day{background:radial-gradient(circle 46px at 84% 13%,#fffdf2 0,#fff6cf 70%,rgba(255,246,207,0) 100%),radial-gradient(circle 340px at 84% 13%,rgba(255,250,225,.75),rgba(255,250,225,0) 70%),linear-gradient(#5da9ea 0%,#9fd0f5 45%,#d9eefa 75%,#f6ecd6 100%)}
#nightsky{background:radial-gradient(circle 30px at 82% 14%,#f4f1e6 0,#e9e5d6 80%,rgba(233,229,214,0) 100%),radial-gradient(circle 260px at 82% 14%,rgba(190,205,255,.16),rgba(190,205,255,0) 70%),
 radial-gradient(1.5px 1.5px at 20px 30px,#fff,transparent),radial-gradient(1px 1px at 120px 80px,#dfe6ff,transparent),radial-gradient(1.5px 1.5px at 210px 160px,#fff,transparent),radial-gradient(1px 1px at 70px 190px,#cfd8ff,transparent),radial-gradient(1px 1px at 260px 40px,#fff,transparent),radial-gradient(1.2px 1.2px at 160px 230px,#fff,transparent),
 linear-gradient(#01020a,#060c26 60%,#0d1638);background-size:auto,auto,280px 260px,280px 260px,280px 260px,280px 260px,280px 260px,280px 260px,auto}
#wrap{z-index:1}
#night{position:absolute;inset:0;z-index:1;pointer-events:none;opacity:0;transition:opacity .9s ease,--nx .5s ease,--ny .5s ease;
 background:radial-gradient(circle 1100px at var(--nx) var(--ny),rgba(1,3,14,0) 0,rgba(1,3,14,0) 80px,rgba(1,3,14,.6) 330px,rgba(1,3,14,.93) 1100px)}
#poster,#poster .nm,#plot,#grid .ab,.lab{transition:color .7s ease,border-color .7s ease,text-shadow .7s ease}
body.day #poster{color:#16171B}
body.day #poster .kick{color:#5B6B00}
body.day #poster :not(#panel *)[style*="color:#9A988F"],body.day .foot{color:#4D4C47!important}
body.day #poster :not(#panel *)[style*="color:#B9B7AE"],body.day .lede{color:#2F2E2A!important}
body.day #poster .nm{color:#16171B}
body.day #poster .g:hover .nm{color:#000}
body.day #poster .lab{text-shadow:0 0 4px #e6f2fb,0 0 4px #e6f2fb,0 0 8px #e6f2fb}
body.day #poster .rg{color:#4A4943!important}
body.day #poster [style*="color:#B79CFF"]:not(#panel *){color:#5B3FB8!important}
body.day #plot{border-color:#16171B}
body.day #grid .ab[style*="dashed"]{border-color:rgba(20,30,50,.22)!important}
'''
MOOD_JS = '''
const L3=['dawn','day','nightsky'].map($),night=$('night'),mpost=$('poster');let hov=null,moodI=-1;
const cl=v=>Math.max(0,Math.min(1,v));
function mood(){const i=hov!=null?hov:PIN;if(i===moodI)return;moodI=i;
  const m=i==null?0:(D[i][2]-5)/5,day=cl((m-.3)/.3),dawn=cl(m/.3)*(1-day),ns=cl(-m/.6);
  L3[0].style.opacity=dawn.toFixed(2);L3[1].style.opacity=day.toFixed(2);L3[2].style.opacity=ns.toFixed(2);
  night.style.opacity=(cl((-m-.15)/.75)*.95).toFixed(2);document.body.classList.toggle('day',day>=.5);
  if(i==null)return;const dot=document.querySelectorAll('#pts .g')[i],r=dot.getBoundingClientRect(),p=mpost.getBoundingClientRect(),k=p.width/1600;
  night.style.setProperty('--nx',((r.left-p.left)/k+60)+'px');night.style.setProperty('--ny',((r.top-p.top)/k)+'px')}
document.addEventListener('pointermove',e=>{const b=e.target.closest&&e.target.closest('#pts .g');const h=b?+b.dataset.i:null;if(h!==hov){hov=h;mood()}});
document.addEventListener('pointerleave',()=>{hov=null;mood()});
const _mp=paint;paint=function(){_mp();mood()};
'''

def build_page(name, title):
    missing = [r for r in re.findall(r"^\['([^']+)'", (ROOT / 'src' / f'{name}.html').read_text(), re.M) if r not in EXTRA[name]]
    assert not missing, (name, missing)
    src = (ROOT / 'src' / f'{name}.html').read_text()
    src = src.replace('<meta name="claude:search"', '<meta name="description"')
    src = src.replace('</style>', NAV_CSS + '</style>', 1)
    src = src.replace('<body>', '<body>\n' + nav(name), 1)
    src = src.replace('<script>\n{', '<script>\n{\nlet PIN=null;const EX=' + json.dumps(EXTRA[name], ensure_ascii=False) + ';', 1)
    for a, b in [("const pick=(e,clicked)=>{const b=e.target.closest('.g');if(!b)return;const i=+b.dataset.i;if(clicked&&!sound)soundOn();", "const pick=(e,clicked)=>{const b=e.target.closest('.g');if(!b)return;const i=+b.dataset.i;if(!clicked&&PIN!=null)return;if(clicked){if(PIN===i){PIN=null;paint();return}PIN=i}if(clicked&&!sound)soundOn();"),
                 ("else if(loop&&!e.target.closest('#panel'))stop()", "else if(loop&&PIN==null&&!e.target.closest('#panel'))stop()"),
                 ("if(!pts.contains(e.relatedTarget))stop()", "if(PIN==null&&!pts.contains(e.relatedTarget))stop()")]:
        assert src.count(a) == 1, (name, a)
        src = src.replace(a, b)
    # leave room for the nav when scaling the poster to the window
    src = src.replace('window.innerHeight/1200', '(window.innerHeight-52)/1200')
    # the page script is one {...} block: add the jump code inside it, before the closing brace
    i = src.rindex('}', 0, src.rindex('</script>'))
    loops = [r for r in EXTRA[name] if (ROOT / 'audio' / f'{slug(r)}.m4a').exists()]
    src = src[:i] + DRILL_JS + LOOP_JS % json.dumps(loops, ensure_ascii=False) + MOOD_JS + src[i:]
    src = src.replace('</style>', MOOD_CSS + '</style>', 1)
    assert src.count('<div id="poster">') == 1 and src.count('<div id="wrap">') == 1
    src = src.replace('<div id="wrap">', '<div id="sky"><div id="dawn"></div><div id="day"></div><div id="nightsky"></div></div>\n<div id="wrap">', 1)
    src = src.replace('<div id="poster">', '<div id="poster">\n<div id="night"></div>', 1)
    out = ROOT / name / 'index.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text(src)
    return read_data(src)


def mini_chart(fam, rows, x0, span):
    w, h = 360, 200
    dots = ''.join(
        f'<circle cx="{(r[1]-x0)/span*w:.1f}" cy="{(10-r[2])/10*h:.1f}" r="4.5" fill="{fam.get(r[3], "#999")}"/>' for r in rows)
    return (f'<svg viewBox="-8 -8 {w+16} {h+16}" aria-hidden="true"><rect x="-8" y="-8" width="{w+16}" height="{h+16}" fill="#141417" rx="8"/>'
            f'<line x1="0" y1="{h}" x2="{w}" y2="{h}" stroke="#2E2E33"/><line x1="0" y1="0" x2="0" y2="{h}" stroke="#2E2E33"/>{dots}</svg>')


def home(data):
    cards = ''
    for (name, title, blurb), (fam, rows, x0, span) in zip(PAGES, data):
        chips = ''.join(
            f'<a class="chip" href="{name}/#{slug(r[0])}" style="--c:{fam.get(r[3], "#999")}">{html.escape(r[0])}</a>'
            for r in sorted(rows, key=lambda r: r[1]))
        cards += f'''<section class="card">
  <a class="head" href="{name}/">{mini_chart(fam, rows, x0, span)}<div><h2>{html.escape(title)}</h2><p>{html.escape(blurb)}</p><span class="go">{len(rows)} genres · open the chart →</span></div></a>
  <div class="chips">{chips}</div>
</section>'''
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Light or dark? Field guides to music</title>
<meta name="description" content="Interactive charts of UK dance music, rock and hip hop: every genre plotted by tempo against how light or dark it feels, with where it came from, what it led to and a short generated loop.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:dark}}*{{box-sizing:border-box}}
body{{margin:0;background:#0E0E10;color:#F2F0EA;font-family:'Space Grotesk',system-ui,sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:64px 28px 80px}}
.kick{{font-size:14px;letter-spacing:.18em;text-transform:uppercase;color:#E3FF4A;font-weight:600}}
h1{{margin:12px 0;font-family:'Archivo Black',sans-serif;font-size:clamp(48px,8vw,84px);line-height:.95;text-transform:uppercase}}
.lede{{margin:0 0 48px;font-size:19px;line-height:1.5;color:#B9B7AE;max-width:760px}}
.card{{border:1px solid #26262B;border-radius:14px;padding:24px;margin-bottom:28px;background:#111114}}
.head{{display:grid;grid-template-columns:360px 1fr;gap:32px;align-items:center;color:inherit;text-decoration:none}}
.head svg{{width:100%;height:auto;display:block}}
.head:hover h2{{color:#E3FF4A}}
h2{{margin:0 0 8px;font-family:'Archivo Black',sans-serif;font-size:40px;text-transform:uppercase}}
.head p{{margin:0 0 16px;font-size:17px;color:#B9B7AE;line-height:1.45}}
.go{{font-weight:600;color:#E3FF4A}}
.chips{{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}}
.chip{{font-size:14px;color:#D8D6CE;text-decoration:none;border:1px solid #2E2E33;border-left:4px solid var(--c);border-radius:6px;padding:5px 10px}}
.chip:hover{{color:#0E0E10;background:var(--c);border-color:var(--c)}}
.foot{{color:#77756E;font-size:14px;margin-top:40px;line-height:1.5}}
@media (max-width:760px){{.head{{grid-template-columns:1fr}}}}
</style></head>
<body><main>
<div class="kick">Field guides to music</div>
<h1>Light or dark?</h1>
<p class="lede">Every genre plotted by tempo against how light or dark it feels. Open a chart, or jump straight to a genre to hear a short loop, see where it came from and what it led to.</p>
{cards}
<p class="foot">Loops are generated in your browser, not real records. Tempos and moods are a typical reading, not a rule. Best on a computer with headphones.</p>
</main></body></html>
'''


if __name__ == '__main__':
    data = [build_page(n, t) for n, t, _ in PAGES]
    (ROOT / 'index.html').write_text(home(data))
    (ROOT / '.nojekyll').write_text('')
    print('built', ', '.join(f'{n} ({len(d[1])})' for (n, _, _), d in zip(PAGES, data)))
