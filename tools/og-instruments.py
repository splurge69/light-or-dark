"""Share images (og/guitar.png and so on) for the four instrument pages: the page's menu card, full size.

  python3 tools/og-instruments.py
"""
import pathlib, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tools')]
from build import PLAYERS, PLAYER_CSS  # noqa: E402
from og import CHROME  # noqa: E402

FONTS = 'https://fonts.googleapis.com/css2?family=Archivo+Black&family=Barlow+Condensed:wght@700;800&family=Familjen+Grotesk:wght@600&display=block'


def shoot(row):
    p, title, many = row
    n = re.search(r'name="description" content="(\d+) ', (ROOT / p / 'index.html').read_text()).group(1)
    page = f"""<!doctype html><meta charset=utf-8><link href="{FONTS}" rel=stylesheet><style>{PLAYER_CSS}
html,body{{margin:0;overflow:hidden}}.pls .card{{box-sizing:border-box;width:240px;height:126px;min-height:0;zoom:5;border-radius:0;display:flex;flex-direction:column;padding:7px 13px 9px;position:relative}}
.cards.pls .card h2{{margin:0;font-size:32px}}.pls .card .go{{margin-top:auto;align-self:flex-end;font-size:14px}}.k{{font:400 7px/1 'Archivo Black';text-transform:uppercase;position:absolute;left:13px;bottom:12px;color:#fff}}</style>
<div class="cards pls" style="display:block"><div class="card p-{p}"><div class="k">Light or dark?</div><h2>{title}</h2><span class="go">{n} {many}</span></div></div>"""
    with tempfile.TemporaryDirectory() as t:
        f = pathlib.Path(t) / 'i.html'
        f.write_text(page)
        subprocess.run([CHROME, '--headless=new', f'--user-data-dir={t}/c', '--hide-scrollbars', '--window-size=1200,630', '--virtual-time-budget=6000',
                        f'--screenshot={ROOT}/og/{p}.png', f.as_uri()], check=True, capture_output=True, timeout=50)
    print('og/' + p + '.png')


with ThreadPoolExecutor(4) as ex:
    list(ex.map(shoot, PLAYERS))
