"""Draws the profile artwork. Run: python3 assets/build.py <folder with Outfit .woff files>

Six strands of light spell the name, run down the page, and each turns into
a drawing of one side of Adam. To change the words, edit INTRO and ROWS and
run again (needs: pip install fonttools).
"""
import math, pathlib, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = pathlib.Path(__file__).parent
FONTS = pathlib.Path(sys.argv[1])
INTRO = ["I’m Adam Fahmi, a network", "engineer in Malaysia. I write", "about life, and I build the", "apps I wish I had."]
ROWS = [  # file, title, line, strands used
    ("ip", "IP networks", "Where I started: how packets find a way", (0, 1)),
    ("optical", "Optical networks", "My job at Huawei: many colours, one fibre", (2, 3)),
    ("writing", "Writing", "Honest pieces about life, on Medium", (4,)),
    ("building", "Building", "Small apps for my own everyday problems", (5,)),
]
THEMES = {
    "dark": dict(ink="#F0F3F6", soft="#A3ADB8",
                 c=["#FF5F62", "#FF9A3D", "#FFD54A", "#46D699", "#43B1FF", "#A884FF"]),
    "light": dict(ink="#15191E", soft="#59636E",
                  c=["#E5383F", "#F07A13", "#E8AE00", "#12A56C", "#1A7FE6", "#7B4FE3"]),
}
W, N, PITCH, SW, PERIOD = 800, 6, 4.4, 3.2, 8
OFF = [(i - (N - 1) / 2) * PITCH for i in range(N)]
HALF = OFF[-1] + SW / 2
XL = 24 + HALF                       # centre of the ribbon where it runs down the page

def strand(x, y, heading, moves, o):
    """One strand of a ribbon, o units right of its centre line."""
    t = math.radians(heading)
    x, y = x - math.sin(t) * o, y + math.cos(t) * o
    d = f"M{x:.2f} {y:.2f}"
    for m, v in moves:
        if m == "F":
            x, y = x + math.cos(t) * v, y + math.sin(t) * v
            d += f"L{x:.2f} {y:.2f}"
        else:
            s = 1 if m == "R" else -1
            r = v - s * o
            cx, cy = x - math.sin(t) * r * s, y + math.cos(t) * r * s
            t += s * math.pi / 2
            x, y = cx + math.sin(t) * r * s, cy - math.cos(t) * r * s
            d += f"A{r:.2f} {r:.2f} 0 0 {int(s > 0)} {x:.2f} {y:.2f}"
    return d

def ribbon(th, *a, extra=""):
    return f"<g {extra}>" + "".join(
        f'<path d="{strand(*a, o)}" stroke="{c}"/>' for o, c in zip(OFF, th["c"])) + "</g>"

_f = {}
def text(s, x, y, size, weight, fill):
    f = _f.setdefault(weight, TTFont(FONTS / f"outfit-latin-{weight}-normal.woff"))
    gs, cm, k = f.getGlyphSet(), f.getBestCmap(), size / f["head"].unitsPerEm
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for ch in s:
        g = cm[ord(ch)]
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += gs[g].width * k
    assert x < W, s
    return f'<path d="{pen.getCommands()}" fill="{fill}" stroke="none"/>'

