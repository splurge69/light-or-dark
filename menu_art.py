"""The menu's designed cards: one per genre family, one per chart. Flat abstract drawings in the spirit of the
guitar, drums, voice and bass cards. The words sit on plain colour at the top, the drawing keeps to the bottom
(families) or the right (charts), and moves a little on hover."""
import math, random

W, H = 240, 160
svg = lambda body, w=W, h=H, pos='xMidYMax': f'<svg class="art" viewBox="0 0 {w} {h}" preserveAspectRatio="{pos} slice" aria-hidden="true">{body}</svg>'
f = lambda x: f'{x:.1f}'.rstrip('0').rstrip('.')
circ = lambda x, y, r, c, k='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"{k}/>'


def pop():  # printed dots, swelling towards the foot
    out = ''
    for r in range(6):
        for c in range(17):
            out += circ(c * 16 + (8 if r % 2 else 0) - 8, 92 + r * 13, 1.2 + r * 1.55, '#E4126E')
    return svg(f'<g class="m up">{out}</g>')


def roots():  # layers of torn gig poster
    def tear(y, seed, c, k):
        r, d, x = random.Random(seed), f'M-20 190V{y}', -20
        while x < 262:
            x += r.uniform(4, 13)
            d += f'L{f(x)} {f(y + r.uniform(-5, 5) + 5 * math.sin(x / 37 + seed))}'
        return f'<path class="m {k}" fill="{c}" d="{d}V190z"/>'
    return svg(tear(107, 3, '#F3E7CF', 'lf') + tear(116, 8, '#F2B632', 'rt') + tear(126, 5, '#17120F', 'lf'))


def dance():  # club lasers
    cols = ['#D7FF3E', '#FF3EA5', '#3EE0FF', '#B98CFF']
    beam = lambda a, c: f'<path fill="{c}" d="M120 164L{f(120 + 230 * math.cos(a) - 2.5 * math.sin(a))} {f(164 - 230 * math.sin(a) - 2.5 * math.cos(a))}L{f(120 + 230 * math.cos(a) + 2.5 * math.sin(a))} {f(164 - 230 * math.sin(a) + 2.5 * math.cos(a))}z"/>'
    return svg('<g class="m sweep">' + ''.join(beam(math.radians(d), cols[i % 4]) for i, d in enumerate((8, 15, 22, 29, 36))) + ''.join(beam(math.radians(180 - d), cols[i % 4]) for i, d in enumerate((8, 15, 22, 29, 36))) + '</g>')


def groove():  # seventies stripes, turning like a record
    ring = ''.join(circ(206, 166, r, c) for r, c in ((92, '#D9531E'), (78, '#FFF0CF'), (66, '#7A2A12'), (52, '#FFB13B'), (40, '#D9531E'), (27, '#FFF0CF'), (15, '#2A0F08')))
    return svg(f'<g class="m grow">{ring}</g>')


def world():  # woven cloth
    out = ''
    cols = ['#FFD23F', '#F2542D', '#F7F3E3', '#0B4F4A']
    for i in range(-1, 9):
        x = i * 32
        out += f'<path fill="{cols[i % 2]}" d="M{x} 124l16-20 16 20-16 20z"/><path fill="{cols[2 + i % 2]}" d="M{x + 8} 124l8-10 8 10-8 10z"/>'
        out += f'<path fill="#0B4F4A" d="M{x} 104h32l-16 20z" opacity=".55"/>'
        out += f'<path fill="{cols[(i + 1) % 2]}" d="M{x} 160l16-14 16 14z"/>'
    return svg(f'<rect y="100" width="240" height="3" fill="#F7F3E3"/><g class="m slide">{out}</g>')


def concert():  # organ pipes
    out = ''
    for i in range(15):
        d = abs(i - 7)
        h = 40 + 4.6 * d if d else 36
        x, y = 3 + i * 16, 160 - h
        out += f'<g class="m pipe" style="--d:{d * 25}ms"><path fill="{"#E2B65A" if i % 2 else "#C6933A"}" d="M{x} 190V{f(y)}q5.5 -6 11 0V190z"/><path fill="#4A0F1E" d="M{x + 2.5} 146q3 -9 6 0z"/></g>'
    return svg(out)


