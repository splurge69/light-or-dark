"""Each guide gets its own look, from how its scene dressed itself.

The shared base palette is swapped colour for colour across the whole page (so text shadows, buttons,
the nav and the chart dots follow), then the theme's CSS goes on top.
"""
import re

FONT_URL = 'https://fonts.googleapis.com/css2?family=Archivo+Black&family=Space+Grotesk:wght@400;500;600;700&display=swap'

# fine paper grain for the photocopied rock poster
NOISE = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E"
         "%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E"
         "%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 .95 0 0 0 0 .88 0 0 0 .07 0'/%3E%3C/filter%3E"
         "%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")")

THEMES = {
    # UK dance: a rave flyer. Inky violet black, acid yellow, wide techno type, a glow like laser haze.
    'dance': dict(
        font='https://fonts.googleapis.com/css2?family=Unbounded:wght@700;900&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0A0912', '#151518': '#14121E', '#2E2E33': '#302B45', '#232327': '#221F33', '#9A988F': '#A19DB5'},
        css="""
html,body{background:radial-gradient(ellipse 60% 45% at 88% 0%,rgba(150,70,255,.20),transparent 70%),radial-gradient(ellipse 50% 40% at 0% 100%,rgba(0,210,255,.10),transparent 70%),#0A0912 fixed}
h1,#site .home{font-family:'Unbounded',sans-serif;font-weight:900}
h1{font-size:66px;letter-spacing:-.01em;text-shadow:3px 0 0 rgba(255,60,200,.55),-3px 0 0 rgba(0,220,255,.45)}
#panel{border-radius:4px;border-left:3px solid #E3FF4A}
#site{background:rgba(10,9,18,.94);border-bottom-color:#241F38}
"""),
    # Rock: a photocopied gig poster. Warm black with grain, cream ink, a red stamp, tall condensed type.
    'rock': dict(
        font='https://fonts.googleapis.com/css2?family=Anton&family=Archivo+Narrow:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#131010', '#151518': '#1C1716', '#2E2E33': '#463B37', '#232327': '#2A2321', '#9A988F': '#A69C90',
              '#E3FF4A': '#F4EBD6', '#FFB547': '#F0A83A', '#FF6FA8': '#FF6B57', '#5CD3FF': '#86B6DB', '#B79CFF': '#B99BD6'},
        css="""
html,body{background:""" + NOISE + """,radial-gradient(ellipse 80% 60% at 50% 30%,#1C1716,#0B0909) fixed;font-family:'Archivo Narrow',system-ui,sans-serif}
#site,#snd{font-family:'Archivo Narrow',system-ui,sans-serif}
h1,#site .home{font-family:'Anton',sans-serif;font-weight:400;letter-spacing:.01em}
h1{font-size:88px;line-height:.92}
.kick{display:inline-block;background:#D8322A;color:#F4EBD6;padding:5px 10px 4px;transform:rotate(-1.5deg);letter-spacing:.2em}
.nm{font-size:16px}
#panel{border-radius:2px;border-color:#5A4C46;box-shadow:6px 6px 0 #050404}
#panel.tag{box-shadow:4px 4px 0 #050404}
#snd{border-radius:2px}
#site{background:rgba(19,16,16,.95);border-bottom-color:#3A302D}
"""),
    # Hip hop: a mixtape J-card. Brown-black with a faint halftone, gold, signwriter type, a colour stripe on the panel.
    'hiphop': dict(
        font='https://fonts.googleapis.com/css2?family=Bungee&family=Space+Mono:wght@400;700&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#110D09', '#151518': '#1C1610', '#2E2E33': '#40342A', '#232327': '#2A2219', '#9A988F': '#A89D8E',
              '#E3FF4A': '#FFC531', '#FFB547': '#FF8F4D', '#5CD3FF': '#4FD8C4'},
        css="""
html,body{background:radial-gradient(rgba(255,197,49,.07) 1px,transparent 1.6px) 0 0/14px 14px,radial-gradient(ellipse 70% 55% at 15% 0%,rgba(255,143,77,.12),transparent 70%),#110D09 fixed}
h1,#site .home{font-family:'Bungee',sans-serif;font-weight:400}
h1{font-size:70px;line-height:1}
.kick,.axt{font-family:'Space Mono',monospace;font-weight:700}
#panel{border-radius:6px;padding-top:24px;background:linear-gradient(90deg,#FF8F4D 0 25%,#FF6FA8 25% 50%,#4FD8C4 50% 75%,#B79CFF 75%) top/100% 5px no-repeat,#1C1610}
#panel.tag{padding-top:12px}
#site{background:rgba(17,13,9,.95);border-bottom-color:#33291F}
"""),
}


def theme(name, src):
    t = THEMES[name]
    assert src.count(FONT_URL) == 1, name
    src = src.replace(FONT_URL, t['font'])
    src = src.replace('</style>', t['css'] + '</style>', 1)
    for a, b in t['swap'].items():
        src = re.sub(re.escape(a), b, src, flags=re.I)
    return src


# Home page: each guide's card wears its guide's theme.
HOME_FONTS = ('https://fonts.googleapis.com/css2?family=Archivo+Black&family=Unbounded:wght@900&family=Anton'
              '&family=Archivo+Narrow:wght@500;600&family=Bungee&family=Space+Mono:wght@700'
              '&family=Space+Grotesk:wght@400;500;600;700&display=swap')
HOME_CSS = """
.card .bg{fill:var(--plot)}.card .ax{stroke:var(--axis)}
.card{background:var(--bg);border-color:var(--line)}
.card .go,.card .head:hover h2{color:var(--acc)}
.card .chip{border-color:var(--line);border-left-color:var(--c)}
.t-dance{--bg:radial-gradient(ellipse 55% 80% at 100% 0%,rgba(150,70,255,.22),transparent 70%),#0C0A15;--plot:#14121E;--line:#302B45;--axis:#3A3454;--acc:#E3FF4A}
.t-dance h2{font-family:'Unbounded',sans-serif;font-weight:900;font-size:32px;text-shadow:2px 0 0 rgba(255,60,200,.55),-2px 0 0 rgba(0,220,255,.45)}
.t-dance{border-left:3px solid #E3FF4A}
.t-rock{--bg:""" + NOISE + """,#151110;--plot:#1C1716;--line:#463B37;--axis:#5A4C46;--acc:#FF6B57;border-radius:2px;box-shadow:6px 6px 0 #050404}
.t-rock h2{font-family:'Anton',sans-serif;font-weight:400;font-size:44px;letter-spacing:.01em}
.t-rock .head p,.t-rock .chip{font-family:'Archivo Narrow',sans-serif}
.t-rock .head p{font-size:18px}
.t-rock .chip{border-radius:2px}
.t-hiphop{--bg:radial-gradient(rgba(255,197,49,.07) 1px,transparent 1.6px) 0 0/14px 14px,#120E0A;--plot:#1C1610;--line:#40342A;--axis:#4E4033;--acc:#FFC531;border-radius:8px;padding-top:24px;
 background:linear-gradient(90deg,#FF8F4D 0 25%,#FF6FA8 25% 50%,#4FD8C4 50% 75%,#B79CFF 75%) top/100% 6px no-repeat,var(--bg)}
.t-hiphop h2{font-family:'Bungee',sans-serif;font-weight:400;font-size:33px}
.t-hiphop .go{font-family:'Space Mono',monospace;font-size:15px}
"""
