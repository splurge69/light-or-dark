#!/usr/bin/env python3
"""Build the site: src/<page>.html -> <page>/index.html with the shared nav, plus the home page.
Run: python3 build.py"""
from themes import theme, HOME_FONTS, HOME_CSS
import menu_art
import hashlib, json, math, re, pathlib, html

ROOT = pathlib.Path(__file__).parent
PAGES = [
    ('flamenco', 'Flamenco and Iberia', 'An interactive infographic of flamenco and the music of Spain and Portugal, from tonás, seguiriya, soleá and saeta to alegrías, bulerías, sevillanas, Paco de Lucía’s guitar, Camarón, rumba, rock andaluz, the Movida, jota, sardana, trikitixa, fado de Coimbra and Rosalía’s flamenco urbano, plotted by tempo and light or dark, with real records from Deezer.'),
    ('andes', 'Andes and Southern Cone', 'An interactive field guide to the music of the Andes and the Southern Cone, from tango, milonga, candombe, murga, chacarera, zamba, chamamé, guarania and cueca to huayno, marinera, vals criollo, landó, festejo, sikuri, morenada, caporal, tinku, pasillo, nueva canción, rock nacional, cuarteto, chicha, cumbia villera and Andean electronica, plotted by tempo and light or dark, with real records from Deezer.'),
    ('eastasia', 'China and Korea', 'An interactive infographic of the music of China and Korea, from guqin, pipa, Jiangnan sizhu, Kunqu, Peking opera, Korean court music, sanjo and pansori to shidaiqu, Hokkien pop, trot, Cantopop, Mandopop, Cui Jian’s Chinese rock, Seo Taiji, K-pop, gufeng and Chinese hip hop, plotted by tempo and light or dark, with real records from Deezer.'),
    ('prog', 'Prog and psychedelia', 'An interactive infographic of prog and psychedelia, from freakbeat, garage psych, raga rock, the San Francisco sound and acid rock to symphonic prog, the Canterbury scene, krautrock, zeuhl, Rock in Opposition, Rock progressivo italiano, Anatolian rock, Zamrock, neo-prog, jam bands, stoner rock and the psych revival, plotted by tempo and light or dark, with real records from Deezer.'),
    ('goth', 'Goth, darkwave and industrial', 'An interactive field guide to goth, darkwave and industrial, from post-punk, gothic rock, deathrock, the Batcave, positive punk, ethereal wave, coldwave, darkwave, minimal wave, Throbbing Gristle’s industrial, power electronics, EBM, electro-industrial, Neue Deutsche Todeskunst, industrial metal, Neue Deutsche Härte, aggrotech and futurepop to neofolk, dark cabaret, witch house and the darkwave revival, plotted by tempo and light or dark, with real records from Deezer.'),
    ('punk', 'Punk and hardcore', 'An interactive infographic of punk and hardcore, from proto-punk, the New York Dolls and CBGB to the Sex Pistols, Oi!, Crass and anarcho-punk, UK82, d-beat and crust, Black Flag, Minor Threat and straight edge, New York hardcore, Japanese and Brazilian hardcore, skate punk, riot grrrl, emo, screamo, pop punk, easycore and IDLES, plotted by tempo and light or dark, with real records from Deezer.'),
    ('caribbean', 'Caribbean', 'An interactive field guide to Caribbean music, from calypso, steelband, parang, chutney, soca, chutney soca, rapso and kaseko to biguine, kompa, mini-jazz, gwoka, zouk, zouk love, mizik rasin, cadence-lypso, bouyon, junkanoo, punta rock, power soca, groovy soca, jab jab and dennery segment, plotted by tempo and light or dark, with real records from Deezer.'),
    ('funk', 'Funk', 'An interactive field guide to funk worldwide, from James Brown, New Orleans funk, Memphis funk, Sly Stone, P-Funk, Tower of Power, Ohio funk, disco-funk, go-go, boogie, the Minneapolis sound and G-funk to Ethio-funk, Ghanaian Afro-funk, Black Rio, Bollywood funk, Japanese funk, acid jazz, Daptone, Vulfpeck and future funk, plotted by tempo and light or dark, with real records from Deezer.'),
    ('rnb', 'Modern R&B', 'An interactive field guide to modern R&B worldwide, from new jack swing, hip hop soul, R&B girl groups, slow jams and neo-soul to Timbaland’s futuristic R&B, crunk&B, UK R&B, 2-step, alternative R&B, trap soul, Afro-R&B, alté, J-R&B, K-R&B and private school amapiano, plotted by tempo and light or dark, with real records from Deezer.'),
    ('techno', 'Techno', 'Techno worldwide from electro, Detroit techno, Chicago acid and Underground Resistance to bleep, Tresor, dub techno, Birmingham techno, acid techno, minimal, schranz, Berlin techno, hypnotic, industrial, peak-time, melodic, Afro tech, Georgian and hard techno, plotted by tempo and light or dark, with real records from Deezer.'),
    ('eurosong', 'European song', 'An interactive infographic of European popular song, from music hall, bal-musette, chanson réaliste, Weimar cabaret and canzone napoletana to fado, copla, Sanremo, cantautori, nova cançó, Schlager, levenslied, Swedish visa, dansband, Finnish tango and Eurovision, plotted by tempo and light or dark, with real records from Deezer.'),
    ('lounge', 'Easy listening and lounge', 'An interactive field guide to easy listening and lounge, from British light music, mood music, Mantovani, exotica, space age pop, bachelor pad, Bert Kaempfert, the Tijuana Brass, Hammond lounge, library music, middle of the road, soft rock and smooth jazz to the lounge revival, tiki revival, Café del Mar chill, nu-lounge, hotel lounge and vaporwave, plotted by tempo and light or dark, with real records from Deezer.'),
    ('opera', 'Opera and musical theatre', 'An interactive infographic of opera and musical theatre, from Monteverdi, opera seria, The Beggar’s Opera, Singspiel and bel canto to grand opera, Wagner’s music drama, verismo, operetta, Gilbert and Sullivan, zarzuela, Peking and Cantonese opera, Show Boat, West Side Story, rock opera, the megamusical, Philip Glass and Hamilton, plotted by tempo and light or dark, with real records from Deezer.'),
    ('trance', 'Trance and hard dance', 'An interactive infographic of trance and hard dance worldwide, from Frankfurt trance, acid trance, uplifting trance and Eurotrance to Goa, full-on and dark psytrance, hard house, makina, jumpstyle, hardstyle, rawstyle, gabber, happy hardcore, UK hardcore, frenchcore, terrorcore and speedcore, plotted by tempo and light or dark, with real records from Deezer.'),
    ('dance', 'UK dance', 'From acid house to the jungle revival: the story of British club music.'),
    ('rock', 'Rock', 'From doom metal to surf rock: rock and its children, worldwide.'),
    ('hiphop', 'Hip hop', 'From Memphis rap to Miami bass: old school to drill.'),
    ('soul', 'Soul, funk and disco', 'From doo-wop to neo-soul: Motown, P-Funk, Studio 54 and Northern soul.'),
    ('jazz', 'Jazz', 'From ragtime to the London scene: 55 styles, from swing and bebop to Blue Note, the avant-garde and fusion.'),
    ('reggae', 'Reggae', 'From mento and ska to roots, dub, lovers rock and dancehall, in Jamaica and Britain. Real records only.'),
    ('country', 'Country and folk', 'From old-time string bands and mountain ballads to bluegrass, outlaw country, the British folk revival and indie folk. Real records only.'),
    ('classical', 'Classical', 'From Gregorian chant to modern classical: Baroque, Romantic, minimalism and more, laid out by year. Real recordings only.'),
    ('electronic', 'Electronic', 'Electronic music worldwide: Kraftwerk to Chicago house, Detroit techno, trance, ambient, EDM, amapiano and hyperpop. Real records only.'),
    ('latin', 'Latin', 'Latin American music: son, mambo and salsa to samba, bossa nova, tango, cumbia, reggaeton and corridos tumbados. Real records only.'),
    ('pop', 'Pop', 'Pop worldwide: Tin Pan Alley and girl groups to yacht rock, ABBA, Kate Bush, Madonna, boy bands, Cantopop, Britney, K-pop, J-pop, the X Factor and Billie Eilish. Real records only.'),
    ('blues', 'Blues and gospel', 'The blues and gospel: spirituals, the Delta and Chicago blues, Mahalia Jackson, soul blues, sacred steel and Kirk Franklin. Real records only.'),
    ('african', 'African music', 'African music: palm-wine and highlife, Congolese rumba, Fela Kuti’s Afrobeat, mbaqanga, soukous, desert blues, raï and Afrobeats. Real records only.'),
    ('indian', 'Indian and South Asian', 'Indian and South Asian music: dhrupad, qawwali and ghazal, Bollywood from Lata Mangeshkar to Arijit Singh, A. R. Rahman, UK bhangra and Punjabi rap. Real records only.'),
    ('seasia', 'South East Asian', 'South East Asian music: gamelan, pinpeat and kulintang, kroncong, luk thung and mor lam, Cambodian rock, dangdut, Vietnamese bolero, the Manila sound, OPM and P-pop. Real records only.'),
    ('mideast', 'Middle Eastern', 'Middle Eastern music: Sufi ney, Ottoman and Persian classical, Umm Kulthum and Fairuz, Arabesk, Anatolian rock, Googoosh, Amr Diab, Mizrahi, Arabic rap and mahraganat. Real records only.'),
    ('japan', 'Japanese music', 'Japanese music: gagaku and shakuhachi, min’yō, Tsugaru shamisen and taiko, enka and kayōkyoku, Group Sounds, city pop, Yellow Magic Orchestra, idols, visual kei, Shibuya-kei, Japanoise, anime songs, Vocaloid, BABYMETAL and YOASOBI. Real records, plotted by tempo against how light or dark they feel.'),
    ('brazil', 'Brazilian music', 'Brazilian music: capoeira, maracatu and choro, early samba and baião, bossa nova, Jovem Guarda, tropicália, Clube da Esquina, Tim Maia, pagode, axé, BRock, Sepultura, manguebeat, funk carioca, sertanejo, tecnobrega, Anitta and piseiro. Real records, plotted by tempo against how light or dark they feel.'),
    ('celtic', 'Celtic and British folk', 'Celtic and British folk: sean-nós singing, pibroch and the Celtic harp, Child ballads, bothy ballads and sea shanties, céilí bands and Jimmy Shand, the folk clubs, the Dubliners, the Chieftains and Planxty, Fairport Convention, Alan Stivell, Runrig, Enya, Riverdance, acid croft, Bellowhead and Lankum, plotted by tempo and light or dark.'),
    ('indie', 'Indie and alternative', 'Indie and alternative: garage rock, the Velvet Underground, krautrock and Big Star, post-punk, goth, R.E.M. and the Smiths, Sonic Youth, the Pixies, the Jesus and Mary Chain, C86, grebo, shoegaze, grunge, riot grrrl, slowcore, Pavement, post-rock, Britpop, midwest emo, the Strokes, LCD Soundsystem, Arctic Monkeys, MGMT, Phoebe Bridgers, Clairo and black midi, plotted by tempo and light or dark.'),
    ('pacific', 'Pacific and Oceania', 'Music from the Pacific and Oceania: Yolŋu song cycles, hula and kapa haka, Solomon panpipes and PNG string bands, slack key, the steel guitar and exotica, Iz and Jawaiian, Slim Dusty, AC/DC and the Saints, Nick Cave, Yothu Yindi, Kylie, Split Enz, the Dunedin sound, Herbs, Fat Freddy’s Drop, Tame Impala, OneFour and Lorde, plotted by tempo and light or dark.'),
    ('balkans', 'Balkans and Eastern Europe', 'Music from the Balkans and Eastern Europe: Byzantine chant, Bulgarian voices, rebetiko and laïko, sevdalinka, doina, klezmer, Roma lăutari, čoček and Balkan brass, turbo-folk, chalga, manele and disco polo, Soviet estrada, bard songs, Kino and Siberian punk, Yugoslav rock and novi val, and doomer post-punk, plotted by tempo and light or dark, with real records from Deezer.'),
    ('film', 'Film and TV scores', 'Film and TV scores: silent film accompaniment, golden-age Hollywood, movie musicals and Disney, film noir, Bernard Herrmann, jazz scores, Bond and spy films, Morricone and spaghetti westerns, giallo, library music, John Williams, synth scores and John Carpenter, Hans Zimmer and trailer music, anime, Korean thrillers, prestige TV and ambient dread, plotted by tempo and light or dark, with real records from Deezer.'),
    ('house', 'House worldwide', 'House music around the world: Chicago house, jackin’ and acid house, New York garage, diva, Latin, tribal and soulful house, hip house, Baltimore and Jersey club, Italo house, Balearic, progressive and hard house, UK garage and speed garage, French touch, microhouse, electro and big room house, Afro house, kwaito, gqom and amapiano, deep house, lo-fi, melodic, organic and slap house, plotted by tempo and light or dark, with real records from Deezer.'),
    ('ambient', 'Ambient and experimental', 'Ambient and experimental music: Satie and Futurist noise, musique concrète, drone and minimalism, Eno, industrial, Japanoise, chill-out, IDM, glitch, hauntology and lo-fi beats. Real records only.'),
    ('videogame', 'Video game music', 'Video game music: arcade bleeps, NES chiptune, the C64 SID and Mega Drive FM, JRPG orchestras, Out Run, Streets of Rage, WipEout, Silent Hill, Halo, Persona, Minecraft and Undertale. Real records only.'),
    ('christmas', 'Christmas music', 'Christmas music: plainchant and medieval carols, Bach and Silent Night, King’s College, Bing Crosby, the Wall of Sound, Slade, the Pogues, Wham! and Mariah Carey. Real records only.'),
    ('metal', 'Metal', 'Metal from Black Sabbath and Iron Maiden to thrash, death metal, Norwegian black metal, funeral doom, nu metal, djent and BABYMETAL. Real records only.'),
]
# guides that play only real records: no generated loops, no switch, no Sound button
# every guide plays only real records now; the generated loops (LOOP_JS, audio/) are kept but hidden
REC_ONLY = {n for n, _, _ in PAGES}
COLOURS = ['#FFB547', '#FF6FA8', '#5CD3FF', '#B79CFF', '#E3FF4A', '#FF9A4D']


def slug(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower().replace('’', '')).strip('-')


SHARED = json.loads((pathlib.Path(__file__).parent / 'src' / 'shared.json').read_text())
# one home guide for every style that sits in more than one guide: search lists it once, in its home, and a heart on any copy is the same heart.
# rule: the most specific place first (a regional guide), then the genre family, then the broad umbrellas; HOME_FIX corrects the misfits
HOME_ORDER = '''brazil andes flamenco caribbean latin african indian seasia mideast japan eastasia pacific balkans celtic eurosong dance
metal goth punk prog techno trance house hiphop reggae rnb funk soul jazz blues country opera classical
rock electronic ambient pop lounge film videogame christmas indie'''.split()
HOME_FIX = {'Acid house': 'house', 'Disco': 'soul', 'Cosmic disco': 'soul', 'Hi-NRG': 'soul', 'Northern soul': 'soul', 'Trance': 'trance', 'Makina': 'trance',
            'Goa trance': 'trance', 'Electropop': 'electronic', 'Italo disco': 'electronic', 'Dark ambient': 'ambient', 'Aussie hip hop': 'hiphop', 'Pub rock': 'rock',
            'Exotica': 'lounge', 'Easy listening': 'lounge', 'Filmi': 'film', 'Classic blues': 'blues', 'Jump blues': 'blues', 'Boogie-woogie': 'blues',
            'Blues rock': 'rock', 'Rock and roll': 'rock', 'Southern rock': 'rock', 'Funk rock': 'rock', 'Stoner rock': 'rock', 'Post-punk': 'rock',
            'Kizomba': 'african', 'Mahraganat': 'mideast', 'Western swing': 'country'}
_occ = {}
for _n, _, _ in PAGES:
    for _m in re.findall(r"^\['([^']+)'", (ROOT / 'src' / f'{_n}.html').read_text(), re.M): _occ.setdefault(_m, []).append(_n)
assert sorted(HOME_ORDER) == sorted(n for n, _, _ in PAGES), 'every guide needs a place in HOME_ORDER'
HOME = {k: HOME_FIX.get(k) or min(v, key=HOME_ORDER.index) for k, v in _occ.items() if len(v) > 1}
assert all(HOME[k] in _occ[k] for k in HOME) and set(HOME_FIX) <= set(HOME), 'HOME_FIX names a style or guide that does not match'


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
    m = re.search(r'X=b=>Math\.round\(\(b-(\d+)\)/(\d+)\*W\)', src)  # a warped axis (house) has no single domain
    x0, span = map(float, m.groups()) if m else (None, None)
    return fam, rows, x0, span


# the logo: a half-light, half-dark moon wearing headphones
MARK_BODY = ('<path d="M11 33a21 21 0 0 1 42 0" fill="none" stroke="#F3F1EB" stroke-width="3.5" stroke-linecap="round"/>'
             '<rect x="7" y="28" width="7.5" height="14" rx="3.75" fill="#F3F1EB"/><rect x="49.5" y="28" width="7.5" height="14" rx="3.75" fill="#F3F1EB"/>'
             '<circle cx="32" cy="35" r="17" fill="#0D0D0F" stroke="#F3F1EB" stroke-width="3.5"/><path d="M32 18a17 17 0 0 0 0 34z" fill="#F3F1EB"/>')
MARK = f'<svg class="lg" viewBox="5 9.5 54 46" aria-hidden="true">{MARK_BODY}</svg>'
FAVICON = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0E0E10"/><g transform="translate(32 33) scale(1.12) translate(-32 -32.5)">{MARK_BODY}</g></svg>\n'
(ROOT / 'favicon.svg').write_text(FAVICON)


# long guide names get a short nav label on narrow screens
SHORT = {'soul': 'Soul'}


def label(p, t):
    return f'<span class="lf">{html.escape(t)}</span><span class="ls">{html.escape(SHORT[p])}</span>' if p in SHORT else html.escape(t)


# the top bar groups the guides into short menus; the current guide shows beside its group
GROUPS = [('Dance and electronic', 'Dance', ['dance', 'electronic', 'house', 'ambient', 'trance', 'techno']),
          ('Rock and roots', 'Roots', ['rock', 'indie', 'metal', 'country', 'celtic', 'blues', 'punk', 'goth', 'prog']),
          ('Groove', 'Groove', ['soul', 'hiphop', 'reggae', 'rnb', 'funk', 'caribbean']),
          ('World', 'World', ['latin', 'african', 'indian', 'seasia', 'mideast', 'japan', 'brazil', 'pacific', 'balkans', 'eastasia', 'andes', 'flamenco']),
          ('Concert hall', 'Concert', ['jazz', 'classical', 'opera']),
          ('Pop', 'Pop', ['pop', 'lounge', 'eurosong']),
          ('Film, games and Christmas', 'Misc', ['film', 'videogame', 'christmas'])]
# the menu lists Pop first, then Rock and roots, then the rest in nav order (George, 19 Dec)
MENU_GROUPS = sorted(GROUPS, key=lambda g: {'Pop': 0, 'Roots': 1}.get(g[1], 2))
# Film, games and Christmas (Misc in the code) is music made for a purpose rather than a genre family:
# it keeps its guides and menu place but stays out of the style-level charts (map, fusion, light/time chart)
CHART_GROUPS = [g for g in GROUPS if g[1] != 'Misc']
CHART_GUIDES = {n for _, _, gs in CHART_GROUPS for n in gs}
# the cross-guide charts, in the top bar's last menu
CHARTS = [('chart', 'Every genre on one chart'), ('map', 'Where every style was born'), ('fusion', 'Where styles fuse'), ('scale', 'How light and dark are scored')]
NAV_JS = """<script>window.INK=c=>{const m=(c||'').match(/[\\d.]+/g);if(!m)return'rgb(242,240,234)';const a=m[3]==null?1:+m[3],L=(.2126*m[0]+.7152*m[1]+.0722*m[2])/255;return a<.3||L<.55?'rgb(242,240,234)':'rgb(20,20,20)'};(()=>{const N=document.getElementById('site'),gs=[...N.querySelectorAll('.grp')];
const shut=g=>{g.classList.remove('open');g.querySelector('.gb').setAttribute('aria-expanded','false')};
gs.forEach(g=>g.querySelector('.gb').addEventListener('click',e=>{e.preventDefault();const o=!g.classList.contains('open');gs.forEach(shut);if(o){g.classList.add('open');e.currentTarget.setAttribute('aria-expanded','true')}}));
document.addEventListener('click',e=>{if(!e.target.closest('#site .grp'))gs.forEach(shut)});
document.addEventListener('keydown',e=>{if(e.key==='Escape')gs.forEach(shut)});
const B=N.querySelector('.burger');if(B){{const hc=INK(getComputedStyle(N).backgroundColor);B.style.color=hc;const H=N.querySelector('.here');if(H)H.style.color=hc}const set=o=>{N.classList.toggle('nav-open',o);B.setAttribute('aria-expanded',String(o));if(o){const c=N.querySelector('.tabs .gb.on');gs.forEach(shut);if(c){c.parentNode.classList.add('open');c.setAttribute('aria-expanded','true')}}};
  B.addEventListener('click',e=>{e.stopPropagation();set(!N.classList.contains('nav-open'))});
  document.addEventListener('click',e=>{if(!e.target.closest('#site'))set(false)});document.addEventListener('keydown',e=>{if(e.key==='Escape')set(false)})}
addEventListener('load',()=>{const T=N.querySelector('.tabs'),on=T&&T.querySelector('.gb.on,.solo.on');if(on&&T.scrollWidth>T.clientWidth)T.scrollLeft=Math.max(0,on.getBoundingClientRect().right-T.getBoundingClientRect().right+40)});})();</script>"""


HEART_SVG = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M12 20.5s-7.3-4.5-9.3-9C1.3 8.2 3.3 4.5 6.9 4.5c2.1 0 3.7 1.2 5.1 3 1.4-1.8 3-3 5.1-3 3.6 0 5.6 3.7 4.2 7-2 4.5-9.3 9-9.3 9z"/></svg>'
HEART_LINK = f'<a class="hl" href="../hearts/" aria-label="Favourite artists and genres" title="Favourite artists and genres">{HEART_SVG}</a>'
HEART_NAV_JS = """<script>(()=>{const L=document.querySelector('#site .hl');if(!L)return;const f=()=>{let n=0;try{n=(JSON.parse(localStorage.getItem('lod-hearts'))||[]).length+(JSON.parse(localStorage.getItem('lod-artists'))||[]).length}catch(e){}L.classList.toggle('has',n>0)};f();addEventListener('lod-hearts',f);addEventListener('storage',f)})()</script>"""
def nav(current):
    names = {p: t for p, t, _ in PAGES}
    assert sorted(p for _, _, ps in GROUPS for p in ps) == sorted(names), 'every guide needs a nav group'
    out = ''
    for full, short, ps in GROUPS:
        on = current in ps
        if current in dict(CHARTS): on = False
        items = ''.join(f'<a href="../{p}/"{" class=on" if p == current else ""}>{html.escape(names[p])}</a>' for p in ps)
        cur = f'<span class="cur">{html.escape(names[current])}</span>' if on else ''
        if len(ps) == 1:
            out += f'<a class="solo{" on" if on else ""}" href="../{ps[0]}/">{html.escape(full)}</a>'
            continue
        out += (f'<div class="grp"><a class="gb{" on" if on else ""}" href="../{ps[0]}/" aria-haspopup="true" aria-expanded="false">'
                f'<span class="lf">{html.escape(full)}</span><span class="ls">{dict(Misc="Film", Roots="Rock").get(short, short)}</span>{cur}</a><div class="gm">{items}</div></div>')
    inst = ''.join(f'<a href="../{p}/">{t}</a>' for p, t, _ in PLAYERS)
    out += (f'<div class="grp"><a class="gb" href="../menu/#instruments" aria-haspopup="true" aria-expanded="false">'
            f'<span class="lf">Instruments</span><span class="ls">Instruments</span></a><div class="gm">{inst}</div></div>')
    cn = dict(CHARTS)
    charts = ''.join(f'<a href="../{u}/"{" class=on" if u == current else ""}>{t}</a>' for u, t in CHARTS)
    out += (f'<div class="grp"><a class="gb{" on" if current in cn else ""}" href="../chart/" aria-haspopup="true" aria-expanded="false">'
            f'<span class="lf">Charts</span><span class="ls">Charts</span></a><div class="gm">{charts}</div></div>')
    here = names.get(current) or cn.get(current, '')
    burger = ('<button class="burger" type="button" aria-label="All guides" aria-expanded="false" aria-controls="site-tabs">'
              '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>')
    return f'''<nav id="site"><a class="home" href="../menu/" aria-label="Light or dark? All the guides">{MARK}<span>Light or dark?</span></a><span class="here">{html.escape(here)}</span><div class="tabs" id="site-tabs">{out}</div>{HEART_LINK}{burger}</nav>''' + NAV_JS + HEART_NAV_JS


