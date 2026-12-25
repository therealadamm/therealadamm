"""Draws the profile artwork. Run: python3 assets/build.py <folder with Outfit .woff files>

DWDM sends many signals down one fibre, each on its own colour. Here six
strands spell the name, then split off one by one, one per project.
To change a project, edit PROJECTS and run again (needs: pip install fonttools).
"""
import math, pathlib, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = pathlib.Path(__file__).parent
FONTS = pathlib.Path(sys.argv[1])
PROJECTS = [
    ("trenok", "TrenOk", "Tells me the train is down before I leave the house"),
    ("fitnesshub", "FitnessHub", "Calories, dumbbell sessions and slow, honest weight gain"),
    ("notes", "Notes", "My own Google Keep, with widgets I can type straight into"),
    ("financehub", "FinanceHub", "Answers one question: can I afford this?"),
    ("petik", "Petik", "A guitar coach that listens to my chord changes"),
    ("pocket-reader", "Pocket Reader", "A calm e-reader that keeps my place on every screen"),
]
THEMES = {
    "dark": dict(ink="#F0F3F6", soft="#A3ADB8",
                 c=["#FF5F62", "#FF9A3D", "#FFD54A", "#46D699", "#43B1FF", "#A884FF"]),
    "light": dict(ink="#15191E", soft="#59636E",
                  c=["#E5383F", "#F07A13", "#E8AE00", "#12A56C", "#1A7FE6", "#7B4FE3"]),
}
W, N, PITCH, SW, PERIOD = 800, 6, 6.6, 4.8, 8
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
<style>.p{{stroke:#fff;stroke-width:2.6;stroke-dasharray:var(--l) 3000;stroke-dashoffset:var(--l);animation:p {PERIOD}s linear infinite both}}
@keyframes p{{{travel}}}
@media(prefers-reduced-motion:reduce){{.p{{display:none}}}}</style>
<g fill="none" stroke-width="{SW}" stroke-linecap="butt">{body}</g></svg>
'''

def hero(th):
    top, asc, R, r = 14, 74, 52, 41
    ring_y = top + asc + R + HALF
    base = ring_y + R + HALF
    gap, x, b, masks = 22, 24, "", ""
    def cut(i, cx, y0):
        g = 3.5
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
              f'stroke="#000" stroke-width="{2*HALF+7:.2f}"/></mask>')
    turn, under = 40, base + 46
    h = round(under + 172)
    # the second arch slips behind the first, then runs on as the underline
    b += ribbon(th, x2, arch, 270, [("R", r)], extra='mask="url(#k9)"')
    b += ribbon(th, *first)
    tail = (x2 + r - 1, arch - r, 0, [("F", 1), ("R", r), ("F", under - turn - arch), ("R", turn),
            ("F", x2 + 2 * r - turn - XL - turn), ("L", turn), ("F", h - under - turn + 1)])
    b += ribbon(th, *tail)
    for i, o in enumerate(OFF):
        b += f'<path class="p" style="--l:46px;animation-delay:{i*.13:.2f}s" d="{strand(*tail, o)}"/>'
    b += text("I’m Adam Fahmi. At work, I send many colours", 100, under + 72, 27, 500, th["ink"])
    b += text("of light down one fibre. At home, I build apps", 100, under + 106, 27, 500, th["ink"])
    b += text("for my own phone.", 100, under + 140, 27, 500, th["ink"])
    return svg(h, "Adam Fahmi, DWDM engineer and app builder", f"<defs>{masks}</defs>" + b,
               "0%{stroke-dashoffset:46px}32%,100%{stroke-dashoffset:-1500px}")

def row(th, k):
    _, name, desc = PROJECTS[k]
    h, line, r, c = 104, 90, 30, th["c"]
    xs = [XL - o for o in OFF]
    b = "".join(f'<path d="M{xs[j]:.2f} 0V{h}" stroke="{c[j]}"/>' for j in range(k + 1, N))
    d = f"M{xs[k]:.2f} 0V{line-r}A{r} {r} 0 0 0 {xs[k]+r:.2f} {line}H778"
    b += f'<path d="{d}" stroke="{c[k]}"/>'
    b += f'<path class="p" style="--l:46px;animation-delay:{2.2+k*.35:.2f}s" d="{d}"/>'
    b += f'<circle cx="785" cy="{line}" r="7" stroke="{c[k]}"/>'
    b += text(name, 100, 42, 31, 600, th["ink"]) + text(desc, 100, 72, 21, 400, th["soft"])
    return svg(h, f"{name}. {desc}", b, "0%{stroke-dashoffset:46px}14%,100%{stroke-dashoffset:-900px}")

for t, th in THEMES.items():
    (OUT / f"hero-{t}.svg").write_text(hero(th))
    for k, p in enumerate(PROJECTS):
        (OUT / f"{p[0]}-{t}.svg").write_text(row(th, k))
