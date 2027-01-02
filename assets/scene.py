"""The room: one SVG, used by both the website and the GitHub profile."""
import random
C = ['#ff4358','#ffae34','#9fead6','#d3a47e','#38bd78','#f47834']
def scene():
    R = random.Random(7); o = []; a = o.append
    a('''<defs><linearGradient id="sky" x2="0" y2="1"><stop style="stop-color:var(--s1,#3b3566)"/><stop offset=".55" style="stop-color:var(--s2,#d2647a)"/><stop offset="1" style="stop-color:var(--s3,#ffc07a)"/></linearGradient>
<clipPath id="win"><rect x="70" y="70" width="760" height="370" rx="6"/></clipPath><clipPath id="scr"><rect x="598" y="378" width="264" height="142"/></clipPath>
<radialGradient id="lamp"><stop stop-color="#ffdf9e" stop-opacity=".55"/><stop offset="1" stop-color="#ffdf9e" stop-opacity="0"/></radialGradient>
<linearGradient id="wood" x2="0" y2="1"><stop stop-color="#e79a4e"/><stop offset="1" stop-color="#b9602a"/></linearGradient></defs>
<style>.tr{animation:tr 17s linear infinite}@keyframes tr{0%,8%{transform:translateX(-420px)}60%,100%{transform:translateX(900px)}}
.led{animation:led 1.7s steps(2,jump-none) infinite}@keyframes led{50%{opacity:.25}}
.pl{stroke-dasharray:14 190;animation:pl 2.6s linear infinite}@keyframes pl{from{stroke-dashoffset:204}to{stroke-dashoffset:0}}
.nod{animation:nod 1.9s ease-in-out infinite;transform-origin:730px 600px}@keyframes nod{50%{transform:translateY(2.5px) rotate(.8deg)}}
.st{animation:st 4s ease-in-out infinite}@keyframes st{0%{opacity:0;transform:translateY(6px)}50%{opacity:.5}100%{opacity:0;transform:translateY(-12px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}.tr{transform:translateX(330px)}}</style>
<rect width="1440" height="800" style="fill:var(--wall,#14444b)"/><path d="M0 668H1440V800H0z" fill="#6b3d2a"/><path d="M0 668H1440v9H0z" fill="#0c2c31"/>''')
    for x in range(-100,1500,170): a(f'<path d="M{x+(720-x)*-.25:.0f} 800L{x+(720-x)*.1:.0f} 677" stroke="#57301f" stroke-width="3"/>')
    # window
    a('<g clip-path="url(#win)"><rect x="70" y="70" width="760" height="370" fill="url(#sky)"/><circle id="orb" cx="640" cy="235" r="30" style="fill:var(--orb,#ffe2ae)"/><g id="stars" style="opacity:var(--star,.25)" fill="#fff">')
    for _ in range(46): a(f'<circle cx="{R.randint(75,825)}" cy="{R.randint(75,250)}" r="{R.choice([1,1.3,1.8])}"/>')
    a('</g><g style="fill:var(--far,#9a5478)">')
    x=60
    while x<840:
        w=R.randint(26,58); h=R.randint(50,140); a(f'<rect x="{x}" y="{440-h-20}" width="{w}" height="{h+20}"/>'); x+=w+R.choice([0,0,5])
    a('</g><g style="fill:var(--near,#472c55)">')
    # Merdeka 118, KL Tower, twin towers
    a('<path d="M150 440L158 210 176 168 180 92 184 168 204 214 212 440z"/><path d="M512 440L517 226H525L530 440z"/><path d="M499 212Q521 236 543 212L538 196Q521 186 504 196z"/><path d="M519.500 190L521 120 522.500 190z"/>')
    for cx in (330,404):
        for w,y in ((54,215),(44,186),(32,164),(20,148),(10,136)): a(f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="{440-y}"/>')
        a(f'<path d="M{cx-1.5} 138L{cx} 98L{cx+1.5} 138z"/>')
    a('<path d="M355 292h24v8h-24zM357 318L367 298 377 318z"/>')
    blds=[(70,66,120),(232,62,95),(440,54,110),(556,70,150),(634,52,92),(694,70,176),(772,64,122)]
    for x,w,h in blds: a(f'<rect x="{x}" y="{440-h}" width="{w}" height="{h}"/>')
    a('</g><g style="fill:var(--lit,#ffd58a)">')
    for x,w,h in blds:
        for yy in range(440-h+10,385,13):
            for xx in range(x+8,x+w-8,11):
                if R.random()<.42: a(f'<rect x="{xx}" y="{yy}" width="5" height="6"/>')
    for cx in (330,404):
        for yy in range(160,390,9):
            w = 54 if yy>215 else 44 if yy>186 else 32
            a(f'<rect x="{cx-w/2+4}" y="{yy}" width="{w-8}" height="2.400" opacity="{R.choice([.5,.8,1])}"/>')
    for yy in range(222,390,12): a(f'<rect x="{166+R.randint(0,10)}" y="{yy}" width="{R.randint(10,26)}" height="2.400" opacity=".8"/>')
    a('</g>')
    # LRT
    a('<g style="fill:var(--rail,#2b1c3a)"><rect x="70" y="404" width="760" height="13"/>'+''.join(f'<path d="M{x} 417h34l-9 9v20h-16v-20z"/>' for x in range(100,830,150))+'</g>')
    car=lambda x,n:f'<rect x="{x}" y="375" width="104" height="27" rx="5" fill="#f4f1ea"/>'+''.join(f'<rect x="{x+8+i*18}" y="380" width="13" height="9" rx="1.500" fill="#ffdf9e"/>' for i in range(5))+f'<rect x="{x}" y="393" width="104" height="4" fill="#e4102f"/>'
    a('<g class="tr">'+car(0,0)+car(107,0)+car(214,0)+'<path d="M318 375h10q14 8 17 22v5h-27z" fill="#f4f1ea"/><path d="M325 380h6q7 4 9 10h-15z" fill="#22334a"/><path d="M318 393h26l1 4h-27z" fill="#e4102f"/></g></g>')
    a('<path d="M62 62H838V448H62zM70 70V440H830V70z" fill="#0c2c31" fill-rule="evenodd"/><path d="M262 70v370M576 70v370" stroke="#0c2c31" stroke-width="6"/><rect x="50" y="446" width="800" height="14" rx="3" fill="#1d5a62"/>')
    # lamp glow
    a('<g id="glow"><circle cx="925" cy="500" r="210" fill="url(#lamp)"/></g>')
    # guitar on a stand
    a('<g id="guitar" role="button" tabindex="0" aria-label="Strum the guitar" style="cursor:pointer"><rect x="360" y="330" width="160" height="380" fill="transparent"/><path d="M412 706L440 600 468 706M440 690v22" stroke="#0a2226" stroke-width="7" fill="none" stroke-linecap="round"/>'
      '<g transform="rotate(6 440 600)"><path d="M440 545C408 538 398 560 405 585C410 603 384 612 384 648C384 684 410 700 440 700S496 684 496 648C496 612 470 603 475 585C482 560 472 538 440 545z" fill="url(#wood)" stroke="#70351a" stroke-width="4"/>'
      '<rect x="433" y="375" width="14" height="200" fill="#5a2d18"/><path d="M430 340h20l-3 38h-14z" fill="#3c1d10"/>'+''.join(f'<path d="M433 {y}h14" stroke="#d9b48a" stroke-width="1.200"/>' for y in range(392,560,17))+
      '<circle cx="440" cy="596" r="17" fill="#2c130a" stroke="#f1c48c" stroke-width="3"/><rect x="421" y="652" width="38" height="8" rx="2" fill="#3c1d10"/>'
      +''.join(f'<path class="gs" d="M{435+i*2} 345V655" stroke="#fff3da" stroke-width=".8" opacity=".85"/>' for i in range(6))+''.join(f'<circle cx="{x}" cy="{y}" r="3.200" fill="#f1e2c8"/>' for x in (427,453) for y in (348,358,368))+'</g></g>')
    # desk
    a('<path d="M540 566l-14 136M938 566l14 136" stroke="#8b5232" stroke-width="12" stroke-linecap="round"/>')
    # monitor
    a('<path d="M710 522h40l6 32h-52z" fill="#09191c"/><rect x="588" y="368" width="284" height="162" rx="8" fill="#09191c"/><rect x="598" y="378" width="264" height="142" fill="#0e2528"/><g id="screen" clip-path="url(#scr)"><!--SCREEN--></g>')
    a('<rect x="500" y="550" width="478" height="18" rx="4" fill="#c07a47"/><rect x="500" y="562" width="478" height="6" fill="#8b5232"/>')
    # lamp, mug, phone, books
    a('<g id="lampbtn" role="button" tabindex="0" aria-label="Turn the lamp on or off" style="cursor:pointer"><rect x="880" y="440" width="96" height="112" fill="transparent"/><path d="M925 549V486" stroke="#f3e5cc" stroke-width="5"/><ellipse cx="925" cy="549" rx="22" ry="4" fill="#f3e5cc"/><path id="shade" d="M905 448h40l17 42h-74z" fill="#ffdf9e"/></g>')
    a('<path class="st" d="M560 520q-6-8 0-15t0-15" stroke="#fff" stroke-width="2.500" fill="none"/><path d="M546 526h27v19q0 5-5 5h-17q-5 0-5-5z" fill="#ff6b57"/><path d="M573 531q10 0 8 8-2 6-9 6" stroke="#ff6b57" stroke-width="4" fill="none"/>')
    # Adam, from behind
    a('<g class="nod"><path d="M640 700Q638 622 690 606L770 606Q822 622 820 700Q820 722 798 722H662Q640 722 640 700z" fill="#f2e6cf"/><path d="M712 584h36v28q-18 12-36 0z" fill="#b67a52"/><ellipse cx="692" cy="556" rx="7" ry="11" fill="#b67a52"/><ellipse cx="768" cy="556" rx="7" ry="11" fill="#b67a52"/><path d="M692 560Q686 502 730 500Q774 502 768 560Q766 590 748 594Q730 598 712 594Q694 590 692 560z" fill="#17110f"/><path d="M700 514q10-20 36-18 22 2 28 22-16-12-34-10-20 0-30 6z" fill="#2b201c"/>'
      '<path d="M688 552Q684 490 730 489Q776 490 772 552" stroke="#ff6b57" stroke-width="7" fill="none"/><rect x="679" y="540" width="15" height="32" rx="7" fill="#ff6b57"/><rect x="766" y="540" width="15" height="32" rx="7" fill="#ff6b57"/></g>')
    a('<rect x="656" y="634" width="148" height="100" rx="22" fill="#0a2327"/><rect x="670" y="646" width="120" height="68" rx="14" fill="#103338"/><path d="M730 734v34M690 776l40-12 40 12" stroke="#0a2327" stroke-width="10" fill="none" stroke-linecap="round"/>')
    # rack
    a('<rect x="1004" y="404" width="158" height="296" rx="6" fill="#081a1d"/><rect x="1014" y="414" width="138" height="276" fill="#10292d"/>')
    for r in range(5):
        y=420+r*33; a(f'<rect x="1019" y="{y}" width="128" height="28" rx="2" fill="#1d3f45"/><rect x="1024" y="{y+5}" width="34" height="18" fill="#0d2327"/>')
        for i in range(9): a(f'<circle {"class=led" if 0 else ""} cx="{1067+i*8.500}" cy="{y+9}" r="2.100" fill="{R.choice(["#54e39a","#54e39a","#ffc45c"])}"><animate attributeName="opacity" values="1;.2;1" dur="{R.uniform(.5,2.8):.2f}s" repeatCount="indefinite" calcMode="discrete"/></circle>')
        a(f'<path d="M1066 {y+19}h72" stroke="#0d2327" stroke-width="4" stroke-dasharray="6 3"/>')
    a('<rect x="1019" y="588" width="128" height="40" rx="2" fill="#2a555c"/>')
    for i,c in enumerate(C):
        x=1032+i*20; d=f'M{x} 608C{x} 660 {x-4+i} 640 {1060+i*9} 700S{1060+i*9} 760 {1060+i*9} 802'
        a(f'<rect x="{x-6}" y="601" width="12" height="12" rx="2" fill="#081a1d"/><path d="{d}" stroke="{c}" stroke-width="4.500" fill="none"/><path class="pl" style="animation-delay:{-i*.43:.2f}s" d="{d}" stroke="#fff" stroke-width="4.500" fill="none" stroke-linecap="round"/>')
    # shelf: books and plant
    a('<rect x="1206" y="560" width="190" height="10" rx="2" fill="#c07a47"/><path d="M1230 570v22M1372 570v22" stroke="#8b5232" stroke-width="6"/>')
    x=1216
    for w,h,c in ((16,82,'#ff6b57'),(12,70,'#f2e6cf'),(20,90,'#ffae34'),(13,76,'#9fead6'),(17,84,'#8a3b4a'),(11,66,'#f2e6cf')): a(f'<rect x="{x}" y="{560-h}" width="{w}" height="{h}" rx="1.500" fill="{c}"/><path d="M{x+3} {560-h+12}h{w-6}" stroke="#0c2c31" stroke-opacity=".5" stroke-width="2"/>'); x+=w+2
    a('<path d="M1338 526h42l-5 34h-32z" fill="#f2e6cf"/><path d="M1358 526Q1330 500 1326 470Q1352 486 1359 518Q1352 470 1366 444Q1380 480 1362 520Q1376 492 1398 484Q1394 512 1361 526z" fill="#3fae6c"/>')
    return '\n'.join(o)