NAV_CSS = '''
#site .key{margin-left:auto;display:flex;align-items:center;gap:9px;color:#9A988F;font-size:13px;white-space:nowrap}
#site .key i{width:9px;height:9px;border-radius:50%;background:#55534D;outline:1.5px dashed #9A988F;outline-offset:3px}
#site .key+.jump{margin-left:0}
@media(max-width:820px){#site .key{display:none}#site .key+.jump{margin-left:auto}}
#site{position:fixed;top:0;left:0;right:0;height:52px;z-index:50;display:flex;align-items:center;gap:28px;padding:0 24px;background:rgba(14,14,16,.94);border-bottom:1px solid #26262B;backdrop-filter:blur(6px);font-family:'Space Grotesk',system-ui,sans-serif}
#site a{color:#9A988F;text-decoration:none;font-weight:600;font-size:15px}
#site a{white-space:nowrap}#site .ls{display:none}
/* nine items: the bar gives up the current guide's name, then the long group names, then the arrows, as the window narrows */
@media(max-width:1700px){#site .gb .cur{display:none}#site .tabs{gap:16px}#site{gap:22px!important}}
@media(max-width:1490px){#site .lf{display:none}#site .ls{display:inline}#site .tabs{gap:20px}}
@media(min-width:761px) and (max-width:1160px){#site .tabs{gap:13px!important}#site{gap:14px!important;padding:0 14px!important}}
@media(min-width:761px) and (max-width:1040px){#site .home span{display:none}}
@media(min-width:761px) and (max-width:900px){#site .tabs{gap:12px!important}#site .gb::after{display:none}#site .gb{font-size:14px!important}}
#site a:hover,#site a.on{color:#F2F0EA}
#site a.on{box-shadow:inset 0 -2px 0 #E3FF4A;padding-bottom:4px}
#site .home{font-family:'Archivo Black',sans-serif;text-transform:uppercase;color:#E3FF4A;letter-spacing:.02em;display:inline-flex;align-items:center;gap:8px}
#site .lg{width:30px;height:auto;flex:none;display:block}
#site .tabs{display:flex;gap:22px}
#site .grp{position:relative}
#site .gb{display:inline-flex;align-items:center;gap:7px}
#site .gb .cur{font-weight:500;opacity:.75}
#site .gb .cur::before{content:'· ';opacity:.6}
#site .gb::after{content:'';width:5px;height:5px;margin-left:1px;border-right:1.5px solid currentColor;border-bottom:1.5px solid currentColor;transform:translateY(-2px) rotate(45deg);opacity:.6}
#site .gm{position:absolute;top:calc(100% + 16px);left:-12px;min-width:210px;display:none;flex-direction:column;gap:2px;padding:8px;background:#17171A;border:1px solid #303036;border-radius:10px;box-shadow:0 14px 34px rgba(0,0,0,.45);z-index:60}
#site .gm::before{content:'';position:absolute;left:0;right:0;top:-18px;height:18px}
#site .gm a{padding:9px 12px;border-radius:6px;box-shadow:none!important;font-size:15px}
#site .gm a:hover{background:rgba(255,255,255,.06)}
#site .gm a.on{background:rgba(255,255,255,.09)}
#site .grp.open .gm{display:flex}
@media(max-width:760px){#site .tabs{flex:1 1 auto;min-width:0;overflow-x:auto;scrollbar-width:none;-webkit-mask:linear-gradient(90deg,#000 88%,transparent);mask:linear-gradient(90deg,#000 88%,transparent);padding-right:18px}#site .tabs::-webkit-scrollbar{display:none}#site .home,#site .cog{flex:none}}
@media(hover:hover) and (min-width:761px){#site .grp:hover .gm{display:flex}}
@media(max-width:400px){#site{gap:9px!important;padding:0 10px!important}#site .tabs{gap:11px!important}#site .gb::after{display:none}#site .lg{width:28px!important}#site a{font-size:14px!important}}
@media(max-width:340px){#site{gap:7px!important;padding:0 8px!important}#site .tabs{gap:8px!important}#site .lg{width:24px!important}#site a{font-size:13px!important}}
@media(max-width:760px){#site .gm{position:fixed;top:56px;left:10px;right:10px;min-width:0}#site .gm::before{display:none}#site .gm a{font-size:16px;padding:12px 14px}}
#site .burger,#site .here{display:none}
@media(max-width:760px){
#site .here{display:block;flex:1 1 auto;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#F2F0EA;font-weight:600;font-size:15px}
#site .burger{display:grid;place-items:center;flex:none;width:36px;height:36px;margin-left:auto;padding:0;border:0;border-radius:8px;background:none;color:#F2F0EA;cursor:pointer}
#site .burger~.cog{margin-left:0!important}
#site.nav-open .burger{background:rgba(255,255,255,.1)}
#site .tabs{display:none!important;position:fixed;top:52px;left:0;right:0;max-height:calc(100dvh - 52px);overflow-y:auto!important;-webkit-mask:none!important;mask:none!important;flex-direction:column;gap:0!important;padding:6px 12px 18px!important;background:#131315;border-bottom:1px solid #303036;box-shadow:0 18px 40px rgba(0,0,0,.5)}
#site.nav-open .tabs{display:flex!important}#site.nav-open{z-index:1000}
#site .tabs .grp{border-top:1px solid rgba(255,255,255,.08)}#site .tabs .grp:first-child{border-top:0}
#site .tabs .gb,#site .tabs .solo{display:flex;width:100%;justify-content:space-between;padding:14px 6px!important;font-size:17px!important;box-shadow:none!important}
#site .tabs .gb::after{display:block!important;transform:rotate(45deg);transition:transform .2s}#site .tabs .grp.open .gb::after{transform:rotate(-135deg)}
#site .tabs .lf{display:inline!important}#site .tabs .ls{display:none!important}#site .tabs .gb .cur{display:none!important}
#site .tabs .gm{position:static!important;display:none;padding:0 0 10px;margin:0;background:none;border:0;box-shadow:none;min-width:0}
#site .tabs .grp.open .gm{display:flex}
#site .tabs .gm a{font-size:16px!important;padding:11px 12px!important}
}
#site .hl{margin-left:auto;flex:none;display:inline-flex;align-items:center;gap:6px}
#site .hl svg{fill:none;stroke:currentColor;stroke-width:2}#site .hl.has svg{fill:#FF5A7A;stroke:#FF5A7A}
#site .hl~.cog,#site .hl~.burger,#site .hl~.jump,#site .hl~.key{margin-left:0!important}
#site .jump{margin-left:auto;display:flex;align-items:center;gap:8px;color:#9A988F;font-size:14px}
#panel a.sp{display:inline-flex;align-items:center;gap:8px;margin-top:12px;padding:8px 14px;border-radius:20px;background:#1DB954;color:#0E0E10;font-weight:700;font-size:14px;text-decoration:none}
#panel a.sp:hover{background:#3BE477}
#panel a.sp svg{flex:none}
#panel a.ar{color:#F2F0EA;text-decoration:underline;text-decoration-color:#55555C;text-underline-offset:3px}
#panel a.ar:hover{text-decoration-color:#1DB954}
#panel .pin{margin-top:10px;font-size:12px;color:#77756E}
#site select{background:#18181B;color:#F2F0EA;border:1px solid #34343A;border-radius:6px;padding:6px 8px;font:inherit;font-size:14px}
body{padding-top:52px}
'''

# the chart pages (chart, map, fusion, scale) carry the same top bar; the phone rules guides get from MOBILE_CSS come along
CHART_NAV_CSS = '@media(max-width:760px){#site{gap:12px;padding:0 12px}#site .tabs{gap:12px}#site a{font-size:14px}#site .home span{display:none}#site .lg{width:34px}}'


def with_nav(page, current):
    assert page.count('<body>') == 1 and '</style>' in page
    page = page.replace('</style>', NAV_CSS + CHART_NAV_CSS + '</style>', 1)
    page = page.replace('<a href="/menu/">← All the guides</a>', '')
    page = page.replace('<div class="kick"></div>', '<div class="kick">Charts</div>')
    if '<title>' not in page: page = page.replace('</head>', f'<title>{html.escape(dict(CHARTS)[current] if current != "scale" else "Light or dark? How light and dark are scored")}</title></head>', 1)
    return page.replace('<body>', '<body>\n' + nav(current), 1)

DRILL_JS = '''
// site: jump list and #genre links
(()=>{const sl=n=>n.toLowerCase().replace(/’/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const jump=document.createElement('select');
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
  const b=document.createElement('a');b.className='sp';b.href=x.pl||sp(x.q||d[0],'playlists');b.target='_blank';b.rel='noopener';b.innerHTML='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="currentColor"><path d="M12 0C5.4 0 0 5.4 0 12s5.4 12 12 12 12-5.4 12-12S18.66 0 12 0zm5.521 17.34c-.24.359-.66.48-1.021.24-2.82-1.74-6.36-2.101-10.561-1.141-.418.122-.779-.179-.899-.539-.12-.421.18-.78.54-.9 4.56-1.021 8.52-.6 11.64 1.32.42.18.479.659.301 1.02zm1.44-3.3c-.301.42-.841.6-1.262.3-3.239-1.98-8.159-2.58-11.939-1.38-.479.12-1.02-.12-1.14-.6-.12-.48.12-1.021.6-1.141C9.6 9.9 15 10.561 18.72 12.84c.361.181.54.78.241 1.2zm.12-3.36C15.24 8.4 8.82 8.16 5.16 9.301c-.6.179-1.2-.181-1.38-.721-.18-.601.18-1.2.72-1.381 4.26-1.26 11.28-1.02 15.721 1.621.539.3.719 1.02.419 1.56-.299.421-1.02.599-1.559.3z"/></svg>';b.append(x.pl?'Play the playlist on Spotify':'Find '+d[0]+' playlists on Spotify');pb.append(b);
};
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

# Real records (dance guide first): a switch that swaps the generated loop for a 30-second preview of a real record,
# played in Deezer's own widget (their terms allow audio only through it). ?rec=1 turns it on; the choice is remembered.
REC = json.loads((ROOT / 'src' / 'records.json').read_text())
REC_JS = '''
const REC=%s;let REAL=false;try{const q=/[?&]rec=([01])/.exec(location.search);if(q)localStorage.setItem('rec',q[1]);REAL=localStorage.getItem('rec')==='1'}catch(e){}
const footEl=[...document.querySelectorAll('div,p')].find(e=>!e.children.length&&e.textContent.trim()==='Loops are generated, not real records.'),footT=footEl&&footEl.textContent;
function recFoot(){if(footEl)footEl.textContent=REAL?'Real records: 30-second previews from Deezer.':footT}recFoot();
if(window.REC_ONLY)REAL=true;
window.isReal=()=>REAL;window.setReal=v=>{if(window.REC_ONLY)return;REAL=v;try{localStorage.setItem('rec',v?'1':'0')}catch(e){}stop();recFoot();paint()};
// The record lives in its own box under the card text, which paint() leaves alone while the same genre is showing,
// so the player is not torn down and reloaded on every mouse movement.
const RH=document.createElement('div');RH.className='rec';RH.hidden=true;$('pb').after(RH);{const cs=getComputedStyle($('pb'));RH.style.marginLeft=cs.paddingLeft;RH.style.marginRight=cs.paddingRight}let recT=null;
// several records per genre: Next in the top bar, and the card moves on by itself when a 30-second clip ends
const IDX={};let advT=null;const NX=document.createElement('button');NX.type='button';NX.className='rnx';NX.hidden=true;NX.textContent='Next ›';
$('pk').after(NX);NX.addEventListener('click',e=>{e.stopPropagation();recNext()});
// phones: a back button on the player's left, shown whenever Next is
const PV=document.createElement('button');PV.type='button';PV.className='rnx rpv';PV.hidden=true;PV.textContent='‹';PV.setAttribute('aria-label','Previous record');
PV.addEventListener('click',e=>{e.stopPropagation();recPrev()});new MutationObserver(()=>PV.hidden=NX.hidden).observe(NX,{attributes:true,attributeFilter:['hidden']});
function recPrev(){if(cur==null)return;const L=REC[D[cur][0]];if(!L||L.length<2)return;IDX[D[cur][0]]=((IDX[D[cur][0]]||0)-1+L.length)%%L.length;RH.dataset.k='';paint()}
function recNext(){if(cur==null)return;const L=REC[D[cur][0]];if(!L||L.length<2)return;IDX[D[cur][0]]=((IDX[D[cur][0]]||0)+1)%%L.length;RH.dataset.k='';paint()}
function recClear(){$('pk').parentNode.classList.remove('hasrec');clearTimeout(recT);clearTimeout(advT);RH.innerHTML='';RH.dataset.k='';RH.hidden=true;RH.classList.remove('box');$('pk').classList.remove('rpk');NX.hidden=true}
const _rst=stop;stop=function(){_rst();if(PIN==null)recClear()};
// moving onto empty page space lets go of a record that was only hovered, as it does for the loops
document.addEventListener('mouseover',e=>{if(REAL&&PIN==null&&RH.dataset.k&&!e.target.closest('#pts .g')&&!e.target.closest('#panel'))recClear()});
const _rs=start;start=function(i){const L=REC[D[i][0]];if(window.REC_ONLY||(REAL&&L&&L.length)){_rst();return}_rs(i)};
const player=r=>{clearTimeout(advT);if(!TOUCH)advT=setTimeout(recNext,31500);const f=document.createElement('iframe');f.title=r.a+' – '+r.t+' on Deezer';
  f.src='https://widget.deezer.com/widget/dark/track/'+r.dz+'?tracklist=false&autoplay=1&radius=true';f.allow='autoplay; encrypted-media; clipboard-write';
  f.setAttribute('frameborder','0');f.width='100%%';f.height='152';
  // phones will not start sound in a hidden cross-origin player, so on touch screens Deezer's own player shows right under the card's top bar, not autoplaying (it would show Pause while silent), and one tap on it plays;
  // the clip's end can't be seen from outside the player, so phones move on with Next only
  if(TOUCH){f.src=f.src.replace('autoplay=1','autoplay=0');f.className='show';f.height='92';$('pb').before(RH);NX.textContent='›';NX.setAttribute('aria-label','Next record');requestAnimationFrame(()=>{RH.hidden=false;if(f.isConnected){RH.prepend(PV);RH.append(NX);PV.hidden=NX.hidden}try{placePanel()}catch(x){}})}return f};
const TOUCH=matchMedia('(hover:none)').matches;
const _rp=paint;paint=function(){_rp();if(!REAL||cur==null){recClear();return}
  // Chrome lets a page start sound by itself once the visitor has clicked or tapped anywhere on it
  const name=D[cur][0],L=REC[name]||[],ix=(IDX[name]||0)%%(L.length||1),r=L[ix],base=name+'#'+ix,held=PIN===cur,live=held||!navigator.userActivation||navigator.userActivation.hasBeenActive,k=base+(held?'|held':live?'':'|wait');
  // the record goes in the card's top bar; the Deezer player itself is hidden (George's call, 16 Dec)
  const pk=$('pk');pk.classList.add('rpk');const of=L.length>1?' '+(ix+1)+'/'+L.length:'',kick=r?(held||live?(TOUCH?'Real record':'Now playing')+of+' · Deezer':'Real record'+of+' · Deezer'):'No real record yet';
  pk.innerHTML='';const a=document.createElement('span');a.className='rk';a.textContent=kick;const t=document.createElement('span');t.className='rt';t.textContent=r?r.a+' – '+r.t+(r.y?' ('+r.y+')':''):'Playing the generated loop';pk.append(a,t);pk.parentNode.classList.toggle('hasrec',!!r);NX.style.color=getComputedStyle($('pk')).color;NX.hidden=!(r&&L.length>1&&(held||live));
  if(RH.dataset.k===k||(RH.dataset.k===base+'|held'&&!held))return;
  if(RH.dataset.k===base&&held&&RH.querySelector('iframe'))return void(RH.dataset.k=k);
  recClear();pk.classList.add('rpk');pk.parentNode.classList.toggle('hasrec',!!r);NX.hidden=!(r&&L.length>1&&(held||live));RH.dataset.k=k;if(!r)return;
  if(held){RH.append(player(r));return}
  if(live){recT=setTimeout(()=>{if(RH.dataset.k===k)RH.append(player(r))},250);return}
  RH.hidden=false;RH.classList.add('box');
  const b=document.createElement('button');b.type='button';b.className='rp';b.textContent='▶ Play 30 seconds';RH.append(b);
  const n=document.createElement('div');n.className='rn';n.textContent='Click once anywhere and records will then play as you hover.';RH.append(n);
  b.addEventListener('click',e=>{e.stopPropagation();RH.classList.remove('box');RH.hidden=true;RH.innerHTML='';RH.append(player(r));
    if(pk.firstChild)pk.firstChild.textContent=(TOUCH?'Real record':'Now playing')+of+' · Deezer';NX.hidden=L.length<2;try{placePanel()}catch(x){}})};
