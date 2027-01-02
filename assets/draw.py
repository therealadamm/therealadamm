"""Draws room.svg and stats.svg from stats.json. Run: python3 assets/draw.py  (needs: pip install fonttools)
Text is drawn as shapes because GitHub blocks web fonts inside images."""
import datetime as dt, json, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from scene import scene
A = os.path.dirname(os.path.abspath(__file__))
F = {}
for w in (400,700,800):
    f = TTFont(f'{A}/fonts/sg-{w}.ttf'); F[w] = (f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm)
def text(s, x, y, size, color, w=400, anchor='start', track=0):
    gs, cm, em = F[w]; k = size/em; pen = SVGPathPen(gs, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
    names = [cm.get(ord(c), 'space') for c in s]; width = sum(gs[n].width*k+track for n in names)
    x -= {'start':0,'end':width,'middle':width/2}[anchor]
    for n in names:
        gs[n].draw(TransformPen(pen,(k,0,0,-k,x,y))); x += gs[n].width*k+track
    return f'<path fill="{color}" d="{pen.getCommands()}"/>'
S = json.load(open(f'{A}/stats.json')); num = lambda n: f'{n:,}'
nice = lambda d: f"{int(d[8:10])} {dt.date.fromisoformat(d[:10]).strftime('%b')}"

lines = [f'{r}: {t}' for _,r,t in S['latest']][:5]
screen = ''.join(f'<g opacity="0">{text(l if len(l)<37 else l[:36]+"...",608,400+i*18,13,"#ffdf9e" if i==4 else "#7fd6c2")}<animate attributeName="opacity" values="0;1" begin="{.6+i*.9}s" dur=".2s" fill="freeze"/></g>' for i,l in enumerate(lines))
room = scene().replace('<!--SCREEN-->', screen)
name = text('Adam',884,168,112,'#f8ecd8',800,track=-4)+text('Fahmi',884,272,112,'#f8ecd8',800,track=-4)
name += text('Network engineer in Malaysia. After work',888,325,24,'#f8ecd8')+text('I build the small apps I wish I had.',888,358,24,'#f8ecd8')
open(f'{A}/room.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 800">{room}{name}</svg>')

# stats panel
D, C = '#12343a', '#4c6a6c'; o = []; a = o.append
def head(s,y): a(text(s,70,y,34,D,700))
for i,(n,l1,l2) in enumerate([('8','apps built in the five','weeks from 29 Nov 2026'),(num(S['commits']),'commits to my','public repos'),(num(S['bots']),'more made by the bots','I left running'),(f"{S['evening']}%",'of my commits land','between 6pm and 4am')]):
    x = 70+i*330; a(text(n,x-3,160,112,D,800,track=-4)+text(l1,x,206,25,C)+text(l2,x,238,25,C))
head('Every day I pushed something',338)
end = dt.date.fromisoformat(S['updated']); W = 28; st = end-dt.timedelta(days=(end.weekday()+1)%7+7*(W-1)); cw = 1300/W; last = None
for i in range(W*7):
    d = st+dt.timedelta(days=i)
    if d > end: break
    n = S['days'].get(str(d),0); c = '#e6d8bf' if not n else '#ffc2a6' if n<3 else '#ff9478' if n<6 else '#f4543f' if n<10 else '#a8231b'
    x, y = 70+i//7*cw, 400+i%7*cw
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw-6:.1f}" height="{cw-6:.1f}" rx="7" fill="{c}"/>')
    if i%7 == 0 and d.month != last and i//7 < W-1:
        last = d.month
        if i or d.day < 15: a(text(d.strftime('%b'),x,386,22,C))
y = 400+7*cw+38
a(text(f"{S['active']} active days",70,y,26,D,700)+text(f"{S['streak']} days in a row at best",340,y,26,D,700)+text(f"{S['busiest'][1]} commits on the busiest day, {nice(S['busiest'][0])}",1370,y,26,D,700,'end'))
head('What it’s written in',y+104)
L = S['languages'][:7]; tot = sum(v for _,v in L); x = 70; K = ['#ffae34','#f4543f','#7a4fa3','#1f7a86','#38a06a','#8a4a2a','#8b9a99']
for i,(n,v) in enumerate(L):
    w = v/tot*1300; a(f'<rect x="{x:.1f}" y="{y+128:.1f}" width="{max(w-4,3):.1f}" height="64" rx="5" fill="{K[i]}"/>'); x += w
    kx = 70+i*(1300/7); a(f'<rect x="{kx:.1f}" y="{y+216:.1f}" width="160" height="6" fill="{K[i]}"/>'+text(n,kx,y+254,26,D,700)+text(num(v)+' lines',kx,y+284,22,C))
H = y+340
open(f'{A}/stats.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 {H:.0f}"><rect width="1440" height="{H:.0f}" fill="#f8ecd8"/>{"".join(o)}</svg>')
