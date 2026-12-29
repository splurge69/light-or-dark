"""The current menu, tidied: explain light and dark, then one thing at a time. Writes concepts/menu-2/ from the built menu."""
import html, json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R))
import build
t = (R / 'menu' / 'index.html').read_text()
def sub(a, b, n=1, rx=False):
    global t
    c = len(re.findall(a, t, re.S)) if rx else t.count(a)
    assert c >= 1 and (n == 0 or c == n), (c, a[:80])
    t = re.sub(a, lambda m: b, t, flags=re.S) if rx else t.replace(a, b)
IX = json.JSONDecoder().raw_decode(t[t.index('const IX=') + 9:])[0]
light = {s[0]: s[2] for e in IX for s in e[3]}

# five moods over the shared 0 to 10 scale; the picks are well-known styles, checked against their real scores
MOODS = [('Joyful', 'Disco, ska', 8.5, 10, 'Disco|Ska|Motown|Britpop|Calypso|UK garage|Power pop|Lovers rock|Jump blues|French touch|Tropical house|Western swing'),
         ('Warm', 'Bossa nova, folk rock', 6.5, 8.5, 'Bossa nova|Folk rock|Chicago house|Indie pop|City pop|Amapiano|Garage rock|Italo disco|Balearic|Wall of Sound|Choro|Chillwave'),
         ('Wistful', 'Dream pop, cool jazz', 4.9, 6.5, 'Dream pop|Cool jazz|Indie folk|Synth-pop|Roots reggae|Deep house|Tropicália|Bedroom pop|Broken beat|MPB|Tech house|Reggaeton'),
         ('Brooding', 'Trip hop, shoegaze', 3.0, 4.9, 'Trip hop|Shoegaze|Alternative rock|Delta blues|Post-rock|Classic blues|Krautrock|Synthwave|Modern classical|Glitch|Proto-punk|Math rock'),
         ('Heavy', 'Grunge, doom metal', 0, 3.0, 'Grunge|Doom metal|Post-punk|Thrash metal|Dark ambient|Hardcore punk|Black metal|Nu metal|Death metal|Grindcore|Gqom|Free improvisation')]
picks = []
for n, eg, lo, hi, names in MOODS:
    ok = [x for x in names.split('|') if x in light and lo <= light[x] <= hi]
    print(n, len(ok), 'left out:', [(x, light.get(x)) for x in names.split('|') if x not in ok])
    assert len(ok) >= 9 and all(x.lower() in ' '.join(ok).lower() for x in eg.split(', '))
    picks.append(ok)
SHADE = ['#F3F1EB', '#BDB9AF', '#98948A', '#3B3A3A', '#050506']
cells = ''.join(f'<button type="button" class="md" aria-pressed="false" style="--b:{SHADE[i]};--c:{"#141416" if i < 3 else "#F3F1EB"}"><b>{n}</b><span>{eg}</span></button>' for i, (n, eg, *_) in enumerate(MOODS))

WHAT = {'Pop': 'Pop, easy listening, European song', 'Roots': 'Rock, indie, metal, punk, country, folk, blues', 'Dance': 'House, techno, trance, UK dance, ambient',
        'Groove': 'Soul, funk, disco, hip hop, reggae, R&B', 'World': 'Latin, African, Indian, Japanese and more', 'Concert': 'Jazz, classical, opera and musicals', 'Misc': 'Film and TV, video games, Christmas'}
tiles = ''.join(f'<a class="gt" href="#{s.lower()}" style="--g:{build.GROUP_COL[s]}"><b>{html.escape("Film, games and Christmas" if s == "Misc" else l)}</b><span>{html.escape(WHAT[s] if s != "Misc" else "Music made for something else")}</span><i>{len(g)} guides</i></a>'
                for l, s, g in build.MENU_GROUPS) + f'<a class="gt" href="#all-guides" style="--g:#F2F0EA"><b>Show me everything</b><span>Every guide on one page</span><i>{len(build.PAGES)} guides</i></a>'