'''
REC_UI = '''
{const o=document.querySelector('.opts');if(o&&window.setReal){const l=document.createElement('label');l.className='fam rc';l.innerHTML='<input type="checkbox"> Real records';
const c=l.querySelector('input');c.checked=window.isReal();c.addEventListener('change',()=>window.setReal(c.checked));o.append(l)}}
'''
REC_CSS = '''
#panel .rec[hidden]{display:none}
#panel .rec{position:relative}
#panel .rec.box{margin-top:10px;padding-top:9px;border-top:1px dashed #3A3355}
#panel .rec .rn{font-size:12px;color:#9A988F;margin-top:6px}
#panel .rec .rp{min-height:40px;padding:0 14px;border-radius:20px;border:0;background:#E3FF4A;color:#0E0E10;font:600 14px 'Space Grotesk',sans-serif;cursor:pointer}
#panel .rec iframe{position:absolute;width:1px;height:1px;opacity:0;pointer-events:none;border:0;left:0;bottom:0}
#panel .rec iframe.show{position:static;display:block;flex:1;min-width:0;width:auto;height:92px;opacity:1;pointer-events:auto;margin:0;border-radius:10px}
#panel .rec:has(iframe.show){display:flex;align-items:center;gap:8px}
#panel .rec .rnx{flex:none;width:44px;height:44px;padding:0;border:1.5px solid currentColor;border-radius:50%;background:none;font:700 22px/1 sans-serif;cursor:pointer}#panel .rec .rnx[hidden]{display:none}
#panel .ph .rnx{flex:none;min-height:32px;padding:0 12px;border:1.5px solid currentColor;border-radius:999px;background:none;color:inherit;font:700 12px 'Space Grotesk',sans-serif;cursor:pointer;white-space:nowrap}
#panel .ph .rnx[hidden],#panel .ph.hasrec #snd{display:none!important}
#panel #pk.rpk{display:flex!important;flex-direction:column;gap:2px;min-width:0;text-transform:none!important;letter-spacing:0!important}
#panel #pk.rpk .rk{display:block;font-size:9px!important;letter-spacing:.18em!important;text-transform:uppercase!important;opacity:.7}
#panel #pk.rpk .rt{display:block;font-family:'Space Grotesk',sans-serif!important;font-weight:700!important;font-size:13px!important;line-height:1.25;letter-spacing:0!important;text-transform:none!important}
@media(max-width:440px){.ctl .opts{flex-wrap:wrap;justify-content:center;max-width:calc(100vw - 20px)}.ctl .fam{padding:0 7px;font-size:12px;gap:4px}}
'''


# Mood: hovering (or holding) a light genre lifts the page towards daylight; a dark one dims everything
# except a pool of light around the dot. Neutral (today's look) when nothing is hovered or held.
# Phones: the chart turned on its side. Tempo runs down the page so you scroll through it, dark to light runs across,
# and the panel is a sheet that slides up from the bottom. The desktop poster is hidden, not rebuilt: taps go to its buttons.
MOBILE_CSS = '''
#m{display:none;position:relative;z-index:1;padding:22px 16px 46vh}
.mhint{display:flex;align-items:center;gap:8px;margin:16px 0 0;font-size:16px;font-weight:700;line-height:1.3}.mhint svg{width:22px;height:22px;flex:none}
body.phone #m{display:block}body.phone #wrap{display:none}
#m .top{display:block}
#m h1{font-size:clamp(44px,14vw,64px)!important;line-height:1!important;margin:10px 0 14px!important}
#m .lede{font-size:17px;max-width:none}
#m .legend{margin:18px 0 6px;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 14px;font-size:13px}
.mband{position:sticky;top:52px;z-index:3;display:flex;align-items:center;gap:10px;margin:14px -16px 0;padding:9px 16px;font-size:12px;font-weight:700;color:#9A988F;background:#0E0E10;border-bottom:1px solid #2E2E33}
#mplot{position:relative;margin-top:18px}
.mband i{flex:1;height:8px;border-radius:4px;background:linear-gradient(90deg,#050506,#3A3A40 30%,#8A877E 62%,#FFF6D8);box-shadow:inset 0 0 0 1px rgba(128,128,128,.35)}
.mt{position:absolute;left:0;right:0;border-top:1px dashed #232327}
.mt span{position:absolute;left:0;top:-9px;font-size:12px;line-height:18px;color:#9A988F;background:#0E0E10;padding-right:6px}
.ml{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}
#mplot .g{position:absolute}
#mplot .lab{top:0}
#m .foot{display:block;margin-top:28px;font-size:13px}
#m .foot>*{margin-bottom:8px}
.mx{display:none}
body.phone #panel{position:fixed!important;left:8px!important;right:8px!important;top:auto!important;bottom:8px!important;width:auto!important;max-width:none!important;max-height:62vh;overflow:auto;z-index:60;
 transform:translateY(calc(100% + 24px));transition:transform .25s ease!important;pointer-events:auto!important}
body.phone.sheet #panel{transform:none}
body.phone .mx{display:block;min-height:44px;padding:0 14px;border:1px solid #2E2E33;border-radius:22px;background:none;color:#F2F0EA;font:600 14px 'Space Grotesk',sans-serif;cursor:pointer}
body.phone #panel .ph{gap:10px}body.phone #panel #pk{margin-right:auto}
@media(max-width:760px){#site{gap:12px;padding:0 12px}#site .tabs{gap:12px}#site a{font-size:14px}#site .home{font-size:15px!important;background:none!important;padding:0!important}#site .home span{display:none}#site .lg{width:34px}}
body.phone.sheet #panel{max-height:85vh}
body.phone #panel>.ph{display:none!important}
.mhd,.mlh,.mmore{display:none}
body.phone #panel .mhd{order:-2;display:flex;justify-content:center;padding:4px 0 0;margin:0;cursor:pointer}body.phone #panel .mhd span{width:40px;height:5px;border-radius:3px;background:currentColor;opacity:.35}
body.phone #panel #pb{order:0}body.phone #panel #pb>:first-child{padding-right:54px}
body.phone #panel>.mx{position:absolute;top:14px;right:12px;width:44px;height:44px;min-height:0;padding:0;display:grid;place-items:center;border:1.5px solid currentColor;border-radius:50%;background:none}
body.phone #panel .mlh{order:1;display:flex;justify-content:space-between;align-items:baseline;margin-top:4px;padding-top:6px;font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
body.phone #panel .mlh{justify-content:flex-start;align-items:baseline;gap:8px}body.phone #panel .mlh .n{display:none}body.phone #panel .rnx{color:var(--mc)!important;background:none!important}body.phone #panel .mlh .tr{flex:1;min-width:0;font-size:14px;line-height:1.35;letter-spacing:0;text-transform:none;font-weight:600}
body.phone #panel:not(:has(.rec iframe)) .mlh{display:none}
body.phone #panel>.rec{order:2}.mrule{display:none}body.phone #panel .mrule{order:1;display:block;height:0;margin-top:8px;margin-bottom:6px}body.phone #panel:not(:has(.rec iframe)) .mrule{display:none}
body.phone #panel>a.sp{order:3;display:flex!important;justify-content:center;width:100%;box-sizing:border-box;min-height:48px;margin:4px 0 0!important;font-size:15px}body.phone #panel>a.sp svg{width:22px;height:22px}
body.phone #panel .mmore{order:4;display:block;min-height:44px;border:0;background:none;font:600 14px 'Space Grotesk',sans-serif;cursor:pointer;text-decoration:underline;text-underline-offset:3px}

@media (prefers-reduced-motion:reduce){body.phone #panel{transition:none!important}}
'''
MOBILE_JS = '''
// phones: tempo down the page, dark to light across, panel as a bottom sheet
(()=>{const PHQ=matchMedia('(max-width:760px)'),MP=document.createElement('div');MP.id='m';
const real=[...document.querySelectorAll('#pts .g')];let built=false,mg=[],mlines=[],mleads=[],MPL=null,b0=0,PX=20;
const mx=document.createElement('button');mx.type='button';mx.className='mx';mx.setAttribute('aria-label','Close');mx.innerHTML='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>';PNL.append(mx);
// the phone card: a handle, the style's name with Close, its tempo and Listen; pull up (or tap More) for where it came from and Spotify
const MHD=document.createElement('div');MHD.className='mhd';MHD.innerHTML='<span></span>';
const MLH=document.createElement('div');MLH.className='mlh';MLH.innerHTML='<span class="t">Listen</span><span class="n"></span><span class="tr"></span>';
const MORE=document.createElement('button');MORE.type='button';MORE.className='mmore';MORE.addEventListener('click',()=>PNL.classList.add('full'));
const MRL=document.createElement('div');MRL.className='mrule';PNL.append(MHD,MRL,MLH);let mcur=null;
// the light label beside the tempo tag: the label scale from LIGHT_SCALE.md, light to dark
window.LBAND=l=>l>=9?'Pure joy':l>=8?'Bright':l>=7?'Light':l>=6?'Mellow':l>=5?'In between':l>=4?'Moody':l>=3?'Dark':l>=2?'Very dark':'Extreme';
function ltag(){const pb=$('pb'),t=pb&&pb.firstElementChild,b=t&&t.nextElementSibling;if(!b||b.dataset.lt||!/BPM/.test(b.textContent))return;
  const i=D.findIndex(d=>d[0]===t.textContent.trim());if(i<0)return;b.dataset.lt=1;const q=getComputedStyle(b),K=['backgroundColor','color','fontFamily','fontSize','fontWeight','letterSpacing','textTransform','padding','border','borderRadius','boxShadow','lineHeight'];
  const chip=x=>{const e=document.createElement('div');e.textContent=x;K.forEach(k=>e.style[k]=q[k]);e.style.display='inline-block';e.style.setProperty('color',q.color,'important');e.style.setProperty('margin','0','important');return e};
  const a=chip(b.textContent),c=chip(LBAND(D[i][2]));c.style.setProperty('margin-left','8px','important');c.title='Light score '+D[i][2]+' of 10';
  ['background','padding','border','boxShadow','borderRadius'].forEach(k=>b.style[k]='none');b.style.padding='0';b.style.backgroundColor='transparent';b.textContent='';b.append(a,c)}
function mcard(){ltag();const pb=$('pb'),sp=pb&&pb.querySelector(':scope>a.sp');PNL.querySelectorAll(':scope>a.sp').forEach(x=>{if(x!==sp)x.remove()});
  if(!document.body.classList.contains('phone'))return;if(sp)PNL.append(sp);
  const t=pb&&pb.firstElementChild,c=getComputedStyle(t||$('pk')).color;[MHD,MLH,MORE].forEach(e=>e.style.color=c);PNL.style.setProperty('--mc',c);const nx=PNL.querySelector('.rnx:not(.rpv)');if(nx){nx.textContent='›';nx.setAttribute('aria-label','Next record')}
  if(t){const P=PNL.getBoundingClientRect(),T=t.getBoundingClientRect(),L=Math.max(0,T.left-P.left-PNL.clientLeft)+'px',R=Math.max(0,P.right-T.right-(PNL.offsetWidth-PNL.clientWidth-PNL.clientLeft))+'px';[MLH,MORE,MRL].forEach(e=>{e.style.marginLeft=L;e.style.marginRight=R});MRL.style.borderBottom='1px solid '+getComputedStyle(t).color;MRL.style.opacity='.3';if(sp){sp.style.setProperty('margin-left',L,'important');sp.style.setProperty('width','calc(100% - '+L+' - '+R+')','important')}}
  MORE.textContent='More about '+(t?t.textContent.trim():'this style')+' ↑';const lb=pb&&pb.querySelector(':scope>div>span:first-child');if(lb){const q=getComputedStyle(lb);['fontFamily','fontSize','fontWeight','letterSpacing','textTransform','color'].forEach(k=>MLH.firstChild.style[k]=q[k])}
  const rk=document.querySelector('#pk .rk'),m=rk&&/(\d+)\/(\d+)/.exec(rk.textContent);MLH.children[1].textContent=m?'Record '+m[1]+' of '+m[2]:'';const rt=document.querySelector('#pk .rt');MLH.children[2].textContent=rt?rt.textContent.replace(/ – /,' · '):'';MLH.children[2].style.color=getComputedStyle(pb.querySelector(':scope>div:nth-child(3)')||pb).color}
mx.addEventListener('click',()=>{PIN=null;cur=null;stop();paint()});
// Close takes the colour of the bar's own label, so it shows on any bar colour
const mxc=()=>{const p=$('pb'),k=p&&p.firstElementChild||document.getElementById('pk');if(k)mx.style.color=getComputedStyle(k).color};
// swipe the sheet down to close it: from the top bar, or from anywhere once its text is scrolled to the top
{let sy=null,dy=0;const T=v=>{PNL.style.setProperty('transition',v?'none':'','important');PNL.style.transform=v?'translateY('+v+'px)':''};
 PNL.addEventListener('touchstart',e=>{sy=null;dy=0;if(!document.body.classList.contains('sheet')||e.touches.length>1||e.target.closest('button,a,label,input'))return;
   if(PNL.scrollTop<=0)sy=e.touches[0].clientY},{passive:true});
 PNL.addEventListener('touchmove',e=>{if(sy==null)return;dy=e.touches[0].clientY-sy;if(dy>0){T(dy);if(e.cancelable)e.preventDefault()}else{sy=null;T(0)}},{passive:false});
 PNL.addEventListener('touchend',()=>{if(sy==null)return;sy=null;T(0);if(dy>70)mx.click()});
 PNL.addEventListener('touchcancel',()=>{sy=null;T(0)})}
function build(){built=true;
  const top=document.querySelector('#poster .top').cloneNode(true);
  const ld=top.querySelector('.lede');if(ld)ld.textContent='Tempo runs down the page, dark to light across. Tap a genre to hear its loop and see where it came from.';
  MP.append(top);
  const hint=document.createElement('p');hint.className='mhint';hint.innerHTML='<svg viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8.7 6.6v8.8l7-4.4z" fill="currentColor"/></svg>Tap a style to hear it';MP.append(hint);
  const band=document.createElement('div');band.className='mband';const a=document.createElement('span'),z=document.createElement('span');
  a.textContent='Dark';z.textContent='Light';band.append(a,document.createElement('i'),z);MP.append(band);
  MPL=document.createElement('div');MPL.id='mplot';MPL.innerHTML='<svg class="ml" width="100%"></svg>';
  const svg=MPL.querySelector('svg');
  mlines=LK.map(()=>{const l=document.createElementNS('http://www.w3.org/2000/svg','line');svg.append(l);return l});
  mleads=D.map(d=>{const l=document.createElementNS('http://www.w3.org/2000/svg','line');l.setAttribute('stroke',C[d[3]]);l.setAttribute('stroke-width','1.5');svg.append(l);return l});
  mg=real.map(b=>{const c=b.cloneNode(true);c.removeAttribute('style');MPL.append(c);return c});
  MP.append(MPL);
  const ft=document.querySelector('#poster .foot');if(ft)MP.append(ft.cloneNode(true));
  MP.addEventListener('click',e=>{const b=e.target.closest('.g');
    if(b){e.preventDefault();real[+b.dataset.i].click();requestAnimationFrame(()=>{const r=b.querySelector('.dot').getBoundingClientRect(),room=innerHeight-PNL.offsetHeight-24;if(document.body.classList.contains('sheet')&&r.bottom>room-20)scrollBy({top:r.bottom-room+60,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})});return}
    if(e.target.closest('#mplot')&&PIN!=null){PIN=null;stop();paint()}});
  new ResizeObserver(()=>{if(document.body.classList.contains('phone'))lay()}).observe(MP)}
const DYS=[0];for(let k=6;k<=180;k+=6){DYS.push(k);if(k<=36)DYS.push(-k)}
// a zone name too long for its strip drops a leading 'The', then shrinks
function fitZone(t){const sp=t.firstChild,room=t.offsetHeight-12;if(sp.offsetHeight<=room)return;sp.textContent=sp.textContent.replace(/^The /,'');if(sp.offsetHeight>room)sp.style.fontSize=Math.max(7,9*room/sp.offsetHeight)+'px'}
window.MSTEP=window.MSTEP||[16,22];
// era ticks, the same rule on every guide (decades from 1900, half-centuries before): round years first (1000, 500, 100, 50, 20, 10), each kept only if it sits at least `gap` px from every tick already kept
window.ERA_TK=(lo,hi,pos,gap)=>{const pr=y=>[1000,500,100,50,20,10].findIndex(m=>Number.isInteger(y/m)),c=[];for(let y=Math.ceil(lo/10)*10;y<=hi;y+=10)if(y>=1900||Number.isInteger(y/50))c.push(y);/* before 1900 only half-centuries, so sparse early stretches don't get odd years like 1360 */
  const keep=[];c.sort((a,b)=>pr(a)-pr(b)||a-b).forEach(y=>{const x=pos(y);if(keep.every(z=>Math.abs(pos(z)-x)>=gap))keep.push(y)});return keep.sort((a,b)=>a-b)};
function lay(){if(!MPL)return;const era=window.ERA_ON&&ERA_ON(),val=i=>era?ERA_Y(i):D[i][1],step=PX,vs=D.map((d,i)=>val(i));
  // era: a year with genres gets a full step; a run of empty years shares a height that grows slowly with its length (a few px a year, then only logarithmically), so centuries of quiet close up but a quiet decade still reads as a gap
  const lo=Math.min(...vs),hi=Math.max(...vs),cnt={},cum=[0];vs.forEach(v=>cnt[v]=(cnt[v]||0)+1);
  const st=[];for(let y=lo;y<=hi;y++){let s;if(cnt[y])s=window.MSTEP[0]+window.MSTEP[1]*cnt[y];else if(!era)s=4;else{let a=y,b=y;while(a>lo&&!cnt[a-1])a--;while(b<hi&&!cnt[b+1])b++;const n=b-a+1;s=(Math.min(n,4)*4+10*Math.log2(1+Math.max(0,n-4)))/n}st.push(s)}
  // era height budget: a guide that would run past ~2400px squeezes its empty years (never below a fifth) until it fits; years with genres keep their full room
  if(era){let full=0,gap=0;st.forEach((s,k)=>cnt[lo+k]?full+=s:gap+=s);const room=Math.max(2400,full*1.15)-full;if(gap>room){const f=Math.max(.2,room/gap);st.forEach((s,k)=>{if(!cnt[lo+k])st[k]=s*f})}}
  st.forEach(s=>cum.push(cum[cum.length-1]+s));
  const EY=y=>{y=Math.max(lo,Math.min(hi+1,y));const k=Math.min(Math.floor(y)-lo,cum.length-2);return 30+cum[k]+(y-lo-k)*(cum[k+1]-cum[k])};
  b0=lo;const b1=hi+1,Hm=EY(hi+1)+30;
  mg.forEach((c,i)=>{const r=c.querySelector('.rg');if(!r)return;if(!r.dataset.t)r.dataset.t=r.textContent;r.textContent=era?String(vs[i]):r.dataset.t});
  MPL.style.height=Hm+'px';MPL.querySelector('svg').setAttribute('height',Hm);MPL.querySelectorAll('.mt').forEach(t=>t.remove());
  MPL.querySelectorAll('.mgold').forEach(t=>t.remove());if(!era&&window.TEMPO_ZONES)TEMPO_ZONES.forEach(([a,c,n])=>{if(c<=lo||a>hi)return;const t=document.createElement('div');t.className='mgold mzone';const ta=a<=lo?0:EY(a);t.style.top=ta+'px';t.style.height=(EY(c)-ta)+'px';t.innerHTML=`<span>${n}</span>`;MPL.prepend(t);fitZone(t)});
  if(era&&window.ERA_GOLD)ERA_GOLD.forEach(([a,c,n])=>{if(c<lo||a>hi)return;const t=document.createElement('div');t.className='mgold';t.style.top=EY(a)+'px';t.style.height=(EY(c+1)-EY(a))+'px';t.innerHTML=`<span>${n}</span>`;MPL.prepend(t)});
  if(era){const tp=b=>b<lo?0:EY(b);ERA_TK(Math.floor(lo/10)*10,hi,tp,56).forEach(b=>{const t=document.createElement('div');t.className='mt';t.style.top=tp(b)+'px';t.innerHTML=`<span>${b}</span>`;MPL.prepend(t)})}
  else{const d0=Math.floor(lo/10)*10;for(let b=d0;b<=hi;b+=10){const t=document.createElement('div');t.className='mt';t.style.top=(b<lo?0:EY(b))+'px';t.innerHTML=`<span>${b===d0?b+' BPM':b}</span>`;MPL.prepend(t)}}
  const ld=MP.querySelector('.lede');if(ld)ld.textContent=(era?'The years run':'Tempo runs')+' down the page, dark to light across. Tap a genre to hear its loop and see where it came from.';
  const W=MPL.clientWidth,gl=40,pad=10,iw=W-gl-pad*2,pos=D.map((d,i)=>[gl+pad+d[2]/10*iw,EY(val(i)+.5)]);
  pos.forEach((p,i)=>{while(pos.slice(0,i).some(q=>Math.abs(q[0]-p[0])<18&&Math.abs(q[1]-p[1])<18))p[1]+=18});// dots that would sit on top of each other step down
  mg.forEach((c,i)=>{c.style.left=pos[i][0]+'px';c.style.top=pos[i][1]+'px'});
  mlines.forEach((l,k)=>{const A=pos[LK[k].a],B=pos[LK[k].b];l.setAttribute('x1',A[0]);l.setAttribute('y1',A[1]);l.setAttribute('x2',B[0]);l.setAttribute('y2',B[1])});
  // labels: right of the dot unless that runs off screen, then left; shifted down past any label already placed
  // labels that find no room go first on the next try, up to four tries
  let first=[];for(let t=0;t<4;t++){const fail=[];
  const placed=pos.map(([x,y],i)=>({l:x-10,r:x+24,t:y-10,b:y+10,d:i}));/* the space just right of a dot is kept for its own label */
  [...first,...[...mg.keys()].filter(i=>!first.includes(i)).sort((a,b)=>pos[a][1]-pos[b][1])].forEach(i=>{const lab=mg[i].querySelector('.lab');lab.style.cssText='';
    const w=lab.offsetWidth,h=lab.offsetHeight,[x,y]=pos[i];
    const sides=x+14+w<=W?['r','l']:['l','r'];let best=null;
    for(const sh of [0,24,48,72,96,120,144,168,192])for(const dy of DYS)for(const sd of sides){if(best)break;if(sh&&Math.abs(dy)>90)continue;
      const L=sd==='r'?x+14+sh:x-14-w-sh;if(sd==='l'&&L<gl-4)continue;if(sd==='r'&&L+w>W)continue;const T=y-h/2+dy;
      if(!placed.some(p=>p.d!==i&&L<p.r+4&&L+w>p.l-4&&T<p.b&&T+h>p.t)){best={sd,L,T,dy,sh}}}
    if(!best){fail.push(i);best={sd:sides[0],L:sides[0]==='r'?x+14:x-14-w,T:y-h/2,dy:0,sh:0}}
    lab.style.left=(best.L-x)+'px';lab.style.top=(best.T-y)+'px';lab.style.textAlign=best.sd==='r'?'left':'right';
    placed.push({l:best.L,r:best.L+w,t:best.T,b:best.T+h});
    const ld=mleads[i],far=Math.abs(best.dy)>10||best.sh>0;ld.style.display=far?'':'none';
    if(far){const ax=best.sd==='r'?best.L-2:best.L+w+2,ay=best.T+Math.min(h/2,11);ld.setAttribute('x1',x);ld.setAttribute('y1',y);ld.setAttribute('x2',ax);ld.setAttribute('y2',ay)}});
  if(!fail.length)break;first=[...new Set([...fail,...first])]}
  sync()}
function sync(){if(!built)return;
  mg.forEach((c,i)=>{c.querySelector('.dot').style.boxShadow=dots[i].style.boxShadow});
  mlines.forEach((l,k)=>{const d=famLit(k),lit=d>0;let st='#5A5A62';
    if(lit){const c=C[D[famEnd(k)][3]],id='fg'+k,svg=l.ownerSVGElement;let g=svg.querySelector('#'+id);
      if(!g){let defs=svg.querySelector('defs');if(!defs){defs=document.createElementNS(svg.namespaceURI,'defs');svg.prepend(defs)}
        g=document.createElementNS(svg.namespaceURI,'linearGradient');g.id=id;g.setAttribute('gradientUnits','userSpaceOnUse');g.innerHTML='<stop offset="0"/><stop offset="1"/>';defs.append(g)}
      const near=famNear(k)==='a',[s0,s1]=g.children;['x1','y1','x2','y2'].forEach(a=>g.setAttribute(a,l.getAttribute(a)));
      s0.setAttribute('stop-color',c);s1.setAttribute('stop-color',c);s0.setAttribute('stop-opacity',famOp(near?d-1:d));s1.setAttribute('stop-opacity',famOp(near?d:d-1));st=`url(#${id})`}
    l.setAttribute('stroke',st);l.setAttribute('stroke-width',lit?(d===1?2:1.5):1);l.setAttribute('stroke-dasharray',lit?'':'4 4');l.setAttribute('opacity',lit?1:(cur==null?.3:.12))});
  document.body.classList.toggle('sheet',PIN!=null&&PIN===cur);mxc();
}
const _mp2=paint;paint=function(){_mp2();mcard();if(document.body.classList.contains('phone'))sync()};
window.MLAY=()=>{if(document.body.classList.contains('phone'))lay()};
// a finger scrolling over a dot should not start it playing
addEventListener('pointermove',e=>{if(document.body.classList.contains('phone')&&e.pointerType!=='mouse')e.stopPropagation()},true);
function set(){const on=PHQ.matches;document.body.classList.toggle('phone',on);
  if(on){if(!built)build();if(!MP.isConnected)$('wrap').after(MP);if(PNL.parentNode!==document.body)document.body.append(PNL);lay()}
  else{document.body.classList.remove('sheet');if(PNL.parentNode!==PLOT)PLOT.insertBefore(PNL,$('pts'));placePanel()}}
PHQ.addEventListener('change',set);set();if(document.fonts)document.fonts.ready.then(()=>{if(PHQ.matches)lay()});})();
'''


MOOD_CSS = '''
@property --nx{syntax:'<length>';inherits:false;initial-value:800px}
@property --ny{syntax:'<length>';inherits:false;initial-value:600px}
#sky{position:fixed;inset:0;z-index:0;pointer-events:none;opacity:0;transition:opacity .8s ease;
 background:radial-gradient(ellipse 110% 75% at 50% -8%,rgba(255,246,222,.62),rgba(255,236,200,.22) 50%,transparent 80%),linear-gradient(#8a857b,#66625a)}
#wrap{z-index:1}
body.lift #poster .lede,body.lift #poster .foot,body.lift #poster .axt,body.lift #poster .kick,body.lift #poster :not(#panel *)[style*="color:#9A988F"],body.lift #grid div{text-shadow:0 0 2px rgba(14,14,16,.85),0 0 7px rgba(14,14,16,.75)}
body.lift #poster .lede,body.lift #poster .foot,body.lift #poster :not(#panel *)[style*="color:#9A988F"]{color:#EDEAE1!important}
#dusk{position:fixed;inset:0;z-index:0;pointer-events:none;opacity:0;transition:opacity .8s ease,--nx .5s ease,--ny .5s ease;
 background:radial-gradient(circle calc(1100px*var(--k,1)) at calc(var(--px,0px) + var(--nx)*var(--k,1)) calc(var(--py,0px) + var(--ny)*var(--k,1)),rgba(3,2,7,0) 0,rgba(3,2,7,0) calc((80px - 30px*var(--deep,0))*var(--k,1)),rgba(3,2,7,calc(.6 + .15*var(--deep,0))) calc((330px - 60px*var(--deep,0))*var(--k,1)),rgba(3,2,7,.9) calc((1100px - 200px*var(--deep,0))*var(--k,1)))}
body.phone #dusk{display:none}
#night{position:absolute;inset:0;z-index:1;pointer-events:none;opacity:0;transition:opacity .8s ease,--nx .5s ease,--ny .5s ease;
 background:radial-gradient(circle 1100px at var(--nx) var(--ny),rgba(3,2,7,0) 0,rgba(3,2,7,0) calc(80px - 30px*var(--deep,0)),rgba(3,2,7,calc(.6 + .15*var(--deep,0))) calc(330px - 60px*var(--deep,0)),rgba(3,2,7,.9) calc(1100px - 200px*var(--deep,0)))}
'''
# Per-guide darkness curves (light level -> layer opacity). A guide without one keeps the straight line from 5.
# deep: below this light level the spotlight tightens and the dark goes near-black (black metal).
# guides whose light axis is stretched where their styles crowd (the ticks keep their real values)
LIGHT_WARP = {'pop', 'christmas'}

MOOD_CURVES = {
    'rock': dict(night=[[0, .9], [1, .88], [2, .84], [3, .77], [4, .68], [5, .54], [6, .38], [7, .2], [8, .05], [8.5, 0], [10, 0]],
                 sky=[[0, 0], [8, 0], [8.6, .25], [9.2, .6], [10, 1]], deep=1.6),
}

# Selecting a genre lights its whole family: every ancestor back to the root and every descendant,
# fading a little with each generation. famLit(k) gives link k's generation (0 = not lit).
FAMILY_JS = '''
let famFor=-2,famUp=new Map(),famDown=new Map();
function famLit(k){if(cur==null)return 0;if(famFor!==cur){famFor=cur;famUp=new Map();famDown=new Map();
    const walk=(m,from,to)=>{let q=[cur],d=0;while(q.length){d++;const nx=[];for(const n of q)LK.forEach(l=>{if(l[from]===n&&!m.has(l[to])&&l[to]!==cur){m.set(l[to],d);nx.push(l[to])}});q=nx}};
    walk(famUp,'b','a');walk(famDown,'a','b')}
  const l=LK[k];if(!window.FAM_ALL)return l.a===cur||l.b===cur?1:0;if((l.b===cur||famUp.has(l.b))&&famUp.has(l.a)&&(l.b===cur||famUp.get(l.a)>famUp.get(l.b)))return famUp.get(l.a);
  if((l.a===cur||famDown.has(l.a))&&famDown.has(l.b)&&(l.a===cur||famDown.get(l.b)>famDown.get(l.a)))return famDown.get(l.b);return 0}
// the far end of a lit link gives its colour
function famEnd(k){const l=LK[k];return famUp.has(l.a)&&(l.b===cur||famUp.has(l.b))?l.a:l.b}
// each lit line fades along its length, from its generation nearer the selected genre to the one further out
const famOp=d=>Math.pow(.7,d),famA=(hex,o)=>hex+Math.round(Math.min(1,o)*255).toString(16).padStart(2,'0');
// the near end of a lit link, as 'a' or 'b' (lines are drawn from a to b)
const famNear=k=>{const l=LK[k];return famUp.has(l.a)&&(l.b===cur||famUp.has(l.b))?'b':'a'};
const _fp=paint;paint=function(){_fp();lkEls.forEach((el,k)=>{const d=famLit(k);
  if(!d){el.style.background='';el.style.height='0';el.style.marginTop='';return}
  const c=C[D[famEnd(k)][3]],n=famA(c,famOp(d-1)),f=famA(c,famOp(d)),w=d===1?2:1.5;
  el.style.borderTop='0';el.style.height=w+'px';el.style.marginTop=(-w/2)+'px';el.style.opacity=1;
  el.style.background=`linear-gradient(to right,${famNear(k)==='a'?n:f},${famNear(k)==='a'?f:n})`})};
'''

MOOD_JS = '''
const sky=$('sky'),night=$('night'),dusk=$('dusk'),mpost=$('poster');let hov=null,moodI=-1;
// the dark mood reaches past the poster: #dusk carries the same spotlight across the page, with a hole where the poster (and #night) sits
function duskPlace(){const p=mpost.getBoundingClientRect();if(!p.width)return;const k=p.width/1600,W=innerWidth,H=innerHeight;
  dusk.style.setProperty('--px',p.left+'px');dusk.style.setProperty('--py',p.top+'px');dusk.style.setProperty('--k',k);
  dusk.style.clipPath=`path(evenodd,'M0 0H${W}V${H}H0Z M${p.left} ${p.top}H${p.right}V${p.bottom}H${p.left}Z')`}
addEventListener('scroll',duskPlace,{passive:true});addEventListener('resize',duskPlace);
function mood(){const i=window.FX_OFF?null:(hov!=null?hov:PIN);if(i===moodI)return;moodI=i;
  if(i==null){sky.style.opacity=0;night.style.opacity=0;dusk.style.opacity=0;document.body.classList.remove('lift');return}
  const L=D[i][2],C=window.MOOD_CURVE,m=(L-5)/5,lerp=t=>{for(let j=1;j<t.length;j++)if(L<=t[j][0]){const[a,x]=t[j-1],[b,y]=t[j];return x+(y-x)*(L-a)/(b-a)}return t[t.length-1][1]};
  const sk=C?lerp(C.sky):Math.max(0,m),nt=C?lerp(C.night):Math.max(0,-m),dp=C?Math.max(0,Math.min(1,(C.deep-L)/C.deep)):0;
  sky.style.opacity=sk.toFixed(2);document.body.classList.toggle('lift',sk>=.4);night.style.opacity=nt.toFixed(2);dusk.style.opacity=mpost.offsetWidth?night.style.opacity:0;
  for(const el of [night,dusk])el.style.setProperty('--deep',dp.toFixed(2));
  const dot=document.querySelectorAll('#pts .g')[i],r=dot.getBoundingClientRect(),p=mpost.getBoundingClientRect(),k=p.width/1600;
  const nx=((r.left-p.left)/k+60)+'px',ny=((r.top-p.top)/k)+'px';
  for(const el of [night,dusk]){el.style.setProperty('--nx',nx);el.style.setProperty('--ny',ny)}duskPlace()}
document.addEventListener('pointermove',e=>{const b=e.target.closest&&e.target.closest('#pts .g');const h=b?+b.dataset.i:null;if(h!==hov){hov=h;mood()}});
document.addEventListener('pointerleave',()=>{hov=null;mood()});
const _mp=paint;paint=function(){_mp();mood()};
'''


# Hovering shows only a small tag (name and BPM) that the mouse passes through; the full panel is for a held genre.
TAG_CSS = '''
#panel.tag{width:auto;max-width:260px;padding:8px 12px;gap:0;pointer-events:none;border-radius:8px}
#panel.tag .ph,#panel.tag #pb>:nth-child(n+3){display:none}
#panel.tag #pb>:first-child{font-size:16px!important;margin:0!important;line-height:1.2!important}
#panel.tag #pb>:nth-child(2){margin-top:2px!important}
'''

# The info panel floats into open space next to the genre being shown: it never covers that genre,
# covers as few others as it can, and stays close to the dot (and put, if its spot is still good).
# hearts: kept in this browser only (localStorage 'lod-hearts': guide, guide title, name, slug, light, colour, time), listed on /hearts/
HEART_JS = '''
(()=>{const G=__GUIDE__,HM=__HOMES__,K='lod-hearts',sl=n=>n.toLowerCase().replace(/’/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const get=()=>{try{return JSON.parse(localStorage.getItem(K))||[]}catch(e){return[]}},put=a=>{try{localStorage.setItem(K,JSON.stringify(a))}catch(e){}dispatchEvent(new Event('lod-hearts'))};
const has=n=>get().some(h=>h.n===n);/* a style shared by several guides is one heart, kept under its home guide */
const mark=()=>{const a=get();document.querySelectorAll('.g[data-i]').forEach(e=>{const d=D[+e.dataset.i];e.classList.toggle('hrt',!!d&&a.some(h=>h.n===d[0]))})};
const base=paint;paint=function(){base();mark();if(cur==null||PIN!==cur)return;const d=D[cur],pb=$('pb'),on=has(d[0]);
  const t=pb.firstChild,b=document.createElement('button');b.type='button';b.className='heart'+(on?' on':'');b.setAttribute('aria-pressed',on);
  b.setAttribute('aria-label',on?'Hearted: remove '+d[0]+' from your favourites':'Heart '+d[0]);b.title=on?'Hearted (click to remove)':'Heart it, to find it again in your favourites';b.innerHTML='__SVG__';
  b.addEventListener('click',e=>{e.stopPropagation();let a=get();const hg=HM[d[0]]||G;if(has(d[0]))a=a.filter(h=>h.n!==d[0]);else a.push({g:hg[0],t:hg[1],n:d[0],s:sl(d[0]),l:d[2],c:C[d[3]],at:Date.now()});put(a);paint()});
  t.classList.add('ht');t.append(b)};
// liked artists: a heart beside the record that's playing saves the artist (with the track and the style it was found in) under lod-artists
const KA='lod-artists',aget=()=>{try{return JSON.parse(localStorage.getItem(KA))||[]}catch(e){return[]}},ak=a=>a.toLowerCase().trim();
const aput=a=>{try{localStorage.setItem(KA,JSON.stringify(a))}catch(e){}dispatchEvent(new Event('lod-hearts'))};
const abtn=(r,d)=>{const on=aget().some(x=>ak(x.a)===ak(r.a)),b=document.createElement('button');b.type='button';b.className='aheart'+(on?' on':'');b.setAttribute('aria-pressed',on);
  b.setAttribute('aria-label',on?'Liked: remove '+r.a+' from your favourites':'Heart '+r.a);b.title=on?'Liked (click to remove)':'Heart '+r.a+', to find them again in your favourites';b.innerHTML='__SVG__';
  b.addEventListener('click',e=>{e.stopPropagation();e.preventDefault();let a=aget();const hg=HM[d[0]]||G;if(a.some(x=>ak(x.a)===ak(r.a)))a=a.filter(x=>ak(x.a)!==ak(r.a));
    else a.push({a:r.a,tr:r.t||'',dz:r.dz||null,n:d[0],g:hg[0],t:hg[1],s:sl(d[0]),l:d[2],c:C[d[3]],at:Date.now()});aput(a);paint()});return b};
const rec=()=>{if(cur==null||typeof REC==='undefined'||!window.isReal||!window.isReal())return null;const L=REC[D[cur][0]]||[];return L.length?L[(IDX[D[cur][0]]||0)%L.length]:null};
const base2=paint;paint=function(){base2();const pk=$('pk'),rt=pk&&pk.querySelector('.rt'),r=rec(),ml=document.querySelector('#panel .mlh');
  document.querySelectorAll('#panel .aheart').forEach(x=>x.remove());if(cur==null)return;const d=D[cur];
  if(!r||!rt)return;rt.append(abtn(r,d));if(ml)ml.append(abtn(r,d))};
addEventListener('storage',e=>{if(e.key===K||e.key===KA)paint()});paint();
})();
'''.replace('__SVG__', HEART_SVG)
HEART_CSS = '''
#pb .ht{display:flex;align-items:flex-start;justify-content:space-between;gap:10px}
#panel .heart{flex:none;display:grid;place-items:center;width:34px;height:34px;margin-top:-3px;padding:0;border-radius:50%;border:1.5px solid currentColor;background:none;color:inherit;cursor:pointer;opacity:.85}
#panel .heart svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:2}
#panel .heart:hover{opacity:1;color:#FF5A7A}
#panel .heart.on{opacity:1;background:#FF5A7A;border-color:#FF5A7A;color:#fff}#panel .heart.on svg{fill:currentColor}
/* phone sheet: a bigger pink heart, so it doesn't read as sheet chrome next to the close button */
@media(max-width:760px){#panel .heart{width:42px;height:42px;margin-top:-4px;border:2px solid #FF5A7A;color:#FF5A7A;background:rgba(255,90,122,.1);opacity:1}
#panel .heart svg{width:21px;height:21px}#panel .heart.on{color:#fff;background:#FF5A7A}}
.g.hrt .dot::after{content:'';position:absolute;right:-8px;top:-8px;width:11px;height:11px;background:#FF5A7A;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M12 20.5s-7.3-4.5-9.3-9C1.3 8.2 3.3 4.5 6.9 4.5c2.1 0 3.7 1.2 5.1 3 1.4-1.8 3-3 5.1-3 3.6 0 5.6 3.7 4.2 7-2 4.5-9.3 9-9.3 9z'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M12 20.5s-7.3-4.5-9.3-9C1.3 8.2 3.3 4.5 6.9 4.5c2.1 0 3.7 1.2 5.1 3 1.4-1.8 3-3 5.1-3 3.6 0 5.6 3.7 4.2 7-2 4.5-9.3 9-9.3 9z'/%3E%3C/svg%3E") center/contain no-repeat;pointer-events:none}
#mplot .g.hrt .dot{position:relative}
/* liked artist: a small heart right after the playing record's artist and track */
#panel #pk.rpk .rt:has(.aheart){display:flex!important;align-items:center}#panel .aheart{flex:none;display:inline-grid;place-items:center;width:22px;height:22px;margin:-4px 0 -4px 4px;padding:0;border:0;border-radius:50%;background:none;color:inherit;cursor:pointer;opacity:.8}
#panel .aheart svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2.2}
#panel .aheart:hover{opacity:1;color:#FF5A7A}#panel .aheart.on{opacity:1;color:#FF5A7A}#panel .aheart.on svg{fill:currentColor}
body.phone #panel #pk .aheart{display:none}body.phone #panel .mlh .aheart{flex:none;align-self:center;width:34px;height:34px;margin:-6px 0;color:#FF5A7A;opacity:1}
body.phone #panel .mlh .aheart svg{width:19px;height:19px}
'''
PANEL_JS = '''
const PNL=$('panel'),PLOT=$('plot');let pxy=null,wasTag=false;
function placePanel(){if(!PLOT.offsetWidth)return;const tag=cur!=null&&PIN!==cur;PNL.classList.toggle('tag',tag);PNL.style.transition=(tag||wasTag)?'none':'left .3s ease,top .3s ease';wasTag=tag;const pr=PLOT.getBoundingClientRect(),PW=PLOT.offsetWidth,PH=PLOT.offsetHeight,k=pr.width/PW,w=PNL.offsetWidth,h=PNL.offsetHeight,m=16;
  const boxes=[...document.querySelectorAll('#pts .g')].map((g,i)=>{const r=[g.querySelector('.dot'),g.querySelector('.lab')].map(e=>e.getBoundingClientRect());
    return{i,l:(Math.min(r[0].left,r[1].left)-pr.left)/k,t:(Math.min(r[0].top,r[1].top)-pr.top)/k,r:(Math.max(r[0].right,r[1].right)-pr.left)/k,b:(Math.max(r[0].bottom,r[1].bottom)-pr.top)/k}});
  const me=cur!=null?boxes[cur]:null,cx=me?(me.l+me.r)/2:PW/2,cy=me?(me.t+me.b)/2:PH/2;
  const score=(x,y)=>{let sc=0;boxes.forEach(b=>{const pad=b===me?14:6;if(b.r>x-pad&&b.l<x+w+pad&&b.b>y-pad&&b.t<y+h+pad)sc+=b===me?1e4:10});
    const dx=Math.max(x-cx,0,cx-(x+w)),dy=Math.max(y-cy,0,cy-(y+h));return sc+Math.hypot(dx,dy)/(tag?3:25)};
  let best=null,bs=1e9;const st=tag?8:20;for(let x=m;x<=PW-w-m;x+=st)for(let y=m;y<=PH-h-m;y+=st){const sc=score(x,y);if(sc<bs){bs=sc;best=[x,y]}}
  if(!tag&&pxy&&pxy[0]<=PW-w-m&&pxy[1]<=PH-h-m&&score(pxy[0],pxy[1])<=bs+.8)best=pxy;
  if(!tag)pxy=best;PNL.style.left=best[0]+'px';PNL.style.top=best[1]+'px'}
const _pp=paint;paint=function(){_pp();placePanel()};
addEventListener('resize',placePanel);let lastSz='';new ResizeObserver(()=>{const z=PNL.offsetWidth+'x'+PNL.offsetHeight;if(z!==lastSz){lastSz=z;placePanel()}}).observe(PNL);placePanel();if(document.fonts)document.fonts.ready.then(placePanel);
'''


_Y = json.loads((ROOT / 'src' / 'years.json').read_text())
YEARS = {k: v for k, v in _Y.items() if not k.startswith('_')}
GOLD = _Y.get('_gold', {})

# Era axis: the same chart, with the x axis switched from tempo to the year each genre took shape.
# Dots, labels and lineage lines slide to their new places; the light-to-dark axis, zoom and panel stay as they are.
ERA_CSS = '''
.vw{display:flex;border:1px solid #34343A;border-radius:18px;overflow:hidden;flex-shrink:0}
#site .vw button,.ctl .vw button,.bar .vw button{background:none;border:0;color:#9A988F;font:600 13px 'Space Grotesk',system-ui,sans-serif;padding:7px 12px;min-height:34px;cursor:pointer;white-space:nowrap}
#site .vw button[aria-pressed=true],.ctl .vw button[aria-pressed=true],.bar .vw button[aria-pressed=true]{background:#E3FF4A;color:#0E0E10}
.opts{display:flex;align-items:center;border:1px solid #34343A;border-radius:18px;min-height:34px;flex-shrink:0;margin-left:10px}
.opts .fx{border-left:1px solid #34343A}
.fam{display:flex;align-items:center;gap:6px;padding:0 12px;align-self:stretch;color:#9A988F;font:600 13px 'Space Grotesk',system-ui,sans-serif;cursor:pointer;white-space:nowrap}
.fam input{accent-color:#E3FF4A;width:15px;height:15px;margin:0;cursor:pointer}
.ctl{display:none!important;position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:55;display:flex;gap:8px;transition:opacity .2s}
.axw{display:flex;justify-content:center;margin:14px 0 6px;width:100%;box-sizing:border-box;align-self:stretch;position:relative;z-index:5}.axw.float{width:auto}.axw.float{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);margin:0;z-index:55;transition:opacity .2s}.axw.float .vw{box-shadow:0 6px 20px rgba(0,0,0,.45)}body.sheet>.axw{opacity:0;pointer-events:none}
@media(max-width:760px){#site .cog{width:30px;height:30px;margin-left:auto}#site .cog svg{width:17px;height:17px}}@media(max-width:440px){#site{gap:7px!important;padding:0 7px!important}#site .tabs{gap:8px!important}#site .cog{width:28px;height:28px}}
.axw .vw{background:#18181B;border-radius:22px}.axw .vw button{background:none;border:0;color:#9A988F;font:600 14px 'Space Grotesk',system-ui,sans-serif;padding:8px 16px;min-height:36px;cursor:pointer}
.axw .vw button[aria-pressed=true]{background:#E3FF4A;color:#0E0E10}
#site .cog{margin-left:auto;flex:none;background:none;border:1px solid #34343A;border-radius:50%;width:34px;height:34px;display:grid;place-items:center;color:#C9C7BF;cursor:pointer;padding:0}
#site .cog:hover,#site .cog[aria-expanded=true]{color:#0E0E10;background:#E3FF4A;border-color:#E3FF4A}
#site .setp,#site .setp *{color:var(--ink,#E9E7E0)!important}#site .setp .opts,#site .setp .fam{background:none!important}
#site .setp{position:absolute;top:50px;right:12px;background:#18181B!important;border:1px solid #34343A!important;border-radius:14px;padding:12px 14px;box-shadow:0 10px 30px rgba(0,0,0,.5);z-index:60}
#site .setp .opts{display:flex;flex-direction:column;gap:12px;margin:0;padding:0;border:0;border-radius:0;min-height:0;align-items:flex-start;max-width:none}#site .setp .fx{border:0}#site .setp .fam{padding:0;align-self:auto;font:600 14px 'Space Grotesk',system-ui,sans-serif}#site .setp .fam input{width:16px;height:16px;margin:0}#site .setp .fam{font-size:14px;color:#E9E7E0;display:flex;gap:8px;align-items:center;white-space:nowrap;cursor:pointer}
.ctl>*{background:#18181B;box-shadow:0 6px 20px rgba(0,0,0,.45)}
.ctl{flex-wrap:wrap;justify-content:center;width:max-content;max-width:calc(100vw - 20px)}
.ctl .opts{margin:0;min-height:38px}.ctl .fam{font-size:13px}
body.sheet>.ctl{opacity:0;pointer-events:none}
.ctl .vw button{padding:8px 14px;font-size:14px}
.side{display:flex;flex-direction:column;align-items:flex-end;gap:22px;flex-shrink:0}
.bar{display:flex;gap:10px;align-items:center}
.bar .vw{border-radius:22px}.bar .vw button{padding:9px 18px;font-size:15px;min-height:42px}
.bar .opts{margin:0;min-height:42px;border-radius:22px}.bar .fam{font-size:15px;padding:0 16px;gap:8px}.bar .fam input{width:17px;height:17px}
.vw .vl{color:#77756E;font:600 12px 'Space Grotesk',system-ui,sans-serif;padding:0 4px 0 12px;align-self:center}
body>.vw{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:55;background:#18181B;box-shadow:0 6px 20px rgba(0,0,0,.45);transition:opacity .2s}
body.sheet>.vw{opacity:0;pointer-events:none}
body>.vw button{padding:8px 14px;font-size:14px}
#pts .g{transition:left .7s cubic-bezier(.4,0,.2,1)}
#pts .lab{transition:left .35s ease,top .35s ease,transform .35s ease}
#pts .lead{position:absolute;left:0;top:0;height:0;border-top:1.5px solid currentColor;opacity:.85;transform-origin:0 0;pointer-events:none;transition:opacity .35s ease}
.lk{transition:left .7s cubic-bezier(.4,0,.2,1),top .7s cubic-bezier(.4,0,.2,1),width .7s cubic-bezier(.4,0,.2,1),transform .7s cubic-bezier(.4,0,.2,1)}
#grid{transition:opacity .25s ease}
body.era #pts .rg{display:none}
.mgold{position:absolute;left:40px;right:0;background:rgba(194,120,0,.07);border-top:1px solid rgba(194,120,0,.22);border-bottom:1px solid rgba(194,120,0,.22);pointer-events:none}
.mzone{background:none;border-bottom:0;border-top:1px solid rgba(46,46,51,.45)}.mzone span{color:#9A988F!important}
.mgold span{position:absolute;left:0;top:8px;writing-mode:vertical-rl;transform:rotate(180deg);font-size:9px;line-height:10px;letter-spacing:.1em;text-transform:uppercase;color:#FFB547;font-weight:700;white-space:nowrap}
#mplot .g{transition:left .5s ease,top .5s ease}
/* phones held sideways and small tablets: keep the top bar on one line */
@media(min-width:761px) and (max-width:1000px){#site{gap:10px!important;padding:0 10px!important}#site .tabs{gap:10px!important}#site a,#site .home{white-space:nowrap}#site .tabs a{font-size:14px}#site .home{font-size:15px!important}#site .vw button{padding:6px 9px;font-size:12px}.opts{margin-left:6px}.fam{padding:0 8px;font-size:12px;gap:5px}}
@media (prefers-reduced-motion:reduce){#pts .g,#pts .lab,.lk,#grid,#mplot .g{transition:none}}
'''
ERA_JS = '''
// x axis: tempo or era (see ERA_CSS)
(()=>{const YR=%s,GOLD=%s,PHQ=matchMedia('(max-width:760px)');
// the era scale, the same rule on every guide: width follows the genres, so each year with genres gets room for its dots and a gap between years costs a little,
// growing only slowly with its length; a share of plain linear time is mixed back in, larger for short spans, so a modern guide stays close to a true timeline
const ys=D.map(d=>YR[d[0]]),E0=Math.floor((Math.min(...ys)-3)/10)*10,E1=Math.ceil((Math.max(...ys)+4)/10)*10,XF=(()=>{const c={};ys.forEach(y=>c[y]=(c[y]||0)+1);
  const u=Object.keys(c).map(Number).sort((a,b)=>a-b),gc=g=>Math.min(g,4)/4+.35*Math.log2(1+Math.max(0,g-4)),k=[[u[0]-3,0]];let t=1.5;k.push([u[0],t]);
  for(let i=1;i<u.length;i++){t+=(c[u[i-1]]+c[u[i]])/2+gc(u[i]-u[i-1]);k.push([u[i],t])}t+=1.5;k.push([u[u.length-1]+4,t]);
  const a=k[0][0],b=k[k.length-1][0],L=Math.min(.6,Math.max(.1,70/(b-a)));
  return y=>{let d=y<=a?0:1;if(y>a&&y<b)for(let i=1;i<k.length;i++)if(y<=k[i][0]){const[p,q]=k[i-1],[r,s]=k[i];d=(q+(y-p)/(r-p)*(s-q))/t;break}return L*(y-a)/(b-a)+(1-L)*d}})(),
  XE=y=>Math.round(XF(y)*W);
// dots that would sit on each other are nudged sideways, the smallest move either way, earliest year first; a nudge may never put a genre before its parent or after its child
const EX=[],done=[],yr=i=>YR[D[i][0]];[...D.keys()].sort((a,b)=>yr(a)-yr(b)||a-b).forEach(i=>{const x0=XE(yr(i)),y=Y(D[i][2]);let x=x0;for(let k=0;k<60;k++){const c=x0+(k%%2?1:-1)*Math.ceil(k/2)*8;if(done.some(j=>Math.abs(EX[j]-c)<26&&Math.abs(Y(D[j][2])-y)<20))continue;if(TREE.some(([p,q])=>(q===D[i][0]&&idx[p]!=null&&EX[idx[p]]!=null&&yr(idx[p])<yr(i)&&EX[idx[p]]>=c)||(p===D[i][0]&&idx[q]!=null&&EX[idx[q]]!=null&&yr(idx[q])>yr(i)&&EX[idx[q]]<=c)))continue;x=c;break}EX[i]=x;done.push(i)});
let era=false;window.ERA_ON=()=>era;window.ERA_Y=i=>YR[D[i][0]];
const G=$('grid'),gT=G.innerHTML,tmp=document.createElement('div');tmp.innerHTML=gT;
let gE=[...tmp.children].filter(e=>/left:0;right:0|left:-22px/.test(e.getAttribute('style'))).map(e=>e.outerHTML).join('');
// golden eras: faint bands behind the dots, named along the top (a narrow band's name gets 150px, centred, so it doesn't stack word by word)
window.ERA_GOLD=GOLD;
GOLD.forEach(([a,b,n])=>{const l=XE(a),r=XE(b+1);gE+=`<div class="ab" style="top:0;bottom:0;left:${l}px;width:${r-l}px;background:rgba(194,120,0,.07);border-left:1px solid rgba(194,120,0,.22);border-right:1px solid rgba(194,120,0,.22)"></div><div class="ab" style="bottom:calc(100%% + 6px);left:${(l+r)/2-Math.max(r-l,150)/2}px;width:${Math.max(r-l,150)}px;text-align:center;font-size:11px;line-height:1.25;letter-spacing:.1em;text-transform:uppercase;color:#FFB547;font-weight:700">${n}</div>`});
ERA_TK(E0,E1,XE,70).forEach(y=>{const x=XE(y);gE+=`<div class="ab" style="top:0;bottom:0;left:${x}px;border-left:1px dashed #232327"></div>`+(y<E1?`<div class="ab" style="top:752px;left:${x}px;transform:translateX(-50%%);font-size:14px;color:#9A988F;font-weight:500">${y}</div>`:'')})
const axt=[...document.querySelectorAll('#poster .axt')].find(e=>/tempo/i.test(e.textContent)),axT=axt&&axt.textContent;
const lede=document.querySelector('#poster .lede'),ledeT=lede&&lede.textContent;
const fd=document.querySelector('#poster .foot>div'),fdT=fd&&fd.textContent;
const gs=[...document.querySelectorAll('#pts .g')],labs=gs.map(g=>g.querySelector('.lab')),rgs=gs.map(g=>g.querySelector('.rg')),rgT=rgs.map(r=>r&&r.textContent);
let sideT=null,sideE=null;
function placeEra(xf,pref){xf=xf||(i=>EX[i]);// labels go right or left of the dot, nudged up or down, or just above or below it; never over a dot or a label.
  // Greedy placement depends on the order, so many orders are tried and the layout whose furthest label is closest wins.
  let seed=7;const rnd=()=>(seed=(seed*16807)%%2147483647)/2147483647;
  const base=[...D.keys()].sort((a,b)=>YR[D[a][0]]-YR[D[b][0]]||D[b][2]-D[a][2]);let best=null;
  for(let t=0;t<160;t++){let ord=base.slice();if(t){for(let k=ord.length-1;k>0;k--){const j=Math.floor(rnd()*(k+1));[ord[k],ord[j]]=[ord[j],ord[k]]}}
    if(best&&best.fail.length)ord=[...best.fail,...ord.filter(i=>!best.fail.includes(i))];
    const r=tryEra(ord,xf,pref);if(!best||r.fail.length<best.fail.length||(r.fail.length===best.fail.length&&(r.max<best.max||(r.max===best.max&&r.sum<best.sum))))best=r}
  best.fail.forEach(i=>console.warn('label: no room for',D[i][0]));return best.out}
function tryEra(ord,xf,pref){
  const boxes=D.map((d,i)=>{const x=xf(i),y=Y(d[2]);return{l:x-9,r:x+9,t:y-9,b:y+9}}),placed=[...boxes],out=[],fail=[];let max=0,sum=0;
  ord.forEach(i=>{const x=xf(i),y=Y(D[i][2]),w=labs[i].offsetWidth,h=labs[i].offsetHeight;const C=[];
    for(const dy of [0,-10,10,-18,18,-26,26,-34,34,-44,44,-54,54,-64,64,-76,76])for(const s of ['R','L'])C.push({s,dy,c:Math.abs(dy)+(pref?(s===pref(i)?0:3):(s==='L'?2:0)),L:s==='R'?x+16:x-16-w,T:y-h/2+dy});
    for(const s of ['T','B'])for(const dx of [0,-12,12,-24,24])C.push({s,dy:0,dx,c:12+Math.abs(dx),L:x-w/2+dx,T:s==='T'?y-11-h:y+11});
    C.sort((a,b)=>a.c-b.c);let best=null;
    for(const k of C){const bx={l:k.L,r:k.L+w,t:k.T,b:k.T+h};if(bx.l<-4||bx.r>W+60||bx.t<-8||bx.b>H+40)continue;
      if(!placed.some(p=>p!==boxes[i]&&bx.l<p.r+4&&bx.r>p.l-4&&bx.t<p.b&&bx.b>p.t)){best={...k,bx};break}}
    if(!best){fail.push(i);let lo=1e9;for(const k of C){const bx={l:k.L,r:k.L+w,t:k.T,b:k.T+h};if(bx.l<-4||bx.r>W+60||bx.t<-8||bx.b>H+40)continue;
      let o=0;for(const p of placed){if(p===boxes[i])continue;const ox=Math.min(bx.r,p.r+4)-Math.max(bx.l,p.l-4),oy=Math.min(bx.b,p.b)-Math.max(bx.t,p.t);if(ox>0&&oy>0)o+=ox*oy}
      o+=k.c*4;if(o<lo){lo=o;best={...k,bx}}}if(!best)best={s:'R',dy:0,c:0,bx:null}}if(best.bx)placed.push(best.bx);max=Math.max(max,best.c);sum+=best.c;
    let lead=null;if(best.bx&&best.c>11){const px=Math.max(best.bx.l,Math.min(x,best.bx.r)),py=Math.max(best.bx.t,Math.min(y,best.bx.b)),dx=px-x,dy=py-y,len=Math.hypot(dx,dy);if(len>12)lead={len:len-9,ang:Math.atan2(dy,dx)*180/Math.PI}}
    out[i]=best.s==='T'||best.s==='B'?{left:best.dx+'px',top:(best.s==='T'?-11:11)+'px',transform:best.s==='T'?'translate(-50%%,-100%%)':'translate(-50%%,0)',textAlign:'center'}
      :{left:(best.s==='L'?-16:16)+'px',top:best.dy+'px',transform:best.s==='L'?'translate(-100%%,-50%%)':'translateY(-50%%)',textAlign:best.s==='L'?'right':''};out[i].lead=lead});
  return {out,fail,max,sum}}
function links(){LK.forEach((l,k)=>{const A=D[l.a],B=D[l.b],xa=era?EX[l.a]:X(A[1]),xb=era?EX[l.b]:X(B[1]),ay=Y(A[2]),dx=xb-xa,dy=Y(B[2])-ay,e=lkEls[k];
  e.style.left=xa+'px';e.style.top=ay+'px';e.style.width=Math.round(Math.hypot(dx,dy))+'px';e.style.transform=`rotate(${(Math.atan2(dy,dx)*180/Math.PI).toFixed(1)}deg)`})}
function apply(first){
  rgs.forEach((r,i)=>{if(r)r.textContent=era?String(YR[D[i][0]]):rgT[i]});
  document.body.classList.toggle('era',era);if(era&&!sideE)sideE=placeEra();if(!era&&!sideT)sideT=placeEra(i=>X(D[i][1]),i=>D[i][4]);
  gs.forEach((g,i)=>{g.style.left=(era?EX[i]:X(D[i][1]))+'px';const st=era?sideE[i]:sideT[i];Object.assign(labs[i].style,{left:st.left,top:st.top,transform:st.transform,textAlign:st.textAlign});
    let ld=g.querySelector('.lead');const L=(era?sideE:sideT)[i].lead;if(L&&!ld){ld=document.createElement('span');ld.className='lead';g.prepend(ld)}
    if(ld){ld.style.width=L?L.len+'px':'0';ld.style.transform=L?'rotate('+L.ang.toFixed(1)+'deg) translateX(9px)':'none';ld.style.opacity=L?'':'0'}});
  links();if(first)G.innerHTML=era?gE:gT;else{G.style.opacity=0;setTimeout(()=>{G.innerHTML=era?gE:gT;G.style.opacity=1},250)}
  if(axt)axt.textContent=era?'Era: the year each genre took shape':axT;
  if(lede)lede.textContent=era?ledeT.replace(/^Tempo across the bottom/,'Era across the bottom'):ledeT;
  if(fd)fd.textContent=era?fdT.replace(/^Dots sit at a typical tempo; small print shows the usual range\\./,'Dots sit at the year each genre took shape, shown in small print.'):fdT;
  setTimeout(()=>{placePanel();moodI=-1;mood()},750);if(window.MLAY)MLAY()}
const vw=document.createElement('div');vw.className='vw';vw.setAttribute('role','group');vw.setAttribute('aria-label','Across the bottom');
vw.innerHTML='<button type="button" data-v="tempo">Tempo</button><button type="button" data-v="era">Era</button>';
const famw=document.createElement('div');famw.className='opts';famw.innerHTML='<label class="fam"><input type="checkbox"> Whole family tree</label><label class="fam fx"><input type="checkbox" checked> Light effects</label>';
// Light effects: the page brightening and darkening with each genre; off keeps the page plain
const fxBox=famw.querySelector('.fx input');try{fxBox.checked=localStorage.getItem('fx')!=='0'}catch(e){}window.FX_OFF=!fxBox.checked;
fxBox.addEventListener('change',()=>{window.FX_OFF=!fxBox.checked;try{localStorage.setItem('fx',fxBox.checked?'1':'0')}catch(e){}moodI=-1;mood()});
// on phones both controls float together at the bottom, side by side
const ctl=document.createElement('div');ctl.className='ctl';
// unticked: a genre's parents and children; ticked: every ancestor and descendant, fading with distance
const famBox=famw.querySelector('.fam input');try{famBox.checked=window.FAM_ALL=localStorage.getItem('tree')==='1'}catch(e){}
famBox.addEventListener('change',()=>{window.FAM_ALL=famBox.checked;try{localStorage.setItem('tree',famBox.checked?'1':'0')}catch(e){}paint();if(window.MLAY)MLAY()});
// on bigger screens they sit in the poster, under the legend, just above the chart
const bar=document.createElement('div');bar.className='bar';const lg=document.querySelector('#poster .legend');let side=null;
if(lg){side=document.createElement('div');side.className='side';lg.before(side);side.append(lg,bar)}
// below 1200px the poster shrinks too far for the controls to be tappable, so they float at the bottom as on phones
const BQ=matchMedia('(max-width:1199px)');
// Tempo/Era sits under the x-axis; the two display settings live behind a cog at the right of the nav
const axw=document.createElement('div');axw.className='axw';axw.append(vw);
const chartEl=document.querySelector('#poster .chart'),posterEl=document.getElementById('poster');
const cog=document.createElement('button');cog.type='button';cog.className='cog';cog.setAttribute('aria-label','Settings');cog.setAttribute('aria-expanded','false');
cog.innerHTML='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M19.4 13a7.6 7.6 0 0 0 0-2l2.1-1.6-2-3.5-2.5 1a7.4 7.4 0 0 0-1.7-1L15 3.3h-4l-.4 2.6a7.4 7.4 0 0 0-1.7 1l-2.5-1-2 3.5L6.6 11a7.6 7.6 0 0 0 0 2l-2.1 1.6 2 3.5 2.5-1a7.4 7.4 0 0 0 1.7 1l.4 2.6h4l.4-2.6a7.4 7.4 0 0 0 1.7-1l2.5 1 2-3.5zM13 15.5a3.5 3.5 0 1 1 0-7 3.5 3.5 0 0 1 0 7z" transform="translate(-1 0)"/></svg>';
const setp=document.createElement('div');setp.className='setp';setp.hidden=true;setp.append(famw);
const siteNav=document.getElementById('site');if(siteNav){siteNav.append(cog,setp)}
cog.addEventListener('click',e=>{e.stopPropagation();setp.hidden=!setp.hidden;if(!setp.hidden)setp.style.setProperty('--ink',INK(getComputedStyle(setp).backgroundColor));cog.setAttribute('aria-expanded',String(!setp.hidden))});
document.addEventListener('click',e=>{if(!setp.hidden&&!setp.contains(e.target)&&e.target!==cog){setp.hidden=true;cog.setAttribute('aria-expanded','false')}});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!setp.hidden){setp.hidden=true;cog.setAttribute('aria-expanded','false');cog.focus()}});
// phones use the vertical layout, where tempo runs down the page: there the switch floats at the bottom instead
const PQ=matchMedia('(max-width:760px)');
const home=()=>{if(PQ.matches){axw.classList.add('float');if(axw.parentNode!==document.body)document.body.append(axw);return}
  axw.classList.remove('float');const t=chartEl;if(t&&axw.previousElementSibling!==t)t.after(axw);requestAnimationFrame(alignAx)};PQ.addEventListener('change',home);
// line the switch up with the middle of the plot (the x-axis title), not the page
function alignAx(){vw.style.marginLeft='';if(axw.classList.contains('float')||!chartEl)return;const xs=[...chartEl.querySelectorAll('.axt')];if(!xs.length)return;
  const x=xs.reduce((a,b)=>b.getBoundingClientRect().bottom>a.getBoundingClientRect().bottom?b:a),r=x.getBoundingClientRect();axw.style.justifyContent='flex-start';
  const c=axw.getBoundingClientRect(),k=c.width/axw.offsetWidth||1,v=vw.getBoundingClientRect();vw.style.marginLeft=Math.max(0,(r.left+r.width/2-c.left-v.width/2)/k)+'px';
  // correct for anything the first estimate missed (padding, scaling) by measuring once more
  const v2=vw.getBoundingClientRect(),d=(r.left+r.width/2)-(v2.left+v2.width/2);if(Math.abs(d)>1)vw.style.marginLeft=Math.max(0,parseFloat(vw.style.marginLeft)+d/k)+'px'}
addEventListener('resize',()=>requestAnimationFrame(alignAx));addEventListener('load',alignAx);if(document.fonts)document.fonts.ready.then(alignAx);setTimeout(alignAx,900);if(window.ResizeObserver&&chartEl)new ResizeObserver(()=>requestAnimationFrame(alignAx)).observe(chartEl);
function set(v,first){era=v==='era';if(!first)try{localStorage.setItem('axis2',v)}catch(e){}vw.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===v));
  if(first)document.querySelectorAll('#pts .g,#pts .lab,.lk').forEach(e=>{e.style.transition='none';requestAnimationFrame(()=>requestAnimationFrame(()=>e.style.transition=''))});apply(first)}
vw.addEventListener('click',e=>{const b=e.target.closest('button');if(b&&b.dataset.v!==(era?'era':'tempo'))set(b.dataset.v)});
home();BQ.addEventListener('change',home);
let v0=PHQ.matches?'era':'tempo';try{v0=new URLSearchParams(location.search).get('axis')||localStorage.getItem('axis2')||v0}catch(e){}if(window.ERA_ONLY)v0='era';
if(v0==='era')G.innerHTML=gE;const go=()=>set(v0==='era'?'era':'tempo',true);if(document.fonts)document.fonts.ready.then(go);else go();})();
'''


SITE = 'https://lightordark.co.uk'


def og_url(img):
    # the content hash makes WhatsApp, Slack and the rest fetch the image again whenever it changes
    f = ROOT / 'og' / f'{img}.png'
    return f"{SITE}/og/{img}.png" + (f"?h={hashlib.md5(f.read_bytes()).hexdigest()[:8]}" if f.exists() else '')


def head_meta(title, desc, path, img, alt='genres plotted by tempo against how light or dark they feel'):
    e = lambda t: html.escape(t, quote=True)
    url = SITE + path
    if not (ROOT / 'og' / f'{img}.png').exists():
        img = 'home'
    return f"""<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0E0E10">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Light or dark?">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_url(img)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(title)}: {e(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{og_url(img)}">
"""


def build_page(name, title):
    missing = [r for r in re.findall(r"^\['([^']+)'", (ROOT / 'src' / f'{name}.html').read_text(), re.M) if r not in EXTRA[name]]
    assert not missing, (name, missing)
    src = (ROOT / 'src' / f'{name}.html').read_text()
    src = src.replace('<meta name="claude:search"', '<meta name="description"')
    desc = re.search(r'<meta name="description" content="([^"]*)"', src)[1]
    src = src.replace('<title>', head_meta(f'Light or dark? {title}', html.unescape(desc), f'/{name}/', name) + '<title>', 1)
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
    a = 'Math.min(1.25,Math.max(.55,Math.min(window.innerWidth/1600,(window.innerHeight-52)/1200)))'
    assert src.count(a) == 1, name
    src = src.replace(a, 'Math.min(1.25,window.innerWidth/1600,Math.max(.55,(window.innerHeight-52)/1200))')
    # the page script is one {...} block: add the jump code inside it, before the closing brace
    i = src.rindex('}', 0, src.rindex('</script>'))
    loops = [r for r in EXTRA[name] if (ROOT / 'audio' / f'{slug(r)}.m4a').exists()]
    tree = ERA_JS % (json.dumps(YEARS[name], ensure_ascii=False), json.dumps(GOLD.get(name, []), ensure_ascii=False)) if name in YEARS else ''
    if tree:
        missing = [d for d in re.findall(r"^\['([^']+)'", src, re.M) if d not in YEARS[name]]
        assert not missing, (name, 'no year for', missing)
    # light is on one scale across guides (LIGHT_SCALE.md), so each chart zooms its light axis to the guide's own range
    ls = [r[2] for r in read_data(src)[1]]
    lo, hi = max(0, math.floor(min(ls) - .4)), min(10, math.ceil(max(ls) + .4))
    yfn = f'Y=v=>Math.round(({hi}-v)/{hi - lo}*H)'
    if name in LIGHT_WARP:  # crowded guides: each whole point of light gets room by how many styles sit in it
        ks = list(range(lo, hi))
        wts = [(sum(k <= v < k + 1 or (k == hi - 1 and v == hi) for v in ls) + 1.5) ** .75 for k in ks]
        tot, acc, pts = sum(wts), 0, []
        for k, w in zip(ks, wts):
            pts.append([k, round(acc / tot, 4)]); acc += w
        pts.append([hi, 1.0])
        yfn = f'_LW={json.dumps(pts)},Y=v=>{{let k=1;while(k<_LW.length-1&&v>_LW[k][0])k++;const[a,p]=_LW[k-1],[b,q]=_LW[k];return Math.round((1-(p+(v-a)/(b-a)*(q-p)))*H)}}'
    for x, y in (('Y=v=>Math.round((10-v)/10*H)', yfn),
                 ('ylab.forEach((l,i)=>{const y=Y(i*2);', f'ylab.forEach((l,i)=>{{if(i*2<{lo}||i*2>{hi})return;const y=Y(i*2);')):
        assert src.count(x) == 1, (name, x)
        src = src.replace(x, y)
    i = src.rindex('}', 0, src.rindex('</script>'))
    # a style that appears in several guides keeps one tempo, light and year everywhere (src/shared.json)
    for r in read_data(src)[1]:
        sh = SHARED.get(r[0])
        if sh:
            assert r[2] == sh['light'] and (name == 'classical' or r[1] == sh['bpm']) and YEARS[name][r[0]] == sh['year'], (name, r[0], 'differs from src/shared.json')
    src = src[:i] + DRILL_JS + LOOP_JS % json.dumps(loops, ensure_ascii=False) + ('window.REC_ONLY=1;\n' if name in REC_ONLY else '') + (REC_JS % json.dumps(REC[name], ensure_ascii=False) if name in REC else '') + ('window.MOOD_CURVE=%s;\n' % json.dumps(MOOD_CURVES[name]) if name in MOOD_CURVES else '') + FAMILY_JS + MOOD_JS + HEART_JS.replace('__GUIDE__', json.dumps([name, title], ensure_ascii=False)).replace('__HOMES__', json.dumps({r: [HOME[r], {p: t for p, t, _ in PAGES}[HOME[r]]] for r in _occ if r in HOME and name in _occ[r] and HOME[r] != name}, ensure_ascii=False)) + PANEL_JS + MOBILE_JS + tree + (REC_UI if name in REC and name not in REC_ONLY else '') + src[i:]
    src = src.replace('</style>', MOOD_CSS + TAG_CSS + HEART_CSS + MOBILE_CSS + (ERA_CSS if name in YEARS else '') + (REC_CSS if name in REC else '') + ('#snd,.foot{display:none!important}' if name in REC_ONLY else '') + ('.vw{display:none!important}' if name == 'classical' else '') + '</style>', 1)
    assert src.count('<div id="poster">') == 1 and src.count('<div id="wrap">') == 1
    src = src.replace('<div id="wrap">', '<div id="sky"></div>\n<div id="dusk"></div>\n<div id="wrap">', 1)
    src = src.replace('<div id="poster">', '<div id="poster">\n<div id="night"></div>', 1)
    if name in REC_ONLY:
        src = src.replace('Tap a genre to hear its loop', 'Tap a genre to hear real records')
        # older guides were written for the generated loops: point their copy at the records instead
        src = re.sub(r'Hover a genre to hear an? (?:loop|band loop|beat|groove|combo) and see', 'Hover a genre to hear real records and see', src)
        src = re.sub(r'Turn sound on, then hover any genre to hear a short [a-z ]+ made in your browser at that tempo and mood\.',
                     'Click any genre to hear 30-second previews of real records from Deezer. After that first click, hovering plays them too.', src)
        src = re.sub(r'hear a short generated (?:band loop|loop|beat|groove)', 'hear 30-second previews of real records', src)
        src = src.replace('Loops are generated, not real records.', 'Real records: 30-second previews from Deezer.')
    # the chart explains itself: drop the 'Tempo across the bottom, light to dark up the side…' line
    src = re.sub(r'<p class="lede">[^<]*across the bottom, light to dark up the side[^<]*</p>\s*', '', src)
    if name == 'classical':
        src = src.replace('Tap a genre to hear real records', 'Tap a style to hear real recordings')
    src = theme(name, src)
    out = ROOT / name / 'index.html'
    out.parent.mkdir(exist_ok=True)
    if name == 'classical':
        src = src.replace('Key artists', 'Key composers')
    out.write_text(src)
    return read_data(src)


TAG = {'flamenco': 'Cante jondo and Paco de Lucía to Rosalía', 'andes': 'Chacarera and huayno to rock nacional and chicha', 'eastasia': 'Guqin and pansori to Cui Jian, trot and K-pop', 'prog': 'Pink Floyd and Magma to King Gizzard', 'goth': 'Bauhaus and Throbbing Gristle to Lebanon Hanover', 'punk': 'The Ramones and Crass to IDLES', 'caribbean': 'Calypso and steelpan to zouk, kompa and soca', 'funk': 'James Brown and the Meters to Vulfpeck and future funk', 'rnb': 'New jack swing and TLC to Frank Ocean and SZA', 'techno': 'Detroit and Tresor to hypnotic and hard techno', 'eurosong': 'Piaf and Sanremo to schlager and Eurovision', 'lounge': 'Mantovani and Martin Denny to Café del Mar', 'opera': 'Monteverdi and Mozart to Sondheim and Hamilton', 'trance': 'Dream trance and Goa to hardstyle and speedcore', 'dance': 'Acid house to the jungle revival', 'rock': 'Rock and roll and all its children',
       'hiphop': 'Old school to drill', 'soul': 'Doo-wop, Motown, P-Funk and Studio 54',
       'jazz': 'Ragtime to the London scene', 'reggae': 'Mento and ska to dancehall',
       'country': 'Old-time string bands to indie folk', 'classical': 'Gregorian chant to minimalism, by year',
       'electronic': 'Kraftwerk to amapiano and hyperpop', 'latin': 'Son and salsa to corridos tumbados',
       'pop': 'Tin Pan Alley to K-pop and Billie Eilish', 'blues': 'Spirituals and the Delta to Kirk Franklin',
       'african': 'Highlife and Afrobeat to Afrobeats', 'indian': 'Dhrupad and qawwali to Punjabi rap',
       'seasia': 'Gamelan and luk thung to P-pop', 'mideast': 'Sufi ney and Umm Kulthum to mahraganat',
       'ambient': 'Satie and drone to IDM and lo-fi beats', 'metal': 'Black Sabbath to BABYMETAL',
       'videogame': 'Arcade bleeps to Undertale and Genshin',
       'christmas': 'Plainchant and carols to Mariah Carey',
       'japan': 'Gagaku and enka to city pop and YOASOBI',
       'brazil': 'Choro and samba to funk carioca and piseiro',
       'celtic': 'Sean-nós and pibroch to Riverdance and Lankum',
       'pacific': 'Hula and slack key to AC/DC and Lorde',
       'balkans': 'Byzantine chant and klezmer to turbo-folk and Molchat Doma',
       'house': 'Disco and Frankie Knuckles to amapiano and slap house',
       'film': 'Silent film and Max Steiner to Hans Zimmer and Hildur Guðnadóttir',
       'indie': 'The Velvet Underground to black midi'}


# The home page map: one bubble per guide inside a big copy of the logo, light on the cream half, dark on the black half.
GROUP_COL = {'Dance': '#B98CFF', 'Roots': '#FF5A4E', 'Groove': '#FFB13B', 'World': '#2EC4B6', 'Concert': '#5C9BFF', 'Pop': '#FF77C8', 'Misc': '#B5AE9E'}
MAPLAB = {'flamenco': 'Flamenco', 'andes': 'Andes', 'eastasia': 'China, Korea', 'prog': 'Prog', 'goth': 'Goth', 'punk': 'Punk', 'caribbean': 'Caribbean', 'funk': 'Funk', 'rnb': 'R&B', 'techno': 'Techno', 'eurosong': 'Euro song', 'lounge': 'Lounge', 'opera': 'Opera', 'trance': 'Trance', 'dance': 'UK dance', 'hiphop': 'Hip hop', 'soul': 'Soul', 'country': 'Country', 'blues': 'Blues', 'african': 'African',
          'indian': 'Indian', 'seasia': 'SE Asia', 'mideast': 'Mid East', 'ambient': 'Ambient', 'videogame': 'Games', 'christmas': 'Christmas',
          'japan': 'Japan', 'brazil': 'Brazil', 'celtic': 'Celtic', 'pacific': 'Pacific', 'balkans': 'Balkans', 'film': 'Film', 'house': 'House', 'indie': 'Indie', 'electronic': 'Electronic', 'latin': 'Latin', 'classical': 'Classical'}


def logo_map(info, group_of, up='../'):
    import statistics as st, math
    cx, cy, R = 640, 700, 340
    med = {}
    for name, (title, fam, rows) in info.items():
        bpms = [r[1] for r in rows]
        med[name] = (st.median(r[2] for r in rows), st.median(bpms) if len(set(bpms)) > 1 else None)
    ls = [l for l, _ in med.values()]; bs = [b for _, b in med.values() if b]
    lo_l, hi_l, lo_b, hi_b = min(ls), max(ls), min(bs), max(bs)
    rad = {n: 12 + len(info[n][2]) ** .5 * 2.1 for n in info}
    lab = {n: MAPLAB.get(n, info[n][0]) for n in info}
    bw = {n: max(2 * rad[n], len(lab[n]) * 12.5) + 14 for n in info}
    bh = {n: 2 * rad[n] + 36 for n in info}
    P = {}
    # place by rank, so the lighter half of the guides sits on the cream side and the faster half up top
    rl = {n: i for i, n in enumerate(sorted(med, key=lambda n: -med[n][0]))}
    timed = sorted((n for n in med if med[n][1]), key=lambda n: med[n][1])
    rb = {n: i / (len(timed) - 1) for i, n in enumerate(timed)}
    for n in med:
        x = cx + (rl[n] / (len(med) - 1) - .5) * 2 * R * .7
        y = cy + 10 - (rb.get(n, .5) - .5) * 2 * R * .7
        P[n] = [x, y]
    left = {n: P[n][0] < cx for n in P}
    for _ in range(1500):  # nudge bubbles and labels apart, keep each on its own half and inside the face
        for a in P:
            for c in P:
                if a < c:
                    dx, dy = P[c][0] - P[a][0], P[c][1] - P[a][1]
                    ox, oy = (bw[a] + bw[c]) / 2 + 4 - abs(dx), (bh[a] + bh[c]) / 2 + 2 - abs(dy)
                    if ox > 0 and oy > 0:
                        if ox < oy:
                            s = (ox / 2 + .3) * (1 if dx >= 0 else -1); P[a][0] -= s; P[c][0] += s
                        else:
                            s = (oy / 2 + .3) * (1 if dy >= 0 else -1); P[a][1] -= s; P[c][1] += s
        for n in P:
            x, y = P[n]
            m = bw[n] / 2 + 8
            x = min(x, cx - m) if left[n] else max(x, cx + m)
            yc = y + 15  # the box centre sits a little below the bubble
            far = max(math.hypot(x + sx * bw[n] / 2 - cx, yc + sy * bh[n] / 2 - cy) for sx in (-1, 1) for sy in (-1, 1))
            if far > R - 24:
                k = (far - (R - 24)) * .5
                d = math.hypot(x - cx, yc - cy) or 1
                x -= (x - cx) / d * k; y -= (yc - cy) / d * k
            P[n] = [x, y]
    bub = ''
    for i, (n, (x, y)) in enumerate(sorted(P.items(), key=lambda kv: kv[1][0])):
        title, _, rows = info[n]
        col = GROUP_COL[group_of[n]]
        side = 'lt' if x < cx else 'dk'
        l, b = med[n]
        tell = f'{title}: {len(rows)} styles, average {l:.1f} out of 10 for light' + (f', about {round(b)} BPM' if b else '')
        bub += (f'<a href="{up}{n}/" class="bb {side}" data-g="{group_of[n]}" data-t="{html.escape(tell)}" style="--d:{i * 45}ms;--f:{(i * 7) % 11 * .3:.1f}s">'
                f'<g class="fl"><circle cx="{x:.0f}" cy="{y:.0f}" r="{rad[n]:.0f}" fill="{col}"/>'
                f'<text x="{x:.0f}" y="{y + rad[n] + 27:.0f}" text-anchor="middle">{html.escape(lab[n])}</text></g></a>')
    svg = (f'<svg class="lmap" viewBox="100 180 1080 930" role="img" aria-label="Each guide plotted from light on the left to dark on the right, faster towards the top">'
           f'<path class="band" pathLength="1" d="M220 660a420 420 0 0 1 840 0" fill="none" stroke="#F3F1EB" stroke-width="40" stroke-linecap="round"/>'
           f'<g class="cup l"><rect x="140" y="560" width="150" height="280" rx="75" fill="#F3F1EB"/><text transform="translate(227 700) rotate(-90)" text-anchor="middle" dy="12" class="ax">LIGHT</text></g>'
           f'<g class="cup r"><rect x="990" y="560" width="150" height="280" rx="75" fill="#F3F1EB"/><text transform="translate(1053 700) rotate(90)" text-anchor="middle" dy="12" class="ax">DARK</text></g>'
           f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#0D0D0F"/><path class="half" d="M{cx} {cy - R}a{R} {R} 0 0 0 0 {2 * R}z" fill="#F3F1EB"/>'
           f'<g class="bubs">{bub}</g>'
           f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#F3F1EB" stroke-width="40"/></svg>')
    chips = ''.join(f'<button type="button" data-g="{g}"><i style="background:{c}"></i>{g}</button>' for g, c in GROUP_COL.items())
    return (f'<section class="lwrap"><div class="lfig">{svg}</div><div class="ltxt"><h3>Every guide, light to dark</h3>'
            f'<p>Each bubble is a guide, ranked by the average of its styles: the lighter half of the guides on the cream side, the darker half on the black side, faster ones higher up. Bigger bubbles hold more styles.</p>'
            f'<div class="chips">{chips}</div><p class="readout" aria-live="polite">Hover or tap a bubble to see what it is.</p></div></section>')


LMAP_CSS = """
.lwrap{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:28px;align-items:center;margin:10px 0 18px}
.lmap{width:100%;height:auto;display:block;overflow:visible}
.lmap .ax{font-family:'Archivo Black',sans-serif;font-size:34px;letter-spacing:.14em;fill:#0D0D0F}
.lmap .bb text{font:700 22px 'Space Grotesk',sans-serif;pointer-events:none}.lmap .bb.lt text{fill:#0D0D0F}.lmap .bb.dk text{fill:#F3F1EB}
.lmap .bb circle{stroke:#0D0D0F;stroke-width:3;transition:transform .25s cubic-bezier(.3,1.6,.5,1),opacity .2s;transform-box:fill-box;transform-origin:center}
.lmap .bb.dk circle{stroke:#F3F1EB}
.lmap .bb text{transition:opacity .2s}
.lmap .bb:hover circle,.lmap .bb:focus circle,.lmap .bb.on circle{transform:scale(1.22)}
.lmap.hl .bb circle,.lmap.hl .bb text{opacity:.15}.lmap.hl .bb.lit circle,.lmap.hl .bb.lit text,.lmap.hl .bb:hover circle,.lmap.hl .bb:hover text{opacity:1}
.lmap .fl{animation:bob 4.2s ease-in-out var(--f) infinite}
@keyframes bob{50%{transform:translateY(-7px)}}
.lmap .cup{transform-box:fill-box;transform-origin:center;animation:beat .6s ease-in-out infinite}
.lmap .cup.r{animation-delay:.3s}
@keyframes beat{50%{transform:scale(1.035)}}
.lmap.in .band{stroke-dasharray:1;stroke-dashoffset:1;animation:draw 1s cubic-bezier(.6,0,.2,1) forwards}
@keyframes draw{to{stroke-dashoffset:0}}
.lmap.in .half{transform-box:fill-box;transform-origin:right center;animation:wipe .9s .3s cubic-bezier(.6,0,.2,1) backwards}
@keyframes wipe{from{transform:scaleX(0)}}
.lmap.in .bb{animation:pop .55s calc(var(--d) + .7s) cubic-bezier(.3,1.6,.5,1) backwards}
.lmap .bb{transform-box:fill-box;transform-origin:center}
@keyframes pop{from{transform:scale(0);opacity:0}}
@media (prefers-reduced-motion:no-preference){.lmap:not(.in) .bb,.lmap:not(.in) .half,.lmap:not(.in) .band{opacity:0}}
@media (prefers-reduced-motion:reduce){.lmap *{animation:none!important;transition:none!important}}
.ltxt h3{border:0;padding:0;margin:0 0 10px}
.ltxt p{margin:0 0 16px;color:#B9B7AE;font-size:16px;line-height:1.5}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:16px}
.chips button{font:600 14px 'Space Grotesk',sans-serif;color:#F2F0EA;background:#151518;border:1px solid #34343A;border-radius:99px;padding:6px 12px;cursor:pointer}
.chips button i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:7px}
.chips button.on{border-color:#F2F0EA;background:#232327}
.ltxt .readout{min-height:3em;color:#F2F0EA;font-weight:600;font-size:18px}
@media (max-width:820px){.lwrap{grid-template-columns:1fr;gap:6px}.ltxt .readout{min-height:2.6em}}
"""

LMAP_JS = """<script>(()=>{const s=document.querySelector('.lmap');if(!s)return;const D=[...s.querySelectorAll('.bb')],out=document.querySelector('.readout'),B=[...document.querySelectorAll('.chips button')];let g=null,cur=null;
new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){s.classList.add('in');o.disconnect()}},{threshold:.25}).observe(s);
const show=a=>{out.textContent=a.dataset.t};
D.forEach(a=>{a.addEventListener('mouseenter',()=>show(a));a.addEventListener('focus',()=>show(a));
a.addEventListener('touchstart',e=>{if(cur!==a){e.preventDefault();cur&&cur.classList.remove('on');cur=a;a.classList.add('on');show(a);out.textContent+=' (tap again to open)'}},{passive:false})});
B.forEach(b=>b.addEventListener('click',()=>{g=g===b.dataset.g?null:b.dataset.g;B.forEach(x=>x.classList.toggle('on',x.dataset.g===g));s.classList.toggle('hl',!!g);D.forEach(a=>a.classList.toggle('lit',a.dataset.g===g))}))})()</script>"""


def scale_page(data):
    """/scale/: LIGHT_SCALE.md for readers, without the notes meant for whoever edits the guides."""
    md = (ROOT / 'LIGHT_SCALE.md').read_text()
    md = md.replace(' (from `src/shared.json`, the same in every guide)', '')
    def inl(t):
        t = html.escape(t)
        t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
        t = re.sub(r'(?<![*\w])\*([^*]+)\*(?![*\w])', r'<em>\1</em>', t)
        return re.sub(r'`(.+?)`', r'<code>\1</code>', t)
    out, rows, lst = [], [], []
    def flush():
        if lst: out.append('<ul>' + ''.join(f'<li>{x}</li>' for x in lst) + '</ul>'); lst.clear()
        if rows:
            h, *body = rows
            out.append('<table><tr>' + ''.join(f'<th>{c}</th>' for c in h) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in body) + '</table>'); rows.clear()
    for line in md.split('\n'):
        if 'src/' in line or 'build.py' in line or line.startswith('Every new guide is scored') or line.startswith('Every style in every guide has'):
            continue
        if line.startswith('|'):
            if set(line) <= set('|- '): continue
            rows.append([inl(c.strip()) for c in line.strip('|').split('|')]); continue
        if line.startswith('- '):
            lst.append(inl(line[2:])); continue
        flush()
        if line.startswith('# '): out.append(f'<h1>{inl(line[2:])}</h1>')
        elif line.startswith('## '): out.append(f'<h2>{inl(line[3:])}</h2>')
        elif line.strip(): out.append(f'<p>{inl(line)}</p>')
    flush()
    intro = '<p>Every style in every guide has a light score from 0, the darkest, to 10, the lightest, on one scale shared by all the guides. A 7 in Christmas music feels as light as a 7 in Metal, so a mostly bright guide sits mostly high and a mostly dark one mostly low.</p>'
    def q(a, f):
        a = sorted(a); i = (len(a) - 1) * f; lo = math.floor(i)
        return a[lo] + (a[math.ceil(i)] - a[lo]) * (i - lo)
    gcol = {g: c for (_, _, gs), c in zip(GROUPS, ['#B98CFF', '#FF7A52', '#FFC233', '#2EE6A8', '#5CC8FF', '#FF5FC8', '#B5AE9E']) for g in gs}
    spec = []
    for (name, title, _), (_, rows, _, _) in zip(PAGES, data):
        if name not in CHART_GUIDES: continue
        L = [r[2] for r in rows]
        spec.append((q(L, .5), name, title, q(L, .75), q(L, .25)))
    spec.sort(key=lambda r: -r[0])
    pct = lambda l: f'{(10 - l) * 10:.1f}%'
    lis = ''.join(f'<a href="/{n}/" style="--i:{i};--c:{gcol[n]};--m:{pct(m)};--a:{pct(a)};--w:{(a - b) * 10:.1f}%">'
                  f'<span class="nm">{html.escape(t)}</span><span class="track"><i class="band"></i><i class="pin"></i></span></a>'
                  for i, (m, n, t, a, b) in enumerate(spec))
    spectrum = ('<h2>Every guide on the scale</h2><div class="spec">'
                '<div class="sp-scale"><span></span><span><span class="sp-bar"></span><span class="ends"><span>10 · Light</span><span>Dark · 0</span></span></span></div>'
                f'<div class="sp-list">{lis}</div></div>'
                '<p class="note">The dot is the middle of a guide\'s styles; the band covers the middle half of them. Open a row to go to that guide.</p>')
    body = '\n'.join(out).replace('</h1>', '</h1>' + intro, 1)  # the guide spectrum goes after The bands (George, 20 Dec)
    # the style-by-style chart left this page 20 Dec (George): it lives on /chart/
    assert body.count('<h2>Rules</h2>') == 1
    body = body.replace('<h2>Rules</h2>', spectrum + '<h2>Rules</h2>')
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<script>try{{if(localStorage.getItem('lod-mode')==='light')document.documentElement.classList.add('light')}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
{head_meta('Light or dark? How light and dark are scored', 'How every style in every guide gets its light score: one scale from 0 to 10 shared by all the guides, with anchor styles for each band.', '/scale/', 'home')}
<style>
:root{{color-scheme:dark}}*{{box-sizing:border-box}}
body{{margin:0;background:#0E0E10;color:#F2F0EA;font:17px/1.55 'Space Grotesk',system-ui,sans-serif}}
main{{max-width:820px;margin:0 auto;padding:40px 24px 72px}}
.kick{{font-size:13px;letter-spacing:.18em;text-transform:uppercase;font-weight:600}}.kick a{{color:#77756E;text-decoration:none}}.kick a:hover{{color:inherit}}
h1{{margin:12px 0 18px;font-family:'Archivo Black',sans-serif;font-size:clamp(34px,6vw,60px);line-height:.95;text-transform:uppercase}}
h2{{margin:36px 0 10px;font-size:22px}}p,li{{color:#C9C6BD}}b{{color:#F2F0EA}}code{{font-size:.9em}}
table{{width:100%;border-collapse:collapse;font-size:15px;margin-top:8px}}th{{text-align:left;color:#77756E;font-weight:600;font-size:12px;letter-spacing:.12em;text-transform:uppercase;padding:8px 10px 8px 0}}
td{{padding:10px 10px 10px 0;border-top:1px solid #26262B;vertical-align:top;color:#C9C6BD}}td:first-child{{white-space:nowrap;font-weight:600;color:#F2F0EA;padding-left:14px;position:relative}}
td:first-child::before{{content:'';position:absolute;left:0;top:12px;bottom:12px;width:5px;border-radius:3px;background:var(--sw)}}
.lchip{{display:inline-block;padding:3px 10px;border-radius:999px;font-size:13px;font-weight:600;white-space:nowrap;box-shadow:inset 0 0 0 1px rgba(128,128,128,.35)}}
.lscale{{display:flex;align-items:center;gap:10px;margin:14px 0 18px;flex-wrap:wrap}}.lscale .chips{{display:flex;flex-wrap:wrap;gap:6px;align-items:center}}.lscale .chips .lchip:not(:last-child)::after{{content:''}}
.lscale .end{{font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#77756E}}.lscale .end:first-child::after{{content:' ›'}}
.spec{{margin-top:6px}}.sp-scale,.sp-list a{{display:grid;grid-template-columns:190px 1fr;gap:18px;align-items:center}}
.sp-scale{{padding:4px 0 8px}}.sp-bar{{display:block;height:8px;border-radius:4px;background:linear-gradient(90deg,#EFEBE2,#6E6C66 50%,#000);box-shadow:inset 0 0 0 1px #34343A}}
.ends{{display:flex;justify-content:space-between;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#77756E;font-weight:600;margin-top:6px}}
.sp-list a{{padding:5px 0;color:inherit;text-decoration:none;border-top:1px solid #1E1E22;opacity:0;transform:translateY(8px);animation:in .5s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:calc(var(--i)*28ms)}}
@keyframes in{{to{{opacity:1;transform:none}}}}
.nm{{font-weight:600;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;transition:color .2s}}
.track{{position:relative;height:22px;display:block}}.track::before{{content:'';position:absolute;left:0;right:0;top:50%;height:1px;background:#26262B}}
.band{{position:absolute;top:50%;height:10px;margin-top:-5px;border-radius:5px;opacity:.28;background:var(--c);left:0;width:0;transition:opacity .2s,height .2s,margin .2s;animation:grow .9s cubic-bezier(.6,0,.2,1) forwards;animation-delay:calc(var(--i)*28ms + .15s)}}
@keyframes grow{{to{{left:var(--a);width:var(--w)}}}}
.pin{{position:absolute;top:50%;width:14px;height:14px;margin:-7px 0 0 -7px;border-radius:50%;border:2px solid #0E0E10;background:var(--c);left:0;transition:transform .2s;animation:slide .9s cubic-bezier(.6,0,.2,1) forwards;animation-delay:calc(var(--i)*28ms + .15s)}}
@keyframes slide{{to{{left:var(--m)}}}}
.sp-list a:hover .band,.sp-list a:focus-visible .band{{opacity:.6;height:14px;margin-top:-7px}}.sp-list a:hover .pin{{transform:scale(1.3)}}
.sp-list a:hover .nm,.sp-list a:focus-visible .nm{{color:var(--c)}}.sp-list a:focus-visible{{outline:2px solid #E3FF4A;outline-offset:2px;border-radius:6px}}
.note{{font-size:14px;color:#77756E;margin-top:14px}}
@media (max-width:700px){{.sp-scale,.sp-list a{{grid-template-columns:1fr;gap:2px}}.sp-scale>span:first-child{{display:none}}.sp-list a{{padding:6px 0}}}}
@media (prefers-reduced-motion:reduce){{.sp-list a,.band,.pin{{animation-duration:1ms;animation-delay:0s}}}}
html.light .sp-list a{{border-color:#DDD9CE}}html.light .track::before{{background:#D3CFC4}}html.light .pin{{border-color:#F3F1EA}}html.light .sp-bar{{box-shadow:inset 0 0 0 1px #C9C5BA}}html.light .band{{opacity:.4}}
html.light{{color-scheme:light}}html.light body{{background:#F3F1EA;color:#141416}}html.light p,html.light li,html.light td{{color:#3A3934}}html.light b,html.light td:first-child{{color:#141416}}html.light td{{border-color:#D8D4C9}}
</style></head><body><main>
<div class="kick"><a href="/menu/">← All the guides</a></div>
{body}
</main>
<script>{{const T=document.querySelector('table'),ls=document.createElement('div');ls.className='lscale';ls.innerHTML='<span class="end">Light</span><span class="end r">Dark</span>';const ch=document.createElement('div');ch.className='chips';
document.querySelectorAll('tr').forEach((r,i)=>{{if(!i)return;const v=10-i+.5,g=Math.round(239-(239-10)*(1-v/10)),c=`rgb(${{g}},${{g-2}},${{g-8}})`,ink=g>120?'#141414':'#F2F0EA';r.firstElementChild.style.setProperty('--sw',c);
  const L=r.children[1],t=L.textContent,k=document.createElement('span');k.className='lchip';k.textContent=t;k.style.background=c;k.style.color=ink;L.textContent='';L.append(k);ch.append(k.cloneNode(true))}});
ls.insertBefore(ch,ls.lastChild);T.before(ls)}}</script>
</body></html>"""
    (ROOT / 'scale').mkdir(exist_ok=True)
    (ROOT / 'scale' / 'index.html').write_text(with_nav(page, 'scale'))


_YR = re.compile(r"\b(1[0-9]{3}|20[0-9]{2}|[0-9]{1,2}(st|nd|rd|th) century|[0-9]{3,4}s|BC|AD|antiquity|ancient|medieval)\b", re.I)
def origin_place(o):
    """The place at the start of a style's origin line: everything before the first part that dates it."""
    parts = [x.strip() for x in o.split(',')]
    out = []
    for x in parts:
        if _YR.search(x): break
        out.append(x)
    return ', '.join(out) if out else parts[0]


def natural_earth(lon, lat):
    """Natural Earth projection (Šavrič et al.), in radians-scaled units."""
    l, f = math.radians(lon), math.radians(lat)
    f2 = f * f; f4 = f2 * f2
    x = l * (0.8707 - 0.131979 * f2 + f4 * (-0.013791 + f4 * (0.003971 * f2 - 0.001529 * f4)))
    y = f * (1.007226 + f2 * (0.015085 + f4 * (-0.044475 + 0.028874 * f2 - 0.005916 * f4)))
    return x, y


def map_concept(data):
    """/map/: every style on the spot it was born, from src/places.json (origin place → lat, lon or "online")."""
    places = json.loads((ROOT / 'src' / 'places.json').read_text())
    land = json.loads((ROOT / 'src' / 'land.json').read_text())
    W = 1200
    x0, _ = natural_earth(-180, 0); x1, _ = natural_earth(180, 0)
    _, ytop = natural_earth(0, 84); _, ybot = natural_earth(0, -57)
    k = W / (x1 - x0); H = round((ytop - ybot) * k)
    def pr(lon, lat):
        x, y = natural_earth(lon, lat)
        return round((x - x0) * k, 1), round((ytop - y) * k, 1)
    path = ''.join('M' + 'L'.join('%g %g' % pr(lo, la) for lo, la in r) + 'Z' for r in land)
    ONLINE = (-150, -38)
    dots, seen, missing, online, spots = [], set(), [], 0, {}
    ing = {}
    chart = [(p_, d_) for p_, d_ in zip(PAGES, data) if p_[0] in CHART_GUIDES]
    for (name, _, _), (_, rows, _, _) in chart:
        for r in rows: ing.setdefault(r[0], []).append(name)
    for (name, title, _), (_, rows, _, _) in chart:
        for r in rows:
            if r[0] in seen: continue
            seen.add(r[0])
            key = origin_place(r[6]); ll = places.get(key, 'missing')
            if ll == 'missing' or ll is None: missing.append((name, r[0], key)); continue
            if ll == 'online': online += 1; lon, lat = ONLINE
            else: lat, lon = ll
            x, y = pr(lon, lat)
            dots.append([r[0], name, r[2], YEARS.get(name, {}).get(r[0]), x, y, r[6], ing[r[0]]])
            if ll != 'online':
                sp = spots.setdefault((round(lat), round(lon)), {}); sp[key] = sp.get(key, 0) + 1
    if missing: print('map: no place for', len(missing), missing[:8])
    labels = []
    for (la, lo), keys in sorted(spots.items(), key=lambda kv: -sum(kv[1].values())):
        if sum(keys.values()) < 9 or len(labels) >= 18: break
        best = [kk for kk in sorted(keys, key=lambda kk: -keys[kk]) if ' and ' not in kk and not kk.lower().startswith('the ') and len(kk) < 18]
        best = [kk for kk in best if kk not in ('Britain', 'Italy', 'England', 'Japan', 'Brazil', 'India', 'France', 'America', 'Europe', 'Africa') and 'radio' not in kk and all(w[0].isupper() for w in kk.split())]
        if not best: continue
        x, y = pr(lo, la)
        if any(abs(x - lx) < (len(best[0]) + len(t)) * 3.6 + 8 and abs(y - ly) < 24 for t, lx, ly in labels): continue
        labels.append([best[0], x, y])
    labels.append(['Online', *pr(*ONLINE)])
    guides = {n: [t, next(i for i, (_, _, gs) in enumerate(CHART_GROUPS) if n in gs)] for n, t, _ in PAGES if n in CHART_GUIDES}
    note = (f'{len(dots)} styles, each pinned to the first place its origin line names; where that is a country or region, its middle. '
            f'{online} styles born online sit in the Online circle in the Pacific. Land outline from Natural Earth.')
    js = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    page = ((ROOT / 'src' / 'map_concept.html').read_text().replace('__LAND__', path).replace('__DOTS__', js(dots))
            .replace('__GUIDES__', js(guides)).replace('__LABELS__', js(labels)).replace('__W__', str(W)).replace('__H__', str(H))
            .replace('__GROUPS__', js([[n, s_, g] for n, s_, g in CHART_GROUPS])).replace('__NOTE__', html.escape(note)))
    page = page.replace('__META__', head_meta('Light or dark? Where every style was born', 'Every style from the Light or dark? guides on a world map, coloured light to dark, playing out year by year.', '/map/', 'home'))
    (ROOT / 'map').mkdir(parents=True, exist_ok=True)
    (ROOT / 'map' / 'index.html').write_text(with_nav(page, 'map'))


def fusion_concept(data):
    """/fusion/: styles whose parents (from each guide's TREE) live in more than one guide."""
    ing, row, par = {}, {}, {}
    for (name, _, _), (_, rows, _, _) in ((p_, d_) for p_, d_ in zip(PAGES, data) if p_[0] in CHART_GUIDES):
        for r in rows:
            ing.setdefault(r[0], []).append(name); row.setdefault(r[0], (name, r))
        src = (ROOT / 'src' / f'{name}.html').read_text()
        m = re.search(r'const TREE=(\[.*?\]);', src, re.S)
        for a, b in (json.loads(m.group(1).replace("'", '"')) if m else []):
            par.setdefault(b, set()).add(a)
    fus = []
    for child, ps in par.items():
        if len(ps) < 2 or child not in row: continue
        if len({g for p_ in ps for g in ing.get(p_, [])}) < 2: continue
        g, r = row[child]
        recs = REC.get(g, {}).get(child) or next((REC[x][child] for x in ing[child] if child in REC.get(x, {})), [])
        arts = list(EXTRA.get(g, {}).get(child, {}).get('a', [])) + [x['a'] for x in recs]
        seen_a = set(); arts = [x for x in arts if not (x.lower() in seen_a or seen_a.add(x.lower()))][:10]
        fus.append([child, g, r[2], YEARS.get(g, {}).get(child), [[p_, ing.get(p_, [])] for p_ in sorted(ps)],
                    [[x['dz'], x['a'], x['t'], x.get('y')] for x in recs[:7]], arts])
    guides = {n: [t, next(i for i, (_, _, gs) in enumerate(CHART_GROUPS) if n in gs)] for n, t, _ in PAGES if n in CHART_GUIDES}
    note = (f'{len(fus)} styles with two or more parents in the guides\' family trees, where those parents between them appear in more than one guide. '
            'Across genres keeps the ones whose parents span two or more of the menu\'s guide groups (Film, games and Christmas is left out). A parent shared by several guides pulls toward each of them.')
    js = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    page = ((ROOT / 'src' / 'fusion_concept.html').read_text().replace('__FUSION__', js(fus)).replace('__GUIDES__', js(guides))
            .replace('__GROUPS__', js([[n, s_, g] for n, s_, g in CHART_GROUPS])).replace('__NOTE__', html.escape(note)))
    page = page.replace('__META__', head_meta('Light or dark? Where styles fuse', 'The styles whose parents come from different corners of music, on a wheel of every Light or dark? guide. Point at one to hear it.', '/fusion/', 'home'))
    (ROOT / 'fusion').mkdir(parents=True, exist_ok=True)
    (ROOT / 'fusion' / 'index.html').write_text(with_nav(page, 'fusion'))


# "How it works" on /menu: search (how), read the chart (what), discover (why). Closed until asked for, like "How it's scored" beside it.
HOW_CSS = """
.how{position:relative;margin:4px 0 22px;border:1px solid #26262B;border-radius:14px;background:#111114;padding:18px 20px 20px}
.how[hidden]{display:none}
.how h2{margin:0 0 14px;font-size:13px;letter-spacing:.18em;text-transform:uppercase;color:#77756E;font-weight:600}
.how .x{position:absolute;top:10px;right:10px;width:34px;height:34px;border:0;border-radius:99px;background:none;color:#77756E;font-size:22px;line-height:1;cursor:pointer}
.how .x:hover{color:#F2F0EA;background:#1C1C21}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none;counter-reset:st}
.steps li{display:flex;gap:14px;align-items:flex-start}
.steps svg{flex:none;width:74px;height:74px;border-radius:12px;background:#0B0B0D;border:1px solid #26262B}
.steps b{display:block;font-family:'Archivo Black',sans-serif;font-weight:400;font-size:17px;text-transform:uppercase;margin:2px 0 4px}
.steps b::before{counter-increment:st;content:counter(st);display:inline-grid;place-items:center;width:22px;height:22px;margin-right:8px;border-radius:99px;background:#E3FF4A;color:#0E0E10;font-family:'Space Grotesk',sans-serif;font-size:13px;font-weight:700;vertical-align:2px}
.steps p{margin:0;font-size:15px;line-height:1.4;color:#B9B7AE}
.steps a,.steps button.lk{font:inherit;font-size:14px;font-weight:600;color:#E3FF4A;text-decoration:none;background:none;border:0;padding:0;cursor:pointer}
.steps a:hover,.steps button.lk:hover{text-decoration:underline}
.hows{display:flex;gap:8px;margin:0 0 18px}.hows button{font:600 15px 'Space Grotesk',sans-serif;color:#B9B7AE;background:none;border:0;padding:6px 0;margin-right:14px;cursor:pointer}.hows button::after{content:'';display:inline-block;width:6px;height:6px;margin:0 2px 3px 9px;border:solid currentColor;border-width:0 1.8px 1.8px 0;transform:rotate(45deg);transition:transform .15s}
.hows button[aria-expanded=true]{color:#F2F0EA}.hows button[aria-expanded=true]::after{transform:rotate(225deg);margin-bottom:0}.hows button:hover{color:#F2F0EA}
.sct{margin:0 0 16px;font-size:16px;line-height:1.5;color:#B9B7AE}.sct b{color:#F2F0EA}
.bands{display:grid;grid-template-columns:repeat(9,minmax(0,1fr));gap:3px;margin:0;padding:0;list-style:none}.bands li{padding:11px 10px 12px}.bands i,.bands b,.bands span{display:block;font-style:normal}.bands i{font-size:13px;font-weight:600}.bands b{margin:3px 0 6px;font:400 15px/1.15 'Archivo Black',sans-serif}.bands span{font-size:13px;line-height:1.3}
.bands li:nth-child(1){background:#F2F0EA;color:#141416}.bands li:nth-child(2){background:#DAD7CE;color:#141416}.bands li:nth-child(3){background:#BDBAB1;color:#141416}.bands li:nth-child(4){background:#9F9C94;color:#141416}.bands li:nth-child(5){background:#6A6862;color:#FFFFFF}.bands li:nth-child(6){background:#504E4A;color:#FFFFFF}.bands li:nth-child(7){background:#38373A;color:#FFFFFF}.bands li:nth-child(8){background:#232327;color:#FFFFFF}.bands li:nth-child(9){background:#08080A;color:#FFFFFF}
.scl{margin:14px 0 0;font-size:15px;font-weight:600}.scl a{color:#E3FF4A;text-decoration:none}.scl a:hover{text-decoration:underline}
@media(max-width:1000px){.bands{grid-template-columns:1fr}.bands li{display:grid;grid-template-columns:62px 104px 1fr;align-items:baseline;gap:8px;padding:8px 12px}.bands b{margin:0}}
html.light .hows button,html.light .sct{color:#4A4842}html.light .hows button[aria-expanded=true],html.light .hows button:hover,html.light .sct b{color:#141416}html.light .scl a{color:#5A6A00}html.light .bands li{box-shadow:inset 0 0 0 1px #D8D4C9}
.s1 .cur{animation:blink 1s steps(1) infinite}.s1 .typ{animation:typ 3.2s steps(6) infinite}
.s2 .d1{animation:bob 3s ease-in-out infinite}.s2 .d2{animation:bob 3s ease-in-out .6s infinite}.s2 .d3{animation:bob 3s ease-in-out 1.2s infinite}
.s3 .w1{animation:ring 2s ease-out infinite}.s3 .w2{animation:ring 2s ease-out .7s infinite}
@keyframes blink{50%{opacity:0}}@keyframes typ{0%{width:0}60%,100%{width:30px}}
@keyframes bob{50%{transform:translateY(-3px)}}@keyframes ring{0%{opacity:.9;transform:scale(.6)}100%{opacity:0;transform:scale(1.25)}}
.s3 .w1,.s3 .w2{transform-origin:37px 37px}
@media (prefers-reduced-motion:reduce){.how *{animation:none!important}}
@media(max-width:900px){.steps{grid-template-columns:1fr;gap:12px}.steps svg{width:56px;height:56px}.how{padding:16px 16px 16px}}
html.light .how{background:#FFFFFF;border-color:#D8D4C9}html.light .steps svg{background:#F3F1EA;border-color:#D8D4C9}
html.light .steps p{color:#4A4842}html.light .steps a,html.light .steps button.lk{color:#5A6A00}html.light .how h2,html.light .how .x{color:#6E6B63}
html.light .steps b::before{background:#141416;color:#F3F1EA}html.light .how .x:hover{background:#ECE9E0;color:#141416}
"""
HOW_HTML = """<section class="how" id="how" aria-labelledby="howh" hidden>
<h2 id="howh">How it works</h2><button class="x" type="button" aria-label="Close how it works">×</button>
<ol class="steps">
<li class="s1"><svg viewBox="0 0 74 74" aria-hidden="true"><rect x="10" y="27" width="54" height="20" rx="10" fill="none" stroke="#77756E" stroke-width="2"/><circle cx="21" cy="37" r="4" fill="none" stroke="#E3FF4A" stroke-width="2"/><path d="M24 40l3 3" stroke="#E3FF4A" stroke-width="2"/><svg x="30" y="32" width="30" height="10" overflow="hidden"><rect class="typ" x="0" y="2" height="6" rx="3" fill="#F2F0EA" width="30"/></svg><rect class="cur" x="60" y="31" width="2" height="12" fill="#E3FF4A"/></svg>
<div><b>Search</b><p>Type an artist or a genre to find the guide and style it lives in.</p></div></li>
<li class="s2"><svg viewBox="0 0 74 74" aria-hidden="true"><defs><linearGradient id="hg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2F0EA"/><stop offset="1" stop-color="#2A2A30"/></linearGradient></defs><rect x="12" y="12" width="4" height="50" rx="2" fill="url(#hg)"/><path d="M22 62h42" stroke="#34343A" stroke-width="2"/><circle class="d1" cx="30" cy="22" r="5" fill="#FFC233"/><circle class="d2" cx="46" cy="38" r="5" fill="#5CC8FF"/><circle class="d3" cx="58" cy="52" r="5" fill="#B98CFF"/></svg>
<div><b>Explore</b><p>Light styles rise, dark ones sink. Lay them out by tempo or by era.</p></div></li>
<li class="s3"><svg viewBox="0 0 74 74" aria-hidden="true"><circle class="w2" cx="37" cy="37" r="22" fill="none" stroke="#E3FF4A" stroke-width="2"/><circle class="w1" cx="37" cy="37" r="22" fill="none" stroke="#E3FF4A" stroke-width="2"/><circle cx="37" cy="37" r="11" fill="#FF7A52"/><path d="M34 32v10l8-5z" fill="#0E0E10"/></svg>
<div><b>Discover</b><p>Tap a dot to hear real record samples, with links to Spotify playlists.</p></div></li>
</ol></section>"""
HOW_JS = """<script>(()=>{const P=[['howo','how'],['sco','score']].map(p=>p.map(i=>document.getElementById(i)));
const show=k=>P.forEach(([b,p],i)=>{p.hidden=i!==k;b.setAttribute('aria-expanded',i===k)});
P.forEach(([b,p],i)=>{b.addEventListener('click',()=>{const o=p.hidden;show(o?i:-1)});p.querySelector('.x').addEventListener('click',()=>{show(-1);b.focus()})});})()</script>"""


# "How it's scored" on /menu: the short version of /scale/, with each band's name and example styles read from LIGHT_SCALE.md
def score_panel():
    md = (ROOT / 'LIGHT_SCALE.md').read_text()
    rows = [[c.strip() for c in l.strip('|').split('|')] for l in md.split('\n') if re.match(r'\|\s*\d+ to \d+', l)]
    assert len(rows) == 9, len(rows)
    known = ['Disco', 'Tropical house', 'Britpop', 'UK garage', 'Folk rock', 'Chicago house', 'Bossa nova', 'Deep house', 'Dream pop', 'Indie folk', 'Shoegaze', 'Synthwave', 'Heavy metal', 'Post-rock', 'Grunge', 'Post-punk', 'Death metal', 'Dark ambient']
    def eg(t):
        a = [re.sub(r'[*`]|\s[\d.]+$', '', x.strip()) for x in t.split(',')]
        got = [x for x in known if x in a]
        assert len(got) == 2, (t, got)
        return ', '.join(got)
    li = ''.join(f'<li><i>{html.escape(s)}</i><b>{html.escape(n)}</b><span>{html.escape(eg(anchors))}</span></li>' for s, n, _, anchors in rows)
    return f'''<section class="how" id="score" aria-labelledby="scoh" hidden>
<h2 id="scoh">How it’s scored</h2><button class="x" type="button" aria-label="Close how it’s scored">×</button>
<p class="sct">Every style gets a score from 10, the lightest, to 0, the darkest. It goes by how the music feels to a casual listener: its <b>mood</b>, its <b>sound</b> and its <b>subject</b>. Speed does not count, so a fast style can be dark and a slow one light. Every guide shares the same scale.</p>
<ol class="bands">{li}</ol><p class="scl"><a href="../scale/">See every guide on the scale →</a></p></section>'''


# the four player pages (built by hand in guitar/, drums/, singers/ and bass/): their own menu group, each card a small copy of its page's look, light at the top
PLAYERS = [('guitar', 'Guitar', 'guitarists'), ('drums', 'Drums', 'drummers'), ('singers', 'Voice', 'singers'), ('bass', 'Bass', 'bass players')]
_svg = lambda body: "url(\"data:image/svg+xml," + f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 240 130' preserveAspectRatio='none'>{body}</svg>".replace('<', '%3C').replace('>', '%3E').replace('#', '%23') + "\")"
_wave = lambda y, c: f"<path fill='{c}' d='M0 {y}q30 -9 60 0t60 0 60 0 60 0V130H0z'/>"
PLAYER_CSS = (              '.cards.pls{grid-template-columns:repeat(4,minmax(0,1fr))}.pls .card{min-height:132px;border:0;border-radius:4px;padding:13px 16px 12px;font-family:"Familjen Grotesk",sans-serif;background-size:100% 100%}'
              '.cards.pls .card h2{font:600 25px/1.1 "Familjen Grotesk",sans-serif;letter-spacing:-.035em;text-transform:none;color:#111211}.pls .card .go{font-weight:600;font-size:15px;color:#fff}'
              '.cards.pls .p-guitar h2{font:800 28px/1 "Barlow Condensed",sans-serif;letter-spacing:0;color:#1B1210}.pls .p-guitar .go{font:700 18px/1.2 "Barlow Condensed",sans-serif;color:#F1EADB}'
              '.pls .p-guitar{background-image:' + _svg(''.join(f"<path d='M{x} 0V130' stroke='#cfc8bd' stroke-opacity='.55' stroke-width='1.6'/>" for x in (66, 124, 175, 218))) + ',linear-gradient(#E9CD95,#B98650 45%,#3A241B 72%,#1B1210)}'
              '.pls .p-drums{background-color:#E9EAE6;background-image:' + _svg("<path fill='#111211' d='M0 130V100" + ''.join(f"L{x + 15} 42 {x + 30} 100" for x in range(0, 240, 30)) + "V130z'/>") + '}'
              '.pls .p-singers{background-color:#FBF2EE;background-image:' + _svg(_wave(38, '#F0C6BA') + _wave(58, '#D9705F') + _wave(76, '#A32F3C') + _wave(92, '#4A1326')) + '}'
              '.pls .p-bass{background:linear-gradient(#D6E0E6 0 34%,#E8EDEE 34% 35.5%,#A5B8E2 35.5% 52%,#E8EDEE 52% 54%,#4E72D8 54% 68%,#E8EDEE 68% 71%,#080D2B 71%)}'
              '@media(max-width:1000px){.cards.pls{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:600px){.cards.pls{gap:12px}.pls .card{padding:11px 12px 10px}.cards.pls .card h2{font-size:21px}.cards.pls .p-guitar h2{font-size:25px}}')

def players_group(up):
    tiles = ''
    for p, title, many in PLAYERS:
        n = re.search(r'name="description" content="(\d+) ', (ROOT / p / 'index.html').read_text()).group(1)
        tiles += f'<a class="card p-{p}" href="{up}{p}/"><h2>{title}</h2><span class="go">{n} {many} →</span></a>'
    return f'<section class="grp" id="instruments"><h3>Instruments<span>{len(PLAYERS)} guides</span></h3><div class="cards pls">{tiles}</div></section>\n'

# the menu's mood picker: five moods over the shared 0 to 10 scale (George, 29 Dec). Name, examples, score range, well-known styles
MOODS = [('Joyful', 'Disco, ska', 8.5, 10, 'Disco|Ska|Motown|Britpop|Calypso|UK garage|Power pop|Lovers rock|Jump blues|French touch|Tropical house|Western swing'),
         ('Warm', 'Bossa nova, folk rock', 6.5, 8.5, 'Bossa nova|Folk rock|Chicago house|Indie pop|City pop|Amapiano|Garage rock|Italo disco|Balearic|Wall of Sound|Choro|Chillwave'),
         ('Wistful', 'Dream pop, cool jazz', 4.9, 6.5, 'Dream pop|Cool jazz|Indie folk|Synth-pop|Roots reggae|Deep house|Tropicália|Bedroom pop|Broken beat|MPB|Tech house|Reggaeton'),
         ('Brooding', 'Trip hop, shoegaze', 3.0, 4.9, 'Trip hop|Shoegaze|Alternative rock|Delta blues|Post-rock|Classic blues|Krautrock|Synthwave|Modern classical|Glitch|Proto-punk|Math rock'),
         ('Heavy', 'Grunge, doom metal', 0, 3.0, 'Grunge|Doom metal|Post-punk|Thrash metal|Dark ambient|Hardcore punk|Black metal|Nu metal|Death metal|Grindcore|Gqom|Free improvisation')]
MOOD_SHADE = ['#F3F1EB', '#BDB9AF', '#98948A', '#3B3A3A', '#050506']
# what is inside each genre family, for its menu tile
WHAT = {'Pop': 'Pop, easy listening, European song', 'Roots': 'Rock, indie, metal, punk, country, folk, blues', 'Dance': 'House, techno, trance, UK dance, ambient',
        'Groove': 'Soul, funk, disco, hip hop, reggae, R&B', 'World': 'Latin, African, Indian, Japanese and more', 'Concert': 'Jazz, classical, opera and musicals', 'Misc': 'Music made for something else'}

def stamp_players():
    for p, _, _ in PLAYERS:
        f = ROOT / p / 'index.html'
        s = f.read_text()
        n = re.sub(r'\.\./players\.(js|css)(\?v=\w+)?"', lambda m: f'../players.{m[1]}?v=' + hashlib.md5((ROOT / f'players.{m[1]}').read_bytes()).hexdigest()[:8] + '"', s)
        # what Google and shared links read, from the page's own title and description
        title, desc = (html.unescape(re.search(x, n).group(1)) for x in (r'<title>(.*?)</title>', r'<meta name="description" content="(.*?)">'))
        meta = head_meta(title, desc, f'/{p}/', p, 'names plotted by how light or dark they sound')
        n = re.sub(r'<!--meta-->.*?<!--/meta-->', lambda m: f'<!--meta-->{meta}<!--/meta-->', n, flags=re.S)
        assert f'{SITE}/{p}/' in n and 'noindex' not in n, f'{p}: head not stamped'
        if n != s: f.write_text(n)

def player_index():
    """The people on the four instrument pages, for the menu's search: page, label, [name, band, how light they play]."""
    row = re.compile(r"""(?m)^\s*\[(['"])(.+?)\1,\s*(['"])(.*?)\3,\s*(['"])\w+\5,\s*[\d.]+,\s*[\d.]+,\s*[\d.]+,\s*([\d.]+),""")
    out = []
    for p, title, many in PLAYERS:
        s = (ROOT / p / 'index.html').read_text()
        people = [[m[1], '' if m[3] == 'Solo' else m[3], float(m[5])] for m in row.findall(s)]
        want = int(re.search(r'name="description" content="(\d+) ', s).group(1))
        assert len(people) == want, f'{p}: found {len(people)} people for search, the page says {want}'
        out.append([p, title, people])
    return json.dumps(out, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

def mood_parts(data):
    light = {r[0]: r[2] for _, rows, _, _ in data for r in rows}
    out = []
    for name, _, lo, hi, styles in MOODS:
        styles = styles.split('|')
        bad = [s for s in styles if not lo <= light.get(s, -1) <= hi]
        assert not bad, f'menu mood {name}: {bad} no longer score {lo} to {hi}'
        out.append({'n': name, 's': styles})
    cells = ''.join(f'<button type="button" class="md" aria-pressed="false" style="--b:{MOOD_SHADE[i]};--c:{"#141416" if i < 3 else "#F3F1EB"}"><b>{m[0]}</b><span>{m[1]}</span></button>' for i, m in enumerate(MOODS))
    return cells, json.dumps(out, ensure_ascii=False)

def menu_page(data, up='../'):
    info = {name: (title, fam, rows) for (name, title, _), (fam, rows, _, _) in zip(PAGES, data)}
    total = len({r[0] for _, _, rows in info.values() for r in rows})  # a style in several guides counts once
    group_of = {n: short for _, short, names in GROUPS for n in names}
    stamp_players()
    mood_cells, mood_json = mood_parts(data)
    family = ''.join(f'<a class="gt f-{s.lower()}" href="#{s.lower()}">{menu_art.FAMILY[s]()}<b>{html.escape(l)}</b><span>{html.escape(WHAT[s])}</span><i>{len(g)} guides</i></a>' for l, s, g in MENU_GROUPS)
    menu_css, menu_js = (ROOT / 'src' / 'menu.css').read_text(), (ROOT / 'src' / 'menu.js').read_text().replace('__M__', mood_json)
    cards = ''
    for label, short, names in MENU_GROUPS:
        tiles = ''
        for name in names:
            title, fam, rows = info[name]
            tiles += (f'<a class="card t-{name}" href="{up}{name}/"><h2>{html.escape(title)}</h2>'
                      f'<span class="go">{len(rows)} styles →</span></a>')
        plural = 's' if len(names) > 1 else ''
        cards += (f'<section class="grp" id="{short.lower()}"><h3>{html.escape(label)}<span>{len(names)} guide{plural}</span></h3>'
                  f'<div class="cards">{tiles}</div></section>\n')
    # search index: guide, title, tagline, then each style with tempo, lightness, year and its artists
    idx, full, merged = [], [], {}
    for name, title, _ in PAGES:
        _, gfam, rows = info[name]
        st, sf = [], []
        for r in rows:
            arts = list(EXTRA.get(name, {}).get(r[0], {}).get('a', [])) + [x['a'] for x in REC.get(name, {}).get(r[0], [])]
            seen = set(); arts = [a for a in arts if not (a.lower() in seen or seen.add(a.lower()))]
            sf.append([r[0], r[1], r[2], YEARS.get(name, {}).get(r[0]), arts])
            if r[0] in HOME:  # a shared style: search keeps the home copy only, holding every copy's artists
                m = merged.setdefault(r[0], [])
                m.extend(a for a in arts if a.lower() not in {x.lower() for x in m})
                if HOME[r[0]] == name: st.append([r[0], r[1], r[2], YEARS.get(name, {}).get(r[0]), m, gfam.get(r[3])])
            else:
                st.append(sf[-1] + [gfam.get(r[3])])
        idx.append([name, title, TAG[name], st]); full.append([name, title, TAG[name], sf])
    idx_js = json.dumps(idx, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    menu_page.idx_js = idx_js
    menu_page.chart_idx_js = json.dumps([x for x in full if x[0] in CHART_GUIDES], ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')  # the charts leave out Film, games and Christmas
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Light or dark? All the guides</title>
<script>document.documentElement.classList.add('js');try{{if(localStorage.getItem('lod-mode')==='light')document.documentElement.classList.add('light')}}catch(e){{}}</script>
{head_meta('Light or dark? All the guides', 'Every genre plotted by how light or dark it feels, with real records to hear and where it came from. UK dance, rock, metal, hip hop, soul, funk and disco, jazz, reggae, country and folk, blues and gospel, classical, electronic, ambient and experimental, video game music, Christmas music, Latin, African, Middle Eastern, Indian and South East Asian music and pop.', '/menu/', 'home')}<meta name="description" content="Interactive charts of UK dance music, rock, metal, hip hop, soul, funk and disco, jazz, reggae, country and folk, blues and gospel, classical, electronic, ambient and experimental, video game music, Christmas music, Latin, African, Middle Eastern, Indian and South East Asian music and pop: every genre plotted by tempo against how light or dark it feels, with where it came from and what it led to.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="{HOME_FONTS}" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Familjen+Grotesk:wght@600&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:dark}}*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;background:#0E0E10;color:#F2F0EA;font-family:'Space Grotesk',system-ui,sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:56px 28px 80px}}
.kick{{font-size:14px;letter-spacing:.18em;text-transform:uppercase;color:#E3FF4A;font-weight:600}}
.brand{{color:inherit;text-decoration:none;display:flex;align-items:center;gap:clamp(14px,2.4vw,26px);margin:20px 0 14px}}.brand .lg{{width:clamp(56px,9vw,96px);height:auto;flex:none}}
h1{{margin:0;font-family:'Archivo Black',sans-serif;font-size:clamp(40px,8vw,84px);line-height:.95;text-transform:uppercase}}
.lede{{margin:0 0 18px;font-size:19px;line-height:1.5;color:#B9B7AE}}
.grp{{margin-top:26px;scroll-margin-top:70px}}
h3{{display:flex;align-items:baseline;gap:12px;margin:0 0 16px;font-family:'Archivo Black',sans-serif;font-size:21px;font-weight:400;text-transform:uppercase;letter-spacing:.02em;border-bottom:1px solid #26262B;padding-bottom:10px}}
h3 span{{white-space:nowrap;font-family:'Space Grotesk',sans-serif;font-size:14px;font-weight:500;color:#77756E;text-transform:none;letter-spacing:0}}
.cards{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}}
.card{{display:flex;flex-direction:column;border:1px solid #26262B;border-radius:12px;padding:16px 18px 18px;background:#111114;color:inherit;text-decoration:none;transition:transform .15s}}
.card:hover{{transform:translateY(-3px)}}
.card h2{{text-transform:uppercase}}.cards .card h2{{margin:0 0 6px;font-size:24px;line-height:1.25;text-wrap:balance}}
.card p{{margin:0 0 12px;font-size:15px;color:#B9B7AE;line-height:1.4;flex:1}}
.go{{font-weight:600;font-size:15px;color:#E3FF4A}}
{HOME_CSS}.cards .go{{margin-top:auto;padding-top:14px;align-self:flex-end}}{HOW_CSS}.cards .t-rock h2{{font-size:28px;padding:0 10px;align-self:flex-start}}.cards .t-rock p{{font-size:16px;color:#2A2724}}
.cards .t-soul{{margin-top:18px}}.cards .t-hiphop h2{{font-size:30px;margin-bottom:10px}}.cards .t-jazz h2{{font-size:30px}}
.foot{{color:#77756E;font-size:14px;margin-top:44px;line-height:1.5}}
.srch{{flex:1 1 260px;max-width:380px;display:flex;align-items:center;gap:8px;border:1px solid #34343A;border-radius:99px;padding:0 14px;background:#0E0E10}}
.srch:focus-within{{border-color:#E3FF4A}}.srch svg{{width:17px;height:17px;flex:none;fill:none;stroke:#77756E;stroke-width:2.2;stroke-linecap:round}}
.srch input{{flex:1;min-width:0;background:none;border:0;outline:0;color:#F2F0EA;font:500 15px 'Space Grotesk',sans-serif;padding:8px 0}}.srch input::placeholder{{color:#77756E}}
#res{{margin-top:10px}}.rh{{color:#B9B7AE;font-size:16px;margin:4px 0 18px}}.rh b{{color:#F2F0EA}}
.row{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:20px;align-items:start;padding:0 0 22px;margin-bottom:22px;border-bottom:1px solid #26262B}}
.row .card{{margin:0!important}}.hits{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:10px}}
.hit{{display:block;border:1px solid #26262B;border-radius:10px;padding:11px 13px;color:inherit;text-decoration:none;background:#111114}}.hit:hover{{border-color:#E3FF4A}}.hit.hasp{{position:relative;padding-right:64px}}.hit .pct{{position:absolute;top:10px;right:12px;font-family:'Archivo Black',sans-serif;font-size:20px;line-height:1;color:#E3FF4A}}.hit .pct::after{{content:'match';display:block;font:600 10px 'Space Grotesk',system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#77756E;text-align:right;margin-top:3px}}
.hit b{{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:16px}}
.sh{{flex:none;display:inline-grid;place-items:center;width:30px;height:30px;margin:-7px -7px -7px 0;padding:0;border:0;border-radius:50%;background:none;color:#77756E;cursor:pointer}}.sh svg{{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2.2}}
.sh:hover,.sh.on{{color:#FF5A7A}}.sh.on svg{{fill:currentColor}}.vn .sh{{margin:-7px 0 -7px 2px;vertical-align:middle}}.hit.hasp b .sh{{margin-right:0}}.hit .who{{display:block;font-size:14px;color:#E3FF4A;margin-top:2px}}.hit .at{{display:block;font-size:13px;color:#9A988F;margin-top:4px}}
.mt{{position:relative;height:6px;border-radius:3px;margin:9px 0 3px;background:linear-gradient(90deg,#EFEBE2,#6E6C66 50%,#000);box-shadow:inset 0 0 0 1px #34343A}}.mt i{{position:absolute;top:50%;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;background:#E3FF4A;border:2px solid #0E0E10}}
.ml{{display:flex;justify-content:space-between;font-size:11px;color:#77756E;letter-spacing:.06em;text-transform:uppercase}}
.sim{{display:block}}.vd{{display:flex;align-items:center;gap:22px;margin:6px 0 26px}}.vg{{width:clamp(96px,16vw,150px);height:auto;flex:none;overflow:visible}}.vf{{transform-box:fill-box;transform-origin:left;animation:vfin .9s cubic-bezier(.2,.7,.2,1) both}}@keyframes vfin{{from{{transform:scaleX(0)}}}}.vt{{min-width:0}}.vn{{font-size:14px;letter-spacing:.14em;text-transform:uppercase;color:#9A988F;font-weight:600}}.vw{{font-family:'Archivo Black',sans-serif;font-size:clamp(34px,6vw,58px);line-height:1;text-transform:uppercase;margin:4px 0 2px}}.vs{{font-size:14px;color:#77756E}}.vc{{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}}.chip{{display:inline-flex;align-items:center;gap:6px;font-size:13px;border:1px solid #34343A;border-radius:99px;padding:4px 10px}}.chip i{{width:10px;height:10px;border-radius:50%;box-shadow:0 0 0 1px #4A4A50}}.chip.like{{color:#9A988F}}.more{{font-size:14px;color:#9A988F;align-self:center}}.none{{color:#B9B7AE;font-size:17px}}.lede a{{color:inherit;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}}.lede a:hover{{color:#E3FF4A}}html.light .lede a:hover{{color:inherit;text-decoration-thickness:2px}}.sug{{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:0 0 18px;font-size:14px;color:#9A988F}}.sug span{{margin-right:4px}}.sug .chip{{background:none;color:inherit;font:inherit;font-size:13px;cursor:pointer;color:#F3F1EB}}.sug .chip:hover{{border-color:#E3FF4A}}html.light .sug .chip{{color:#141416}}
/* artist search on desktop: verdict and the guides it appears in share one row */
@media (min-width:761px){{.arow{{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:20px 40px;align-items:start;padding-bottom:26px;margin-bottom:26px;border-bottom:1px solid #26262B}}.arow .vd{{margin:0;position:sticky;top:76px;gap:18px}}.arow .vg{{width:96px}}.arow .vw{{font-size:clamp(34px,3.4vw,46px)}}.agr{{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:18px;align-items:start}}.agr .rh{{grid-column:1/-1;margin:0 0 -4px}}.agr .row{{display:flex;flex-direction:column;align-items:stretch;gap:10px;padding:0;margin:0;border:0}}.agr .hits{{grid-template-columns:1fr}}.agr .card{{min-height:0!important;height:auto!important}}}}
html.light .arow{{border-color:#D8D4C9}}
@media (max-width:760px){{.row{{grid-template-columns:1fr}}.srch{{flex-basis:100%;max-width:none}}}}
@media (max-width:1060px){{.cards .card h2{{font-size:21px}}.cards .t-hiphop h2,.cards .t-jazz h2{{font-size:26px}}}}
/* light mode: the logo top right is the switch; the guide cards keep their own colours */
#mode{{position:absolute;top:10px;right:28px;width:68px;padding:0;border:0;background:none;cursor:pointer;color:inherit;-webkit-tap-highlight-color:transparent}}
#mode svg{{display:block;width:100%;height:auto;overflow:visible}}
#mode .face{{transform-box:view-box;transform-origin:32px 35px;transform:rotate(var(--r,0deg));transition:transform .9s cubic-bezier(.65,-0.35,.3,1.4)}}
#mode .cans{{transform-box:view-box;transform-origin:32px 35px;transition:transform .45s cubic-bezier(.3,1.6,.5,1)}}
#mode:hover .face{{transform:rotate(calc(var(--r,0deg) + 28deg))}}#mode:hover .cans{{transform:translateY(-1.5px) scale(1.04)}}
#mode:active .face{{transform:rotate(calc(var(--r,0deg) + 28deg)) scale(.9)}}#mode:focus-visible{{outline:2px solid #E3FF4A;outline-offset:6px;border-radius:12px}}
#mode .tip{{position:absolute;top:100%;left:50%;transform:translate(-50%,0);font:600 11px 'Space Grotesk',sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#77756E;white-space:nowrap;opacity:0;transition:opacity .25s,transform .25s}}
#mode:hover .tip,#mode:focus-visible .tip{{opacity:1;transform:translate(-50%,6px)}}
::view-transition-old(root),::view-transition-new(root){{animation:none;mix-blend-mode:normal}}
@media (prefers-reduced-motion:reduce){{#mode .face,#mode .cans{{transition:none}}}}
main{{position:relative}}.kick{{padding-right:100px}}
html.light{{color-scheme:light}}html.light body{{background:#F3F1EA;color:#141416}}
html.light .kick,html.light .hit .who,html.light .hit .pct{{color:#5A6A00}}
html.light .lede,html.light .rh,html.light .none{{color:#4A4842}}html.light .rh b{{color:#141416}}
html.light .srch{{background:#FBFAF6;border-color:#CFCBBF;color:#141416}}html.light .srch input{{color:#141416}}
html.light .srch:focus-within{{border-color:#141416}}
html.light h3 span,html.light .foot,html.light .ml,html.light .vs,html.light .hit .pct::after{{color:#6E6B63}}
html.light h3,html.light .row{{border-color:#D8D4C9}}
html.light .hit{{background:#FFFFFF;border-color:#D8D4C9}}html.light .hit:hover{{border-color:#141416}}html.light .hit .at,html.light .vn,html.light .more,html.light .chip.like{{color:#5E5B54}}
html.light .chip{{border-color:#CFCBBF}}
html.light #mode path[stroke],html.light .vg path,html.light .vg circle[stroke],html.light #mode circle{{stroke:#141416}}
html.light #mode rect,html.light .vg rect:not(.vf){{fill:#141416}}
@media (max-width:900px){{.cards{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media (max-width:600px){{.cards{{grid-template-columns:1fr}}main{{padding:40px 18px 64px;position:relative}}#mode{{top:10px;right:18px;width:46px}}.kick{{padding-right:64px}}h1{{font-size:clamp(28px,9.4vw,44px)}}main>.lede{{display:none}}.brand{{margin-bottom:18px}}}}
{PLAYER_CSS}
{menu_css}</style></head>
<body><main>
<button id="mode" type="button"><svg viewBox="5 9.5 54 46" aria-hidden="true"><g class="cans"><path d="M11 33a21 21 0 0 1 42 0" fill="none" stroke="#F3F1EB" stroke-width="3.5" stroke-linecap="round"/><rect x="7" y="28" width="7.5" height="14" rx="3.75" fill="#F3F1EB"/><rect x="49.5" y="28" width="7.5" height="14" rx="3.75" fill="#F3F1EB"/></g><g class="face"><circle cx="32" cy="35" r="17" fill="#0D0D0F" stroke="#F3F1EB" stroke-width="3.5"/><path d="M32 18a17 17 0 0 0 0 34z" fill="#F3F1EB"/></g></svg><span class="tip"></span></button>
<script>(()=>{{const R=document.documentElement,b=document.getElementById('mode'),tip=b.querySelector('.tip');let turns=R.classList.contains('light')?1:0;b.style.setProperty('--r',turns*180+'deg');const label=()=>{{const l=R.classList.contains('light');b.setAttribute('aria-label',l?'Switch to dark':'Switch to light');tip.textContent=l?'Go dark':'Go light'}};const flip=()=>{{const m=R.classList.contains('light')?'dark':'light';R.classList.toggle('light',m==='light');try{{localStorage.setItem('lod-mode',m)}}catch(e){{}}label()}};label();b.addEventListener('click',()=>{{turns++;b.style.setProperty('--r',turns*180+'deg');const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;if(!document.startViewTransition||calm){{flip();return}}const r=b.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2,e=Math.hypot(Math.max(x,innerWidth-x),Math.max(y,innerHeight-y));document.startViewTransition(flip).ready.then(()=>{{R.animate({{clipPath:['circle(0px at '+x+'px '+y+'px)','circle('+e+'px at '+x+'px '+y+'px)']}},{{duration:900,easing:'cubic-bezier(.7,0,.2,1)',pseudoElement:'::view-transition-new(root)'}})}})}})}})();</script>
<div class="kick">Field guides to music</div>
<div class="brand"><h1>Every artist, every genre, light to dark</h1></div>
<p class="lede"><b>Light</b> music feels warm and joyful. <b>Dark</b> music feels heavy, tense or sad.<span class="wide"> Every style here has a place between the two, with real records to hear.</span></p>
<p class="lede say"><b>Streaming apps feed you more of what you already listen to.</b> Start with an artist or a genre<span class="wide"> you love</span>, and find music you didn’t know you were looking for.</p>
<p class="lede wide">Best on a computer with headphones.</p>
<div class="sr"><label class="srch"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg><input id="q" type="search" placeholder="Search an artist or genre" aria-label="Search an artist or genre" autocomplete="off" spellcheck="false"></label>
<span class="try">Try <button type="button">Radiohead</button><button type="button">Sade</button><button type="button">Afrobeat</button></span><a class="hj" href="../hearts/">{HEART_SVG}<span>Favourite artists and genres</span></a></div>
<section id="res" hidden aria-live="polite"></section>
<div class="hows"><button id="howo" type="button" aria-expanded="false" aria-controls="how">How it works</button><button id="sco" type="button" aria-expanded="false" aria-controls="score">How it’s scored</button></div>
{HOW_HTML}{score_panel()}
<div id="all"><div class="br"><h2 class="ask" id="bh">Browse by</h2><nav class="tabs" aria-label="Browse by"><a href="#genres">Genre</a><a href="#instruments">Instrument</a><a href="#charts">Chart</a></nav></div>
<div class="gts">{family}<a class="gt f-all" href="#all-guides">{menu_art.everything(MENU_GROUPS, GROUP_COL)}<b>Show me everything</b><span>Every guide on one page</span><i>{len(PAGES)} guides</i></a></div><div class="in" hidden><a href="#genres">← All genres</a></div>{cards}{players_group(up)}<section class="grp" id="charts"><h3>Every style at once<span>4 charts</span></h3><div class="xp">
<a class="c-chart" href="../chart/">{menu_art.CHART["chart"]()}<b>Every genre on one chart</b><span>Each guide as a bubble, by how light its styles feel and when they took shape. Open one to see its styles.</span><i>Open the chart →</i></a>
<a class="c-map" href="../map/">{menu_art.CHART["map"]()}<b>Where every style was born</b><span>A world map of every style, coloured light to dark, playing out year by year.</span><i>Open the map →</i></a>
<a class="c-fusion" href="../fusion/">{menu_art.CHART["fusion"]()}<b>Where styles fuse</b><span>The styles whose parents come from different corners of music, from Trip hop to Latin trap.</span><i>Open the fusions →</i></a>
<a class="c-scale" href="../scale/">{menu_art.CHART["scale"]()}<b>How light and dark are scored</b><span>One 0 to 10 scale shared by every guide, with every guide and style plotted on it.</span><i>Open the scale →</i></a>
</div></section></div>
<section class="moods" aria-labelledby="mh"><h2 class="ask" id="mh">Not sure where to start? Pick a mood</h2>
<div class="ends" aria-hidden="true"><span>Light</span><i></i><span>Dark</span></div><div class="mds">{mood_cells}</div><div id="mp" hidden aria-live="polite"></div></section>
</main>
<script>
(()=>{{const IX={idx_js},PI={player_index()},up={json.dumps(up)};
const nm=t=>t.replace(/ø/gi,'o').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[’'`ʻ]/g,'').replace(/&/g,' and ').replace(/[^a-z0-9]+/g,' ').trim();
const sl=n=>n.toLowerCase().replace(/’/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const mood=l=>l>=9?'Pure joy':l>=8?'Bright':l>=7?'Light':l>=6?'Mellow':l>=5?'In between':l>=4?'Moody':l>=3?'Dark':l>=2?'Very dark':'Extreme';
const q=document.getElementById('q'),res=document.getElementById('res'),all=document.getElementById('all');
const el=(t,c,x)=>{{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}};
// hearts in the results: styles go to lod-hearts, the searched artist to lod-artists (same stores as the guides and /hearts/)
const HS={json.dumps(HEART_SVG)},K='lod-hearts',KA='lod-artists',TT=Object.fromEntries(IX.map(e=>[e[0],e[1]])),ak=a=>a.toLowerCase().trim();
const lg=k=>{{try{{return JSON.parse(localStorage.getItem(k))||[]}}catch(e){{return[]}}}};
const sync=()=>{{const H=lg(K),A=lg(KA);document.querySelectorAll('#res .sh').forEach(b=>{{const on=b.dataset.n?H.some(h=>h.n===b.dataset.n):A.some(x=>ak(x.a)===ak(b.dataset.a));b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)}});
  const j=document.querySelector('.hj'),n=H.length+A.length;if(j){{j.classList.toggle('has',n>0);j.querySelector('span').textContent='Favourite artists and genres'+(n?' ('+n+')':'')}}}};
const lp=(k,a)=>{{try{{localStorage.setItem(k,JSON.stringify(a))}}catch(e){{}}sync()}};
const hb=(key,val,label,fn)=>{{const b=el('button','sh');b.type='button';b.dataset[key]=val;b.setAttribute('aria-label',label);b.title=label;b.innerHTML=HS;b.addEventListener('click',e=>{{e.preventDefault();e.stopPropagation();fn()}});return b}};
const gh=(g,s)=>hb('n',s[0],'Heart '+s[0],()=>{{let a=lg(K);if(a.some(h=>h.n===s[0]))a=a.filter(h=>h.n!==s[0]);else a.push({{g,t:TT[g],n:s[0],s:sl(s[0]),l:s[2],c:s[5]||null,at:Date.now()}});lp(K,a)}});
addEventListener('storage',sync);
function find(raw){{const w=nm(raw);if(w.length<2)return null;const ws=w.split(' ');const has=t=>{{const n=' '+nm(t)+' ';return ws.every(x=>n.includes(' '+x)||n.includes(x)&&x.length>2)}};const hasW=t=>{{const n=' '+nm(t)+' ';return ws.every(x=>n.includes(' '+x))}};
  const out=[];for(const[g,title,tag,st]of IX){{let score=hasW(title)?100:has(title)?20:0;const hits=[];
    for(const s of st){{if(has(s[0])){{const w=hasW(s[0]);hits.push({{s,who:null,weak:!w}});score+=w?10:3;continue}}const a=s[4].filter(has);if(a.length){{hits.push({{s,who:a}});score+=6}}}}
    if(score)out.push({{g,title,score,hits}})}}
  return out.sort((a,b)=>b.score-a.score||b.hits.length-a.hits.length)}}
const tile=(g,s,who,gt)=>{{const a=el('a','hit');a.href=up+g+'/#'+sl(s[0]);const nb=el('b',null,s[0]);nb.append(gh(g,s));a.append(nb);
  if(gt)a.append(el('span','at',gt));if(who)a.append(el('span','who',who));
  const m=el('div','mt'),d=el('i');d.style.left=Math.max(2,Math.min(98,(10-s[2])*10))+'%';m.append(d);a.append(m);
  const ml=el('div','ml');ml.append(el('span',null,'Light'),el('span',null,'Dark'));a.append(ml);
  a.append(el('span','at',[mood(s[2]),'about '+Math.round(s[1])+' BPM',s[3]?(s[3]<1600?'ancient roots':'from '+s[3]):''].filter(Boolean).join(' · ')));return a}};
// people on the guitar, drums, voice and bass pages: by name, by band, or the whole page by its instrument
const PW={{guitar:/^(guitars?|guitarists?|guitar players?)$/,drums:/^(drums?|drummers?|percussion)$/,singers:/^(voices?|vocals?|vocalists?|singers?|singing)$/,bass:/^(bass|bassists?|bass players?|bass guitar)$/}};
// a near miss, only when nothing else matches: "jimmy hendricks" finds Jimi Hendrix
const fz=w=>w.replace(/cks/g,'x').replace(/ck/g,'k').replace(/ph/g,'f').replace(/y/g,'i').replace(/(.)\\1/g,'$1');
const near=(a,b,many)=>{{a=fz(a);b=fz(b);if(a===b)return true;if(Math.min(a.length,b.length)<(many?3:5)||Math.abs(a.length-b.length)>1)return false;let i=0;while(a[i]&&a[i]===b[i])i++;const x=a.slice(i),y=b.slice(i);return x.slice(1)===y.slice(1)||x.slice(1)===y||x===y.slice(1)||x[0]===y[1]&&x[1]===y[0]&&x.slice(2)===y.slice(2)}};
function people(raw,genre,loose){{const w=nm(raw);if(w.length<3)return[];const ws=w.split(' ');
  const L=PI.map(([p,t,P])=>{{const hit=P.filter(([n,b])=>{{const k=' '+nm(n)+' ';return ws.every(x=>k.includes(' '+x+' '))||!genre&&ws.every(x=>k.includes(' '+x))||b&&!genre&&(' '+nm(b)+' ').includes(' '+w+' ')}});
    return{{p,t,top:PW[p].test(w)||hit.some(([n])=>ws.every(x=>(' '+nm(n)).includes(' '+x))),hit:hit.sort((a,b)=>(nm(b[0])===w)-(nm(a[0])===w)),page:PW[p].test(w)}}}}).filter(x=>x.hit.length||x.page);
  return L.length||!loose||w.length<5?L:PI.map(([p,t,P])=>({{p,t,top:true,hit:P.filter(([n])=>{{const k=nm(n).split(' ');return ws.every(x=>k.some(y=>near(x,y,ws.length>1)))}}),page:false}})).filter(x=>x.hit.length)}}
const prow=x=>{{const row=el('div','row ppl'),bx=el('div','cards pls one'),c=document.querySelector('#all .card.p-'+x.p);if(c)bx.append(c.cloneNode(true));row.append(bx);const hs=el('div','hits');
  x.hit.slice(0,6).forEach(([n,b,l])=>{{const a=el('a','hit');a.href=up+x.p+'/?who='+nm(n).replace(/ /g,'-');a.append(el('b',null,n));if(b)a.append(el('span','who',b));
    const m=el('div','mt'),d=el('i');d.style.left=Math.max(2,Math.min(98,(10-l)*10))+'%';m.append(d);const ml=el('div','ml');ml.append(el('span',null,'Light'),el('span',null,'Dark'));a.append(m,ml);hs.append(a)}});
  if(x.hit.length>6)hs.append(el('span','more','+'+(x.hit.length-6)+' more on the page'));if(x.hit.length)row.append(hs);return row}};
// every artist in the guides, for matching Deezer's related artists
const AM=new Map();IX.forEach(([g,t,,st],gi)=>g==='christmas'||st.forEach((s,si)=>s[4].forEach(a=>{{const k=nm(a);if(!AM.has(k))AM.set(k,[]);AM.get(k).push([gi,si])}})));
const jp=u=>new Promise((ok,no)=>{{const cb='dz'+Math.random().toString(36).slice(2),sc=document.createElement('script');
  const end=()=>{{clearTimeout(t);delete window[cb];sc.remove()}},t=setTimeout(()=>{{end();no()}},7000);
  window[cb]=d=>{{end();ok(d)}};sc.onerror=()=>{{end();no()}};sc.src='https://api.deezer.com/'+u+'&output=jsonp&callback='+cb;document.head.append(sc)}});
// the verdict: an artist's place light to dark, averaged over the styles they (or artists like them) sit in
const word=a=>a>=7.5?'Light':a>=5.5?'Light side':a>=4.5?'Middle':a>=2.5?'Dark side':'Dark';
const grey=l=>'hsl(40 8% '+Math.round(8+l*8.6)+'%)';
let vid=0;
// someone on an instrument page keeps the score they have there (the average, if they are on more than one)
const own=n=>{{const k=nm(n||'');return PI.flatMap(([p,t,P])=>P.filter(x=>nm(x[0])===k).map(x=>({{t,n:x[0],l:x[2]}})))}};
function verdict(vd,name,direct,sim){{if(direct.length)sim=[];const me=own(name),P=(me.length?me:direct).map(o=>({{l:o.l,w:1}}));const sw=sim.reduce((n,o)=>n+o.w,0);
  if(sw&&!me.length)sim.forEach(o=>P.push({{l:o.l,w:o.w/sw}}));if(!P.length){{vd.remove();return}}
  const W=P.reduce((n,o)=>n+o.w,0),a=P.reduce((n,o)=>n+o.l*o.w,0)/W,f=Math.max(.04,Math.min(.96,a/10)),id='vc'+(++vid);
  vd.textContent='';vd.hidden=false;
  // the logo as a gauge: the light half fills to the artist's score
  vd.insertAdjacentHTML('beforeend','<svg class="vg" viewBox="5 9.5 54 46" aria-hidden="true"><defs><clipPath id="'+id+'"><circle cx="32" cy="35" r="17"/></clipPath></defs>'
    +'<path d="M11 33a21 21 0 0 1 42 0" fill="none" stroke="#F3F1EB" stroke-width="3.5" stroke-linecap="round"/><rect x="7" y="28" width="7.5" height="14" rx="3.75" fill="#F3F1EB"/><rect x="49.5" y="28" width="7.5" height="14" rx="3.75" fill="#F3F1EB"/>'
    +'<circle cx="32" cy="35" r="17" fill="#0D0D0F"/><rect class="vf" clip-path="url(#'+id+')" x="15" y="18" height="34" width="'+(34*f).toFixed(1)+'" fill="#F3F1EB"/><circle cx="32" cy="35" r="17" fill="none" stroke="#F3F1EB" stroke-width="3.5"/></svg>');
  const t=el('div','vt'),vn=el('div','vn',name),top=direct[0]||[...sim].sort((x,y)=>y.w-x.w)[0];
  if(top){{const g=top.g||IX[top.gi][0],ss=top.g?null:IX[top.gi][3][top.si],n=top.n||ss[0],c=top.c||(ss&&ss[5])||null,sc=Math.round(a*10)/10;
    vn.append(hb('a',name,'Heart '+name,()=>{{let A=lg(KA);if(A.some(x=>ak(x.a)===ak(name)))A=A.filter(x=>ak(x.a)!==ak(name));else A.push({{a:name,tr:'',dz:null,n,g,t:TT[g],s:sl(n),l:sc,c,at:Date.now()}});lp(KA,A)}}))}}
  t.append(vn,el('div','vw',word(a)),el('div','vs',(Math.round(a*10)/10)+' / 10 light'));
  const c=el('div','vc');me.forEach(o=>{{const k=el('span','chip'),d=el('i');d.style.background=grey(o.l);k.append(d,o.t+(me.length>1?' '+o.l:''));c.append(k)}});[...new Map(direct.map(o=>[o.n,o])).values()].slice(0,4).forEach(o=>{{const k=el('span','chip');const d=el('i');d.style.background=grey(o.l);k.append(d,o.n);c.append(k)}});
  [...new Set(sim.flatMap(o=>o.via))].slice(0,direct.length?2:4).forEach(n=>{{const k=el('span','chip like');k.append('≈ '+n);c.append(k)}});
  t.append(c);vd.append(t);sync()}}
// similar artists: from the site's own cache (/api/similar, filled from Deezer once per artist), or straight from Deezer if that fails
async function similar(v){{
  try{{const r=await fetch('/api/similar?q='+encodeURIComponent(v));if(r.ok){{const d=await r.json();return{{ar:d.id?{{id:d.id,name:d.name}}:null,rel:d.rel||[],radio:async()=>d.radio||[]}}}}}}catch(e){{}}
  const f=await jp('search/artist?limit=1&q='+encodeURIComponent(v)),ar=f&&f.data&&f.data[0];if(!ar)return{{ar:null}};
  const rel=await jp('artist/'+ar.id+'/related?limit=30');
  return{{ar,rel:(rel.data||[]).map(x=>x.name),radio:async()=>{{const rd=await jp('artist/'+ar.id+'/radio?limit=60'),c=new Map();
    (rd.data||[]).forEach(t=>{{const n=t.artist&&t.artist.name;if(n&&nm(n)!==nm(ar.name))c.set(n,(c.get(n)||0)+1)}});
    return[...c.entries()].sort((a,b)=>b[1]-a[1]).map(e=>e[0])}}}}}}
let tok=0;
async function like(v,box,shown,known,vd,direct){{const my=++tok;
  try{{const S=await similar(v);if(my!==tok)return;const ar=S.ar;if(!ar){{if(known)verdict(vd,known,direct,[]);else vd.remove();box.textContent='';if(!box.nextSibling&&!res.querySelector('.ppl'))box.append(el('p','none','Nothing matches “'+v+'”. Try an artist, a band, a style or a country.'));else box.remove();return}}
    let rl=S.rel.map(name=>({{name}}));
    // brand-new artists often have no related list yet: fall back to the artist's Deezer radio, ranked by how often each artist plays
    if(rl.filter(x=>AM.has(nm(x.name))).length<3){{const rd=await S.radio();if(my!==tok)return;rl=rl.concat(rd.map(name=>({{name}})))}}
    const sc=new Map();rl.forEach((x,k)=>{{(AM.get(nm(x.name))||[]).filter(([gi,si])=>!shown.has(gi+'|'+si)).forEach(([gi,si])=>{{const key=gi+'|'+si,o=sc.get(key)||{{gi,si,w:0,via:[]}};o.w+=Math.max(2,40-k);if(!o.via.includes(x.name))o.via.push(x.name);sc.set(key,o)}})}});
    const va=new Map();rl.forEach((x,k)=>{{(AM.get(nm(x.name))||[]).forEach(([gi,si])=>{{const key=gi+'|'+si,o=va.get(key)||{{l:IX[gi][3][si][2],w:0,via:[],gi,si}};o.w+=Math.max(2,40-k);if(!o.via.includes(x.name))o.via.push(x.name);va.set(key,o)}})}});
    const vs=[...va.values()].sort((a,b)=>b.w-a.w),vtop=vs.filter(o=>o.w>=vs[0].w*.3).slice(0,8);
    verdict(vd,known?known:ar.name,direct,vtop);
    // match %: of the similar artists that sit somewhere in the guides (weighted by Deezer's ranking), the share that sit in this style
    const wm=rl.reduce((n,x,k)=>n+(AM.has(nm(x.name))?Math.max(2,40-k):0),0)||1;
    const all=[...sc.values()].sort((a,b)=>b.w-a.w),top=all.filter(o=>o.w>=all[0].w*.4).slice(0,6);box.textContent='';
    if(!top.length){{if(known)box.remove();else box.append(el('p','none','No match for '+ar.name+' or anyone like them yet.'));return}}
    const h=el('p','rh');h.append(el('b',null,direct.length?'Also near':'Nearest styles'),' · from similar artists');box.append(h);
    const hs=el('div','hits');top.forEach(o=>{{const[g,title,,st]=IX[o.gi];const t=tile(g,st[o.si],'Like '+o.via.slice(0,3).join(', '),title);t.classList.add('hasp');t.append(el('span','pct',Math.min(99,Math.round(o.w/wm*100))+'%'));hs.append(t)}});box.append(hs);sync()}}
  catch(e){{if(my===tok){{if(known)verdict(vd,known,direct,[]);else vd.remove();box.textContent='';if(!box.nextSibling&&!res.querySelector('.ppl'))box.append(el('p','none','Nothing matches “'+v+'”. Try an artist, a band, a style or a country.'));else box.remove()}}}}}}
// telemetry: what people search for and what they open from the results (worker/index.js; no cookies, sid is per page view)
const sid=Math.random().toString(36).slice(2,10),dev=matchMedia('(max-width:600px)').matches?'phone':'desktop';let cur=null,pend,lastQ='';
const send=o=>{{try{{const b=JSON.stringify(Object.assign({{sid,d:dev}},o));if(!(navigator.sendBeacon&&navigator.sendBeacon('/e',b)))fetch('/e',{{method:'POST',body:b,keepalive:true}})}}catch(e){{}}}};
const logS=()=>{{clearTimeout(pend);if(!cur||cur.q.length<2||cur.q.toLowerCase()===lastQ)return;lastQ=cur.q.toLowerCase();send({{k:'search',q:cur.q,a:cur.a||null,n:cur.n}})}};
addEventListener('pagehide',logS);
res.addEventListener('click',e=>{{const a=e.target.closest('a[href]');if(!a||!cur)return;logS();const u=new URL(a.href,location.href),g=u.pathname.split('/').filter(Boolean)[0]||'';
  const via=a.classList.contains('card')?'guide':a.classList.contains('hasp')?'similar':'style';const st=a.classList.contains('hit')?(a.querySelector('b')||{{}}).textContent:null;
  send({{k:'pick',q:cur.q,a:cur.a||null,g,s:st,v:via}})}});
function draw(){{tok++;let v=q.value;const r=find(v);try{{history.replaceState(null,'',v.trim()?'?q='+encodeURIComponent(v.trim()):location.pathname)}}catch(e){{}}
  document.body.classList.toggle('srch-on',!!r);if(!r){{res.hidden=true;all.hidden=false;res.textContent='';return}}
  all.hidden=true;res.hidden=false;res.textContent='';
  const nh=r.reduce((n,x)=>n+x.hits.length,0),h=el('p','rh');
  // whole words that fit only one artist in the guides ("red hot chili") count as that artist; part of a word ("daughter" in Our Native Daughters) does not
  if(nm(v).length>=4&&!own(v).length&&!r.some(x=>x.hits.some(h=>h.who&&h.who.some(a=>nm(a)===nm(v))))){{const pre=new Map();r.forEach(x=>x.hits.forEach(h=>h.who&&h.who.forEach(a=>{{if((' '+nm(a)+' ').includes(' '+nm(v)+' '))pre.set(nm(a),a)}})));if(pre.size===1)v=[...pre.values()][0]}}
  const exact=r.some(x=>x.hits.some(h=>h.who&&h.who.some(a=>nm(a)===nm(v)))),shown=new Set();
  r.forEach(x=>{{const gi=IX.findIndex(e=>e[0]===x.g);x.hits.forEach(h=>shown.add(gi+'|'+IX[gi][3].indexOf(h.s)))}});
  const direct=[];let known='';r.forEach(x=>x.hits.forEach(h=>{{const a=h.who&&h.who.find(a=>nm(a)===nm(v));if(a){{known=known||a;direct.push({{l:h.s[2],n:h.s[0],g:x.g,c:h.s[5]}})}}}}));
  if(!known&&own(v)[0])known=own(v)[0].n;
  cur={{q:q.value.trim(),a:known||(exact?v:''),n:r.length+people(q.value,false,!r.length).length}};clearTimeout(pend);pend=setTimeout(logS,1500);
  const isGenre=r.some(x=>x.score>=100||x.hits.some(h=>!h.who&&!h.weak));
  const pp=people(q.value,isGenre,!r.length),pex=pp.some(x=>x.hit.some(h=>nm(h[0])===nm(q.value)));
  // other artists the search could mean: guide artists whose name holds it, then well-known Deezer artists with it in their name
  if(!exact&&!pex&&nm(v).length>=3){{const seen=new Set([nm(v)]),sg=el('p','sug');sg.hidden=true;sg.append(el('span',null,'Did you mean'));res.append(sg);
    const add=n=>{{const k=nm(n);if(seen.has(k)||sg.querySelectorAll('button').length>=6)return;seen.add(k);const b=el('button','chip','');b.type='button';b.textContent=n;b.onclick=()=>{{q.value=n;draw();scrollTo(0,0)}};sg.append(b);sg.hidden=false}};
    r.forEach(x=>x.hits.forEach(h=>h.who&&h.who.forEach(add)));
    const my=tok;jp('search/artist?limit=8&q='+encodeURIComponent(v.trim())).then(d=>{{if(my!==tok)return;const L=(d&&d.data)||[];if(L[0])seen.add(nm(L[0].name));
      L.slice(1).filter(a=>a.nb_fan>=5000&&(' '+nm(a.name)+' ').includes(' '+nm(v))).forEach(a=>add(a.name))}}).catch(()=>{{}})}}
  const vd=el('div','vd');vd.hidden=true;res.append(vd);if(known)verdict(vd,known,direct,[]);
  let box=null;if(nm(v).length>=3&&(exact||!isGenre)){{box=el('div','row sim');box.append(el('p','rh','Looking for artists like “'+v.trim()+'”…'));like(v.trim(),box,shown,known,vd,direct)}}
  const early=pp.filter(x=>x.page||!direct.length&&(x.top||!r.length&&!box)),late=pp.filter(x=>!early.includes(x));early.forEach(x=>res.append(prow(x)));
  if(!r.length)late.forEach(x=>res.append(prow(x)));
  if(box&&!exact)res.append(box);
  if(!r.length){{if(!pp.length&&(nm(v).length<3||!box))res.append(el('p','none','Nothing matches “'+v.trim()+'”. Try an artist, a band, a style or a country.'));return}}
  const ns=new Set(r.flatMap(x=>x.hits.map(h=>h.s[0]))).size;h.append('Appears in ',el('b',null,r.length+pp.length+' guide'+(r.length+pp.length>1?'s':'')),ns>1?' · '+ns+' styles':'');res.append(h);
  for(const x of r){{const row=el('div','row'),card=document.querySelector('#all .card.t-'+x.g);if(card)row.append(card.cloneNode(true));
    const hs=el('div','hits');const shown=x.hits.slice(0,8);
    for(const{{s,who}}of shown)hs.append(tile(x.g,s,who&&who.slice(0,3).join(', ')));
    if(x.hits.length>shown.length)hs.append(el('span','more','+'+(x.hits.length-shown.length)+' more in the guide'));
    if(x.hits.length)row.append(hs);res.append(row)}}late.forEach(x=>res.append(prow(x)));sync();if(direct.length&&vd.isConnected){{const ar=el('div','arow'),gr=el('div','agr');vd.before(ar);ar.append(vd,gr);gr.append(h,...res.querySelectorAll(':scope>.row:not(.sim)'))}}if(box&&exact)res.append(box)}}
let t;q.addEventListener('input',()=>{{clearTimeout(t);t=setTimeout(draw,120)}});
q.addEventListener('keydown',e=>{{if(e.key==='Escape'){{q.value='';draw()}}}});
document.addEventListener('keydown',e=>{{if(e.key==='/'&&document.activeElement!==q){{e.preventDefault();q.focus()}}}});
{menu_js}const q0=new URLSearchParams(location.search).get('q');if(q0){{q.value=q0;draw()}}}})();
</script>{HOW_JS}</body></html>
'''


def home_page():
    desc = ('Field guides to music. Every subgenre plotted by how light or dark it feels, with real records to hear '
            'and where each style came from.')
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Light or dark? Field guides to music</title>
{head_meta('Light or dark? Field guides to music', desc, '/', 'home')}<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}html,body{{margin:0;height:100%;overflow:hidden;overscroll-behavior:none}}
body{{--x:50%;background:linear-gradient(90deg,#EFEBE2 var(--x),#101012 var(--x));cursor:crosshair;touch-action:none;-webkit-tap-highlight-color:transparent}}
.ink{{position:fixed;inset:0;mix-blend-mode:difference;color:#fff;pointer-events:none}}
.k{{position:absolute;top:max(26px,env(safe-area-inset-top));left:28px;font:500 12px/1 'DM Mono',monospace;letter-spacing:.22em;text-transform:uppercase;opacity:0;animation:up .9s 1.5s cubic-bezier(.2,.7,.2,1) forwards}}
h1{{position:absolute;left:24px;right:24px;bottom:max(18px,env(safe-area-inset-bottom));margin:0;font:italic 400 clamp(54px,11vw,170px)/.9 'Instrument Serif',serif;letter-spacing:-.02em}}
h1 a{{color:inherit;text-decoration:none;pointer-events:auto;cursor:pointer;display:inline-block}}
h1 .w{{display:inline-block;opacity:0;transform:translateY(.4em);animation:up 1s cubic-bezier(.2,.7,.2,1) forwards}}
h1 a:hover .w,h1 a:focus-visible .w{{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:.12em}}
@keyframes up{{to{{opacity:1;transform:none}}}}
.lg{{position:absolute;left:50%;top:46%;width:min(78vmin,640px);height:auto;transform:translate(-50%,-50%) perspective(900px) rotateX(var(--ry,0deg)) rotateY(var(--rx,0deg));overflow:visible;pointer-events:auto;cursor:pointer}}
.lg .band{{stroke-dasharray:1;stroke-dashoffset:1;animation:draw 1.3s .15s cubic-bezier(.65,0,.25,1) forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.lg .cup{{transform-box:fill-box;transform-origin:center;opacity:0;animation:cup .8s .9s cubic-bezier(.3,1.5,.5,1) forwards}}
.lg .cup.l{{--from:-60px}}.lg .cup.r{{--from:60px}}
@keyframes cup{{from{{opacity:0;translate:var(--from) 0}}to{{opacity:1;translate:0 0}}}}
.lg .disc{{transform-box:fill-box;transform-origin:center;animation:disc 1s .45s cubic-bezier(.3,1.4,.5,1) backwards}}
@keyframes disc{{from{{transform:scale(0)}}}}
.lg .ring{{fill:none;stroke:#fff;stroke-width:2;transform-box:fill-box;transform-origin:center;animation:ring 2.4s cubic-bezier(.1,.6,.3,1) forwards}}
@keyframes ring{{from{{transform:scale(1);opacity:.9}}to{{transform:scale(3.2);opacity:0}}}}
.grain{{position:fixed;inset:-50%;pointer-events:none;opacity:.09;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");animation:grain .9s steps(6) infinite}}
@keyframes grain{{0%{{transform:translate(0,0)}}20%{{transform:translate(-4%,3%)}}40%{{transform:translate(3%,-5%)}}60%{{transform:translate(-6%,1%)}}80%{{transform:translate(5%,4%)}}100%{{transform:translate(0,0)}}}}
.go{{position:fixed;inset:0;background:#101012;opacity:0;pointer-events:none;transition:opacity .5s}}
body.leave .go{{opacity:1}}
@media (max-width:600px){{.lg{{top:44%;width:92vw}}h1{{left:18px}}.k{{left:20px}}}}
@media (prefers-reduced-motion:reduce){{*{{animation-duration:.01s!important;animation-delay:0s!important}}.grain{{animation:none}}}}
</style></head>
<body>
<div class="ink">
<div class="k">Field guides to music</div>
<svg class="lg" viewBox="0 0 640 600" role="link" tabindex="0" aria-label="Open the guides">
<path class="band" pathLength="1" d="M115 330a205 205 0 0 1 410 0" fill="none" stroke="#fff" stroke-width="26" stroke-linecap="round"/>
<rect class="cup l" x="58" y="270" width="82" height="150" rx="41" fill="#fff"/>
<rect class="cup r" x="500" y="270" width="82" height="150" rx="41" fill="#fff"/>
<circle class="disc" cx="320" cy="345" r="168" fill="#fff"/>
<g class="waves"></g>
</svg>
<h1><a href="menu/"><span class="w" style="animation-delay:1.1s">Light</span> <span class="w" style="animation-delay:1.22s">or</span> <span class="w" style="animation-delay:1.34s">dark?</span></a></h1>
</div>
<div class="grain"></div><div class="go"></div>
<script>(()=>{{const B=document.body,S=document.querySelector('.lg'),W=S.querySelector('.waves'),L=S.querySelector('.cup.l'),R=S.querySelector('.cup.r'),D=S.querySelector('.disc');
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;let tx=.5,x=.5,ty=.5,y=.5,last=-1,touched=0,t0=performance.now();
const set=e=>{{const p=e.touches?e.touches[0]:e;tx=p.clientX/innerWidth;ty=p.clientY/innerHeight;touched=performance.now()}};
addEventListener('pointermove',set);addEventListener('touchmove',set,{{passive:true}});addEventListener('touchstart',set,{{passive:true}});
const ring=(cx,cy,r)=>{{const c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('class','ring');c.setAttribute('cx',cx);c.setAttribute('cy',cy);c.setAttribute('r',r);W.appendChild(c);setTimeout(()=>c.remove(),2500)}};
const go=()=>{{B.classList.add('leave');ring(320,345,168);setTimeout(()=>location.href='menu/',still?0:450)}};
S.addEventListener('click',go);S.addEventListener('keydown',e=>{{if(e.key==='Enter'||e.key===' '){{e.preventDefault();go()}}}});
document.querySelector('h1 a').addEventListener('click',e=>{{e.preventDefault();go()}});
addEventListener('pageshow',()=>B.classList.remove('leave'));
const tick=now=>{{const s=(now-t0)/1000,idle=now-touched>2500;
if(idle){{tx=.5+Math.sin(s*.45)*.16+Math.sin(s*.17)*.06;ty=.5+Math.cos(s*.3)*.12}}
x+=(tx-x)*(still?1:.08);y+=(ty-y)*.06;B.style.setProperty('--x',(x*100).toFixed(2)+'%');
B.style.setProperty('--rx',((x-.5)*14).toFixed(2)+'deg');B.style.setProperty('--ry',((.5-y)*10).toFixed(2)+'deg');
const bpm=70+x*70,beat=s*bpm/60,ph=beat%1,k=Math.floor(beat);
if(!still&&s>1.7){{const p=Math.exp(-ph*6);L.style.scale=R.style.scale=(1+p*.06).toFixed(3);D.style.scale=(1+p*.015).toFixed(3);
if(k!==last){{last=k;ring(99,345,60);ring(541,345,60);if(k%4===0)ring(320,345,168)}}}}
requestAnimationFrame(tick)}};requestAnimationFrame(tick)}})()</script>
</body></html>
'''

if __name__ == '__main__':
    data = [build_page(n, t) for n, t, _ in PAGES]
    # homepage = the dots concept (picked 17 Dec), with real meta instead of noindex
    _home = (ROOT / 'concepts' / 'dots' / 'index.html').read_text()
    _meta = ('<meta name="description" content="Field guides to music: every genre plotted by how light or dark it feels, with real records to hear.">'
             '<link rel="canonical" href="https://lightordark.co.uk/">'
             '<meta property="og:type" content="website"><meta property="og:site_name" content="Light or dark?">'
             '<meta property="og:title" content="Light or dark? Field guides to music">'
             '<meta property="og:description" content="Every genre plotted by how light or dark it feels, with real records to hear.">'
             '<meta property="og:url" content="https://lightordark.co.uk/"><meta property="og:image" content="' + og_url('home') + '">'
             '<meta name="twitter:card" content="summary_large_image">')
    # on rotation: every load of / rolls the dice, a fifth each for the dots home, glitch, eclipse, split and record (/concepts/<name>/,
    # which shows / in the address bar). Crawlers, no-JS visitors and ?home=dots always get dots; ?home=<name>
    # forces that one.
    _rot = ('<script>(()=>{try{const q=new URLSearchParams(location.search).get("home");'
            'if(q==="dots"||/bot|crawl|spider|slurp|facebookexternalhit|embedly|preview/i.test(navigator.userAgent))return;'
            'const R=["glitch","eclipse","split","record"],h=R.includes(q)?q:R[Math.floor(Math.random()*5)];'
            'if(h)location.replace("/concepts/"+h+"/#home")}catch(e){}})()</script>')
    _meta = _rot + _meta
    assert '<meta name="robots" content="noindex">' in _home
    (ROOT / 'index.html').write_text(_home.replace('<meta name="robots" content="noindex">', _meta))
    (ROOT / 'menu').mkdir(exist_ok=True)
    (ROOT / 'menu' / 'index.html').write_text(menu_page(data))
    # concept: every guide on one chart, as a way into the guides (not linked from the site yet)
    scale_page(data)
    map_concept(data)
    fusion_concept(data)
    # the spectrum concept was retired 19 Dec: the same view is on /scale/, and the worker redirects its old address
    (ROOT / 'chart').mkdir(parents=True, exist_ok=True)
    (ROOT / 'chart' / 'index.html').write_text(with_nav((ROOT / 'src' / 'chart_concept.html').read_text()
            .replace('__META__', head_meta('Light or dark? Every genre on one chart', 'Every Light or dark? guide on one chart: how light its styles feel, and when they took shape. Point at a guide to see each of its styles.', '/chart/', 'home'))
            .replace('__IX__', menu_page.chart_idx_js)
            .replace('__GROUPS__', json.dumps([[n, s, g] for n, s, g in CHART_GROUPS])), 'chart'))
    # your music on the chart: a Last.fm user's top artists, placed from the guides (worker /api/lastfm + /api/similar)
    (ROOT / 'hearts').mkdir(parents=True, exist_ok=True)
    (ROOT / 'hearts' / 'index.html').write_text(with_nav((ROOT / 'src' / 'hearts.html').read_text()
            .replace('__META__', head_meta('Light or dark? Favourite artists and genres', 'The genres you hearted across every Light or dark? guide, and whether you are a light or a dark listener.', '/hearts/', 'home'))
            .replace('__HEART__', HEART_SVG).replace('__HOMES__', json.dumps({k: [g, {p: t for p, t, _ in PAGES}[g]] for k, g in HOME.items()}, ensure_ascii=False)), 'hearts'))
    (ROOT / 'me').mkdir(parents=True, exist_ok=True)
    (ROOT / 'me' / 'index.html').write_text(with_nav((ROOT / 'src' / 'me.html').read_text()
            .replace('__META__', head_meta('Light or dark? Your music on the chart', 'Put your Last.fm top artists on the Light or dark? chart: how light or dark each one sounds, and when their sound took shape.', '/me/', 'home'))
            .replace('__IX__', menu_page.chart_idx_js)
            .replace('__GROUPS__', json.dumps([[n, s, g] for n, s, g in CHART_GROUPS])), 'me'))
    (ROOT / '.nojekyll').write_text('')
    print('built', ', '.join(f'{n} ({len(d[1])})' for (n, _, _), d in zip(PAGES, data)))
