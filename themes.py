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

# the same grain in dark ink, for newsprint
INK_NOISE = NOISE.replace("values='0 0 0 0 1 0 0 0 0 .95 0 0 0 0 .88 0 0 0 .07 0'", "values='0 0 0 0 .05 0 0 0 0 .04 0 0 0 0 .03 0 0 0 .10 0'")

# a dark brick wall with spray-paint glows in the family colours
BRICK = ("radial-gradient(ellipse 34% 28% at 8% 12%,rgba(255,143,77,.16),transparent 70%),"
         "radial-gradient(ellipse 30% 26% at 92% 6%,rgba(255,111,168,.14),transparent 70%),"
         "radial-gradient(ellipse 36% 30% at 85% 95%,rgba(79,216,196,.12),transparent 70%),"
         "radial-gradient(ellipse 30% 26% at 10% 92%,rgba(183,156,255,.12),transparent 70%),"
         "linear-gradient(#0B0A09 3px,transparent 3px) 0 0/120px 44px,"
         "linear-gradient(90deg,#0B0A09 3px,transparent 3px) 0 0/120px 88px,"
         "linear-gradient(90deg,#0B0A09 3px,transparent 3px) 60px 44px/120px 88px,"
         "linear-gradient(180deg,#25201B,#1A1714)")

THEMES = {
    # UK dance: a rave flyer. Inky violet black, acid yellow, wide techno type, a glow like laser haze.
    'dance': dict(
        font='https://fonts.googleapis.com/css2?family=Unbounded:wght@700;900&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0A0912', '#151518': '#14121E', '#2E2E33': '#302B45', '#232327': '#221F33', '#9A988F': '#A19DB5'},
        css="""
html,body{background:radial-gradient(ellipse 60% 45% at 88% 0%,rgba(150,70,255,.20),transparent 70%),radial-gradient(ellipse 50% 40% at 0% 100%,rgba(0,210,255,.10),transparent 70%),#0A0912 fixed}
h1,#site .home{font-family:'Unbounded',sans-serif;font-weight:900}
h1{font-size:66px;letter-spacing:-.01em;text-shadow:3px 0 0 rgba(255,60,200,.55),-3px 0 0 rgba(0,220,255,.45)}
#site{background:rgba(10,9,18,.94);border-bottom-color:#241F38}
/* the card as a rave flyer: acid-yellow header strip, chrome-split headline, pill info, line-up artists */
#panel{border:0;border-radius:0;padding:0 0 14px;gap:0;overflow:hidden;background:#0F0D1A;box-shadow:0 0 0 1px #E3FF4A,0 0 26px rgba(227,255,74,.16),0 0 70px rgba(150,70,255,.28)}
#panel .ph{background:#E3FF4A;padding:7px 10px 7px 14px;margin:0}
#panel #pk{color:#0A0912!important;font-family:'Unbounded',sans-serif;font-weight:900!important;font-size:11px!important;letter-spacing:.18em!important}
#snd{min-height:32px;border-radius:0;border:2px solid #0A0912;background:#0A0912;color:#E3FF4A;font:700 12px 'Space Grotesk',sans-serif;text-transform:uppercase;letter-spacing:.08em}
#snd.on{background:transparent;color:#0A0912}
#pb{padding:14px 16px 0;font-size:14px!important}
#pb>div:first-child{font-family:'Unbounded',sans-serif!important;font-weight:900;text-transform:uppercase;font-size:27px!important;line-height:1.02!important;letter-spacing:-.01em;color:#F7F5FF!important;text-shadow:2px 0 0 rgba(255,60,200,.75),-2px 0 0 rgba(0,220,255,.65);margin:0 0 10px!important}
#pb>div:nth-child(2){display:inline-block;border:1.5px solid #E3FF4A;border-radius:999px;color:#E3FF4A!important;font-family:'Unbounded',sans-serif;font-weight:700;font-size:11px!important;letter-spacing:.08em;padding:4px 11px;margin:0 0 4px!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px dashed #3A3355;padding-top:8px;margin-top:9px!important;color:#E9E6F5!important;font-size:14px!important}
#pb>div>span{display:block;color:#E3FF4A!important;font-family:'Unbounded',sans-serif;font-weight:700;font-size:9.5px;letter-spacing:.2em;text-transform:uppercase;margin-bottom:2px}
#panel a.ar{color:#F7F5FF;font-weight:700;text-transform:uppercase;letter-spacing:.03em;text-decoration:none}
#panel a.ar:hover{color:#FF5CD6}
#panel a.sp{border-radius:0;background:#E3FF4A;color:#0A0912;font-family:'Unbounded',sans-serif;font-weight:700;font-size:10px;text-transform:uppercase;letter-spacing:.04em;padding:10px 12px;box-shadow:0 0 18px rgba(227,255,74,.35)}
#panel a.sp:hover{background:#FF5CD6;box-shadow:0 0 18px rgba(255,92,214,.45)}
#panel .pin{color:#8A84A3!important;font-size:11.5px!important;letter-spacing:.02em}
#panel.tag{padding:0}
#panel.tag #pb{padding:7px 11px}
#panel.tag #pb>:first-child{font-size:15px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;padding:2px 8px;margin-top:5px!important}
body.phone #panel{border-radius:0!important}
"""),
    # Rock: a UK music weekly. Newsprint paper, black ink, a red masthead box, cover lines in black strips.
    # The page turns light here, so the dark greys swap to paper tones and the light ones to ink.
    'rock': dict(
        font='https://fonts.googleapis.com/css2?family=Anton&family=Archivo+Narrow:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#ECE7DA', '#111114': '#E4DECF', '#18181B': '#F4F0E6', '#151518': '#FBF8F1', '#232327': '#D6CFBF',
              '#26262B': '#CFC7B5', '#2E2E33': '#141414', '#34343A': '#B9B1A0', '#55555C': '#8C8578', '#5A5A62': '#8C8578',
              '#55534D': '#9A9284', '#F2F0EA': '#141414', '#EDEAE1': '#141414', '#D8D6CE': '#2A2724', '#B9B7AE': '#2A2724',
              '#9A988F': '#5A544B', '#77756E': '#6E675D', '#E3FF4A': '#E2231A',
              '#FFB547': '#C27800', '#FF9A4D': '#D8601A', '#FF6FA8': '#E2231A', '#5CD3FF': '#1D5FB4', '#B79CFF': '#5B2C8A'},
        css="""
html,body{background:""" + INK_NOISE + """,#ECE7DA fixed;font-family:'Archivo Narrow',system-ui,sans-serif}
#snd{font-family:'Archivo Narrow',system-ui,sans-serif;border-radius:0;border-width:2px;font-weight:700;text-transform:uppercase;letter-spacing:.04em}
#snd.on{color:#fff}
h1{display:inline-block;margin:14px 0 18px;padding:12px 24px 6px;background:#E2231A;color:#fff;font-family:'Anton',sans-serif;font-weight:400;font-size:96px;line-height:1;letter-spacing:0;transform:rotate(-1.2deg);box-shadow:6px 6px 0 #141414}
.kick{display:table;background:#141414;color:#fff;padding:6px 12px 5px;letter-spacing:.14em;font-weight:700}
.lede{font-size:21px;font-weight:600;color:#141414;max-width:820px}
.legend{font-weight:700;text-transform:uppercase;font-size:14px;letter-spacing:.04em}
.sw{border-radius:0}
.dot{border-radius:0;box-shadow:2px 2px 0 #141414}
.nm{font-size:16px;font-weight:700}
.axt{font-weight:700}
#panel{border:2px solid #141414;border-radius:0;background:#FBF8F1;box-shadow:7px 7px 0 #E2231A}
#panel.tag{box-shadow:4px 4px 0 #E2231A}
#site{background:#141414;border-bottom:0}
#site a{color:#B9B1A0}
#site a:hover,#site a.on{color:#fff}
#site a.on{box-shadow:inset 0 -3px 0 #E2231A}
#site .home{font-family:'Anton',sans-serif;font-weight:400;font-size:19px;letter-spacing:.02em;background:#E2231A;color:#fff;padding:3px 10px 1px}
#sky{background:radial-gradient(ellipse 110% 75% at 50% -8%,rgba(255,255,250,.95),rgba(255,250,235,.5) 50%,transparent 80%),#F7F3E9}
body.lift #poster .lede,body.lift #poster .foot,body.lift #poster .axt,body.lift #poster .kick,body.lift #poster :not(#panel *)[style*="color"],body.lift #grid div{text-shadow:none}
body.lift #poster .lede,body.lift #poster .foot{color:#141414!important}
body.lift #poster .kick{color:#fff}
/* the card as a music-weekly clipping: one headline face, red kickers, black rules, reversed strips */
#panel{border:3px solid #141414;padding:0 0 14px;gap:0;overflow:hidden}
#panel .ph{background:#141414;padding:8px 10px 8px 14px;margin:0}
#panel #pk{color:#fff!important;font-family:'Anton',sans-serif;font-weight:400!important;font-size:15px!important;letter-spacing:.12em!important}
#snd{min-height:34px;padding:0 12px;border:2px solid #E2231A;background:#E2231A;color:#fff;font-size:13px}
#snd.on{background:#fff;border-color:#fff;color:#141414}
#pb{padding:12px 16px 0;color:#141414!important;font-size:15px!important}
#pb>div:first-child{font-family:'Anton',sans-serif!important;font-weight:400;text-transform:uppercase;color:#141414!important;font-size:40px!important;line-height:.95!important;letter-spacing:.005em;margin:0 0 10px!important;padding-bottom:8px;border-bottom:4px solid #141414;box-shadow:0 3px 0 #FBF8F1,0 4px 0 #141414}
#pb>div:nth-child(2){display:inline-block;background:#E2231A;color:#fff!important;font-family:'Anton',sans-serif;font-size:15px!important;letter-spacing:.08em;padding:3px 8px 1px;margin:2px 0 4px!important;transform:rotate(-1.2deg)}
#pb>div{color:#141414!important;font-size:15px!important;line-height:1.4!important}
#pb>div>span{color:#E2231A!important;font-weight:700;text-transform:uppercase;letter-spacing:.06em;font-size:12px;margin-right:2px}
#panel a.ar{color:#141414;font-weight:600;text-decoration-color:#E2231A;text-decoration-thickness:2px}
#panel a.ar:hover{background:#141414;color:#fff;text-decoration:none}
#panel a.sp{border-radius:0;background:#141414;color:#fff;text-transform:uppercase;letter-spacing:.05em;font-size:13px;padding:9px 14px;box-shadow:3px 3px 0 #E2231A}
#panel a.sp svg{color:#1DB954}
#panel a.sp:hover svg{color:#fff}
#panel a.sp:hover{background:#E2231A;box-shadow:3px 3px 0 #141414}
#panel .pin{font-style:italic;color:#6E675D!important;font-size:12px!important;border-top:1px solid #CFC7B5;padding-top:8px}
#panel.tag{padding:0;border-width:2px;border-radius:0}
#panel.tag #pb{padding:6px 10px 6px}
#panel.tag #pb>:first-child{font-size:22px!important;border:0;box-shadow:none;padding:0}
#panel.tag #pb>:nth-child(2){font-size:12px!important;margin-top:4px!important}
body.phone #panel{border-radius:0!important}
/* masthead rules: heavy over thin, like a weekly's front page */
.top{position:relative}
.top::after{content:'';position:absolute;left:0;right:0;bottom:-14px;height:5px;background:#141414;box-shadow:0 4px 0 #ECE7DA,0 6px 0 #141414;pointer-events:none;z-index:3}
body.phone .top::after{display:none}
.legend{font-family:'Anton',sans-serif;font-weight:400;letter-spacing:.06em}
.axt,.mgold span{font-family:'Anton',sans-serif!important;font-weight:400!important;letter-spacing:.1em!important}
.axt{line-height:1!important}
"""),
    # Hip hop: a painted wall. Dark brick, spray glow in the family colours, a 3D graffiti piece for the title.
    'hiphop': dict(
        font='https://fonts.googleapis.com/css2?family=Sedgwick+Ave+Display&family=Permanent+Marker&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#151311', '#151518': '#1E1B18', '#2E2E33': '#3E3832', '#232327': '#2A2622', '#9A988F': '#A8A096',
              '#E3FF4A': '#FFC531', '#FFB547': '#FF8F4D', '#5CD3FF': '#4FD8C4'},
        css="""
html,body{background:radial-gradient(ellipse 50% 40% at 90% 0%,rgba(255,197,49,.08),transparent 70%),radial-gradient(ellipse 45% 35% at 0% 100%,rgba(255,143,77,.06),transparent 70%),#151311 fixed}
h1,#site .home{font-family:'Sedgwick Ave Display',cursive;font-weight:400;text-transform:none}
h1{display:inline-block;margin:6px 0 20px;font-size:104px;line-height:.95;color:#F4F1EA;letter-spacing:.01em;transform:rotate(-3deg);
 -webkit-text-stroke:3px #000;paint-order:stroke fill;
 text-shadow:2px 2px 0 #000,4px 4px 0 #000,6px 6px 0 #000,8px 8px 0 #000,10px 10px 0 #FFC531,12px 12px 0 #FFC531,13px 13px 0 #000}
.kick{font-family:'Permanent Marker',cursive;font-size:20px;letter-spacing:.02em;text-transform:none;color:#FFC531;transform:rotate(-1.5deg);display:table}
.legend{font-family:'Permanent Marker',cursive;font-weight:400;font-size:17px}
#site{background:rgba(12,11,10,.95);border-bottom:2px solid #000}
#site .home{font-size:22px;color:#FFC531;-webkit-text-stroke:1px #000;paint-order:stroke fill;text-shadow:2px 2px 0 #000}
/* the card as a slap-tag sticker: gold header band, marker-pen headline on a cream sticker, slapped on at an angle */
#panel{border:3px solid #000;border-radius:12px;background:#F4F1EA;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #000,0 0 0 0 transparent}
body:not(.phone) #panel{transform:rotate(-.9deg)}
#panel .ph{background:#FFC531;padding:6px 10px 6px 14px;margin:0;border-bottom:3px solid #000}
#panel #pk{color:#000!important;font-family:'Sedgwick Ave Display',cursive;font-weight:400!important;font-size:24px!important;letter-spacing:.01em!important;text-transform:none!important;line-height:1}
#snd{min-height:34px;border-radius:999px;border:2px solid #000;background:#000;color:#FFC531;font:400 14px 'Permanent Marker',cursive;padding:0 14px}
#snd.on{background:#F4F1EA;color:#000}
#pb{padding:12px 16px 0;color:#1A1714!important;font-size:15px!important}
#pb>div:first-child{font-family:'Permanent Marker',cursive!important;font-weight:400;font-size:33px!important;line-height:1.05!important;color:#000!important;transform:rotate(-1.5deg);transform-origin:left;margin:2px 0 8px!important}
#pb>div:nth-child(2){display:inline-block;background:#000;color:#FFC531!important;font-weight:700;font-size:13px!important;letter-spacing:.04em;padding:3px 10px;border-radius:4px;margin:0 0 4px!important}
#pb>div{color:#1A1714!important;font-size:15px!important;line-height:1.4!important}
#pb>div>span{color:#C2410C!important;font-family:'Permanent Marker',cursive;font-size:15px;margin-right:3px}
#panel a.ar{color:#000;font-weight:700;text-decoration-color:#FFC531;text-decoration-thickness:3px;text-underline-offset:2px}
#panel a.ar:hover{background:#FFC531}
#panel a.sp{border-radius:999px;background:#000;color:#fff;font-family:'Permanent Marker',cursive;font-weight:400;font-size:13.5px;padding:8px 14px;box-shadow:3px 3px 0 #FFC531}
#panel a.sp svg{color:#1DB954}
#panel a.sp:hover{background:#C2410C}
#panel a.sp:hover svg{color:#fff}
#panel .pin{color:#6B6259!important;font-size:12px!important;border-top:2px dashed #CFC6B8;padding-top:8px}
#panel.tag{padding:0;border-width:2px;border-radius:8px;box-shadow:4px 4px 0 #000}
#panel.tag #pb{padding:6px 11px 7px}
#panel.tag #pb>:first-child{font-size:20px!important;transform:none}
#panel.tag #pb>:nth-child(2){font-size:11px!important;margin-top:4px!important}
"""),
    # Soul, funk and disco: a 70s soul LP sleeve. Warm brown, cream, sunset stripes, chunky Shrikhand script.
    'soul': dict(
        font='https://fonts.googleapis.com/css2?family=Shrikhand&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#1A100C', '#151518': '#24160F', '#2E2E33': '#4A3122', '#232327': '#33231A', '#9A988F': '#B5A18C',
              '#E3FF4A': '#FFB13B'},
        css="""
html,body{background:repeating-conic-gradient(from 0deg at 50% -10%,rgba(255,177,59,.035) 0 4deg,transparent 4deg 8deg),radial-gradient(ellipse 60% 45% at 50% 0%,rgba(255,120,40,.12),transparent 70%),#1A100C fixed}
h1,#site .home{font-family:'Shrikhand',cursive;font-weight:400;text-transform:none}
h1{display:inline-block;margin:8px 0 22px;font-size:92px;line-height:1;color:#FFF1DC;letter-spacing:.005em;transform:skewX(-4deg);
 text-shadow:3px 3px 0 #FFB13B,6px 6px 0 #F0702A,9px 9px 0 #D23C2A,12px 12px 0 #7A2E12}
.kick{color:#FFB13B;letter-spacing:.22em}
.legend{font-weight:600}
#site{background:rgba(22,13,9,.95);border-bottom:0;box-shadow:0 2px 0 #FFB13B,0 4px 0 #F0702A,0 6px 0 #D23C2A}
#site .home{font-size:21px;color:#FFF1DC;text-shadow:2px 2px 0 #D23C2A}
#site a.on{box-shadow:inset 0 -3px 0 #FFB13B}
/* the card as an LP sleeve: cream board, sunset stripes across the top, script title, a gold price-sticker tempo */
#panel{border:0;border-radius:6px;background:#FFF1DC;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 2px #7A2E12,6px 6px 0 #7A2E12}
#panel .ph{padding:16px 12px 8px 16px;margin:0;background:linear-gradient(#FFB13B 0 6px,#F0702A 6px 12px,#D23C2A 12px 18px,#7A2E12 18px 24px,transparent 24px)}
#panel #pk{color:#7A2E12!important;font-family:'Shrikhand',cursive;font-weight:400!important;font-size:17px!important;letter-spacing:.02em!important;text-transform:none!important;line-height:1;padding-top:12px}
#snd{min-height:34px;margin-top:12px;border-radius:999px;border:2px solid #7A2E12;background:#7A2E12;color:#FFF1DC;font:700 13px 'Space Grotesk',sans-serif;padding:0 14px}
#snd.on{background:#FFF1DC;color:#7A2E12}
#pb{padding:4px 16px 0;color:#3A2418!important;font-size:15px!important}
#pb>div:first-child{font-family:'Shrikhand',cursive!important;font-weight:400;font-size:34px!important;line-height:1.05!important;color:#D23C2A!important;margin:2px 0 8px!important}
#pb>div:nth-child(2){display:inline-block;background:#FFB13B;color:#3A1A0C!important;font-weight:700;font-size:13px!important;letter-spacing:.04em;padding:3px 11px;border-radius:999px;box-shadow:2px 2px 0 #7A2E12;margin:0 0 6px!important}
#pb>div{color:#3A2418!important;font-size:15px!important;line-height:1.42!important}
#pb>div>span{color:#C2501E!important;font-weight:700;text-transform:uppercase;font-size:12px;letter-spacing:.08em;margin-right:4px}
#panel a.ar{color:#3A1A0C;font-weight:700;text-decoration-color:#F0702A;text-decoration-thickness:2px;text-underline-offset:3px}
#panel a.ar:hover{background:#FFB13B}
#panel a.sp{border-radius:999px;background:#3A1A0C;color:#FFF1DC;font-weight:700;font-size:13.5px;padding:8px 15px;box-shadow:3px 3px 0 #F0702A}
#panel a.sp svg{color:#1DB954}
#panel a.sp:hover{background:#D23C2A}
#panel a.sp:hover svg{color:#fff}
#panel .pin{color:#8A7360!important;font-size:12px!important;border-top:1px solid #E5CFB0;padding-top:8px}
#panel.tag{padding:0;box-shadow:0 0 0 2px #7A2E12,4px 4px 0 #7A2E12}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:6px solid #F0702A}
#panel.tag #pb>:first-child{font-size:21px!important}
#panel.tag #pb>:nth-child(2){font-size:11px!important;margin-top:4px!important}
"""),
    # Jazz: a Blue Note sleeve. Near-black, one flat blue, heavy condensed capitals set tight, lots of air.
    'jazz': dict(
        font='https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0C0E12', '#151518': '#13171E', '#2E2E33': '#2A3340', '#232327': '#1C222B', '#9A988F': '#9CA6B4',
              '#E3FF4A': '#3D8BFF'},
        css="""
html,body{background:linear-gradient(90deg,rgba(61,139,255,.05) 0 1px,transparent 1px) 0 0/200px 100%,#0C0E12 fixed}
h1,#site .home{font-family:'Oswald',sans-serif;font-weight:700;text-transform:uppercase}
h1{display:inline-block;margin:8px 0 14px;font-size:96px;line-height:.86;letter-spacing:-.015em;color:#F4F6F8}
h1::first-line{color:#F4F6F8}
.kick{display:table;background:#3D8BFF;color:#0C0E12;padding:6px 12px;letter-spacing:.24em;font-weight:700}
.legend{font-family:'Oswald',sans-serif;font-weight:500;font-size:17px;text-transform:uppercase;letter-spacing:.04em}
#site{background:rgba(10,12,16,.96);border-bottom:4px solid #3D8BFF}
#site .home{font-size:22px;color:#F4F6F8;letter-spacing:.01em}
#site a.on{box-shadow:inset 0 -3px 0 #3D8BFF}
/* the card as a Blue Note back cover: white board, a solid blue band, a heavy condensed title */
#panel{border:0;border-radius:0;background:#F4F6F8;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:8px 8px 0 #3D8BFF}
#panel .ph{background:#0C0E12;padding:10px 12px 10px 16px;margin:0;border-bottom:8px solid #3D8BFF}
#panel #pk{color:#F4F6F8!important;font-family:'Oswald',sans-serif;font-weight:700!important;font-size:17px!important;letter-spacing:.14em!important;text-transform:uppercase!important}
#snd{min-height:32px;border-radius:0;border:2px solid #3D8BFF;background:#3D8BFF;color:#0C0E12;font:700 13px 'Oswald',sans-serif;letter-spacing:.1em;text-transform:uppercase;padding:0 12px}
#snd.on{background:transparent;color:#3D8BFF}
#pb{padding:12px 16px 0;color:#1A1F27!important;font-size:15px!important}
#pb>div:first-child{font-family:'Oswald',sans-serif!important;font-weight:700;font-size:40px!important;line-height:.95!important;text-transform:uppercase;letter-spacing:-.01em;color:#0C0E12!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;background:#0C0E12;color:#F4F6F8!important;font-family:'Oswald',sans-serif;font-weight:500;font-size:14px!important;letter-spacing:.08em;padding:3px 10px;margin:0 0 6px!important}
#pb>div{color:#1A1F27!important;font-size:15px!important;line-height:1.42!important}
#pb>div>span{color:#1F63D6!important;font-family:'Oswald',sans-serif;font-weight:700;text-transform:uppercase;font-size:14px;letter-spacing:.08em;margin-right:4px}
#panel a.ar{color:#0C0E12;font-weight:700;text-decoration-color:#3D8BFF;text-decoration-thickness:2px;text-underline-offset:3px}
#panel a.ar:hover{background:#3D8BFF;color:#fff}
#panel a.sp{border-radius:0;background:#0C0E12;color:#F4F6F8;font-family:'Oswald',sans-serif;font-weight:500;font-size:14px;letter-spacing:.06em;text-transform:uppercase;padding:9px 14px;box-shadow:4px 4px 0 #3D8BFF}
#panel a.sp svg{color:#1DB954}
#panel a.sp:hover{background:#1F63D6}
#panel a.sp:hover svg{color:#fff}
#panel .pin{color:#6B7685!important;font-size:12px!important;border-top:1px solid #D5DBE3;padding-top:8px}
#panel.tag{padding:0;box-shadow:5px 5px 0 #3D8BFF}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:6px solid #3D8BFF}
#panel.tag #pb>:first-child{font-size:24px!important}
#panel.tag #pb>:nth-child(2){font-size:11px!important;margin-top:4px!important}
"""),
    # Reggae: a hand-painted dancehall poster. Warm black, sign-writer gold, sound-system red, block letters.
    'reggae': dict(
        font='https://fonts.googleapis.com/css2?family=Bungee&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0D0B08', '#151518': '#17130D', '#2E2E33': '#3A3226', '#232327': '#241F17', '#9A988F': '#A89F8C',
              '#E3FF4A': '#FFC72C'},
        css="""
html,body{background:radial-gradient(ellipse 60% 50% at 100% 0%,rgba(255,90,78,.10),transparent 70%),radial-gradient(ellipse 50% 45% at 0% 100%,rgba(61,190,92,.09),transparent 70%),#0D0B08 fixed}
h1,#site .home{font-family:'Bungee',sans-serif;font-weight:400;text-transform:uppercase}
h1{display:inline-block;margin:8px 0 14px;font-size:84px;line-height:.92;color:#FFC72C;text-shadow:4px 4px 0 #FF5A4E,8px 8px 0 #0D0B08,9px 9px 0 #3DBE5C}
h1::first-line{color:#FFC72C}
.kick{display:table;background:#FF5A4E;color:#0D0B08;padding:6px 12px;letter-spacing:.2em;font-weight:700}
.legend{font-family:'Bungee',sans-serif;font-size:14px;letter-spacing:.02em}
#site{background:rgba(13,11,8,.96);border-bottom:0;box-shadow:0 3px 0 #3DBE5C,0 6px 0 #FFC72C,0 9px 0 #FF5A4E}
#site .home{font-size:19px;color:#FFC72C}
#site a.on{box-shadow:inset 0 -3px 0 #FFC72C}
/* the card as a dancehall poster: gold board, red banner, block-letter title */
#panel{border:3px solid #0D0B08;border-radius:0;background:#FFC72C;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:7px 7px 0 #FF5A4E,10px 10px 0 #0D0B08}
#panel .ph{background:#FF5A4E;padding:9px 12px 9px 16px;margin:0;border-bottom:3px solid #0D0B08}
#panel #pk{color:#0D0B08!important;font-family:'Bungee',sans-serif;font-weight:400!important;font-size:14px!important;letter-spacing:.06em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#1C1710!important;font-size:15px!important}
#pb>div:first-child{font-family:'Bungee',sans-serif!important;font-weight:400;font-size:34px!important;line-height:1!important;text-transform:uppercase;color:#0D0B08!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;background:#0D0B08;color:#FFC72C!important;font-family:'Bungee',sans-serif;font-size:13px!important;letter-spacing:.04em;padding:3px 10px;margin:0 0 6px!important}
#pb>div{color:#1C1710!important;font-size:15px!important;line-height:1.42!important}
#pb>div:nth-child(n+3):not(.pin){border-top:2px dashed rgba(13,11,8,.35);padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#B3261E!important;font-family:'Bungee',sans-serif;font-size:12px;letter-spacing:.04em;margin-right:4px}
#panel a.ar{color:#0D0B08;font-weight:700;text-decoration-color:#FF5A4E;text-decoration-thickness:2px;text-underline-offset:3px}
#panel a.ar:hover{background:#0D0B08;color:#FFC72C}
#panel a.sp{border-radius:0;background:#0D0B08;color:#FFC72C;font-family:'Bungee',sans-serif;font-size:13px;letter-spacing:.02em;padding:9px 14px;box-shadow:4px 4px 0 #3DBE5C}
#panel a.sp svg{color:#1DB954}
#panel a.sp:hover{background:#3DBE5C;color:#0D0B08}
#panel a.sp:hover svg{color:#0D0B08}
#panel .pin{color:#5A4A2E!important;font-size:12px!important}
#panel .rec .rp{background:#0D0B08;color:#FFC72C}
#panel .rec .rn{color:#4A3D27}
#panel .rec.box{border-top-color:rgba(13,11,8,.35)}
#panel.tag{padding:0;box-shadow:5px 5px 0 #FF5A4E}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:6px solid #FF5A4E}
#panel.tag #pb>:first-child{font-size:20px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    # Country and folk: a letterpress show poster. Dark wood, cream stock, barn red, slab wood type.
    'country': dict(
        font='https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#100D0A', '#151518': '#18130F', '#2E2E33': '#3B3128', '#232327': '#251E18', '#9A988F': '#A99C88',
              '#E3FF4A': '#F1E3C2'},
        css="""
