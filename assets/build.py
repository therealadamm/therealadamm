"""Draws the profile banner. Run: python3 assets/build.py

Six strands of light spell the name, then run on and become four drawings:
an IP network, light waves, handwriting and apps.
"""
import math, pathlib

OUT = pathlib.Path(__file__).parent
THEMES = {
    "dark": dict(ink="#F0F3F6", soft="#7D8792",
                 c=["#FF5F62", "#FF9A3D", "#FFD54A", "#46D699", "#43B1FF", "#A884FF"]),
    "light": dict(ink="#15191E", soft="#8A939D",
                  c=["#E5383F", "#F07A13", "#E8AE00", "#12A56C", "#1A7FE6", "#7B4FE3"]),
}
W, H, N, PITCH, SW = 1000, 118, 6, 3.1, 2.2
OFF = [(i - (N - 1) / 2) * PITCH for i in range(N)]
HALF = OFF[-1] + SW / 2
R, ARCH, GAP, ASC, TOP = 24, 19, 11, 32, 6     # letter shapes
RING = TOP + ASC + R + HALF
BASE = RING + R + HALF
Y = [BASE - HALF + o for o in OFF]             # height of each strand after the name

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

def ribbon(th, *a, mask=""):
    m = f' mask="url(#{mask})"' if mask else ""
    return f"<g{m}>" + "".join(f'<path d="{strand(*a, o)}" stroke="{c}"/>' for o, c in zip(OFF, th["c"])) + "</g>"

def mask(name, d):
    return (f'<mask id="{name}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><path d="M0 0H{W}V{H}H0z" fill="#fff"/>'
            f'<path d="{d}" fill="none" stroke="#000" stroke-width="{2*HALF+3.4:.2f}"/></mask>')

def dot(x, y, fill, r=4):
    return f'<circle cx="{x}" cy="{y:.2f}" r="{r}" fill="{fill}"/>'

def network(th):
    n = [(384, 72), (418, 34), (436, 78), (474, 26), (484, 64), (522, 44)]
    go = lambda *i: "".join(f"L{n[j][0]} {n[j][1]}" for j in i)
    links = f'<path d="M418 34L436 78M418 34L484 64M474 26L484 64" stroke="{th["soft"]}" stroke-width="1.2"/>'
    return {0: "H362" + go(0, 1, 3, 5), 1: "H366" + go(0, 2, 4, 5)}, links, "".join(dot(*p, th["ink"]) for p in n)

def waves(th):
    mid, a, z, out = 56, 572, 690, {}
    for j, n in ((2, 3), (3, 5)):
        d = f"H532C554 {Y[j]:.2f} 550 {mid} {a} {mid}"
        for i in range(1, 121):
            u = i / 120
            d += f"L{a+(z-a)*u:.1f} {mid+31*math.sin(math.pi*u)*math.sin(2*math.pi*n*u):.2f}"
        out[j] = d
    return out, "", dot(z, mid, th["ink"])

def handwriting(th):
    x, y, d = 710, Y[4], "H710"
    for tall in (15, 46, 16, 15, 0, 50, 16, 15, 42, 15):
        w = 13 if tall else 9
        d += (f"C{x+w*.9:.1f} {y:.1f} {x+w*1.35:.1f} {y-tall:.1f} {x+w*.62:.1f} {y-tall:.1f}"
              f"S{x+w*.2:.1f} {y:.1f} {x+w} {y:.1f}") if tall else f"H{x+w}"
        x += w
    return {4: d + f"H{x+8}"}, "", dot(x + 16, y - 1, th["ink"], 2.6)

def phones(th):
    b = Y[5]
    def phone(x):
        return f"M{x+6} {b:.2f}H{x+24}a6 6 0 0 0 6 -6v-42a6 6 0 0 0 -6 -6H{x+6}a6 6 0 0 0 -6 6v42a6 6 0 0 0 6 6"
    m = b - 27
    s = 'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    over = (f'<path d="{phone(876)}{phone(918)}" stroke="{th["c"][5]}"/>'
            f'<path d="M884 {m:.1f}l5 5l9 -11M927 {m-6:.1f}h12M927 {m:.1f}h12M927 {m+6:.1f}h7" stroke="{th["ink"]}" {s}/>'
            f'<path d="{phone(960)}" stroke="{th["soft"]}" stroke-width="1.5" stroke-dasharray="3.5 3.5"/>'
            f'<path d="M975 {m-6:.1f}v12M969 {m:.1f}h12" stroke="{th["soft"]}" {s}/>')
    return {5: "H942"}, "", over

def banner(th):
    defs = body = ""
    x = 2
    for i, tall in enumerate((0, 1, 0)):
        cx = x + HALF + R
        sx, y0 = cx + R, TOP if tall else RING - R - HALF
        defs += mask(f"k{i}", f"M{sx} {y0-3}V{H}")
        body += ribbon(th, cx, RING - R, 0, [("R", R)] * 4, mask=f"k{i}")
        body += ribbon(th, sx, y0, 90, [("F", BASE - y0)])
        x = sx + HALF + GAP
    x1, top = x + HALF, RING - R + ARCH
    x2 = x1 + 2 * ARCH
    first = (x1, BASE, 270, [("F", BASE - top), ("R", ARCH), ("R", ARCH), ("F", BASE - top)])
    defs += mask("k9", strand(*first, 0))
    body += ribbon(th, x2, top, 270, [("R", ARCH)], mask="k9") + ribbon(th, *first)
    turn = 15
    tail = (x2 + ARCH - 1, top - ARCH, 0, [("F", 1), ("R", ARCH), ("F", BASE - HALF - turn - top), ("L", turn)])
    ends, under, over = {}, "", ""
    for f in (network, waves, handwriting, phones):
        e, u, o = f(th)
        ends.update(e); under += u; over += o
    pulses = ""
    for j, o in enumerate(OFF):
        d = strand(*tail, o) + ends[j]
        body += f'<path d="{d}" stroke="{th["c"][j]}" stroke-linejoin="round"/>'
        pulses += f'<path class="p" style="animation-delay:{j*.45:.2f}s" d="{d}"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="adam">
<style>.p{{stroke:#fff;stroke-width:1.3;stroke-dasharray:22 3000;stroke-dashoffset:22px;animation:p 9s linear infinite both}}
@keyframes p{{70%,100%{{stroke-dashoffset:-1300px}}}}
@media(prefers-reduced-motion:reduce){{.p{{display:none}}}}</style>
<defs>{defs}</defs><g fill="none" stroke-width="{SW}">{under}{body}{pulses}{over}</g></svg>
'''

for name, th in THEMES.items():
    (OUT / f"banner-{name}.svg").write_text(banner(th))