sub('<nav class="jump".*?</nav>', '', rx=True)
sub(r'<section class="how" id="how".*?</section><button class="howo".*?</button>', '', rx=True)
sub(r"<script>\(\(\)=>\{const h=document.getElementById\('how'\).*?</script>", '', rx=True)
sub(r'<p class="lede">.*?</p>', f'''<p class="lede"><b>Light</b> music feels warm and joyful. <b>Dark</b> music feels heavy, tense or sad. Every style here has a place between the two, with real records to hear. <a href="../scale/">How it’s scored</a></p>
<h2 class="ask" id="sh">Already know what you like? Search</h2>
<div class="sr"><label class="srch"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg><input id="q" type="search" placeholder="Search an artist or genre" aria-label="Search an artist or genre" autocomplete="off" spellcheck="false"></label>
<span class="try">Try <button type="button">Radiohead</button><button type="button">Sade</button><button type="button">Afrobeat</button></span><a class="hj" href="../hearts/">{build.HEART_SVG}<span>Your hearts</span></a></div>''', rx=True)
sub('<p class="foot">', f'''<section class="moods" aria-labelledby="mh"><h2 class="ask" id="mh">Not sure where to start? Pick a mood</h2>
<div class="ends" aria-hidden="true"><span>Light</span><i></i><span>Dark</span></div><div class="mds">{cells}</div><div id="mp" hidden aria-live="polite"></div></section>
<p class="foot">''')
i = t.index('<div id="all">'); t = t[:i] + f'''<div id="all"><div class="br"><h2 class="ask" id="bh">Or browse by</h2><nav class="tabs" aria-label="Browse by"><a href="#genres">Genre</a><a href="#instruments">Instrument</a><a href="#charts">Chart</a></nav></div>
<div class="gts">{tiles}</div><div class="in" hidden><a href="#genres">← All genres</a></div>''' + t[i + len('<div id="all">'):]
sub('<section class="grp" id="players"><h3>Players<span>4 guides</span></h3>', '<section class="grp" id="instruments"><h3>Instruments<span>4 guides</span></h3>')
for a, b in (('Guitarists', 'Guitar'), ('Drummers', 'Drums'), ('Singers', 'Voice'), ('Bass players', 'Bass')): sub(f'<h2>{a}</h2>', f'<h2>{b}</h2>')
sub('<h3>Miscellaneous<span>', '<h3>Film, games and Christmas<span>')
sub("document.querySelector('.jump .hj');if(j)j.classList.toggle('has',H.length+A.length>0)", "document.querySelector('.hj'),n=H.length+A.length;if(j){j.classList.toggle('has',n>0);j.querySelector('span').textContent='Your hearts'+(n?' ('+n+')':'')}")