html,body{background:radial-gradient(ellipse 60% 50% at 100% 0%,rgba(226,81,59,.10),transparent 70%),radial-gradient(ellipse 50% 45% at 0% 100%,rgba(91,155,213,.08),transparent 70%),#100D0A fixed}
h1,#site .home{font-family:'Alfa Slab One',serif;font-weight:400}
h1{display:inline-block;margin:8px 0 14px;font-size:80px;line-height:.95;color:#F1E3C2;text-shadow:4px 4px 0 #C8372D}
h1::first-line{color:#F1E3C2}
.kick{display:table;background:#C8372D;color:#F1E3C2;padding:6px 12px;letter-spacing:.2em;font-weight:700}
.legend{font-family:'Alfa Slab One',serif;font-size:14px;letter-spacing:.02em}
#site{background:rgba(16,13,10,.96);border-bottom:3px double #C8372D}
#site .home{font-size:19px;color:#F1E3C2}
#site a.on{box-shadow:inset 0 -3px 0 #C8372D}
/* the card as a show poster: cream stock, red banner, slab title */
#panel{border:3px solid #100D0A;border-radius:0;background:#F1E3C2;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:7px 7px 0 #C8372D,10px 10px 0 #100D0A}
#panel .ph{background:#C8372D;padding:9px 12px 9px 16px;margin:0;border-bottom:3px solid #100D0A}
#panel #pk{color:#F1E3C2!important;font-family:'Alfa Slab One',serif;font-weight:400!important;font-size:14px!important;letter-spacing:.04em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#2A2119!important;font-size:15px!important}
#pb>div:first-child{font-family:'Alfa Slab One',serif!important;font-weight:400;font-size:34px!important;line-height:1.02!important;color:#100D0A!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;background:#100D0A;color:#F1E3C2!important;font-family:'Alfa Slab One',serif;font-size:13px!important;letter-spacing:.04em;padding:3px 10px;margin:0 0 6px!important}
#pb>div{color:#2A2119!important;font-size:15px!important;line-height:1.42!important}
#pb>div:nth-child(n+3):not(.pin){border-top:2px solid rgba(16,13,10,.18);padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#A62B22!important;font-family:'Alfa Slab One',serif;font-size:12px;letter-spacing:.04em;margin-right:4px}
#panel a.ar{color:#100D0A;font-weight:700;text-decoration-color:#C8372D;text-decoration-thickness:2px;text-underline-offset:3px}
#panel a.ar:hover{background:#100D0A;color:#F1E3C2}
#panel a.sp{border-radius:0;background:#100D0A;color:#F1E3C2;font-family:'Alfa Slab One',serif;font-size:13px;letter-spacing:.02em;padding:9px 14px;box-shadow:4px 4px 0 #5B9BD5}
#panel a.sp svg{color:#1DB954}
#panel a.sp:hover{background:#C8372D;color:#F1E3C2}
#panel a.sp:hover svg{color:#F1E3C2}
#panel .pin{color:#6A5A44!important;font-size:12px!important}
#panel .rec .rp{background:#100D0A;color:#F1E3C2}
#panel .rec .rn{color:#5A4A36}
#panel .rec.box{border-top-color:rgba(16,13,10,.3)}
#panel.tag{padding:0;box-shadow:5px 5px 0 #C8372D}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:6px solid #C8372D}
#panel.tag #pb>:first-child{font-size:20px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    # Classical: a concert-hall programme. Midnight blue, gold leaf, high-contrast serif.
    'classical': dict(
        font='https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,900;1,700&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0B0F1A', '#151518': '#111727', '#2E2E33': '#2C3550', '#232327': '#1E2539', '#9A988F': '#A3A8B8',
              '#E3FF4A': '#D4B26A'},
        css="""
html,body{background:radial-gradient(ellipse 70% 55% at 50% -10%,rgba(212,178,106,.13),transparent 70%),#0B0F1A fixed}
h1,#site .home{font-family:'Playfair Display',serif;font-weight:900}
h1{margin:8px 0 14px;font-size:82px;line-height:.95;letter-spacing:-.01em;color:#F3EBD8}
h1::first-line{color:#F3EBD8}
.kick{display:table;color:#D4B26A;border-top:1px solid #D4B26A;border-bottom:1px solid #D4B26A;padding:5px 0;letter-spacing:.32em;font-weight:600}
.legend{font-family:'Playfair Display',serif;font-style:italic;font-size:15px}
#site{background:rgba(11,15,26,.95);border-bottom:1px solid #D4B26A}
#site .home{font-size:20px;color:#F3EBD8}
#site a.on{box-shadow:inset 0 -2px 0 #D4B26A}
/* the card as a programme page: midnight with gold rules, serif title */
#panel{border:1px solid #D4B26A;border-radius:2px;background:#111727;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 5px #0B0F1A,0 0 0 6px rgba(212,178,106,.45),0 18px 40px rgba(0,0,0,.5)}
#panel .ph{background:#D4B26A;padding:9px 12px 9px 16px;margin:0}
#panel #pk{color:#0B0F1A!important;font-weight:600!important;font-size:11px!important;letter-spacing:.16em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#D8DAE2!important;font-size:15px!important}
#pb>div:first-child{font-family:'Playfair Display',serif!important;font-weight:700;font-style:italic;font-size:34px!important;line-height:1.05!important;color:#F3EBD8!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#D4B26A!important;border:1px solid #D4B26A;font-size:12px!important;letter-spacing:.14em;padding:2px 9px;margin:0 0 6px!important}
#pb>div{color:#D8DAE2!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid rgba(212,178,106,.3);padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#D4B26A!important;font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:14px;margin-right:4px}
#panel a.ar{color:#F3EBD8;text-decoration-color:rgba(212,178,106,.7);text-underline-offset:3px}
#panel a.ar:hover{color:#D4B26A}
#panel a.sp{border-radius:2px;background:transparent;color:#D4B26A;border:1px solid #D4B26A;font-weight:600;font-size:13px;padding:9px 14px}
#panel a.sp:hover{background:#D4B26A;color:#0B0F1A}
#panel .pin{color:#8A90A3!important;font-size:12px!important}
#panel .rec .rp{background:#D4B26A;color:#0B0F1A}
#panel .rec .rn{color:#A3A8B8}
#panel .rec.box{border-top-color:rgba(212,178,106,.3)}
#panel.tag{padding:0}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:3px solid #D4B26A}
#panel.tag #pb>:first-child{font-size:20px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    # Electronic: a synth front panel. Black, signal orange, monospace labels, hairline grid.
    'electronic': dict(
        font='https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;700&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0A0A0A', '#151518': '#111111', '#2E2E33': '#2A2A2A', '#232327': '#1C1C1C', '#9A988F': '#9C9C9C',
              '#E3FF4A': '#FF5F1F'},
        css="""
html,body{background:linear-gradient(rgba(255,255,255,.025) 1px,transparent 1px) 0 0/100% 32px,#0A0A0A fixed}
h1,#site .home{font-family:'IBM Plex Mono',monospace;font-weight:700;letter-spacing:-.03em}
h1{margin:8px 0 14px;font-size:76px;line-height:.95;color:#F2F2F2}
h1::first-line{color:#F2F2F2}
.kick{display:table;color:#0A0A0A;background:#FF5F1F;padding:5px 10px;font-family:'IBM Plex Mono',monospace;letter-spacing:.18em;font-weight:700}
.legend{font-family:'IBM Plex Mono',monospace;font-size:12px;letter-spacing:.04em;text-transform:uppercase}
#site{background:rgba(10,10,10,.96);border-bottom:1px solid #FF5F1F}
#site .home{font-size:17px;color:#F2F2F2}
#site a.on{box-shadow:inset 0 -2px 0 #FF5F1F}
/* the card as a module: black panel, orange header strip, mono labels */
#panel{border:1px solid #3A3A3A;border-radius:0;background:#0F0F0F;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #FF5F1F}
#panel .ph{background:#FF5F1F;padding:9px 12px 9px 16px;margin:0}
#panel #pk{color:#0A0A0A!important;font-family:'IBM Plex Mono',monospace;font-weight:700!important;font-size:11px!important;letter-spacing:.08em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#D6D6D6!important;font-size:15px!important}
#pb>div:first-child{font-family:'IBM Plex Mono',monospace!important;font-weight:700;font-size:30px!important;line-height:1.05!important;letter-spacing:-.02em;color:#F2F2F2!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FF5F1F!important;font-family:'IBM Plex Mono',monospace;border:1px solid #FF5F1F;font-size:12px!important;padding:2px 8px;margin:0 0 6px!important}
#pb>div{color:#D6D6D6!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #2A2A2A;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#FF5F1F!important;font-family:'IBM Plex Mono',monospace;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#F2F2F2;text-decoration-color:#FF5F1F;text-underline-offset:3px}
#panel a.ar:hover{color:#FF5F1F}
#panel a.sp{border-radius:0;background:#F2F2F2;color:#0A0A0A;font-family:'IBM Plex Mono',monospace;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#FF5F1F}
#panel .pin{color:#7A7A7A!important;font-size:12px!important}
#panel .rec .rp{background:#FF5F1F;color:#0A0A0A}
#panel .rec .rn{color:#9C9C9C}
#panel .rec.box{border-top-color:#2A2A2A}
#panel.tag{padding:0;box-shadow:4px 4px 0 #FF5F1F}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:3px solid #FF5F1F}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    # Latin: a Fania-era record sleeve. Deep plum, hot pink and sunshine yellow, chunky rounded type.
    'latin': dict(
        font='https://fonts.googleapis.com/css2?family=Lilita+One&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#1A0B16', '#151518': '#220F1D', '#2E2E33': '#3D2236', '#232327': '#2D1627', '#9A988F': '#B79AAE',
              '#E3FF4A': '#FF3D8B'},
        css="""
html,body{background:radial-gradient(circle at 85% -10%,rgba(255,196,0,.16),transparent 45%),radial-gradient(circle at 0% 100%,rgba(0,190,170,.12),transparent 40%),#1A0B16 fixed}
h1,#site .home{font-family:'Lilita One',sans-serif;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:84px;line-height:.92;color:#FFC93C;text-shadow:4px 4px 0 #FF3D8B,8px 8px 0 #00B3A4}
.kick{display:table;color:#1A0B16;background:#00C2AE;padding:5px 11px;border-radius:999px;letter-spacing:.14em;font-weight:700}
.legend{font-family:'Lilita One',sans-serif;font-size:14px;letter-spacing:.03em}
#site{background:rgba(26,11,22,.95);border-bottom:0;box-shadow:0 3px 0 #FF3D8B,0 6px 0 #FFC93C,0 9px 0 #00B3A4}
#site .home{font-size:22px;color:#FFC93C;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FF3D8B}
#panel{border:0;border-radius:18px;background:#FFF4E0;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:7px 7px 0 #FF3D8B}
#panel .ph{background:#00B3A4;padding:9px 12px 9px 16px;margin:0}
#panel #pk{color:#1A0B16!important;font-weight:700!important;font-size:11px!important;letter-spacing:.1em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#3A2333!important;font-size:15px!important}
#pb>div:first-child{font-family:'Lilita One',sans-serif!important;font-weight:400;font-size:34px!important;line-height:1!important;color:#C21E63!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#1A0B16!important;background:#FFC93C;border-radius:999px;font-weight:700;font-size:12px!important;padding:3px 10px;margin:0 0 6px!important}
#pb>div{color:#3A2333!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:2px dotted #E9C9B5;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#00877A!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#1A0B16;text-decoration-color:#FF3D8B;text-underline-offset:3px}
#panel a.ar:hover{color:#C21E63}
#panel a.sp{border-radius:999px;background:#1A0B16;color:#FFF4E0;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#C21E63}
#panel .pin{color:#8A6C7E!important;font-size:12px!important}
#panel .rec .rp{background:#FF3D8B;color:#fff}
#panel .rec .rn{color:#6E5265}
#panel .rec.box{border-top-color:#E9C9B5}
#panel.tag{padding:0;box-shadow:4px 4px 0 #FF3D8B}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #00B3A4}
#panel.tag #pb>:first-child{font-size:20px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    # Pop: a teen-magazine pull-out. Deep violet, bubblegum pink and sky blue, round friendly type.
    'pop': dict(
        font='https://fonts.googleapis.com/css2?family=Fredoka:wght@600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#170F2B', '#151518': '#1E1537', '#2E2E33': '#3A2D5C', '#232327': '#2A1F47', '#9A988F': '#ACA2C9',
              '#E3FF4A': '#FF77C8'},
        css="""
html,body{background:radial-gradient(circle at 90% 0%,rgba(255,119,200,.18),transparent 45%),radial-gradient(circle at 0% 90%,rgba(92,200,255,.14),transparent 45%),#170F2B fixed}
h1,#site .home{font-family:'Fredoka',sans-serif;font-weight:700;letter-spacing:-.01em}
h1{margin:8px 0 14px;font-size:84px;line-height:.92;color:#FFE3F1;-webkit-text-stroke:2px #FF77C8;text-shadow:5px 5px 0 #5CC8FF}
.kick{display:table;color:#170F2B;background:#FF77C8;padding:5px 12px;border-radius:999px;letter-spacing:.14em;font-weight:700}
.legend{font-family:'Fredoka',sans-serif;font-size:14px;font-weight:600}
#site{background:rgba(23,15,43,.95);border-bottom:3px solid #FF77C8}
#site .home{font-size:21px;color:#FFE3F1;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FF77C8}
#panel{border:3px solid #FF77C8;border-radius:22px;background:#FFF2F8;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #5CC8FF}
#panel .ph{background:#FF77C8;padding:9px 12px 9px 16px;margin:0}
#panel #pk{color:#170F2B!important;font-weight:700!important;font-size:11px!important;letter-spacing:.1em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#3B2C55!important;font-size:15px!important}
#pb>div:first-child{font-family:'Fredoka',sans-serif!important;font-weight:700;font-size:34px!important;line-height:1!important;color:#C2187A!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#170F2B!important;background:#BDE9FF;border-radius:999px;font-weight:700;font-size:12px!important;padding:3px 10px;margin:0 0 6px!important}
#pb>div{color:#3B2C55!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:2px dashed #F5C2DD;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#C2187A!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#170F2B;text-decoration-color:#FF77C8;text-underline-offset:3px}
#panel a.ar:hover{color:#C2187A}
#panel a.sp{border-radius:999px;background:#170F2B;color:#FFF2F8;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#C2187A}
#panel .pin{color:#8C7BA6!important;font-size:12px!important}
#panel .rec .rp{background:#FF77C8;color:#170F2B}
#panel .rec .rn{color:#6E5C8C}
#panel .rec.box{border-top-color:#F5C2DD}
#panel.tag{padding:0;box-shadow:4px 4px 0 #5CC8FF}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px}
#panel.tag #pb>:first-child{font-size:20px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    # Blues and gospel: a juke-joint show card. Midnight indigo, worn brass and cream, slab type.
    'blues': dict(
        font='https://fonts.googleapis.com/css2?family=Rye&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0D1424', '#151518': '#121A2D', '#2E2E33': '#2A3550', '#232327': '#1C2540', '#9A988F': '#A2A8B8',
              '#E3FF4A': '#E9B44C'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(233,180,76,.16),transparent 55%),#0D1424 fixed}
h1,#site .home{font-family:'Rye',serif;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:74px;line-height:.98;color:#F3E6C8;text-shadow:3px 3px 0 #8C2F1E}
.kick{display:table;color:#0D1424;background:#E9B44C;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(13,20,36,.96);border-bottom:2px solid #E9B44C}
#site .home{font-size:18px;color:#F3E6C8;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #E9B44C}
#panel{border:2px solid #E9B44C;border-radius:4px;background:#F6EEDC;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #8C2F1E}
#panel .ph{background:#0D1424;padding:9px 12px 9px 16px;margin:0}
#panel #pk{color:#E9B44C!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#2B2A33!important;font-size:15px!important}
#pb>div:first-child{font-family:'Rye',serif!important;font-weight:400;font-size:30px!important;line-height:1.05!important;color:#8C2F1E!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#F6EEDC!important;background:#0D1424;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#2B2A33!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #D9C9A3;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#8C2F1E!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#0D1424;text-decoration-color:#E9B44C;text-underline-offset:3px}
#panel a.ar:hover{color:#8C2F1E}
#panel a.sp{border-radius:2px;background:#0D1424;color:#F6EEDC;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#8C2F1E}
#panel .pin{color:#7D7563!important;font-size:12px!important}
#panel .rec .rp{background:#E9B44C;color:#0D1424}
#panel .rec .rn{color:#6A6252}
#panel .rec.box{border-top-color:#D9C9A3}
#panel.tag{padding:0;box-shadow:4px 4px 0 #8C2F1E}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #0D1424}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'african': dict(
        font='https://fonts.googleapis.com/css2?family=Righteous&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#1A0F08', '#151518': '#22150C', '#2E2E33': '#3E2C1D', '#232327': '#2E1F13', '#9A988F': '#B9A890',
              '#E3FF4A': '#F5B83D'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(245,184,61,.15),transparent 55%),#1A0F08 fixed}
h1,#site .home{font-family:'Righteous',sans-serif;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:74px;line-height:.98;color:#F7ECD8;text-shadow:3px 3px 0 #C8372D}
.kick{display:table;color:#1A0F08;background:#F5B83D;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(26,15,8,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#F5B83D 0 18px,#C8372D 18px 36px,#1F7A6B 36px 54px,#F7ECD8 54px 60px) 6}
#site .home{font-size:18px;color:#F7ECD8;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #F5B83D}
#panel{border:2px solid #F5B83D;border-radius:4px;background:#F7ECD8;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #C8372D}
#panel .ph{background:#1A0F08;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#F5B83D 0 12px,#C8372D 12px 24px,#1F7A6B 24px 36px) 5}
#panel #pk{color:#F5B83D!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#2B2118!important;font-size:15px!important}
#pb>div:first-child{font-family:'Righteous',sans-serif!important;font-weight:400;font-size:30px!important;line-height:1.05!important;color:#C8372D!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#F7ECD8!important;background:#1F7A6B;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#2B2118!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #DCC8A6;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#C8372D!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#1A0F08;text-decoration-color:#F5B83D;text-underline-offset:3px}
#panel a.ar:hover{color:#C8372D}
#panel a.sp{border-radius:2px;background:#1A0F08;color:#F7ECD8;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#C8372D}
#panel .pin{color:#7D6E58!important;font-size:12px!important}
#panel .rec .rp{background:#F5B83D;color:#1A0F08}
#panel .rec .rn{color:#6A5C48}
#panel .rec.box{border-top-color:#DCC8A6}
#panel.tag{padding:0;box-shadow:4px 4px 0 #C8372D}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #1F7A6B}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'metal': dict(
        font='https://fonts.googleapis.com/css2?family=Pirata+One&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0A0A0B', '#151518': '#111113', '#2E2E33': '#2C2C31', '#232327': '#1E1E22', '#9A988F': '#A9A9B2',
              '#E3FF4A': '#E5383B'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(229,56,59,.12),transparent 55%),#0A0A0B fixed}
h1,#site .home{font-family:'Pirata One',serif;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:74px;line-height:.98;color:#E9E9EC;text-shadow:3px 3px 0 #7A0F12}
.kick{display:table;color:#0A0A0B;background:#E5383B;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(10,10,11,.96);border-bottom:6px solid transparent;border-image:linear-gradient(90deg,#7A0F12,#E5383B 50%,#7A0F12) 6}
#site .home{font-size:18px;color:#E9E9EC;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #E5383B}
#panel{border:2px solid #E5383B;border-radius:4px;background:#E9E9EC;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #7A0F12}
#panel .ph{background:#0A0A0B;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:linear-gradient(90deg,#7A0F12,#E5383B 50%,#7A0F12) 5}
#panel #pk{color:#E5383B!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#1A1A1D!important;font-size:15px!important}
#pb>div:first-child{font-family:'Pirata One',serif!important;font-weight:400;font-size:30px!important;line-height:1.05!important;color:#7A0F12!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#E9E9EC!important;background:#3A3A40;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#1A1A1D!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #C9C9CF;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#7A0F12!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#0A0A0B;text-decoration-color:#E5383B;text-underline-offset:3px}
#panel a.ar:hover{color:#7A0F12}
#panel a.sp{border-radius:2px;background:#0A0A0B;color:#E9E9EC;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#7A0F12}
#panel .pin{color:#6E6E76!important;font-size:12px!important}
#panel .rec .rp{background:#E5383B;color:#0A0A0B}
#panel .rec .rn{color:#5A5A62}
#panel .rec.box{border-top-color:#C9C9CF}
#panel.tag{padding:0;box-shadow:4px 4px 0 #7A0F12}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #3A3A40}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'indian': dict(
        font='https://fonts.googleapis.com/css2?family=Rozha+One&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#1C0A14', '#151518': '#241019', '#2E2E33': '#43243A', '#232327': '#311627', '#9A988F': '#C4A6B4',
              '#E3FF4A': '#FFB627'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(255,62,127,.16),transparent 55%),#1C0A14 fixed}
h1,#site .home{font-family:'Rozha One',serif;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:74px;line-height:.98;color:#FFF3DC;text-shadow:3px 3px 0 #FF3E7F}
.kick{display:table;color:#1C0A14;background:#FFB627;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(28,10,20,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#FFB627 0 18px,#FF3E7F 18px 36px,#19B5A5 36px 54px,#FFF3DC 54px 60px) 6}
#site .home{font-size:18px;color:#FFF3DC;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FFB627}
#panel{border:2px solid #FFB627;border-radius:4px;background:#FFF3DC;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #FF3E7F}
#panel .ph{background:#1C0A14;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#FFB627 0 12px,#FF3E7F 12px 24px,#19B5A5 24px 36px) 5}
#panel #pk{color:#FFB627!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#2A1622!important;font-size:15px!important}
#pb>div:first-child{font-family:'Rozha One',serif!important;font-weight:400;font-size:30px!important;line-height:1.05!important;color:#FF3E7F!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FFF3DC!important;background:#19B5A5;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#2A1622!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #EBCFB8;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#FF3E7F!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#1C0A14;text-decoration-color:#FFB627;text-underline-offset:3px}
#panel a.ar:hover{color:#FF3E7F}
#panel a.sp{border-radius:2px;background:#1C0A14;color:#FFF3DC;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#FF3E7F}
#panel .pin{color:#86687A!important;font-size:12px!important}
#panel .rec .rp{background:#FFB627;color:#1C0A14}
#panel .rec .rn{color:#6E5060}
#panel .rec.box{border-top-color:#EBCFB8}
#panel.tag{padding:0;box-shadow:4px 4px 0 #FF3E7F}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #19B5A5}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'seasia': dict(
        font='https://fonts.googleapis.com/css2?family=Kanit:wght@800&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0B1620', '#151518': '#101E2A', '#2E2E33': '#22384A', '#232327': '#172836', '#9A988F': '#9FB3C2',
              '#E3FF4A': '#FFB13B'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(255,177,59,.14),transparent 55%),#0B1620 fixed}
h1,#site .home{font-family:'Kanit',sans-serif;font-weight:800;letter-spacing:-.01em}
h1{margin:8px 0 14px;font-size:68px;line-height:.98;color:#FFF4E0;text-shadow:3px 3px 0 #FF5A7A}
.kick{display:table;color:#0B1620;background:#FFB13B;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(11,22,32,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#FFB13B 0 18px,#FF5A7A 18px 36px,#2ED3A5 36px 54px,#B48CFF 54px 72px) 6}
#site .home{font-size:18px;color:#FFF4E0;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FFB13B}
#panel{border:2px solid #FFB13B;border-radius:4px;background:#FFF4E0;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #FF5A7A}
#panel .ph{background:#0B1620;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#FFB13B 0 12px,#FF5A7A 12px 24px,#2ED3A5 24px 36px) 5}
#panel #pk{color:#FFB13B!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#1A2430!important;font-size:15px!important}
#pb>div:first-child{font-family:'Kanit',sans-serif!important;font-weight:400;font-size:30px!important;line-height:1.05!important;color:#FF5A7A!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FFF4E0!important;background:#2ED3A5;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#1A2430!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #E8D6BC;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#FF5A7A!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#0B1620;text-decoration-color:#FFB13B;text-underline-offset:3px}
#panel a.ar:hover{color:#FF5A7A}
#panel a.sp{border-radius:2px;background:#0B1620;color:#FFF4E0;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#FF5A7A}
#panel .pin{color:#6E7F8C!important;font-size:12px!important}
#panel .rec .rp{background:#FFB13B;color:#0B1620}
#panel .rec .rn{color:#53626E}
#panel .rec.box{border-top-color:#E8D6BC}
#panel.tag{padding:0;box-shadow:4px 4px 0 #FF5A7A}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #2ED3A5}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'ambient': dict(
        font='https://fonts.googleapis.com/css2?family=Syne:wght@700&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0E1418', '#151518': '#131B20', '#2E2E33': '#26343B', '#232327': '#18232A', '#9A988F': '#A9B9BC',
              '#E3FF4A': '#7FD1C7'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(127,209,199,.12),transparent 55%),#0E1418 fixed}
h1,#site .home{font-family:'Syne',sans-serif;font-weight:700;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:68px;line-height:.98;color:#EEF1EE;text-shadow:3px 3px 0 #B9A6F2}
.kick{display:table;color:#0E1418;background:#7FD1C7;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(14,20,24,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#7FD1C7 0 18px,#B9A6F2 18px 36px,#F2C14E 36px 54px,#F0606A 54px 72px) 6}
#site .home{font-size:18px;color:#EEF1EE;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #7FD1C7}
#panel{border:2px solid #7FD1C7;border-radius:4px;background:#EEF1EE;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #B9A6F2}
#panel .ph{background:#0E1418;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#7FD1C7 0 12px,#B9A6F2 12px 24px,#F2C14E 24px 36px) 5}
#panel #pk{color:#7FD1C7!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#1A2226!important;font-size:15px!important}
#pb>div:first-child{font-family:'Syne',sans-serif!important;font-weight:400;font-size:30px!important;line-height:1.05!important;color:#B9A6F2!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#EEF1EE!important;background:#F2C14E;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#1A2226!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #D5DEDC;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#B9A6F2!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#0E1418;text-decoration-color:#7FD1C7;text-underline-offset:3px}
#panel a.ar:hover{color:#B9A6F2}
#panel a.sp{border-radius:2px;background:#0E1418;color:#EEF1EE;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#B9A6F2}
#panel .pin{color:#6F8085!important;font-size:12px!important}
#panel .rec .rp{background:#7FD1C7;color:#0E1418}
#panel .rec .rn{color:#56666B}
#panel .rec.box{border-top-color:#D5DEDC}
#panel.tag{padding:0;box-shadow:4px 4px 0 #B9A6F2}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #F2C14E}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'christmas': dict(
        font='https://fonts.googleapis.com/css2?family=Mountains+of+Christmas:wght@700&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0C1A14', '#151518': '#10231A', '#2E2E33': '#24412F', '#232327': '#14291F', '#9A988F': '#B8CBBE',
              '#E3FF4A': '#E8C76A'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(232,199,106,.12),transparent 55%),#0C1A14 fixed}
h1,#site .home{font-family:'Mountains of Christmas',serif;font-weight:700;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:68px;line-height:.98;color:#FFF6E8;text-shadow:3px 3px 0 #E8574F}
.kick{display:table;color:#0C1A14;background:#E8C76A;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(12,26,20,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#E8C76A 0 18px,#E8574F 18px 36px,#4FCB86 36px 54px,#8CCBF2 54px 72px) 6}
#site .home{font-size:18px;color:#FFF6E8;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #E8C76A}
#panel{border:2px solid #E8C76A;border-radius:4px;background:#FFF6E8;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #E8574F}
#panel .ph{background:#0C1A14;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#E8C76A 0 12px,#E8574F 12px 24px,#4FCB86 24px 36px) 5}
#panel #pk{color:#E8C76A!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#173024!important;font-size:15px!important}
#pb>div:first-child{font-family:'Mountains of Christmas',serif!important;font-weight:400;font-size:30px!important;line-height:1.05!important;color:#E8574F!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FFF6E8!important;background:#4FCB86;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#173024!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #E4DDCB;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#E8574F!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#0C1A14;text-decoration-color:#E8C76A;text-underline-offset:3px}
#panel a.ar:hover{color:#E8574F}
#panel a.sp{border-radius:2px;background:#0C1A14;color:#FFF6E8;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#E8574F}
#panel .pin{color:#768C7E!important;font-size:12px!important}
#panel .rec .rp{background:#E8C76A;color:#0C1A14}
#panel .rec .rn{color:#5A6F61}
#panel .rec.box{border-top-color:#E4DDCB}
#panel.tag{padding:0;box-shadow:4px 4px 0 #E8574F}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #4FCB86}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'japan': dict(
        font='https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#101530', '#151518': '#151B3B', '#2E2E33': '#2C3566', '#232327': '#192048', '#9A988F': '#BFC3DA',
              '#E3FF4A': '#F0644A'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(240,100,74,.14),transparent 55%),#101530 fixed}
h1,#site .home{font-family:'Dela Gothic One',sans-serif;font-weight:700;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:60px;line-height:1.02;color:#FBF3E4;text-shadow:3px 3px 0 #F0644A}
.kick{display:table;color:#101530;background:#F0644A;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(12,26,20,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#F0644A 0 18px,#F0644A 18px 36px,#5CD3E6 36px 54px,#FF9EC0 54px 72px) 6}
#site .home{font-size:18px;color:#FBF3E4;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #F0644A}
#panel{border:2px solid #F0644A;border-radius:4px;background:#FBF3E4;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #F0644A}
#panel .ph{background:#101530;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#F0644A 0 12px,#F0644A 12px 24px,#5CD3E6 24px 36px) 5}
#panel #pk{color:#F0644A!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#1E2340!important;font-size:15px!important}
#pb>div:first-child{font-family:'Dela Gothic One',sans-serif!important;font-weight:400;font-size:30px!important;line-height:1.05!important;color:#F0644A!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FBF3E4!important;background:#5CD3E6;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#1E2340!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #E8DFCF;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#F0644A!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#101530;text-decoration-color:#F0644A;text-underline-offset:3px}
#panel a.ar:hover{color:#F0644A}
#panel a.sp{border-radius:2px;background:#101530;color:#FBF3E4;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#F0644A}
#panel .pin{color:#7C8098!important;font-size:12px!important}
#panel .rec .rp{background:#F0644A;color:#101530}
#panel .rec .rn{color:#5E6280}
#panel .rec.box{border-top-color:#E8DFCF}
#panel.tag{padding:0;box-shadow:4px 4px 0 #F0644A}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #5CD3E6}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'brazil': dict(
        font='https://fonts.googleapis.com/css2?family=Titan+One&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0B1E3F', '#151518': '#10264D', '#2E2E33': '#24406E', '#232327': '#132C57', '#9A988F': '#BCCBE0',
              '#E3FF4A': '#FFD23F'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(61,220,151,.14),transparent 55%),#0B1E3F fixed}
h1,#site .home{font-family:'Titan One',sans-serif;font-weight:700;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:60px;line-height:1.02;color:#FFF8E6;text-shadow:3px 3px 0 #FFD23F}
.kick{display:table;color:#0B1E3F;background:#FFD23F;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(12,26,20,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#FFD23F 0 18px,#FFD23F 18px 36px,#3DDC97 36px 54px,#FF6B4A 54px 72px) 6}
#site .home{font-size:18px;color:#FFF8E6;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FFD23F}
#panel{border:2px solid #FFD23F;border-radius:4px;background:#FFF8E6;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #FFD23F}
#panel .ph{background:#0B1E3F;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#FFD23F 0 12px,#FFD23F 12px 24px,#3DDC97 24px 36px) 5}
#panel #pk{color:#FFD23F!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#0B1E3F!important;font-size:15px!important}
#pb>div:first-child{font-family:'Titan One',sans-serif!important;font-weight:400;font-size:30px!important;line-height:1.05!important;color:#FFD23F!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FFF8E6!important;background:#3DDC97;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#0B1E3F!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #E8DFCF;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#FFD23F!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#0B1E3F;text-decoration-color:#FFD23F;text-underline-offset:3px}
#panel a.ar:hover{color:#FFD23F}
#panel a.sp{border-radius:2px;background:#0B1E3F;color:#FFF8E6;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#FFD23F}
#panel .pin{color:#7C8098!important;font-size:12px!important}
#panel .rec .rp{background:#FFD23F;color:#0B1E3F}
#panel .rec .rn{color:#5E6280}
#panel .rec.box{border-top-color:#E8DFCF}
#panel.tag{padding:0;box-shadow:4px 4px 0 #FFD23F}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #3DDC97}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'celtic': dict(
        font='https://fonts.googleapis.com/css2?family=Uncial+Antiqua&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0F2A20', '#151518': '#13332A', '#2E2E33': '#2A4F42', '#232327': '#183A2F', '#9A988F': '#B9CCBF',
              '#E3FF4A': '#E8C15A'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(232,193,90,.12),transparent 55%),#0F2A20 fixed}
h1,#site .home{font-family:'Uncial Antiqua',serif;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:58px;line-height:1.05;color:#F4ECD8;text-shadow:0 3px 0 #0A1F17}
.kick{display:table;color:#0F2A20;background:#E8C15A;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(10,31,23,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(45deg,#E8C15A 0 6px,#3FBF7F 6px 12px) 6}
#site .home{font-size:18px;color:#F4ECD8;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #E8C15A}
#panel{border:2px solid #E8C15A;border-radius:6px;background:#F4ECD8;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #0F2A20,0 0 0 6px #3FBF7F}
#panel .ph{background:#0F2A20;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(45deg,#E8C15A 0 5px,#3FBF7F 5px 10px) 5}
#panel #pk{color:#E8C15A!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#0F2A20!important;font-size:15px!important}
#pb>div:first-child{font-family:'Uncial Antiqua',serif!important;font-weight:400;font-size:28px!important;line-height:1.1!important;color:#1F6B4A!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#F4ECD8!important;background:#1F6B4A;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#0F2A20!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #DCCFAE;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#A8801F!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#0F2A20;text-decoration-color:#E8C15A;text-underline-offset:3px}
#panel a.ar:hover{color:#1F6B4A}
#panel a.sp{border-radius:3px;background:#0F2A20;color:#F4ECD8;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#1F6B4A}
#panel .pin{color:#6E7A6F!important;font-size:12px!important}
#panel .rec .rp{background:#1F6B4A;color:#F4ECD8}
#panel .rec .rn{color:#5C6A60}
#panel .rec.box{border-top-color:#DCCFAE}
#panel.tag{padding:0;box-shadow:0 0 0 3px #3FBF7F}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #E8C15A}
#panel.tag #pb>:first-child{font-size:17px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'indie': dict(
        font='https://fonts.googleapis.com/css2?family=Special+Elite&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#131313', '#151518': '#191919', '#2E2E33': '#303030', '#232327': '#1E1E1E', '#9A988F': '#C9C4BA',
              '#E3FF4A': '#FF4F9A'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(255,79,154,.10),transparent 55%),#131313 fixed}
h1,#site .home{font-family:'Special Elite',monospace;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:58px;line-height:1.05;color:#F3EFE6;text-shadow:0 3px 0 #000000}
.kick{display:table;color:#131313;background:#FF4F9A;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(12,12,12,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#FF4F9A 0 30px,#3A6BFF 30px 60px,#F3EFE6 60px 64px) 6}
#site .home{font-size:18px;color:#F3EFE6;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FF4F9A}
#panel{border:2px solid #FF4F9A;border-radius:6px;background:#F3EFE6;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #131313,0 0 0 6px #3A6BFF}
#panel .ph{background:#131313;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#FF4F9A 0 20px,#3A6BFF 20px 40px) 5}
#panel #pk{color:#FF4F9A!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#131313!important;font-size:15px!important}
#pb>div:first-child{font-family:'Special Elite',monospace!important;font-weight:400;font-size:28px!important;line-height:1.1!important;color:#2B4FCC!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#F3EFE6!important;background:#2B4FCC;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#131313!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #DDD6C8;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#D0337A!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#131313;text-decoration-color:#FF4F9A;text-underline-offset:3px}
#panel a.ar:hover{color:#2B4FCC}
#panel a.sp{border-radius:3px;background:#131313;color:#F3EFE6;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#2B4FCC}
#panel .pin{color:#7A766E!important;font-size:12px!important}
#panel .rec .rp{background:#2B4FCC;color:#F3EFE6}
#panel .rec .rn{color:#66625A}
#panel .rec.box{border-top-color:#DDD6C8}
#panel.tag{padding:0;box-shadow:0 0 0 3px #3A6BFF}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #FF4F9A}
#panel.tag #pb>:first-child{font-size:17px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'balkans': dict(
        font='https://fonts.googleapis.com/css2?family=Yeseva+One&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#1C0D10', '#151518': '#241216', '#2E2E33': '#4A262C', '#232327': '#2A1418', '#9A988F': '#D9C3B5',
              '#E3FF4A': '#E5383B'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(229,56,59,.13),transparent 55%),#1C0D10 fixed}
h1,#site .home{font-family:'Yeseva One',serif;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:58px;line-height:1.05;color:#F6EAD7;text-shadow:0 3px 0 #0E0507}
.kick{display:table;color:#1C0D10;background:#E5383B;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(22,9,12,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#E5383B 0 8px,#F6EAD7 8px 12px,#E8B04B 12px 20px,#F6EAD7 20px 24px) 6}
#site .home{font-size:18px;color:#F6EAD7;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #E5383B}
#panel{border:2px solid #E5383B;border-radius:6px;background:#F6EAD7;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #1C0D10,0 0 0 6px #E8B04B}
#panel .ph{background:#1C0D10;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#E5383B 0 6px,#F6EAD7 6px 9px,#E8B04B 9px 15px,#F6EAD7 15px 18px) 5}
#panel #pk{color:#E5383B!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#1C0D10!important;font-size:15px!important}
#pb>div:first-child{font-family:'Yeseva One',serif!important;font-weight:400;font-size:28px!important;line-height:1.1!important;color:#8E1B24!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#F6EAD7!important;background:#8E1B24;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#1C0D10!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #E6D2B8;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#B8292F!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#1C0D10;text-decoration-color:#E5383B;text-underline-offset:3px}
#panel a.ar:hover{color:#8E1B24}
#panel a.sp{border-radius:3px;background:#1C0D10;color:#F6EAD7;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#8E1B24}
#panel .pin{color:#8A7469!important;font-size:12px!important}
#panel .rec .rp{background:#8E1B24;color:#F6EAD7}
#panel .rec .rn{color:#7A5F57}
#panel .rec.box{border-top-color:#E6D2B8}
#panel.tag{padding:0;box-shadow:0 0 0 3px #E8B04B}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #E5383B}
#panel.tag #pb>:first-child{font-size:17px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'film': dict(
        font='https://fonts.googleapis.com/css2?family=Limelight&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0C0B0E', '#151518': '#141217', '#2E2E33': '#34303A', '#232327': '#1B181F', '#9A988F': '#CFC6B8',
              '#E3FF4A': '#E8C26A'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(232,194,106,.12),transparent 55%),#0C0B0E fixed}
h1,#site .home{font-family:'Limelight',serif;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:58px;line-height:1.05;color:#F4ECDD;text-shadow:0 3px 0 #000}
.kick{display:table;color:#0C0B0E;background:#E8C26A;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(10,9,12,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#F4ECDD 0 7px,#0C0B0E 7px 14px) 6}
#site .home{font-size:18px;color:#F4ECDD;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #E8C26A}
#panel{border:2px solid #E8C26A;border-radius:6px;background:#F4ECDD;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #0C0B0E,0 0 0 6px #B3202A}
#panel .ph{background:#0C0B0E;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#F4ECDD 0 6px,#0C0B0E 6px 12px) 5}
#panel #pk{color:#E8C26A!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#0C0B0E!important;font-size:15px!important}
#pb>div:first-child{font-family:'Limelight',serif!important;font-weight:400;font-size:28px!important;line-height:1.1!important;color:#7E1620!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#F4ECDD!important;background:#7E1620;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#0C0B0E!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #E3D7C2;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#B3202A!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#0C0B0E;text-decoration-color:#E8C26A;text-underline-offset:3px}
#panel a.ar:hover{color:#7E1620}
#panel a.sp{border-radius:3px;background:#0C0B0E;color:#F4ECDD;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#7E1620}
#panel .pin{color:#857A6C!important;font-size:12px!important}
#panel .rec .rp{background:#7E1620;color:#F4ECDD}
#panel .rec .rn{color:#6E655A}
#panel .rec.box{border-top-color:#E3D7C2}
#panel.tag{padding:0;box-shadow:0 0 0 3px #B3202A}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #E8C26A}
#panel.tag #pb>:first-child{font-size:17px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'house': dict(
        font='https://fonts.googleapis.com/css2?family=Krona+One&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#120A1F', '#151518': '#1A1029', '#2E2E33': '#3A2752', '#232327': '#1F1430', '#9A988F': '#C9BEDC',
              '#E3FF4A': '#FFE135'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(255,95,200,.14),transparent 55%),#120A1F fixed}
h1,#site .home{font-family:'Krona One',sans-serif;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:46px;line-height:1.05;color:#F7F1FF;text-shadow:0 3px 0 #000}
.kick{display:table;color:#120A1F;background:#FFE135;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(16,8,28,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#FFE135 0 10px,#FF5FC8 10px 20px,#5CC8FF 20px 30px,#2EE6A8 30px 40px) 6}
#site .home{font-size:18px;color:#F7F1FF;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FFE135}
#panel{border:2px solid #FFE135;border-radius:6px;background:#F7F1FF;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #120A1F,0 0 0 6px #FF5FC8}
#panel .ph{background:#120A1F;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#FFE135 0 8px,#FF5FC8 8px 16px,#5CC8FF 16px 24px,#2EE6A8 24px 32px) 5}
#panel #pk{color:#FFE135!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#120A1F!important;font-size:15px!important}
#pb>div:first-child{font-family:'Krona One',sans-serif!important;font-weight:400;font-size:21px!important;line-height:1.2!important;color:#6B2BD9!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#F7F1FF!important;background:#6B2BD9;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#120A1F!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #E2D6F2;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#FF5FC8!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#120A1F;text-decoration-color:#FFE135;text-underline-offset:3px}
#panel a.ar:hover{color:#6B2BD9}
#panel a.sp{border-radius:3px;background:#120A1F;color:#F7F1FF;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#6B2BD9}
#panel .pin{color:#7C6E92!important;font-size:12px!important}
#panel .rec .rp{background:#6B2BD9;color:#F7F1FF}
#panel .rec .rn{color:#6A5E80}
#panel .rec.box{border-top-color:#E2D6F2}
#panel.tag{padding:0;box-shadow:0 0 0 3px #FF5FC8}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #FFE135}
#panel.tag #pb>:first-child{font-size:17px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'pacific': dict(
        font='https://fonts.googleapis.com/css2?family=Paytone+One&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#06303A', '#151518': '#0A3B47', '#2E2E33': '#1D5866', '#232327': '#0C4350', '#9A988F': '#B5D4D6',
              '#E3FF4A': '#FF8A5B'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(255,138,91,.14),transparent 55%),#06303A fixed}
h1,#site .home{font-family:'Paytone One',sans-serif;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:58px;line-height:1.05;color:#FFF1DC;text-shadow:0 3px 0 #03222A}
.kick{display:table;color:#06303A;background:#FF8A5B;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(4,36,44,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(135deg,#FF8A5B 0 8px,#FFF1DC 8px 12px,#3FD6C6 12px 20px,#FFF1DC 20px 24px) 6}
#site .home{font-size:18px;color:#FFF1DC;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FF8A5B}
#panel{border:2px solid #FF8A5B;border-radius:6px;background:#FFF1DC;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #06303A,0 0 0 6px #3FD6C6}
#panel .ph{background:#06303A;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(135deg,#FF8A5B 0 6px,#FFF1DC 6px 9px,#3FD6C6 9px 15px,#FFF1DC 15px 18px) 5}
#panel #pk{color:#FF8A5B!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#06303A!important;font-size:15px!important}
#pb>div:first-child{font-family:'Paytone One',sans-serif!important;font-weight:400;font-size:28px!important;line-height:1.1!important;color:#0E7C7B!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FFF1DC!important;background:#0E7C7B;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#06303A!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #EAD7BC;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#D2603A!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#06303A;text-decoration-color:#FF8A5B;text-underline-offset:3px}
#panel a.ar:hover{color:#0E7C7B}
#panel a.sp{border-radius:3px;background:#06303A;color:#FFF1DC;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#0E7C7B}
#panel .pin{color:#6A8287!important;font-size:12px!important}
#panel .rec .rp{background:#0E7C7B;color:#FFF1DC}
#panel .rec .rn{color:#557277}
#panel .rec.box{border-top-color:#EAD7BC}
#panel.tag{padding:0;box-shadow:0 0 0 3px #3FD6C6}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #FF8A5B}
#panel.tag #pb>:first-child{font-size:17px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'videogame': dict(
        font='https://fonts.googleapis.com/css2?family=Silkscreen:wght@700&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0B0B1A', '#151518': '#12122A', '#2E2E33': '#2A2A55', '#232327': '#17173A', '#9A988F': '#B0B0D8',
              '#E3FF4A': '#3DF5A0'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(61,245,160,.12),transparent 55%),#0B0B1A fixed}
h1,#site .home{font-family:'Silkscreen',monospace;font-weight:700;letter-spacing:.02em}
h1{margin:8px 0 14px;font-size:68px;line-height:.98;color:#F4F1FF;text-shadow:3px 3px 0 #FF4F7B}
.kick{display:table;color:#0B0B1A;background:#3DF5A0;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(11,11,26,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#3DF5A0 0 18px,#FF4F7B 18px 36px,#F2C14E 36px 54px,#7FB6FF 54px 72px) 6}
#site .home{font-size:18px;color:#F4F1FF;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #3DF5A0}
#panel{border:2px solid #3DF5A0;border-radius:4px;background:#F4F1FF;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #FF4F7B}
#panel .ph{background:#0B0B1A;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#3DF5A0 0 12px,#FF4F7B 12px 24px,#F2C14E 24px 36px) 5}
#panel #pk{color:#3DF5A0!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#1A1A3A!important;font-size:15px!important}
#pb>div:first-child{font-family:'Silkscreen',monospace!important;font-weight:400;font-size:30px!important;line-height:1.05!important;color:#FF4F7B!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#F4F1FF!important;background:#F2C14E;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#1A1A3A!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #DCD8F4;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#FF4F7B!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#0B0B1A;text-decoration-color:#3DF5A0;text-underline-offset:3px}
#panel a.ar:hover{color:#FF4F7B}
#panel a.sp{border-radius:2px;background:#0B0B1A;color:#F4F1FF;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#FF4F7B}
#panel .pin{color:#7676A8!important;font-size:12px!important}
#panel .rec .rp{background:#3DF5A0;color:#0B0B1A}
#panel .rec .rn{color:#5A5A88}
#panel .rec.box{border-top-color:#DCD8F4}
#panel.tag{padding:0;box-shadow:4px 4px 0 #FF4F7B}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #F2C14E}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'mideast': dict(
        font='https://fonts.googleapis.com/css2?family=Reem+Kufi:wght@700&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0E1226', '#151518': '#141932', '#2E2E33': '#2A3157', '#232327': '#1B2140', '#9A988F': '#A7AFD6',
              '#E3FF4A': '#E8B04B'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(140,155,240,.16),transparent 55%),#0E1226 fixed}
h1,#site .home{font-family:'Reem Kufi',sans-serif;font-weight:700;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:68px;line-height:.98;color:#F6EEDC;text-shadow:3px 3px 0 #2EC4B6}
.kick{display:table;color:#0E1226;background:#E8B04B;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(14,18,38,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#E8B04B 0 18px,#2EC4B6 18px 36px,#E4572E 36px 54px,#8C9BF0 54px 72px) 6}
#site .home{font-size:18px;color:#F6EEDC;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #E8B04B}
#panel{border:2px solid #E8B04B;border-radius:4px;background:#F6EEDC;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:6px 6px 0 #2EC4B6}
#panel .ph{background:#0E1226;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#E8B04B 0 12px,#2EC4B6 12px 24px,#E4572E 24px 36px) 5}
#panel #pk{color:#E8B04B!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#1C2036!important;font-size:15px!important}
#pb>div:first-child{font-family:'Reem Kufi',sans-serif!important;font-weight:400;font-size:30px!important;line-height:1.05!important;color:#2EC4B6!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#F6EEDC!important;background:#E4572E;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#1C2036!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #E3D6BC;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#2EC4B6!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#0E1226;text-decoration-color:#E8B04B;text-underline-offset:3px}
#panel a.ar:hover{color:#2EC4B6}
#panel a.sp{border-radius:2px;background:#0E1226;color:#F6EEDC;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#2EC4B6}
#panel .pin{color:#6E7F8C!important;font-size:12px!important}
#panel .rec .rp{background:#E8B04B;color:#0E1226}
#panel .rec .rn{color:#53626E}
#panel .rec.box{border-top-color:#E3D6BC}
#panel.tag{padding:0;box-shadow:4px 4px 0 #2EC4B6}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #E4572E}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'trance': dict(
        font='https://fonts.googleapis.com/css2?family=Audiowide&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#07091A', '#151518': '#0D1026', '#2E2E33': '#26305A', '#232327': '#121733', '#9A988F': '#B9C2E6',
              '#E3FF4A': '#C6F432'},
        css="""
html,body{background:radial-gradient(ellipse at 20% -10%,rgba(92,200,255,.16),transparent 50%),radial-gradient(ellipse at 85% -15%,rgba(255,95,162,.12),transparent 50%),#07091A fixed}
h1,#site .home{font-family:'Audiowide',sans-serif;font-weight:400;letter-spacing:.02em}
h1{margin:8px 0 14px;font-size:50px;line-height:1.05;color:#F2F5FF;text-shadow:0 0 18px rgba(92,200,255,.45),0 3px 0 #000}
.kick{display:table;color:#07091A;background:#C6F432;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(6,8,22,.96);border-bottom:6px solid transparent;border-image:linear-gradient(90deg,#5CC8FF,#B98CFF,#FF5FA2,#C6F432) 6}
#site .home{font-size:17px;color:#F2F5FF;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #C6F432}
#panel{border:2px solid #5CC8FF;border-radius:6px;background:#F2F5FF;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #07091A,0 0 18px 6px rgba(185,140,255,.55)}
#panel .ph{background:#07091A;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:linear-gradient(90deg,#5CC8FF,#B98CFF,#FF5FA2,#C6F432) 5}
#panel #pk{color:#C6F432!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#07091A!important;font-size:15px!important}
#pb>div:first-child{font-family:'Audiowide',sans-serif!important;font-weight:400;font-size:23px!important;line-height:1.15!important;color:#3B2A9E!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#F2F5FF!important;background:#3B2A9E;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#07091A!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #D9DEF2;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#C2185B!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#07091A;text-decoration-color:#5CC8FF;text-underline-offset:3px}
#panel a.ar:hover{color:#3B2A9E}
#panel a.sp{border-radius:3px;background:#07091A;color:#F2F5FF;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#3B2A9E}
#panel .pin{color:#5E6890!important;font-size:12px!important}
#panel .rec .rp{background:#3B2A9E;color:#F2F5FF}
#panel .rec .rn{color:#555F84}
#panel .rec.box{border-top-color:#D9DEF2}
#panel.tag{padding:0;box-shadow:0 0 0 3px #B98CFF}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #C6F432}
#panel.tag #pb>:first-child{font-size:16px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'opera': dict(
        font='https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@700&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#22060E', '#151518': '#2C0A14', '#2E2E33': '#52192A', '#232327': '#330C18', '#9A988F': '#E2C9CF',
              '#E3FF4A': '#F2A7C3'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -15%,rgba(242,167,195,.16),transparent 50%),linear-gradient(90deg,rgba(150,10,40,.30),transparent 14%,transparent 86%,rgba(150,10,40,.30)),#22060E fixed}
h1,#site .home{font-family:'Cinzel Decorative',serif;font-weight:700;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:52px;line-height:1.05;color:#FBF1DE;text-shadow:0 3px 0 #000,0 0 26px rgba(242,167,195,.28)}
.kick{display:table;color:#22060E;background:#F2A7C3;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(28,4,11,.96);border-bottom:7px solid transparent;border-image:repeating-linear-gradient(90deg,#8E1430 0 10px,#B21E3E 10px 14px,#6E0E24 14px 22px) 7;box-shadow:0 2px 10px rgba(242,167,195,.20)}
#site .home{font-size:18px;color:#FBF1DE;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #F2A7C3}
#panel{border:2px solid #F2A7C3;border-radius:6px;background:#FBF1DE;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #22060E,0 0 0 6px #8E1430}
#panel .ph{background:#6E0E24;padding:9px 12px 9px 16px;margin:0;border-bottom:4px solid transparent;border-image:repeating-linear-gradient(90deg,#F2A7C3 0 4px,#6E0E24 4px 10px) 4}
#panel #pk{color:#F2A7C3!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#22060E!important;font-size:15px!important}
#pb>div:first-child{font-family:'Cinzel Decorative',serif!important;font-weight:700;font-size:28px!important;line-height:1.1!important;color:#7A1028!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FBF1DE!important;background:#7A1028;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#22060E!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #E7D5BC;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#9C1B36!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#22060E;text-decoration-color:#D9709B;text-underline-offset:3px}
#panel a.ar:hover{color:#7A1028}
#panel a.sp{border-radius:3px;background:#22060E;color:#FBF1DE;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#7A1028}
#panel .pin{color:#85705F!important;font-size:12px!important}
#panel .rec .rp{background:#7A1028;color:#FBF1DE}
#panel .rec .rn{color:#6E5E50}
#panel .rec.box{border-top-color:#E7D5BC}
#panel.tag{padding:0;box-shadow:0 0 0 3px #8E1430}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #F2A7C3}
#panel.tag #pb>:first-child{font-size:17px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'lounge': dict(
        font='https://fonts.googleapis.com/css2?family=Yellowtail&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0D1A1D', '#151518': '#13242A', '#2E2E33': '#2C4A50', '#232327': '#182C31', '#9A988F': '#BFD3D0',
              '#E3FF4A': '#FF8E72'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(53,205,176,.14),transparent 55%),radial-gradient(ellipse 40% 30% at 92% 4%,rgba(255,142,114,.10),transparent 70%),#0D1A1D fixed}
h1,#site .home{font-family:'Yellowtail',cursive;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:66px;line-height:1.05;color:#FFF4E4;text-shadow:3px 3px 0 #C2412D}
.kick{display:table;color:#0D1A1D;background:#FF8E72;padding:5px 11px;letter-spacing:.16em;font-weight:700;border-radius:14px}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(11,22,25,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#F2B544 0 14px,#35CDB0 14px 28px,#F2708F 28px 42px,#9E8CFF 42px 56px) 6}
#site .home{font-size:22px;color:#FFF4E4;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FF8E72}
#panel{border:2px solid #FF8E72;border-radius:14px;background:#FFF4E4;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #0D1A1D,0 0 0 6px #35CDB0}
#panel .ph{background:#0D1A1D;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#F2B544 0 10px,#35CDB0 10px 20px,#F2708F 20px 30px,#9E8CFF 30px 40px) 5}
#panel #pk{color:#FF8E72!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#13242A!important;font-size:15px!important}
#pb>div:first-child{font-family:'Yellowtail',cursive!important;font-weight:400;font-size:32px!important;line-height:1.1!important;color:#B13A27!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FFF4E4!important;background:#1D6E63;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important;border-radius:10px}
#pb>div{color:#13242A!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #EADBC6;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#B13A27!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#13242A;text-decoration-color:#FF8E72;text-underline-offset:3px}
#panel a.ar:hover{color:#B13A27}
#panel a.sp{border-radius:16px;background:#0D1A1D;color:#FFF4E4;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#1D6E63}
#panel .pin{color:#6E7C7A!important;font-size:12px!important}
#panel .rec .rp{background:#1D6E63;color:#FFF4E4}
#panel .rec .rn{color:#5E6B69}
#panel .rec.box{border-top-color:#EADBC6}
#panel.tag{padding:0;box-shadow:0 0 0 3px #35CDB0}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #FF8E72}
#panel.tag #pb>:first-child{font-size:22px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'eurosong': dict(
        font='https://fonts.googleapis.com/css2?family=Abril+Fatface&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0A1130', '#151518': '#111A42', '#2E2E33': '#2C3A72', '#232327': '#17214F', '#9A988F': '#C9CDE0',
              '#E3FF4A': '#F3E6C8'},
        css="""
html,body{background:radial-gradient(circle at 50% -10%,rgba(247,201,72,.14),transparent 50%),radial-gradient(circle at 100% 100%,rgba(200,50,60,.10),transparent 45%),#0A1130 fixed}
h1,#site .home{font-family:'Abril Fatface',serif;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:60px;line-height:1.05;color:#FBF4E4;text-shadow:0 3px 0 #050922}
.kick{display:table;color:#0A1130;background:#F3E6C8;box-shadow:inset 0 -3px 0 #F7C948;padding:5px 11px;letter-spacing:.16em;font-weight:700;border-radius:2px}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(8,13,38,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#2B4CC4 0 10px,#FBF4E4 10px 20px,#C8323C 20px 30px,#F7C948 30px 34px) 6}
#site .home{font-size:19px;color:#FBF4E4;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #F3E6C8}
#panel{border:2px solid #F3E6C8;border-radius:6px;background:#FBF4E4;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #0A1130,0 0 0 6px #2B4CC4}
#panel .ph{background:#0A1130;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#2B4CC4 0 8px,#FBF4E4 8px 16px,#C8323C 16px 24px) 5}
#panel #pk{color:#F7C948!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#0A1130!important;font-size:15px!important}
#pb>div:first-child{font-family:'Abril Fatface',serif!important;font-weight:400;font-size:28px!important;line-height:1.1!important;color:#1E3A9E!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FBF4E4!important;background:#B02A35;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#0A1130!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #E4D9C0;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#B02A35!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#0A1130;text-decoration-color:#F7C948;text-underline-offset:3px}
#panel a.ar:hover{color:#1E3A9E}
#panel a.sp{border-radius:3px;background:#0A1130;color:#FBF4E4;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#1E3A9E}
#panel .pin{color:#6E6A7E!important;font-size:12px!important}
#panel .rec .rp{background:#1E3A9E;color:#FBF4E4}
#panel .rec .rn{color:#5E5A6E}
#panel .rec.box{border-top-color:#E4D9C0}
#panel.tag{padding:0;box-shadow:0 0 0 3px #F7C948}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #2B4CC4}
#panel.tag #pb>:first-child{font-size:17px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'techno': dict(
        font='https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800;900&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#111214', '#151518': '#17181B', '#2E2E33': '#34363B', '#232327': '#1E1F23', '#9A988F': '#B4B6BB',
              '#E3FF4A': '#EDEDED'},
        css="""
html,body{background:linear-gradient(90deg,rgba(255,255,255,.022) 1px,transparent 1px) 0 0/48px 100%,radial-gradient(ellipse at 50% -25%,rgba(255,255,255,.07),transparent 55%),#111214 fixed}
h1,#site .home{font-family:'Big Shoulders Display',sans-serif;font-weight:900;letter-spacing:.02em;text-transform:uppercase}
h1{margin:8px 0 14px;font-size:84px;line-height:.9;color:#F1F1EE;text-shadow:0 0 18px rgba(255,255,255,.18)}
.kick{display:table;color:#111214;background:#EDEDED;padding:5px 11px;letter-spacing:.2em;font-weight:700;text-transform:uppercase}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(14,15,17,.97);border-bottom:4px solid #EDEDED}
#site .home{font-size:22px;color:#F1F1EE}
#site a.on{box-shadow:inset 0 -3px 0 #EDEDED}
/* the card as a warehouse door sticker: concrete panel, black header, white strobe bar */
#panel{border:0;border-radius:2px;background:#ECEBE7;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 1px #EDEDED,8px 8px 0 #000}
#panel .ph{background:#111214;padding:9px 12px 9px 16px;margin:0;border-bottom:4px solid #8A8C91}
#panel #pk{color:#F1F1EE!important;font-weight:700!important;font-size:11px!important;letter-spacing:.2em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#111214!important;font-size:15px!important}
#pb>div:first-child{font-family:'Big Shoulders Display',sans-serif!important;font-weight:900;font-size:32px!important;line-height:1!important;text-transform:uppercase;letter-spacing:.01em;color:#111214!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#F1F1EE!important;background:#111214;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#111214!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #CFCDC6;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#55575C!important;font-weight:700;font-size:11px;letter-spacing:.1em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#111214;text-decoration-color:#8A8C91;text-underline-offset:3px}
#panel a.ar:hover{color:#55575C}
#panel a.sp{border-radius:0;background:#111214;color:#F1F1EE;font-weight:700;font-size:12px;padding:9px 14px;text-transform:uppercase;letter-spacing:.08em}
#panel a.sp:hover{background:#55575C}
#panel .pin{color:#6E6C66!important;font-size:12px!important}
#panel .rec .rp{background:#111214;color:#F1F1EE}
#panel .rec .rn{color:#5E5C57}
#panel .rec.box{border-top-color:#CFCDC6}
#panel.tag{padding:0;box-shadow:0 0 0 2px #EDEDED}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #111214}
#panel.tag #pb>:first-child{font-size:20px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'rnb': dict(
        font='https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,wght@1,700;1,900&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#150B1A', '#151518': '#1D1124', '#2E2E33': '#3D2747', '#232327': '#22142A', '#9A988F': '#CDBBD3',
              '#E3FF4A': '#F4B9A4'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(255,95,162,.13),transparent 55%),radial-gradient(ellipse 40% 30% at 92% 4%,rgba(244,185,164,.10),transparent 70%),#150B1A fixed}
h1,#site .home{font-family:'Bodoni Moda',serif;font-style:italic;font-weight:900;letter-spacing:-.01em}
h1{margin:8px 0 14px;font-size:62px;line-height:1.02;color:#FFF1EC;text-shadow:0 0 18px rgba(255,95,162,.35),3px 3px 0 #5B1F4F}
.kick{display:table;color:#150B1A;background:linear-gradient(90deg,#F4B9A4,#F7D9C9);padding:5px 12px;letter-spacing:.16em;font-weight:700;border-radius:2px}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(19,10,24,.96);border-bottom:5px solid transparent;border-image:linear-gradient(90deg,#FF5FA2,#F2A93B,#3EC6FF,#A58BFF) 5}
#site .home{font-size:21px;color:#FFF1EC;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #F4B9A4}
#panel{border:1px solid #F4B9A4;border-radius:10px;background:#FFF4EF;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #150B1A,0 0 0 5px #FF5FA2,0 14px 34px rgba(0,0,0,.45)}
#panel .ph{background:linear-gradient(90deg,#150B1A,#3A1640);padding:9px 12px 9px 16px;margin:0;border-bottom:4px solid transparent;border-image:linear-gradient(90deg,#FF5FA2,#F2A93B,#3EC6FF,#A58BFF) 4}
#panel #pk{color:#F4B9A4!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#24122A!important;font-size:15px!important}
#pb>div:first-child{font-family:'Bodoni Moda',serif!important;font-style:italic;font-weight:900;font-size:28px!important;line-height:1.08!important;color:#8A1F5E!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FFF4EF!important;background:#5B1F4F;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important;border-radius:2px}
#pb>div{color:#24122A!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #EFD9D2;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#B0306F!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#24122A;text-decoration-color:#FF5FA2;text-underline-offset:3px}
#panel a.ar:hover{color:#8A1F5E}
#panel a.sp{border-radius:20px;background:#150B1A;color:#FFF1EC;font-weight:700;font-size:12px;padding:9px 15px}
#panel a.sp:hover{background:#8A1F5E}
#panel .pin{color:#7D6A80!important;font-size:12px!important}
#panel .rec .rp{background:#8A1F5E;color:#FFF4EF}
#panel .rec .rn{color:#6B5A6E}
#panel .rec.box{border-top-color:#EFD9D2}
#panel.tag{padding:0;box-shadow:0 0 0 3px #FF5FA2}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #F4B9A4}
#panel.tag #pb>:first-child{font-size:20px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'funk': dict(
        font='https://fonts.googleapis.com/css2?family=Chango&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#1C0F0A', '#151518': '#25150E', '#2E2E33': '#4E3021', '#232327': '#2C1A11', '#9A988F': '#E3CDB9',
              '#E3FF4A': '#FFB627'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(255,182,39,.16),transparent 55%),radial-gradient(ellipse 45% 32% at 94% 6%,rgba(224,71,158,.12),transparent 70%),#1C0F0A fixed}
h1,#site .home{font-family:'Chango',cursive;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:50px;line-height:1.08;color:#FFF1DC;text-shadow:3px 3px 0 #E0479E,6px 6px 0 #6B2A10}
.kick{display:table;color:#1C0F0A;background:#FFB627;padding:5px 12px;letter-spacing:.16em;font-weight:700;border-radius:20px}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(24,12,8,.96);border-bottom:8px solid transparent;border-image:repeating-linear-gradient(90deg,#F2A13A 0 24px,#E0479E 24px 48px,#2EC4B6 48px 72px,#8C7CFF 72px 96px) 8}
#site .home{font-size:18px;color:#FFF1DC;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FFB627}
#panel{border:2px solid #FFB627;border-radius:18px;background:#FFF1DC;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #1C0F0A,0 0 0 6px #E0479E}
#panel .ph{background:#1C0F0A;padding:9px 12px 9px 16px;margin:0;border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#F2A13A 0 14px,#E0479E 14px 28px,#2EC4B6 28px 42px) 6}
#panel #pk{color:#FFB627!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#2C1A11!important;font-size:15px!important}
#pb>div:first-child{font-family:'Chango',cursive!important;font-weight:400;font-size:25px!important;line-height:1.15!important;color:#A3241F!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FFF1DC!important;background:#8E2C6A;font-weight:700;font-size:12px!important;padding:3px 10px;margin:0 0 6px!important;border-radius:12px}
#pb>div{color:#2C1A11!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #EBD3B6;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#A3241F!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#2C1A11;text-decoration-color:#E0479E;text-underline-offset:3px}
#panel a.ar:hover{color:#A3241F}
#panel a.sp{border-radius:20px;background:#1C0F0A;color:#FFF1DC;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#8E2C6A}
#panel .pin{color:#7A6352!important;font-size:12px!important}
#panel .rec .rp{background:#8E2C6A;color:#FFF1DC}
#panel .rec .rn{color:#6B5545}
#panel .rec.box{border-top-color:#EBD3B6}
#panel.tag{padding:0;box-shadow:0 0 0 3px #E0479E}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #FFB627}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'caribbean': dict(
        font='https://fonts.googleapis.com/css2?family=Luckiest+Guy&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0A1C2A', '#151518': '#102636', '#2E2E33': '#2A4A5E', '#232327': '#14303F', '#9A988F': '#BFD6DE',
              '#E3FF4A': '#FFD23F'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(0,196,204,.16),transparent 55%),radial-gradient(ellipse 40% 30% at 92% 4%,rgba(255,122,61,.12),transparent 70%),#0A1C2A fixed}
h1,#site .home{font-family:'Luckiest Guy',cursive;font-weight:400;letter-spacing:.02em}
h1{margin:8px 0 14px;font-size:62px;line-height:1.05;color:#FFF6E0;text-shadow:3px 3px 0 #E0473A,6px 6px 0 #0E7C86}
.kick{display:table;color:#0A1C2A;background:#FFD23F;padding:5px 11px;letter-spacing:.16em;font-weight:700;border-radius:3px;transform:rotate(-1deg)}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(8,22,33,.96);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#FF7A3D 0 14px,#FFD23F 14px 28px,#3DDC84 28px 42px,#4FA8FF 42px 56px,#E15BD6 56px 70px) 6}
#site .home{font-size:21px;color:#FFF6E0;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FFD23F}
#panel{border:2px solid #FFD23F;border-radius:10px;background:#FFF6E0;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #0A1C2A,0 0 0 6px #00C4CC}
#panel .ph{background:#0A1C2A;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#FF7A3D 0 10px,#FFD23F 10px 20px,#3DDC84 20px 30px,#4FA8FF 30px 40px,#E15BD6 40px 50px) 5}
#panel #pk{color:#FFD23F!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#102636!important;font-size:15px!important}
#pb>div:first-child{font-family:'Luckiest Guy',cursive!important;font-weight:400;font-size:28px!important;line-height:1.1!important;letter-spacing:.02em;color:#B8322A!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FFF6E0!important;background:#0E6E78;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important;border-radius:10px}
#pb>div{color:#102636!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #EADDBF;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#B8322A!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#102636;text-decoration-color:#FF7A3D;text-underline-offset:3px}
#panel a.ar:hover{color:#B8322A}
#panel a.sp{border-radius:16px;background:#0A1C2A;color:#FFF6E0;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#0E6E78}
#panel .pin{color:#6B7A80!important;font-size:12px!important}
#panel .rec .rp{background:#0E6E78;color:#FFF6E0}
#panel .rec .rn{color:#5A686E}
#panel .rec.box{border-top-color:#EADDBF}
#panel.tag{padding:0;box-shadow:0 0 0 3px #00C4CC}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #FFD23F}
#panel.tag #pb>:first-child{font-size:19px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'punk': dict(
        font='https://fonts.googleapis.com/css2?family=Rubik+Dirt&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#101010', '#151518': '#181818', '#2E2E33': '#3A3A3A', '#232327': '#202020', '#9A988F': '#CFCDC6',
              '#E3FF4A': '#FF4FA3'},
        css="""
html,body{background:repeating-linear-gradient(0deg,rgba(255,255,255,.018) 0 1px,transparent 1px 3px),radial-gradient(ellipse at 50% -20%,rgba(255,79,163,.13),transparent 55%),#101010 fixed}
h1,#site .home{font-family:'Rubik Dirt',sans-serif;font-weight:400;letter-spacing:.02em}
h1{margin:8px 0 14px;font-size:60px;line-height:1.05;color:#F2F0EA;text-shadow:4px 3px 0 #FF4FA3,-2px -1px 0 #1F7BFF}
.kick{display:table;color:#101010;background:#FFE14D;padding:5px 11px;letter-spacing:.16em;font-weight:700;transform:rotate(-1.5deg);box-shadow:3px 3px 0 #FF4FA3}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(14,14,14,.97);border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#F2F0EA 0 18px,#101010 18px 22px,#FF4FA3 22px 40px,#101010 40px 44px,#FFE14D 44px 62px,#101010 62px 66px) 6}
#site .home{font-size:20px;color:#F2F0EA;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FF4FA3}
#panel{border:2px solid #101010;border-radius:2px;background:#F2F0EA;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 3px #F2F0EA,6px 6px 0 3px #FF4FA3}
#panel .ph{background:#101010;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#FF4FA3 0 12px,#101010 12px 16px,#FFE14D 16px 28px,#101010 28px 32px) 5}
#panel #pk{color:#FFE14D!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#101010!important;font-size:15px!important}
#pb>div:first-child{font-family:'Rubik Dirt',sans-serif!important;font-weight:400;font-size:30px!important;line-height:1.1!important;color:#101010!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#F2F0EA!important;background:#C2186B;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important;transform:rotate(-1deg)}
#pb>div{color:#101010!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px dashed #A9A59B;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#C2186B!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#101010;text-decoration-color:#FF4FA3;text-underline-offset:3px}
#panel a.ar:hover{color:#C2186B}
#panel a.sp{border-radius:0;background:#101010;color:#F2F0EA;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#C2186B}
#panel .pin{color:#6A675F!important;font-size:12px!important}
#panel .rec .rp{background:#101010;color:#FFE14D}
#panel .rec .rn{color:#5E5B54}
#panel .rec.box{border-top-color:#D6D2C8}
#panel.tag{padding:0;box-shadow:0 0 0 3px #FF4FA3}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #101010}
#panel.tag #pb>:first-child{font-size:20px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'goth': dict(
        font='https://fonts.googleapis.com/css2?family=Grenze+Gotisch:wght@600;800&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0B090D', '#151518': '#141018', '#2E2E33': '#3A2F40', '#232327': '#1C1621', '#9A988F': '#CFC4D2',
              '#E3FF4A': '#E0475E'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -25%,rgba(143,123,255,.13),transparent 55%),radial-gradient(ellipse 45% 30% at 8% 0%,rgba(216,52,79,.10),transparent 70%),#0B090D fixed}
h1,#site .home{font-family:'Grenze Gotisch',serif;font-weight:800;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:68px;line-height:1.0;color:#EFE7F2;text-shadow:0 0 18px rgba(224,71,94,.35),0 3px 0 #000}
.kick{display:table;color:#EFE7F2;background:#7A1830;padding:5px 11px;letter-spacing:.18em;font-weight:700;border-left:4px solid #E0475E}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(9,7,11,.96);border-bottom:5px solid transparent;border-image:repeating-linear-gradient(90deg,#D8344F 0 3px,transparent 3px 9px,#8F7BFF 9px 12px,transparent 12px 18px) 5}
#site .home{font-size:24px;color:#EFE7F2;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #E0475E}
#panel{border:1px solid #6B4F78;border-radius:2px;background:#16111A;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #0B090D,0 0 0 5px #D8344F,0 10px 30px rgba(0,0,0,.6)}
#panel .ph{background:#0B090D;padding:9px 12px 9px 16px;margin:0;border-bottom:3px double #6B4F78}
#panel #pk{color:#E0475E!important;font-weight:700!important;font-size:11px!important;letter-spacing:.16em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#E6DDE9!important;font-size:15px!important}
#pb>div:first-child{font-family:'Grenze Gotisch',serif!important;font-weight:800;font-size:34px!important;line-height:1.05!important;color:#F2E9F4!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#EFE7F2!important;background:#7A1830;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#E6DDE9!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #33283A;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#B9A8FF!important;font-weight:700;font-size:11px;letter-spacing:.1em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#F2E9F4;text-decoration-color:#E0475E;text-underline-offset:3px}
#panel a.ar:hover{color:#FF8A9C}
#panel a.sp{border-radius:2px;background:#E0475E;color:#0B090D;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#FF8A9C}
#panel .pin{color:#A396A8!important;font-size:12px!important}
#panel .rec .rp{background:#7A1830;color:#EFE7F2}
#panel .rec .rn{color:#A396A8}
#panel .rec.box{border-top-color:#33283A}
#panel.tag{padding:0;box-shadow:0 0 0 3px #D8344F}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #8F7BFF}
#panel.tag #pb>:first-child{font-size:24px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'prog': dict(
        font='https://fonts.googleapis.com/css2?family=Kavoon&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#120B24', '#151518': '#1A1232', '#2E2E33': '#3B2B5E', '#232327': '#21173B', '#9A988F': '#CBC0E2',
              '#E3FF4A': '#FFB347'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(255,95,162,.16),transparent 55%),radial-gradient(ellipse 45% 35% at 95% 0%,rgba(92,200,255,.12),transparent 70%),radial-gradient(ellipse 40% 30% at 3% 8%,rgba(255,179,71,.10),transparent 70%),#120B24 fixed}
h1,#site .home{font-family:'Kavoon',cursive;font-weight:400;letter-spacing:.01em}
h1{margin:8px 0 14px;font-size:60px;line-height:1.08;color:#FFF1DC;text-shadow:3px 3px 0 #C2307A,6px 6px 0 #2E6FA8}
.kick{display:table;color:#120B24;background:linear-gradient(90deg,#FFB347,#FF5FA2);padding:5px 12px;letter-spacing:.16em;font-weight:700;border-radius:16px}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(16,10,32,.96);border-bottom:6px solid transparent;border-image:linear-gradient(90deg,#FF5FA2,#FFB347,#7EE081,#5CC8FF,#B48CFF) 6}
#site .home{font-size:20px;color:#FFF1DC;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FFB347}
#panel{border:2px solid #FF5FA2;border-radius:18px;background:#FFF1DC;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #120B24,0 0 0 6px #5CC8FF}
#panel .ph{background:#120B24;padding:9px 12px 9px 16px;margin:0;border-bottom:5px solid transparent;border-image:linear-gradient(90deg,#FF5FA2,#FFB347,#7EE081,#5CC8FF,#B48CFF) 5}
#panel #pk{color:#FFB347!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#21173B!important;font-size:15px!important}
#pb>div:first-child{font-family:'Kavoon',cursive!important;font-weight:400;font-size:28px!important;line-height:1.12!important;color:#8A1E5A!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FFF1DC!important;background:#3B2B5E;font-weight:700;font-size:12px!important;padding:3px 10px;margin:0 0 6px!important;border-radius:12px}
#pb>div{color:#21173B!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #EADCC4;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#8A1E5A!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#21173B;text-decoration-color:#FF5FA2;text-underline-offset:3px}
#panel a.ar:hover{color:#8A1E5A}
#panel a.sp{border-radius:18px;background:#120B24;color:#FFF1DC;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#8A1E5A}
#panel .pin{color:#76698C!important;font-size:12px!important}
#panel .rec .rp{background:#3B2B5E;color:#FFF1DC}
#panel .rec .rn{color:#665A7A}
#panel .rec.box{border-top-color:#EADCC4}
#panel.tag{padding:0;box-shadow:0 0 0 3px #5CC8FF}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #FF5FA2}
#panel.tag #pb>:first-child{font-size:19px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'eastasia': dict(
        font='https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#0E1524', '#151518': '#141C2E', '#2E2E33': '#2C3854', '#232327': '#1A2338', '#9A988F': '#BAC3D6',
              '#E3FF4A': '#7CE3C4'},
        css="""
html,body{background:linear-gradient(rgba(124,227,196,.035) 1px,transparent 1px) 0 0/48px 48px,linear-gradient(90deg,rgba(124,227,196,.035) 1px,transparent 1px) 0 0/48px 48px,radial-gradient(ellipse at 80% -10%,rgba(111,166,255,.16),transparent 55%),#0E1524 fixed}
h1,#site .home{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;letter-spacing:-.01em}
h1{margin:8px 0 14px;font-size:54px;line-height:1.02;color:#F4F1EA}
.kick{display:table;color:#0E1524;background:#F4F1EA;border-radius:999px;padding:5px 14px 5px 30px;letter-spacing:.14em;font-weight:700;background-image:radial-gradient(circle at 15px 50%,#0E1524 0 4px,#F4F1EA 4.5px 6px,#7CE3C4 6.5px 9px,transparent 9.5px)}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(12,18,31,.96);border-bottom:8px solid transparent;border-image:linear-gradient(180deg,#7CCFB0 0 2px,#0C121F 2px 3px,#F2875C 3px 5px,#0C121F 5px 6px,#6FA6FF 6px 8px) 8}
#site .home{font-size:19px;color:#F4F1EA;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #7CE3C4}
#panel{border:0;border-radius:14px;background:#F4F1EA;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 2px #2C3854,0 10px 28px rgba(0,0,0,.45)}
#panel .ph{background:#0E1524;padding:10px 12px 10px 18px;margin:0;border-left:8px solid #7CE3C4;border-bottom:3px solid #C68CF0}
#panel #pk{color:#7CE3C4!important;font-weight:700!important;font-size:11px!important;letter-spacing:.14em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#0E1524!important;font-size:15px!important}
#pb>div:first-child{font-family:'Bricolage Grotesque',sans-serif!important;font-weight:800;font-size:27px!important;line-height:1.08!important;color:#1B3A7A!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#F4F1EA!important;background:#1B3A7A;border-radius:999px;font-weight:700;font-size:12px!important;padding:3px 11px;margin:0 0 6px!important}
#pb>div{color:#0E1524!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px dashed #C9CFDA;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#B4472A!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#0E1524;text-decoration-color:#6FA6FF;text-underline-offset:3px}
#panel a.ar:hover{color:#1B3A7A}
#panel a.sp{border-radius:999px;background:#0E1524;color:#F4F1EA;font-weight:700;font-size:12px;padding:9px 15px}
#panel a.sp:hover{background:#1B3A7A}
#panel .pin{color:#5E6678!important;font-size:12px!important}
#panel .rec .rp{background:#1B3A7A;color:#F4F1EA}
#panel .rec .rn{color:#5E6678}
#panel .rec.box{border-top-color:#C9CFDA}
#panel.tag{padding:0;box-shadow:0 0 0 2px #7CE3C4}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:5px solid #7CE3C4}
#panel.tag #pb>:first-child{font-size:17px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'andes': dict(
        font='https://fonts.googleapis.com/css2?family=Bowlby+One+SC&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#150F1B', '#151518': '#1D1524', '#2E2E33': '#45324F', '#232327': '#251B2D', '#9A988F': '#D4C6D6',
              '#E3FF4A': '#FF4FA0'},
        css="""
html,body{background:radial-gradient(ellipse at 50% -20%,rgba(255,79,160,.12),transparent 55%),radial-gradient(ellipse 45% 30% at 8% 4%,rgba(79,163,232,.10),transparent 70%),#150F1B fixed}
h1,#site .home{font-family:'Bowlby One SC',sans-serif;font-weight:400;letter-spacing:.02em}
h1{margin:8px 0 14px;font-size:54px;line-height:1.08;color:#FBEFE3;text-shadow:3px 3px 0 #B8236B}
.kick{display:table;color:#150F1B;background:#FF4FA0;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(18,12,23,.96);border-bottom:7px solid transparent;border-image:repeating-linear-gradient(90deg,#FF4FA0 0 10px,#F2B544 10px 14px,#43BF86 14px 24px,#FBEFE3 24px 27px,#4FA3E8 27px 37px,#F2B544 37px 41px,#E0475F 41px 51px,#FBEFE3 51px 54px) 7}
#site .home{font-size:18px;color:#FBEFE3;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #FF4FA0}
#panel{border:2px solid #FF4FA0;border-radius:6px;background:#FBF3EA;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #150F1B,0 0 0 6px #43BF86}
#panel .ph{background:#150F1B;padding:9px 12px 9px 16px;margin:0;border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#FF4FA0 0 8px,#F2B544 8px 11px,#43BF86 11px 19px,#4FA3E8 19px 27px,#E0475F 27px 35px) 6}
#panel #pk{color:#FF4FA0!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#241A2B!important;font-size:15px!important}
#pb>div:first-child{font-family:'Bowlby One SC',sans-serif!important;font-weight:400;font-size:26px!important;line-height:1.15!important;color:#A61E5E!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FBF3EA!important;background:#2E6E8E;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important;border-radius:3px}
#pb>div{color:#241A2B!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #E8D9CC;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#A61E5E!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#241A2B;text-decoration-color:#FF4FA0;text-underline-offset:3px}
#panel a.ar:hover{color:#A61E5E}
#panel a.sp{border-radius:4px;background:#150F1B;color:#FBEFE3;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#2E6E8E}
#panel .pin{color:#6E6470!important;font-size:12px!important}
#panel .rec .rp{background:#2E6E8E;color:#FBF3EA}
#panel .rec .rn{color:#5E5562}
#panel .rec.box{border-top-color:#E8D9CC}
#panel.tag{padding:0;box-shadow:0 0 0 3px #43BF86}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:5px solid #FF4FA0}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
"""),
    'flamenco': dict(
        font='https://fonts.googleapis.com/css2?family=Alegreya+SC:wght@800&family=Space+Grotesk:wght@400;500;600;700&display=swap',
        swap={'#0E0E10': '#150709', '#151518': '#1E0B0E', '#2E2E33': '#46201F', '#232327': '#260E11', '#9A988F': '#DCC6B4',
              '#E3FF4A': '#F0464E'},
        css="""
html,body{background:radial-gradient(circle,rgba(240,70,78,.07) 2.5px,transparent 3.2px) 0 0/28px 28px,radial-gradient(ellipse at 50% -20%,rgba(240,70,78,.16),transparent 55%),#150709 fixed}
h1,#site .home{font-family:'Alegreya SC',serif;font-weight:800;letter-spacing:.02em}
h1{margin:8px 0 14px;font-size:58px;line-height:1.02;color:#FBF0DC;text-shadow:0 3px 0 #000,4px 4px 0 #9E1622}
.kick{display:table;color:#FBF0DC;background:#B8141F;padding:5px 11px;letter-spacing:.16em;font-weight:700}
.legend{font-size:13px;font-weight:600}
#site{background:rgba(18,6,8,.96);border-bottom:7px solid transparent;border-image:repeating-linear-gradient(90deg,#B8141F 0 14px,#150709 14px 17px,#F2B544 17px 21px,#150709 21px 24px) 7}
#site .home{font-size:19px;color:#FBF0DC;text-transform:none}
#site a.on{box-shadow:inset 0 -3px 0 #F0464E}
#panel{border:2px solid #B8141F;border-radius:6px;background:#FBF0DC;padding:0 0 14px;gap:0;overflow:hidden;box-shadow:0 0 0 4px #150709,0 0 0 6px #F2B544}
#panel .ph{background:#150709;padding:9px 12px 9px 16px;margin:0;border-bottom:6px solid transparent;border-image:repeating-linear-gradient(90deg,#F0464E 0 8px,#150709 8px 11px,#F2B544 11px 14px,#150709 14px 17px) 6}
#panel #pk{color:#F2B544!important;font-weight:700!important;font-size:11px!important;letter-spacing:.12em!important;text-transform:uppercase!important}
#pb{padding:12px 16px 0;color:#1E0B0E!important;font-size:15px!important}
#pb>div:first-child{font-family:'Alegreya SC',serif!important;font-weight:800;font-size:29px!important;line-height:1.08!important;color:#9E1622!important;margin:0 0 8px!important}
#pb>div:nth-child(2){display:inline-block;color:#FBF0DC!important;background:#9E1622;font-weight:700;font-size:12px!important;padding:3px 9px;margin:0 0 6px!important}
#pb>div{color:#1E0B0E!important;font-size:15px!important;line-height:1.45!important}
#pb>div:nth-child(n+3):not(.pin){border-top:1px solid #E8D3B6;padding-top:8px;margin-top:9px!important}
#pb>div>span{color:#B8141F!important;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-right:6px}
#panel a.ar{color:#1E0B0E;text-decoration-color:#F0464E;text-underline-offset:3px}
#panel a.ar:hover{color:#9E1622}
#panel a.sp{border-radius:3px;background:#150709;color:#FBF0DC;font-weight:700;font-size:12px;padding:9px 14px}
#panel a.sp:hover{background:#9E1622}
#panel .pin{color:#7E6655!important;font-size:12px!important}
#panel .rec .rp{background:#9E1622;color:#FBF0DC}
#panel .rec .rn{color:#6B5546}
#panel .rec.box{border-top-color:#E8D3B6}
#panel.tag{padding:0;box-shadow:0 0 0 3px #B8141F}
#panel.tag .ph{display:none}
#panel.tag #pb{padding:7px 11px 8px;border-top:4px solid #F2B544}
#panel.tag #pb>:first-child{font-size:18px!important}
#panel.tag #pb>:nth-child(2){font-size:10px!important;margin-top:4px!important}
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
              '&family=Archivo+Narrow:wght@500;600&family=Sedgwick+Ave+Display&family=Permanent+Marker&family=Shrikhand&family=Yeseva+One&family=Limelight&family=Krona+One&family=Oswald:wght@700&family=Bungee&family=Alfa+Slab+One&family=Playfair+Display:ital,wght@0,900;1,700&family=IBM+Plex+Mono:wght@700&family=Lilita+One&family=Fredoka:wght@700&family=Rye&family=Righteous&family=Rozha+One&family=Pirata+One&family=Kanit:wght@800&family=Reem+Kufi:wght@700&family=Syne:wght@700&family=Silkscreen:wght@700&family=Mountains+of+Christmas:wght@700&family=Dela+Gothic+One&family=Titan+One&family=Uncial+Antiqua&family=Paytone+One&family=Special+Elite'
              '&family=Audiowide&family=Cinzel+Decorative:wght@700&family=Yellowtail&family=Abril+Fatface&family=Big+Shoulders+Display:wght@800;900&family=Bodoni+Moda:ital,wght@1,700;1,900&family=Chango&family=Luckiest+Guy&family=Rubik+Dirt&family=Grenze+Gotisch:wght@600;800&family=Kavoon&family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Bowlby+One+SC&family=Alegreya+SC:wght@800&family=Space+Grotesk:wght@400;500;600;700&display=swap')
HOME_CSS = """
.card .bg{fill:var(--plot)}.card .ax{stroke:var(--axis)}
.card{background:var(--bg);border-color:var(--line)}
.card .go,.card .head:hover h2{color:var(--acc)}
.card .chip{border-color:var(--line);border-left-color:var(--c)}
.t-dance{--bg:radial-gradient(ellipse 55% 80% at 100% 0%,rgba(150,70,255,.22),transparent 70%),#0C0A15;--plot:#14121E;--line:#302B45;--axis:#3A3454;--acc:#E3FF4A}
.t-dance h2{font-family:'Unbounded',sans-serif;font-weight:900;font-size:32px;text-shadow:2px 0 0 rgba(255,60,200,.55),-2px 0 0 rgba(0,220,255,.45)}
.t-dance{border-left:3px solid #E3FF4A}
.t-rock{--bg:""" + INK_NOISE + """,#ECE7DA;--plot:#F4F0E6;--line:#141414;--axis:#141414;--acc:#E2231A;border:2px solid #141414;border-radius:0;box-shadow:7px 7px 0 #E2231A;color:#141414}
.t-rock h2{display:inline-block;font-family:'Anton',sans-serif;font-weight:400;font-size:40px;background:#E2231A;color:#fff;padding:0 14px;transform:rotate(-1.2deg);box-shadow:4px 4px 0 #141414}
.t-rock .head p{font-family:'Archivo Narrow',sans-serif;font-size:18px;font-weight:600;color:#2A2724}
.t-rock .go{font-family:'Archivo Narrow',sans-serif;font-weight:700;text-transform:uppercase}
.t-hiphop{--bg:""" + BRICK + """;--plot:#1E1B18;--line:#3E3832;--axis:#4E4033;--acc:#FFC531;border:3px solid #000;border-radius:4px;box-shadow:0 0 0 2px #FFC531,7px 7px 0 2px #000}
.t-hiphop h2{font-family:'Sedgwick Ave Display',cursive;font-weight:400;font-size:44px;color:#F4F1EA;-webkit-text-stroke:2px #000;paint-order:stroke fill;text-shadow:3px 3px 0 #000,5px 5px 0 #FFC531,6px 6px 0 #000;transform:rotate(-2deg)}
.t-hiphop .go{font-family:'Permanent Marker',cursive;font-size:17px}
.t-soul{--bg:radial-gradient(ellipse 70% 60% at 50% 0%,rgba(255,120,40,.16),transparent 70%),#1A100C;--plot:#24160F;--line:#4A3122;--axis:#5A3B28;--acc:#FFB13B;border:0;border-radius:6px;box-shadow:0 -6px 0 #FFB13B,0 -12px 0 #F0702A,0 -18px 0 #D23C2A;margin-top:18px}
.t-soul h2{font-family:'Shrikhand',cursive;font-weight:400;font-size:36px;text-transform:none;color:#FFF1DC;text-shadow:2px 2px 0 #F0702A,4px 4px 0 #D23C2A}
.t-jazz{--bg:linear-gradient(90deg,#3D8BFF 0 10px,transparent 10px),#0C0E12;--plot:#13171E;--line:#2A3340;--axis:#2A3340;--acc:#3D8BFF;border:0;border-radius:0;padding-left:34px}
.t-jazz h2{font-family:'Oswald',sans-serif;font-weight:700;font-size:46px;letter-spacing:-.01em;color:#F4F6F8}
.t-jazz .go{font-family:'Oswald',sans-serif;font-weight:500;text-transform:uppercase;letter-spacing:.06em}
.t-reggae{--bg:radial-gradient(ellipse 60% 70% at 100% 0%,rgba(255,90,78,.16),transparent 70%),#0D0B08;--plot:#17130D;--line:#3A3226;--axis:#3A3226;--acc:#FFC72C;border:0;border-radius:0;box-shadow:inset 0 5px 0 #3DBE5C,inset 0 10px 0 #FFC72C,inset 0 15px 0 #FF5A4E;padding-top:36px}
.t-reggae h2{font-family:'Bungee',sans-serif;font-weight:400;font-size:38px;color:#FFC72C;text-shadow:3px 3px 0 #FF5A4E}
.t-reggae .go{font-family:'Bungee',sans-serif;font-size:15px}
.t-country{--bg:radial-gradient(ellipse 60% 70% at 100% 0%,rgba(200,55,45,.14),transparent 70%),#100D0A;--plot:#18130F;--line:#3B3128;--axis:#3B3128;--acc:#F1E3C2;border:0;border-radius:0;border-top:3px double #C8372D;border-bottom:3px double #C8372D}
.t-country h2{font-family:'Alfa Slab One',serif;font-weight:400;font-size:36px;color:#F1E3C2;text-shadow:3px 3px 0 #C8372D}
.t-country .go{font-family:'Alfa Slab One',serif;font-size:15px;color:#E2513B}
.t-classical{--bg:radial-gradient(ellipse 70% 80% at 50% -20%,rgba(212,178,106,.16),transparent 70%),#0B0F1A;--plot:#111727;--line:#2C3550;--axis:#2C3550;--acc:#D4B26A;border:1px solid rgba(212,178,106,.55);border-radius:2px}
.t-classical h2{font-family:'Playfair Display',serif;font-weight:900;font-size:38px;color:#F3EBD8}
.t-classical .go{font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:16px;color:#D4B26A}
.t-electronic{--bg:#0A0A0A;--plot:#111111;--line:#2A2A2A;--axis:#2A2A2A;--acc:#FF5F1F;border:1px solid #3A3A3A;border-radius:0;box-shadow:inset 0 4px 0 #FF5F1F}
.t-electronic h2{font-family:'IBM Plex Mono',monospace;font-weight:700;font-size:34px;letter-spacing:-.03em;color:#F2F2F2}
.t-electronic .go{font-family:'IBM Plex Mono',monospace;font-weight:700;font-size:13px;color:#FF5F1F;text-transform:uppercase}
.t-latin{--bg:#1A0B16;--plot:#220F1D;--line:#3D2236;--axis:#3D2236;--acc:#FF3D8B;border:0;box-shadow:inset 0 4px 0 #FF3D8B,inset 0 8px 0 #FFC93C}
.t-latin h2{font-family:'Lilita One',sans-serif;font-weight:400;font-size:40px;color:#FFC93C;text-shadow:2px 2px 0 #FF3D8B}
.t-latin .go{font-family:'Lilita One',sans-serif;font-size:16px;color:#00C2AE}
.t-pop{--bg:#170F2B;--plot:#1E1537;--line:#3A2D5C;--axis:#3A2D5C;--acc:#FF77C8;border:3px solid #FF77C8;border-radius:22px}
.t-pop h2{font-family:'Fredoka',sans-serif;font-weight:700;font-size:40px;color:#FFE3F1;text-shadow:3px 3px 0 #5CC8FF}
.t-pop .go{font-family:'Fredoka',sans-serif;font-weight:700;font-size:16px;color:#FF77C8}
.t-blues{--bg:#0D1424;--plot:#121A2D;--line:#2A3550;--axis:#2A3550;--acc:#E9B44C;border:2px solid #E9B44C;border-radius:4px}
.t-blues h2{font-family:'Rye',serif;font-weight:400;font-size:32px;color:#F3E6C8;text-shadow:2px 2px 0 #8C2F1E}
.t-blues .go{font-family:'Rye',serif;font-size:15px;color:#E9B44C}
.t-african{--bg:#1A0F08;--plot:#22150C;--line:#3E2C1D;--axis:#3E2C1D;--acc:#F5B83D;border:2px solid #F5B83D;border-radius:4px}
.t-african h2{font-family:'Righteous',sans-serif;font-weight:400;font-size:32px;color:#F7ECD8;text-shadow:2px 2px 0 #C8372D}
.t-african .go{font-family:'Righteous',sans-serif;font-size:15px;color:#F5B83D}
.t-indian{--bg:#1C0A14;--plot:#241019;--line:#43243A;--axis:#43243A;--acc:#FFB627;border:2px solid #FFB627;border-radius:4px}
.t-indian h2{font-family:'Rozha One',serif;font-weight:400;font-size:32px;color:#FFF3DC;text-shadow:2px 2px 0 #FF3E7F}
.t-indian .go{font-family:'Rozha One',serif;font-size:15px;color:#FFB627}
.t-metal{--bg:#0A0A0B;--plot:#111113;--line:#2C2C31;--axis:#2C2C31;--acc:#E5383B;border:2px solid #E5383B;border-radius:4px}
.t-metal h2{font-family:'Pirata One',serif;font-weight:400;font-size:34px;color:#E9E9EC;text-shadow:2px 2px 0 #7A0F12}
.t-metal .go{font-family:'Pirata One',serif;font-size:16px;color:#E5383B}
.t-seasia{--bg:#0B1620;--plot:#101E2A;--line:#22384A;--axis:#22384A;--acc:#FFB13B;border:2px solid #FFB13B;border-radius:4px}
.t-seasia h2{font-family:'Kanit',sans-serif;font-weight:800;font-size:30px;color:#FFF4E0;text-shadow:2px 2px 0 #FF5A7A}
.t-seasia .go{font-family:'Kanit',sans-serif;font-weight:800;font-size:15px;color:#FFB13B}
.t-ambient{--bg:radial-gradient(ellipse 70% 80% at 50% -10%,rgba(127,209,199,.14),transparent 70%),#0E1418;--plot:#131B20;--line:#26343B;--axis:#26343B;--acc:#7FD1C7;border:1px solid #3B5359;border-radius:14px}
.t-ambient h2{font-family:'Syne',sans-serif;font-weight:700;font-size:30px;color:#EEF1EE;text-shadow:0 0 18px rgba(127,209,199,.45)}
.t-ambient .go{font-family:'Syne',sans-serif;font-weight:700;font-size:15px;color:#7FD1C7}
.t-videogame{--bg:repeating-linear-gradient(0deg,rgba(255,255,255,.025) 0 2px,transparent 2px 4px),#0B0B1A;--plot:#12122A;--line:#2A2A55;--axis:#2A2A55;--acc:#3DF5A0;border:3px solid #3DF5A0;border-radius:0;box-shadow:5px 5px 0 #FF4F7B}
.t-videogame h2{font-family:'Silkscreen',monospace;font-weight:700;font-size:26px;color:#F4F1FF;text-shadow:3px 3px 0 #FF4F7B}
.t-videogame .go{font-family:'Silkscreen',monospace;font-weight:700;font-size:15px;color:#3DF5A0}
.t-christmas{--bg:radial-gradient(circle at 12% 18%,rgba(255,255,255,.08) 0 2px,transparent 3px),radial-gradient(circle at 78% 30%,rgba(255,255,255,.07) 0 2px,transparent 3px),radial-gradient(circle at 45% 70%,rgba(255,255,255,.06) 0 2px,transparent 3px),#0C1A14;--plot:#10231A;--line:#24412F;--axis:#24412F;--acc:#E8C76A;border:2px solid #E8C76A;border-radius:10px;box-shadow:inset 0 0 0 4px #0C1A14,inset 0 0 0 6px #E8574F}
.t-christmas h2{font-family:'Mountains of Christmas',serif;font-weight:700;font-size:34px;text-transform:none;color:#FFF6E8;text-shadow:2px 2px 0 #E8574F}
.t-christmas .go{font-family:'Mountains of Christmas',serif;font-weight:700;font-size:18px;color:#E8C76A}
.t-mideast{--bg:#0E1226;--plot:#141932;--line:#2A3157;--axis:#2A3157;--acc:#E8B04B;border:2px solid #E8B04B;border-radius:4px}
.t-mideast h2{font-family:'Reem Kufi',sans-serif;font-weight:700;font-size:30px;color:#F6EEDC;text-shadow:2px 2px 0 #2EC4B6}
.t-mideast .go{font-family:'Reem Kufi',sans-serif;font-weight:700;font-size:15px;color:#E8B04B}
.t-japan{--bg:#101530;--plot:#151B3B;--line:#2C3566;--axis:#2C3566;--acc:#F0644A;border:2px solid #F0644A;border-radius:4px;box-shadow:inset 0 0 0 4px #101530,inset 0 0 0 5px #FBF3E433}
.t-japan h2{font-family:'Dela Gothic One',sans-serif;font-weight:400;font-size:28px;color:#FBF3E4;text-shadow:2px 2px 0 #F0644A}
.t-japan .go{font-family:'Dela Gothic One',sans-serif;font-weight:400;font-size:15px;color:#F0644A}
.t-brazil{--bg:#0B1E3F;--plot:#10264D;--line:#24406E;--axis:#24406E;--acc:#FFD23F;border:2px solid #3DDC97;border-radius:4px;box-shadow:inset 0 -6px 0 #FFD23F}
.t-brazil h2{font-family:'Titan One',sans-serif;font-weight:400;font-size:28px;color:#FFF8E6;text-shadow:2px 2px 0 #3DDC97}
.t-brazil .go{font-family:'Titan One',sans-serif;font-weight:400;font-size:15px;color:#FFD23F}
.t-celtic{--bg:#0F2A20;--plot:#13332A;--line:#2A4F42;--axis:#2A4F42;--acc:#E8C15A;border:2px solid #3FBF7F;border-radius:6px;box-shadow:inset 0 0 0 3px #0F2A20,inset 0 0 0 5px #E8C15A}
.t-celtic h2{font-family:'Uncial Antiqua',serif;font-weight:400;font-size:26px;color:#F4ECD8}
.t-celtic .go{font-family:'Uncial Antiqua',serif;font-weight:400;font-size:15px;color:#E8C15A}
.t-indie{--bg:#131313;--plot:#191919;--line:#303030;--axis:#303030;--acc:#FF4F9A;border:2px solid #F3EFE6;border-radius:0;box-shadow:6px 6px 0 #FF4F9A}
.t-indie h2{font-family:'Special Elite',monospace;font-weight:400;font-size:27px;color:#F3EFE6;text-shadow:2px 2px 0 #3A6BFF}
.t-indie .go{font-family:'Special Elite',monospace;font-weight:400;font-size:15px;color:#FF4F9A}
.t-pacific{--bg:#06303A;--plot:#0A3B47;--line:#1D5866;--axis:#1D5866;--acc:#FF8A5B;border:2px solid #3FD6C6;border-radius:10px;box-shadow:inset 0 -6px 0 #FF8A5B}
.t-pacific h2{font-family:'Paytone One',sans-serif;font-weight:400;font-size:27px;color:#FFF1DC}
.t-pacific .go{font-family:'Paytone One',sans-serif;font-weight:400;font-size:15px;color:#FF8A5B}
.t-balkans{--bg:#1C0D10;--plot:#241216;--line:#4A262C;--axis:#4A262C;--acc:#E5383B;border:2px solid #E8B04B;border-radius:4px;box-shadow:inset 0 -6px 0 #E5383B}
.t-balkans h2{font-family:'Yeseva One',serif;font-weight:400;font-size:27px;color:#F6EAD7}
.t-balkans .go{font-family:'Yeseva One',serif;font-weight:400;font-size:15px;color:#E5383B}
.t-film{--bg:#0C0B0E;--plot:#141217;--line:#34303A;--axis:#34303A;--acc:#E8C26A;border:2px solid #B3202A;border-radius:4px;box-shadow:inset 0 -6px 0 #E8C26A}
.t-film h2{font-family:'Limelight',serif;font-weight:400;font-size:26px;color:#F4ECDD}
.t-film .go{font-family:'Limelight',serif;font-weight:400;font-size:15px;color:#E8C26A}
.t-house{--bg:#120A1F;--plot:#1A1029;--line:#3A2752;--axis:#3A2752;--acc:#FFE135;border:2px solid #FF5FC8;border-radius:4px;box-shadow:inset 0 -6px 0 #FFE135}
.t-house h2{font-family:'Krona One',sans-serif;font-weight:400;font-size:19px;color:#F7F1FF}
.t-house .go{font-family:'Krona One',sans-serif;font-weight:400;font-size:12px;color:#FFE135}
.t-trance{--bg:#07091A;--plot:#0D1026;--line:#26305A;--axis:#26305A;--acc:#C6F432;border:2px solid #C6F432;border-radius:4px}
.t-trance h2{font-family:'Audiowide',sans-serif;font-weight:400;font-size:26px;color:#F6F2EA}
.t-trance .go{font-family:'Audiowide',sans-serif;font-weight:400;font-size:15px;color:#C6F432}
.t-opera{--bg:#22060E;--plot:#2C0A14;--line:#52192A;--axis:#52192A;--acc:#F2A7C3;border:2px solid #F2A7C3;border-radius:4px}
.t-opera h2{font-family:'Cinzel Decorative',sans-serif;font-weight:400;font-size:26px;color:#F6F2EA}
.t-opera .go{font-family:'Cinzel Decorative',sans-serif;font-weight:400;font-size:15px;color:#F2A7C3}
.t-lounge{--bg:#0D1A1D;--plot:#13242A;--line:#2C4A50;--axis:#2C4A50;--acc:#FF8E72;border:2px solid #FF8E72;border-radius:4px}
.t-lounge h2{font-family:'Yellowtail',sans-serif;font-weight:400;font-size:30px;text-transform:none;color:#F6F2EA}
.t-lounge .go{font-family:'Yellowtail',sans-serif;font-weight:400;font-size:17px;text-transform:none;color:#FF8E72}
.t-eurosong{--bg:#0A1130;--plot:#111A42;--line:#2C3A72;--axis:#2C3A72;--acc:#F3E6C8;border:2px solid #F3E6C8;border-radius:4px}
.t-eurosong h2{font-family:'Abril Fatface',sans-serif;font-weight:400;font-size:26px;color:#F6F2EA}
.t-eurosong .go{font-family:'Abril Fatface',sans-serif;font-weight:400;font-size:15px;color:#F3E6C8}
.t-techno{--bg:#111214;--plot:#17181B;--line:#34363B;--axis:#34363B;--acc:#EDEDED;border:2px solid #EDEDED;border-radius:4px}
.t-techno h2{font-family:'Big Shoulders Display',sans-serif;font-weight:400;font-size:26px;color:#F6F2EA}
.t-techno .go{font-family:'Big Shoulders Display',sans-serif;font-weight:400;font-size:15px;color:#EDEDED}
.t-rnb{--bg:#150B1A;--plot:#1D1124;--line:#3D2747;--axis:#3D2747;--acc:#F4B9A4;border:2px solid #F4B9A4;border-radius:4px}
.t-rnb h2{font-family:'Bodoni Moda',sans-serif;font-weight:400;font-size:26px;color:#F6F2EA}
.t-rnb .go{font-family:'Bodoni Moda',sans-serif;font-weight:400;font-size:15px;color:#F4B9A4}
.t-funk{--bg:#1C0F0A;--plot:#25150E;--line:#4E3021;--axis:#4E3021;--acc:#FFB627;border:2px solid #FFB627;border-radius:4px}
.t-funk h2{font-family:'Chango',sans-serif;font-weight:400;font-size:26px;color:#F6F2EA}
.t-funk .go{font-family:'Chango',sans-serif;font-weight:400;font-size:15px;color:#FFB627}
.t-caribbean{--bg:#0A1C2A;--plot:#102636;--line:#2A4A5E;--axis:#2A4A5E;--acc:#FFD23F;border:2px solid #FFD23F;border-radius:4px}
.t-caribbean h2{font-family:'Luckiest Guy',sans-serif;font-weight:400;font-size:26px;color:#F6F2EA}
.t-caribbean .go{font-family:'Luckiest Guy',sans-serif;font-weight:400;font-size:15px;color:#FFD23F}
.t-punk{--bg:#101010;--plot:#181818;--line:#3A3A3A;--axis:#3A3A3A;--acc:#FF4FA3;border:2px solid #FF4FA3;border-radius:4px}
.t-punk h2{font-family:'Rubik Dirt',sans-serif;font-weight:400;font-size:26px;color:#F6F2EA}
.t-punk .go{font-family:'Rubik Dirt',sans-serif;font-weight:400;font-size:15px;color:#FF4FA3}
.t-goth{--bg:#0B090D;--plot:#141018;--line:#3A2F40;--axis:#3A2F40;--acc:#E0475E;border:2px solid #E0475E;border-radius:4px}
.t-goth h2{font-family:'Grenze Gotisch',sans-serif;font-weight:400;font-size:26px;color:#F6F2EA}
.t-goth .go{font-family:'Grenze Gotisch',sans-serif;font-weight:400;font-size:15px;color:#E0475E}
.t-prog{--bg:#120B24;--plot:#1A1232;--line:#3B2B5E;--axis:#3B2B5E;--acc:#FFB347;border:2px solid #FFB347;border-radius:4px}
.t-prog h2{font-family:'Kavoon',sans-serif;font-weight:400;font-size:26px;color:#F6F2EA}
.t-prog .go{font-family:'Kavoon',sans-serif;font-weight:400;font-size:15px;color:#FFB347}
.t-eastasia{--bg:#0E1524;--plot:#141C2E;--line:#2C3854;--axis:#2C3854;--acc:#7CE3C4;border:2px solid #7CE3C4;border-radius:4px}
.t-eastasia h2{font-family:'Bricolage Grotesque',sans-serif;font-weight:400;font-size:26px;color:#F6F2EA}
.t-eastasia .go{font-family:'Bricolage Grotesque',sans-serif;font-weight:400;font-size:15px;color:#7CE3C4}
.t-andes{--bg:#150F1B;--plot:#1D1524;--line:#45324F;--axis:#45324F;--acc:#FF4FA0;border:2px solid #FF4FA0;border-radius:4px}
.t-andes h2{font-family:'Bowlby One SC',sans-serif;font-weight:400;font-size:26px;color:#F6F2EA}
.t-andes .go{font-family:'Bowlby One SC',sans-serif;font-weight:400;font-size:15px;color:#FF4FA0}
.t-flamenco{--bg:#150709;--plot:#1E0B0E;--line:#46201F;--axis:#46201F;--acc:#F0464E;border:2px solid #F0464E;border-radius:4px}
.t-flamenco h2{font-family:'Alegreya SC',sans-serif;font-weight:400;font-size:26px;color:#F6F2EA}
.t-flamenco .go{font-family:'Alegreya SC',sans-serif;font-weight:400;font-size:15px;color:#F0464E}
"""