def svg(h, title, body, travel):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{title}">
<style>.p{{stroke:#fff;stroke-width:1.8;stroke-dasharray:var(--l) 3000;stroke-dashoffset:var(--l);animation:p {PERIOD}s linear infinite both}}
@keyframes p{{{travel}}}
@media(prefers-reduced-motion:reduce){{.p{{display:none}}}}</style>
<g fill="none" stroke-width="{SW}" stroke-linecap="butt">{body}</g></svg>
'''

def hero(th):
    top, asc, R, r = 10, 48, 34, 27
    ring_y = top + asc + R + HALF
    base = ring_y + R + HALF
    gap, x, b, masks = 15, 24, "", ""
    def cut(i, cx, y0):
        g = 2.4
        return (f'<mask id="k{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="700">'
                f'<rect width="{W}" height="700" fill="#fff"/><rect x="{cx-HALF-g:.2f}" y="{y0}" '
                f'width="{2*(HALF+g):.2f}" height="400" fill="#000"/></mask>')
    for i, tall in enumerate([0, 1, 0]):
        cx = x + HALF + R
        sx = cx + R
        y0 = top if tall else ring_y - R - HALF
        masks += cut(i, sx, y0 - 4)
        b += ribbon(th, cx, ring_y - R, 0, [("R", R)] * 4, extra=f'mask="url(#k{i})"')
        b += ribbon(th, sx, y0, 90, [("F", base - y0)])
        x = sx + HALF + gap
    x1 = x + HALF
    arch = ring_y - R + r
    x2 = x1 + 2 * r
    first = (x1, base, 270, [("F", base - arch), ("R", r), ("R", r), ("F", base - arch)])
    masks += (f'<mask id="k9" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="700">'
              f'<rect width="{W}" height="700" fill="#fff"/><path d="{strand(*first, 0)}" fill="none" '
              f'stroke="#000" stroke-width="{2*HALF+4.8:.2f}"/></mask>')
    turn, under = 28, base + 32
    h = round(under + 34)
    # the second arch slips behind the first, then runs on as the underline
    b += ribbon(th, x2, arch, 270, [("R", r)], extra='mask="url(#k9)"')
    b += ribbon(th, *first)
    tail = (x2 + r - 1, arch - r, 0, [("F", 1), ("R", r), ("F", under - turn - arch), ("R", turn),
            ("F", x2 + 2 * r - turn - XL - turn), ("L", turn), ("F", h - under - turn + 1)])
    b += ribbon(th, *tail)
    for i, o in enumerate(OFF):
        b += f'<path class="p" style="--l:30px;animation-delay:{i*.13:.2f}s" d="{strand(*tail, o)}"/>'
    for i, t in enumerate(INTRO):
        b += text(t, 506, 48 + i * 31, 23, 500, th["ink"])
    return svg(h, " ".join(INTRO), f"<defs>{masks}</defs>" + b,
               "0%{stroke-dashoffset:30px}32%,100%{stroke-dashoffset:-1000px}")

LINE = 88

def draw_ip(th, y):
    nodes = [(566, 70), (612, 24), (640, 82), (694, 16), (712, 66), (776, 40)]
    pts = lambda *i: "".join(f"L{nodes[j][0]} {nodes[j][1]}" for j in i)
    paths = [f"H540{pts(0, 1, 3, 5)}", f"H546{pts(0, 2, 4, 5)}"]
    under = f'<path d="M612 24L640 82M612 24L712 66M694 16L712 66" stroke="{th["soft"]}" stroke-width="1.6" opacity=".6"/>'
    over = "".join(f'<circle cx="{x}" cy="{y}" r="6.5" fill="{th["ink"]}"/>' for x, y in nodes)
    return paths, under, over

def draw_optical(th, y):
    mid, a, z, paths = 46, 552, 700, []
    for off, waves, yy in ((-PITCH / 2, 3, y[0]), (PITCH / 2, 5, y[1])):
        d = f"H490C520 {yy:.2f} 520 {mid+off:.2f} {a} {mid+off:.2f}"
        for i in range(1, 149):
            u = i / 148
            d += f"L{a+(z-a)*u:.1f} {mid+off+34*math.sin(math.pi*u)*math.sin(2*math.pi*waves*u):.2f}"
        paths.append(d + "H774")
    s = f'stroke="{th["ink"]}" stroke-width="2.4"'
    return paths, "", f'<path d="M712 32H774M712 60H774" {s}/><ellipse cx="712" cy="46" rx="6" ry="14" {s}/><ellipse cx="774" cy="46" rx="6" ry="14" {s}/>'

def draw_writing(th, y):
    """A line of joined-up handwriting: a loop per letter, some tall, some short."""
    x, d = 520, "H520"
    for tall in (22, 66, 24, 22, 0, 24, 70, 22, 24, 0, 58, 22):
        w = 21 if tall else 15
        if tall:
            t = y[0] - tall
            d += f"C{x+w*.9:.1f} {y[0]:.1f} {x+w*1.35:.1f} {t:.1f} {x+w*.62:.1f} {t:.1f}S{x+w*.2:.1f} {y[0]:.1f} {x+w:.1f} {y[0]:.1f}"
        else:
            d += f"H{x+w}"
        x += w
    return [d + f"H{x+14}"], "", f'<circle cx="{x+26}" cy="{y[0]-1:.1f}" r="4" fill="{th["ink"]}"/>'

def draw_building(th, y):
    b, d = y[0], "H566"
    def phone(x):
        return f"M{x+9} {b}H{x+35}A9 9 0 0 0 {x+44} {b-9}V{b-67}A9 9 0 0 0 {x+35} {b-76}H{x+9}A9 9 0 0 0 {x} {b-67}V{b-9}A9 9 0 0 0 {x+9} {b}"
    d = "H664" + phone(560) + phone(640)
    ink = f'stroke="{th["ink"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
    m = b - 38
    return [d], "", (f'<path d="M572 {m}l7 8l13 -16M653 {m-10}h18M653 {m}h18M653 {m+10}h10" {ink}/>'
        f'<path d="{phone(720)}" stroke="{th["soft"]}" stroke-width="2.2" stroke-dasharray="5 5"/>'
        f'<path d="M742 {m-9}v18M733 {m}h18" stroke="{th["soft"]}" stroke-width="2.6" stroke-linecap="round"/>')

def row(th, k):
    name, title, desc, mine = ROWS[k]
    h, r, c = 100, 22, th["c"]
    xs = [XL - o for o in OFF]
    b = "".join(f'<path d="M{xs[j]:.2f} 0V{h}" stroke="{c[j]}"/>' for j in range(mine[-1] + 1, N))
    # the inner strand turns first, so neighbours never cross
    ys = [LINE + i * PITCH - (len(mine) - 1) * PITCH for i in range(len(mine))]
    paths, under, over = globals()["draw_" + name](th, ys)
    b += under
    pulses = ""
    for i, j in enumerate(mine):
        rr = r + i * PITCH
        d = f"M{xs[j]:.2f} 0V{ys[i]-rr:.2f}A{rr:.2f} {rr:.2f} 0 0 0 {xs[j]+rr:.2f} {ys[i]:.2f}" + paths[i]
        b += f'<path d="{d}" stroke="{c[j]}" stroke-linejoin="round"/>'
        first = d if name != "building" else d.split("M")[0] + "M" + d.split("M")[1]
        pulses += f'<path class="p" style="--l:30px;animation-delay:{1.9+k*.4+i*.25:.2f}s" d="{first}"/>'
    b += pulses + over
    b += text(title, 84, 38, 28, 600, th["ink"]) + text(desc, 84, 66, 20.5, 400, th["soft"])
    return svg(h, f"{title}. {desc}", b, "0%{stroke-dashoffset:30px}30%,100%{stroke-dashoffset:-1500px}")

for t, th in THEMES.items():
    (OUT / f"hero-{t}.svg").write_text(hero(th))
    for k, p in enumerate(ROWS):
        (OUT / f"{p[0]}-{t}.svg").write_text(row(th, k))