def misc():  # three frames: a projector beam, a game sprite, a pixel snowflake
    px = lambda rows, x, y, s, c: ''.join(f'<rect x="{f(x + j * s)}" y="{f(y + i * s)}" width="{s + .15}" height="{s + .15}" fill="{c}"/>' for i, r in enumerate(rows) for j, v in enumerate(r) if v == '#')
    ghost = ['..###..', '.#####.', '#.##.##', '#######', '#######', '#.#.#.#']
    flake = ['...#...', '.#.#.#.', '..###..', '#######', '..###..', '.#.#.#.', '...#...']
    out = '<rect x="-60" y="94" width="360" height="70" fill="#0D0D0F"/>' + ''.join(f'<rect x="{x}" y="{y}" width="7" height="5" rx="1" fill="#D9D2C1"/>' for x in range(-56, 300, 14) for y in (97, 153))
    frames = [('#23406B', '<path fill="#F6E7A8" d="M4 121l45-11v36L4 129z"/>'), ('#5B2A86', px(ghost, 64, 113, 5, '#7CF29A')), ('#B3202C', px(flake, 118, 111, 4.8, '#fff')), ('#E0A526', ''), ('#23406B', '')]
    for i, (bg, body) in enumerate(frames):
        out += f'<rect x="{4 + i * 54}" y="105" width="50" height="45" fill="{bg}"/>' + body
    return svg(f'<g class="m slide2">{out}</g>')


def everything(groups, cols):  # one stripe for every guide, in its family's colour
    ks = [cols[s] for _, s, g in groups for _ in g]
    w = W / len(ks)
    return svg(''.join(f'<rect class="m bar" style="--d:{i * 9}ms" x="{f(i * w)}" y="{f(100 + 16 * math.sin(i * .55) + 8 * math.sin(i * 1.7))}" width="{w - 1.2:.2f}" height="90" fill="{c}"/>' for i, c in enumerate(ks)))


# the chart cards are wide: words on the left, drawing on the right
CW, CH = 480, 150
wide = lambda body: svg(body, CW, CH, 'xMaxYMid')


def c_chart():
    b = [(330, 40, 20, '#FF77C8'), (392, 34, 13, '#FFB13B'), (446, 52, 24, '#2EC4B6'), (362, 82, 27, '#FF5A4E'), (418, 92, 17, '#B98CFF'), (462, 112, 14, '#5C9BFF'), (318, 118, 15, '#FFB13B'), (384, 128, 11, '#2EC4B6'), (300, 74, 9, '#B98CFF')]
    return wide(''.join(f'<path d="M290 {y}H480" stroke="#D8CFBC" stroke-width="1"/>' for y in (30, 60, 90, 120)) + ''.join(f'<g class="m bub" style="--d:{i * 30}ms">{circ(x, y, r, c)}</g>' for i, (x, y, r, c) in enumerate(b)))


def c_map():
    cx, cy, R = 402, 84, 88
    g = circ(cx, cy, R, '#0F6470') + ''.join(f'<ellipse class="m mer" cx="{cx}" cy="{cy}" rx="{f(R * k)}" ry="{R}" fill="none" stroke="#7FD6CF" stroke-opacity=".5" stroke-width="1.2"/>' for k in (.28, .6, .86))
    for t in (-55, -28, 0, 28, 55):
        w = math.sqrt(R * R - t * t)
        g += f'<path d="M{f(cx - w)} {cy + t}H{f(cx + w)}" stroke="#7FD6CF" stroke-opacity=".5" stroke-width="1.2"/>'
    dots = [(360, 48, 5, '#FFF6DC'), (384, 40, 3.5, '#FFD23F'), (372, 78, 6, '#FFD23F'), (404, 62, 4, '#FFF6DC'), (418, 88, 7, '#FFF6DC'), (440, 58, 4.5, '#FFD23F'), (452, 100, 5, '#071F26'), (398, 116, 5.5, '#071F26'), (356, 108, 4, '#071F26'), (430, 122, 3.5, '#FFD23F')]
    return wide(g + ''.join(f'<g class="m bub" style="--d:{i * 45}ms">{circ(x, y, r, c)}</g>' for i, (x, y, r, c) in enumerate(dots)))


def c_fusion():
    return wide('<g style="mix-blend-mode:multiply"><g class="m fl" style="mix-blend-mode:multiply">' + circ(366, 75, 58, '#FF7A3D') + '</g><g class="m fr" style="mix-blend-mode:multiply">' + circ(430, 75, 58, '#3FA7E8') + '</g></g>')


def c_scale():  # eleven steps, 10 down to 0
    s = ['#FFFFFF', '#EDEBE3', '#D8D5CB', '#C0BDB3', '#A6A39A', '#8A8880', '#6F6D67', '#55534F', '#3B3A38', '#222221', '#0A0A0A']
    x0, w = 294, 17
    return wide(''.join(f'<rect class="m bar" style="--d:{i * 22}ms" x="{x0 + i * w}" y="{f(26 + i * 7)}" width="{w}" height="150" fill="{c}"/>' for i, c in enumerate(s)))


FAMILY = {'Pop': pop, 'Roots': roots, 'Dance': dance, 'Groove': groove, 'World': world, 'Concert': concert, 'Misc': misc}
CHART = {'chart': c_chart, 'map': c_map, 'fusion': c_fusion, 'scale': c_scale}