CSS = '''
main{padding-top:36px}.brand{margin:14px 0 12px}h1{font-size:clamp(32px,5.3vw,62px)}
.lede{max-width:780px;margin:0;font-size:18px}.lede b{color:#F2F0EA}.lede a{white-space:nowrap}
.cards .card h2{text-transform:uppercase}h2.ask{margin:30px 0 12px;font:400 19px/1.25 'Archivo Black',sans-serif;letter-spacing:0;text-transform:none}
.ends{display:flex;align-items:center;gap:12px;margin:0 0 8px;font-size:13px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:#9A988F}.ends i{flex:1;height:1px;background:#34343A}
.mds{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));border-radius:12px;box-shadow:0 0 0 1px #34343A}
.md{display:block;min-height:84px;border:0;padding:14px 16px;text-align:left;cursor:pointer;background:var(--b);color:var(--c);font-family:'Space Grotesk',sans-serif;transition:transform .15s}
.md:first-child{border-radius:12px 0 0 12px}.md:last-child{border-radius:0 12px 12px 0}
.md b{display:block;font:400 19px/1.2 'Archivo Black',sans-serif}.md span{display:block;margin-top:5px;font-size:14px;line-height:1.3}
.md:hover,.md[aria-pressed=true],.md:focus-visible{position:relative;z-index:1;outline:3px solid #E3FF4A;outline-offset:0}.md:hover{transform:translateY(-3px)}
#res{margin-top:24px}.sug[hidden]{display:none}.srch-on .moods{display:none}.moods h2.ask{margin-top:34px}#mp{padding:18px 0 4px}#mp .hd{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 16px;margin:0 0 12px;font-size:16px;color:#B9B7AE}#mp .hd b{color:#F2F0EA}
#mp button.mo{margin-left:auto;font:600 14px 'Space Grotesk',sans-serif;color:#E3FF4A;background:none;border:0;padding:6px 0;cursor:pointer}#mp button.mo:hover{text-decoration:underline}
#mp .hits{grid-template-columns:repeat(3,minmax(0,1fr))}
.sr{display:flex;align-items:center;gap:12px 18px;flex-wrap:wrap}.sr .srch{flex:1 1 340px;max-width:560px;min-height:50px;padding:0 18px}.sr .srch input{font-size:17px}
.try{color:#9A988F;font-size:15px}.try button{font:600 15px 'Space Grotesk',sans-serif;color:#F2F0EA;background:none;border:0;padding:8px 2px;margin-left:8px;cursor:pointer;text-decoration:underline;text-decoration-color:#55555C;text-underline-offset:4px}.try button:hover{text-decoration-color:currentColor}
.hj{margin-left:auto;display:flex;align-items:center;gap:8px;padding:8px 0;color:#F2F0EA;text-decoration:none;font-weight:600;font-size:15px}.hj svg{width:19px;height:19px;fill:none;stroke:#FF5A7A;stroke-width:2}.hj.has svg{fill:#FF5A7A}.hj:hover span{text-decoration:underline;text-underline-offset:4px}
.br{display:flex;align-items:center;flex-wrap:wrap;gap:10px 16px;margin:30px 0 14px}.br h2.ask{margin:0}.tabs{display:flex;gap:6px}
.tabs a{color:#F2F0EA;text-decoration:none;font-weight:600;font-size:15px;border:1px solid #34343A;border-radius:99px;padding:8px 16px}.tabs a:hover{border-color:#E3FF4A}.tabs a[aria-current]{background:#E3FF4A;border-color:#E3FF4A;color:#0E0E10}
.gts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}.gt{display:flex;flex-direction:column;min-height:118px;padding:14px 16px;border:1px solid #26262B;border-top:4px solid var(--g);border-radius:10px;background:#111114;color:#F2F0EA;text-decoration:none;transition:transform .15s,border-color .15s}
.gt:hover{transform:translateY(-3px);border-color:var(--g)}.gt b{font:400 17px/1.2 'Archivo Black',sans-serif}.gt span{margin:5px 0 10px;font-size:14px;line-height:1.35;color:#B9B7AE}.gt i{margin-top:auto;font-style:normal;font-size:13px;font-weight:600;color:#9A988F}
.gts[hidden],.grp[hidden],.in[hidden],#mp[hidden]{display:none}.in a{display:inline-block;color:#E3FF4A;font-weight:600;font-size:15px;text-decoration:none;padding:6px 0}.in a:hover{text-decoration:underline}.in+.grp,.grp{margin-top:12px}.every .grp{margin-top:28px}
html.light .lede b,html.light #mp .hd b{color:#141416}html.light .ends{color:#5E5B54}html.light .ends i{background:#CFCBBF}html.light .mds{box-shadow:0 0 0 1px #CFCBBF}
html.light .md:hover,html.light .md[aria-pressed=true]{outline-color:#8FA600}html.light #mp .hd,html.light .gt span{color:#4A4842}html.light #mp button.mo,html.light .in a{color:#5A6A00}
html.light .try,html.light .gt i{color:#5E5B54}html.light .try button,html.light .hj{color:#141416}html.light .hj svg{stroke:#D8213F}html.light .hj.has svg{fill:#D8213F}
html.light .tabs a{color:#141416;border-color:#CFCBBF;background:#FBFAF6}html.light .tabs a[aria-current]{background:#141416;border-color:#141416;color:#F3F1EA}
html.light .gt{background:#FFF;color:#141416;border-color:#D8D4C9;border-top-color:var(--g)}html.light .gt[href="#all-guides"]{--g:#141416!important}
@media(max-width:900px){.gts{grid-template-columns:repeat(2,minmax(0,1fr))}#mp .hits{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:760px){.md{min-height:62px;padding:10px 6px;text-align:center}.md b{font-size:clamp(11px,2.95vw,16px)}.md span{display:none}}
@media(max-width:600px){main{padding-top:26px}main>.lede{display:block;font-size:16px}h1{font-size:clamp(28px,8.6vw,40px)}h2.ask{font-size:17px;margin:24px 0 10px}.sr .srch{flex-basis:100%;max-width:none}.try button:last-child{display:none}.br{margin:24px 0 12px}.tabs a{padding:8px 13px}
.gts{gap:10px}.gt{padding:12px;min-height:112px}.gt b{font-size:15px}.gt span{font-size:13px}#mp .hits{grid-template-columns:1fr 1fr;gap:8px}#mp .hit{padding:10px}#mp .hit .at:last-child{display:none}}
'''
sub('</style></head>', CSS + '</style></head>')
JS = '''
/* pick a mood: six well-known styles at that point on the scale, six more on request */
{const M=__M__,mp=document.getElementById('mp'),ms=[...document.querySelectorAll('.md')],at={};let on=-1;
const sty=n=>{for(const e of IX){const s=e[3].find(x=>x[0]===n);if(s)return[e,s]}};
const show=()=>{const l=M[on].s,o=at[on]||0,hs=el('div','hits'),hd=el('p','hd'),t=el('span');t.append(el('b',null,M[on].n),' sounds like this. Tap one to hear it.');hd.append(t);
  if(l.length>6){const b=el('button','mo','Show me others');b.type='button';b.onclick=()=>{at[on]=(o+6)%l.length;show()};hd.append(b)}
  for(let k=0;k<Math.min(6,l.length);k++){const[e,s]=sty(l[(o+k)%l.length]);hs.append(tile(e[0],s,s[4].slice(0,2).join(', '),null))}
  mp.textContent='';mp.append(hd,hs);mp.hidden=false;sync();const b=mp.getBoundingClientRect();if(b.bottom>innerHeight)scrollBy({top:Math.min(b.bottom-innerHeight+24,document.querySelector('.moods').getBoundingClientRect().top-16),behavior:'smooth'})};
ms.forEach((b,i)=>b.addEventListener('click',()=>{on=on===i?-1:i;ms.forEach((x,k)=>x.setAttribute('aria-pressed',k===on));if(on<0){mp.hidden=true;return}if(q.value){q.value='';draw()}show()}));
q.addEventListener('input',()=>{if(on>=0&&q.value.trim()){on=-1;ms.forEach(x=>x.setAttribute('aria-pressed',false));mp.hidden=true}});
document.querySelectorAll('.try button').forEach(b=>b.addEventListener('click',()=>{q.value=b.textContent;q.dispatchEvent(new Event('input',{bubbles:true}))}));
/* browse: one set at a time, and the address remembers it so Back works */
const G=[...document.querySelectorAll('#all .grp')],gts=document.querySelector('.gts'),inn=document.querySelector('.in'),tabs=[...document.querySelectorAll('.tabs a')];
const view=jump=>{let h=location.hash.slice(1);if(h==='players')h='instruments';const g=G.find(x=>x.id===h),ev=h==='all-guides',own=g&&(h==='instruments'||h==='charts');
  gts.hidden=!!(g||ev);inn.hidden=!(ev||g&&!own);G.forEach(x=>x.hidden=!(x===g||ev&&x.id!=='instruments'&&x.id!=='charts'));all.classList.toggle('every',ev);
  tabs.forEach(a=>{const k=a.hash.slice(1);(k===(own?h:'genres'))?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')});
  if(jump){const r=document.querySelector('.br').getBoundingClientRect();if(r.top<0||r.top>innerHeight*.55)scrollTo({top:r.top+scrollY-20})}};
G.forEach(x=>x.dataset.id=x.id);addEventListener('hashchange',()=>view(true));view(false);
/* the groups are shown here, not scrolled to */
document.addEventListener('click',e=>{const a=e.target.closest('#all a[href^="#"]');if(!a||e.metaKey||e.ctrlKey)return;e.preventDefault();history.pushState(null,'',location.pathname+a.hash);view(true)});addEventListener('popstate',()=>view(false));sync()}
'''.replace('__M__', json.dumps([{'n': m[0], 's': p} for m, p in zip(MOODS, picks)], ensure_ascii=False))
sub("const q0=new URLSearchParams(location.search).get('q')", JS + "const q0=new URLSearchParams(location.search).get('q')")
t = t.replace('href="../', 'href="/').replace('up="../"', 'up="/"')
sub(r'<link rel="canonical"[^>]*>', '<meta name="robots" content="noindex">', rx=True)
(R / 'concepts' / 'menu-2' / 'index.html').write_text(t)
