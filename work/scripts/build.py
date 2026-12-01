"""Generate the HyperFrames root composition (index.html) for the Venice edit."""
import json, html, re

W = '/home/user/Italy/work/'
O = 0.8            # hook pre-roll: voiceover starts at 0.8 s
TOTAL = 83.8

# ---------- clips ----------
edl = [l.rstrip('\n').split('\t') for l in open(W + 'edl.tsv')]
clips = []
for i, (t0, t1, c, mi) in enumerate(edl, 1):
    clips.append((i, float(t0), float(t1)))

# ---------- captions ----------
words = []
for s in json.load(open(W + 'voice/vo_words.json')):
    for w in s['words']:
        words.append({'t': w['w'].strip(), 's': w['s'] + O, 'e': w['e'] + O})

fix_once = {'Kalian': 'Kau'}
seen_bus = False
for i, w in enumerate(words):
    t = w['t']
    core = re.sub(r'[^\w]', '', t)
    rep = None
    if i == 0: rep = 'Kau'
    elif core.lower() == 'boat': rep = 'bot'
    elif core == 'tawam': rep = 'awam'
    elif core == 'dengan' and i + 1 < len(words) and 'tawam' in words[i + 1]['t']: rep = 'pengangkutan'
    elif core == 'vaporator': rep = 'vaporetto'
    elif core == 'bus' and not seen_bus: rep = 'bas'; seen_bus = True
    elif core == 'rapid': rep = 'Rapid'
    elif core == 'stasiun': rep = 'stesen'
    elif core == 'pota': rep = 'porter'
    elif core == 'ambut': rep = 'bot'
    elif core == 'ambulan': rep = 'ambulans'
    elif core == 'kalian': rep = 'korang'
    elif core == 'kalau' and i + 1 < len(words) and words[i + 1]['t'].startswith('boleh'): rep = 'kau'
    if rep:
        w['t'] = t.replace(core, rep)

KEY = {'malaysia', 'ambulans', 'kereta', 'polis', 'motor', 'lori', 'venice', 'bot', 'pelik', 'unik',
       'bersejarah', 'pertama', 'kedua', 'vaporetto', 'rapid', 'kl', 'air', 'water', 'bus', 'stop',
       'ketiga', 'kecemasan', 'bomba', 'keempat', 'porter', 'kelima', 'gondola', 'romantik',
       'pelancongan', 'pagi', 'tingkap', 'sesak', 'kehidupan', 'assalamualaikum', 'italy', 'awam',
       'restoran', 'hotel', 'barang', 'dunia'}

# windows where big kinetic text already says the words -> no captions
SUPPRESS = [(72.9, 79.95)]

groups, cur = [], []
for i, w in enumerate(words):
    if any(a <= w['s'] < b for a, b in SUPPRESS):
        continue
    cur.append(w)
    nxt = words[i + 1] if i + 1 < len(words) else None
    brk = (len(cur) >= 3 or re.search(r'[.,?!]$', w['t']) or nxt is None or nxt['s'] - w['e'] > 0.15
           or (nxt and any(a <= nxt['s'] < b for a, b in SUPPRESS)))
    if brk:
        groups.append(cur); cur = []
if cur: groups.append(cur)

cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    gs = max(g[0]['s'] - 0.06, 0.1)
    ge_next = groups[gi + 1][0]['s'] - 0.06 if gi + 1 < len(groups) else TOTAL
    ge = min(max(g[-1]['e'] + 0.25, g[-1]['s'] + 0.45), ge_next)
    spans = []
    for wi, w in enumerate(g):
        txt = re.sub(r'[.,]$', '', w['t'])
        k = re.sub(r'[^\w]', '', txt).lower() in KEY
        spans.append(f'<span class="w{" k" if k else ""}" id="c{gi}_{wi}">{html.escape(txt.upper())}</span>')
        cap_js.append(f'tl.fromTo("#c{gi}_{wi}",{{opacity:0,y:18,scale:0.8}},{{opacity:1,y:0,scale:1,duration:0.16,ease:"back.out(2.2)"}},{max(w["s"]-0.04,gs):.3f});')
    cap_html.append(f'<div class="cg" id="cg{gi}">{" ".join(spans)}</div>')
    cap_js.append(f'tl.set("#cg{gi}",{{opacity:1,visibility:"visible"}},{gs:.3f});')
    cap_js.append(f'tl.to("#cg{gi}",{{opacity:0,duration:0.1,ease:"power2.in"}},{ge-0.1:.3f});')
    cap_js.append(f'tl.set("#cg{gi}",{{opacity:0,visibility:"hidden"}},{ge:.3f});')

# ---------- SFX ----------
sfx = [
    (0.00, 'impact-bass-1', 0.85), (0.02, 'whoosh-cinematic', 0.45),
    (2.86, 'pop', 0.45), (4.20, 'pop', 0.45), (5.62, 'pop', 0.45),
    (7.10, 'whoosh-short', 0.5),
    (10.50, 'pop', 0.5), (10.64, 'pop', 0.5), (10.78, 'pop', 0.5),
    (11.52, 'whoosh', 0.45), (12.14, 'sparkle', 0.35),
    (16.55, 'whoosh-cinematic', 0.4), (20.96, 'whoosh-cinematic', 0.4),
    (26.36, 'click-soft', 0.6), (28.74, 'click-soft', 0.6), (33.52, 'ping', 0.35),
    (35.00, 'whoosh-cinematic', 0.4), (35.08, 'impact-bass-2', 0.35),
    (36.64, 'pop', 0.45), (39.00, 'pop', 0.45), (41.12, 'pop', 0.45),
    (46.76, 'whoosh-cinematic', 0.4), (52.02, 'pop', 0.5),
    (53.84, 'whoosh-cinematic', 0.4), (58.66, 'click-soft', 0.6), (60.70, 'ping', 0.35),
    (64.55, 'whoosh', 0.5), (68.48, 'pop', 0.45), (71.30, 'impact-bass-2', 0.35),
    (73.40, 'whoosh-short', 0.45), (77.12, 'sparkle', 0.4), (80.05, 'chime', 0.4),
]
dur = {'riser': 10.03, 'whoosh': 0.57, 'whoosh-cinematic': 5.54, 'whoosh-short': 0.57, 'impact-bass-1': 2.12,
       'impact-bass-2': 2.59, 'sparkle': 1.8, 'ping': 1.32, 'pop': 0.72, 'chime': 2.54, 'click-soft': 0.37}
sfx_html = '\n'.join(
    f'<audio id="fx{i:02d}" src="assets/audio/{n}.mp3" data-start="{t:.2f}" data-duration="{min(dur[n], TOTAL - t):.2f}" data-volume="{v}" data-track-index="{12 + i}"></audio>'
    for i, (t, n, v) in enumerate(sfx))

# ---------- video layer ----------
vid_html, vid_js = [], []
for i, t0, t1 in clips:
    d = t1 - t0
    vid_html.append(
        f'<div class="kb" id="kb{i:02d}"><video id="v{i:02d}" class="clip" src="assets/clips/s{i:02d}.mp4" '
        f'data-start="{t0:.2f}" data-duration="{d:.2f}" muted playsinline data-track-index="{i % 2}"></video></div>')
    a, b = (1.0, 1.07) if i % 2 else (1.07, 1.0)
    vid_js.append(f'tl.fromTo("#kb{i:02d}",{{scale:{a}}},{{scale:{b},duration:{d:.2f},ease:"none"}},{t0:.2f});')

# chapter starts: flash + punch
for t in [7.18, 16.62, 21.04, 35.08, 46.84, 53.92, 62.32, 72.10, 80.0]:
    vid_js.append(f'tl.fromTo("#cam",{{scale:1.12}},{{scale:1,duration:0.45,ease:"expo.out",immediateRender:false}},{t:.2f});')
    vid_js.append(f'tl.fromTo("#flash",{{opacity:0.55}},{{opacity:0,duration:0.22,ease:"power2.out",immediateRender:false}},{t:.2f});')
# "Pelik kan?" punch-in
vid_js.append('tl.to("#cam",{scale:1.18,duration:0.25,ease:"power3.out"},11.62); tl.to("#cam",{scale:1,duration:0.4,ease:"power2.inOut"},11.95);')
# hook shake
vid_js.append('tl.fromTo("#cam",{x:-14,y:8},{x:0,y:0,duration:0.5,ease:"elastic.out(1,0.3)"},0.02);')

CHAPTERS = [  # (t_in, t_out, num, title, sub)
    (16.62, 20.70, '01', 'TIADA KERETA', '🚫🚗  semua pakai bot'),
    (21.04, 25.90, '02', 'VAPORETTO', '🚌  bas awam atas air'),
    (35.08, 36.62, '03', 'KECEMASAN', '🚨  semua guna bot'),
    (46.84, 51.60, '04', 'HANTAR BARANG', '📦  ke restoran & hotel'),
    (53.92, 58.30, '05', 'GONDOLA', '❤️  pengalaman romantik'),
]

PILLS = [  # (id, t_in, t_out, text, y, style)
    ('p_rapid', 26.36, 28.60, '≈ BAS RAPID KL 🚌', 420, 'gold'),
    ('p_air', 28.74, 30.10, 'TAPI VERSI ATAS AIR 🌊', 420, 'gold'),
    ('p_stop', 33.52, 35.00, '🚏 WATER BUS STOP', 420, 'gold'),
    ('p_porter', 52.02, 53.80, 'BOT = PORTER 💪', 420, 'gold'),
    ('p_bukan', 58.66, 62.20, '✕  BUKAN PENGANGKUTAN AWAM', 420, 'dark sm'),
    ('p_untuk', 60.70, 62.20, '✓  UNTUK PELANCONG 📸', 530, 'gold'),
    ('b_amb', 36.64, 46.70, '🚑  AMBULANS', 640, 'glass'),
    ('b_pol', 39.00, 46.70, '🚓  POLIS', 760, 'glass'),
    ('b_bom', 41.12, 46.70, '🚒  BOMBA', 880, 'glass'),
]

ov_html, ov_js = [], []
for t_in, t_out, num, title, sub in CHAPTERS:
    cid = 'ch' + num
    ov_html.append(f'''<div class="clip chap" id="{cid}" data-start="{t_in}" data-duration="{t_out - t_in:.2f}" data-track-index="5">
  <div class="scrim"></div><div class="chin"><div class="cnum" id="{cid}n">{num}</div><div class="cline" id="{cid}l"></div>
  <div class="ctitle" id="{cid}t">{title}</div><div class="csub" id="{cid}s">{sub}</div></div></div>''')
    d = t_out - t_in
    ov_js.append(f'''tl.fromTo("#{cid}n",{{opacity:0,x:-120}},{{opacity:1,x:0,duration:0.5,ease:"expo.out"}},{t_in+0.05:.2f});
tl.fromTo("#{cid}l",{{scaleX:0}},{{scaleX:1,duration:0.5,ease:"expo.out"}},{t_in+0.15:.2f});
tl.fromTo("#{cid}t",{{opacity:0,y:60,clipPath:"inset(100% 0 0 0)"}},{{opacity:1,y:0,clipPath:"inset(0% 0 0 0)",duration:0.55,ease:"expo.out"}},{t_in+0.2:.2f});
tl.fromTo("#{cid}s",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.4,ease:"power3.out"}},{t_in+0.45:.2f});
tl.to("#{cid} .chin",{{opacity:0,y:-40,duration:0.3,ease:"power2.in"}},{t_in+d-0.32:.2f});''')

for pid, t_in, t_out, text, y, st in PILLS:
    ov_html.append(f'<div class="clip pillrow" id="{pid}" data-start="{t_in}" data-duration="{t_out - t_in:.2f}" data-track-index="6" style="top:{y}px"><span class="pill {st}" id="{pid}i">{html.escape(text)}</span></div>')
    ov_js.append(f'tl.fromTo("#{pid}i",{{opacity:0,scale:0.6,y:30}},{{opacity:1,scale:1,y:0,duration:0.35,ease:"back.out(2)"}},{t_in:.2f});')
    ov_js.append(f'tl.to("#{pid}i",{{opacity:0,scale:0.9,duration:0.2,ease:"power2.in"}},{t_out-0.22:.2f});')

# comparison cards (Malaysia vs Venice)
rows = [('r1', 2.86, '🚑', 'Ambulans', '🚗', 'Kereta'), ('r2', 4.20, '🚓', 'Polis', '🏍️', 'Motor'),
        ('r3', 5.62, '🚚', 'Lori', '🛣️', 'Jalan raya')]
cards = []
for rid, t, e1, n1, e2, n2 in rows:
    cards.append(f'''<div class="crow" id="{rid}"><div class="cl">{e1}<span>{n1}</span></div><div class="carr">→</div>
<div class="cr"><div class="cr1" id="{rid}a">{e2}<span>{n2}</span></div><div class="cr2" id="{rid}b">🚤<span>Bot</span></div></div></div>''')
    ov_js.append(f'tl.fromTo("#{rid}",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:0.4,ease:"expo.out"}},{t:.2f});')
for k, rid in enumerate(['r1', 'r2', 'r3']):
    t = 10.50 + k * 0.14
    ov_js.append(f'tl.to("#{rid}a",{{opacity:0,y:-40,duration:0.18,ease:"power2.in"}},{t:.2f});')
    ov_js.append(f'tl.fromTo("#{rid}b",{{opacity:0,y:40,scale:0.6}},{{opacity:1,y:0,scale:1,duration:0.3,ease:"back.out(2.5)"}},{t+0.1:.2f});')
ov_html.append(f'''<div class="clip" id="cmp" data-start="2.80" data-duration="8.70" data-track-index="5">
<div class="dim" id="cmpdim"></div>
<div class="pillrow" style="top:330px"><span class="pill dark" id="lblmy">🇲🇾  DI MALAYSIA</span></div>
<div class="pillrow" style="top:330px"><span class="pill gold" id="lblit">🇮🇹  DI VENICE</span></div>
<div class="cards">{"".join(cards)}</div></div>''')
ov_js.append('''tl.fromTo("#cmpdim",{opacity:0},{opacity:1,duration:0.3},2.80);
tl.fromTo("#lblmy",{opacity:0,scale:0.7},{opacity:1,scale:1,duration:0.35,ease:"back.out(2)"},2.82);
tl.set("#lblit",{opacity:0},2.80);
tl.to("#lblmy",{opacity:0,y:-20,duration:0.2},7.10);
tl.fromTo("#lblit",{opacity:0,y:20,scale:0.7},{opacity:1,y:0,scale:1,duration:0.35,ease:"back.out(2)"},7.18);
tl.to("#cmp .cards, #lblit, #cmpdim",{opacity:0,duration:0.25,ease:"power2.in"},11.22);''')

# hook
ov_html.append('''<div class="clip" id="hook" data-start="0" data-duration="2.80" data-track-index="5">
<div class="scrimc"></div><div class="hk"><div class="h1" id="h1">DI BANDAR NI,</div><div class="h2" id="h2">AMBULANS PUN</div><div class="h3" id="h3">NAIK BOT 🚤</div>
<div class="h4" id="h4">VENICE, ITALI 🇮🇹</div></div></div>''')
ov_js.append('''tl.fromTo("#h1",{opacity:0,scale:1.8,filter:"blur(12px)"},{opacity:1,scale:1,filter:"blur(0px)",duration:0.28,ease:"expo.out"},0.0);
tl.fromTo("#h2",{opacity:0,scale:1.8,filter:"blur(12px)"},{opacity:1,scale:1,filter:"blur(0px)",duration:0.28,ease:"expo.out"},0.12);
tl.fromTo("#h3",{opacity:0,scale:1.8,filter:"blur(12px)"},{opacity:1,scale:1,filter:"blur(0px)",duration:0.28,ease:"expo.out"},0.26);
tl.fromTo("#h4",{opacity:0,y:20},{opacity:1,y:0,duration:0.4,ease:"power3.out"},0.7);
tl.to("#hook .hk",{opacity:0,y:-60,duration:0.25,ease:"power2.in"},2.53);''')

# VENEZIA title
ov_html.append('''<div class="clip" id="ven" data-start="12.10" data-duration="4.40" data-track-index="5">
<div class="scrimc"></div><div class="vt" id="vt">Venezia</div><div class="vs" id="vs">UNIK · BERSEJARAH</div></div>''')
ov_js.append('''tl.fromTo("#vt",{opacity:0,scale:1.35,y:30},{opacity:1,scale:1,y:0,duration:1.0,ease:"expo.out"},12.12);
tl.fromTo("#vs",{opacity:0,y:20},{opacity:1,y:0,duration:0.5,ease:"power3.out"},14.70);
tl.to("#vt, #vs",{opacity:0,duration:0.25},16.20);''')

# shutters (buka tingkap)
ov_html.append('''<div class="clip" id="shut" data-start="64.20" data-duration="1.40" data-track-index="7">
<div class="sh l" id="shl"></div><div class="sh r" id="shr"></div></div>''')
ov_js.append('''tl.fromTo("#shl",{xPercent:0},{xPercent:-100,duration:0.8,ease:"power3.inOut"},64.55);
tl.fromTo("#shr",{xPercent:0},{xPercent:100,duration:0.8,ease:"power3.inOut"},64.55);''')

# traffic jam (Malaysia sesak)
cars = ''.join(f'<span class="car" id="car{i}">{e}</span>' for i, e in enumerate('🚗🚕🚙🚌🚗🚐'))
ov_html.append(f'''<div class="clip" id="jam" data-start="68.40" data-duration="3.60" data-track-index="5">
<div class="pillrow" style="top:430px"><span class="pill dark" id="jaml">🇲🇾  KAT MALAYSIA…</span></div>
<div class="cars" id="cars">{cars}</div><div class="stamp" id="stamp">SESAK!</div></div>''')
ov_js.append('tl.fromTo("#jaml",{opacity:0,scale:0.7},{opacity:1,scale:1,duration:0.3,ease:"back.out(2)"},68.45);')
for i in range(6):
    ov_js.append(f'tl.fromTo("#car{i}",{{opacity:0,x:-500}},{{opacity:1,x:0,duration:0.5,ease:"power3.out"}},{68.55 + i*0.12:.2f});')
    ov_js.append(f'tl.to("#car{i}",{{y:{-6 if i%2 else 6},duration:0.12,yoyo:true,repeat:9,ease:"sine.inOut"}},{69.4 + i*0.03:.2f});')
ov_js.append('tl.fromTo("#stamp",{opacity:0,scale:2.4,rotation:-14},{opacity:1,scale:1,rotation:-8,duration:0.22,ease:"expo.out"},71.30);')
ov_js.append('tl.to("#jam .pillrow, #cars, #stamp",{opacity:0,duration:0.2},71.78);')

# kinetic quote
ov_html.append('''<div class="clip" id="q1" data-start="73.40" data-duration="3.70" data-track-index="5">
<div class="scrimc"></div><div class="qt"><div class="qa" id="qa">TRAVEL INI</div><div class="qb" id="qb">BUKAN SEKADAR</div><div class="qc" id="qc">TENGOK BANGUNAN</div></div></div>
<div class="clip" id="q2" data-start="77.10" data-duration="2.85" data-track-index="5">
<div class="scrimc"></div><div class="qt"><div class="qa" id="qd">TAPI TENGOK</div><div class="qk" id="qe">KEHIDUPAN</div><div class="qa" id="qf">DI NEGARA LAIN ✨</div></div></div>''')
ov_js.append('''tl.fromTo("#qa",{opacity:0,y:40},{opacity:1,y:0,duration:0.4,ease:"expo.out"},73.42);
tl.fromTo("#qb",{opacity:0,y:40},{opacity:1,y:0,duration:0.4,ease:"expo.out"},73.62);
tl.fromTo("#qc",{opacity:0,y:40},{opacity:1,y:0,duration:0.4,ease:"expo.out"},74.10);
tl.to("#q1 .qt",{opacity:0,duration:0.2},76.85);
tl.fromTo("#qd",{opacity:0,y:40},{opacity:1,y:0,duration:0.4,ease:"expo.out"},77.12);
tl.fromTo("#qe",{opacity:0,scale:1.6,filter:"blur(10px)"},{opacity:1,scale:1,filter:"blur(0px)",duration:0.5,ease:"expo.out"},77.20);
tl.fromTo("#qf",{opacity:0,y:30},{opacity:1,y:0,duration:0.4,ease:"expo.out"},77.90);
tl.to("#q2 .qt",{opacity:0,duration:0.2},79.70);''')

# end card
ov_html.append('''<div class="clip" id="end" data-start="80.00" data-duration="3.80" data-track-index="5">
<div class="dim" id="enddim"></div>
<div class="ec"><div class="vt" id="et">Venezia</div><div class="vs" id="es">ITALIA 🇮🇹</div>
<div class="pillrow rel"><span class="pill gold sm" id="ef">FOLLOW UNTUK EPISOD SETERUSNYA ➜</span></div></div></div>''')
ov_js.append('''tl.fromTo("#enddim",{opacity:0},{opacity:1,duration:0.5},80.6);
tl.fromTo("#et",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.9,ease:"expo.out"},80.7);
tl.fromTo("#es",{opacity:0,y:20},{opacity:1,y:0,duration:0.4},80.95);
tl.fromTo("#ef",{opacity:0,scale:0.7},{opacity:1,scale:1,duration:0.35,ease:"back.out(2)"},81.25);''')

CSS = '''
:root{--gold:#F7C948;--ink:#fff;--dark:rgba(12,14,20,.78);}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
#root{width:100%;height:100%;position:relative;font-family:Montserrat,sans-serif;background:#000}
#cam{position:absolute;inset:0;transform-origin:50% 50%}
.kb{position:absolute;inset:0;transform-origin:50% 45%}
.kb video{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
#flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:20;pointer-events:none}
#grad{position:absolute;inset:0;z-index:21;pointer-events:none;
 background:linear-gradient(180deg,rgba(0,0,0,.45) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 52%,rgba(0,0,0,.55) 78%,rgba(0,0,0,.7) 100%)}
.ovl{position:absolute;inset:0;z-index:30}
.ovl>.clip{z-index:31}
.chap .scrim,.scrimc{position:absolute;left:-200px;right:-200px;top:-140px;height:820px;background:radial-gradient(ellipse at 40% 45%,rgba(0,0,0,.55),rgba(0,0,0,0) 65%)}
.scrimc{top:360px;left:-100px;right:-100px}
.dim{position:absolute;inset:0;background:rgba(5,8,14,.48);opacity:0}
.hk,.qt{position:absolute;left:110px;right:190px;top:420px;text-align:center}
.h1{font:800 64px Montserrat;color:#fff;letter-spacing:.02em;text-shadow:0 6px 30px rgba(0,0,0,.6)}
.h2{font:900 104px Montserrat;color:var(--gold);line-height:1.02;letter-spacing:-.01em;text-shadow:0 8px 40px rgba(0,0,0,.6);margin-top:10px}
.h3{font:900 112px Montserrat;color:#fff;line-height:1.02;text-shadow:0 8px 40px rgba(0,0,0,.6)}
.h4{font:600 40px Montserrat;color:#fff;letter-spacing:.35em;margin-top:34px;opacity:.95}
.pillrow{position:absolute;left:110px;right:190px;text-align:center}
.pillrow.rel{position:relative;margin-top:60px}
.pill{display:inline-block;font:800 40px Montserrat;padding:20px 38px;border-radius:999px;letter-spacing:.02em;box-shadow:0 12px 40px rgba(0,0,0,.35)}
.pill.sm{font-size:32px;white-space:nowrap}
.pill{white-space:nowrap}
.pill.gold{background:var(--gold);color:#111}
.pill.dark{background:var(--dark);color:#fff;border:2px solid rgba(255,255,255,.25)}
.pill.glass{background:rgba(10,14,22,.66);color:#fff;border:2px solid rgba(255,255,255,.55);backdrop-filter:blur(10px);font-size:52px;min-width:520px}
.cards{position:absolute;left:110px;right:190px;top:460px}
.crow{display:flex;align-items:center;justify-content:space-between;height:128px;margin-bottom:26px;padding:0 34px;
 background:rgba(10,14,22,.74);border:2px solid rgba(255,255,255,.35);border-radius:30px;backdrop-filter:blur(12px)}
.cl,.cr1,.cr2{font-size:54px;display:flex;align-items:center;gap:16px}
.cl span,.cr1 span,.cr2 span{font:800 36px Montserrat;color:#fff}
.cr2 span{color:var(--gold)}
.carr{font:900 52px Montserrat;color:var(--gold)}
.cr{position:relative;width:270px;height:100px}
.cr1,.cr2{position:absolute;right:0;top:0;height:100px}
.cr2{opacity:0}
.chap{z-index:30}
.chin{position:absolute;left:130px;right:192px;top:380px}
.cnum{font:italic 700 210px "Playfair Display";color:var(--gold);line-height:.9;text-shadow:0 10px 40px rgba(0,0,0,.45)}
.cline{width:220px;height:8px;background:#fff;margin:18px 0 22px;transform-origin:0 50%}
.ctitle{font:900 88px Montserrat;color:#fff;line-height:1;text-shadow:0 8px 34px rgba(0,0,0,.6)}
.csub{font:700 42px Montserrat;color:#fff;margin-top:18px;opacity:.95;text-shadow:0 4px 20px rgba(0,0,0,.7)}
.vt{position:absolute;left:110px;right:190px;top:520px;text-align:center;font:italic 700 168px "Playfair Display";color:#fff;text-shadow:0 10px 50px rgba(0,0,0,.55)}
.vs{position:absolute;left:110px;right:190px;top:770px;text-align:center;font:700 44px Montserrat;color:var(--gold);letter-spacing:.4em;text-shadow:0 4px 20px rgba(0,0,0,.7)}
.ec{position:absolute;inset:0}
.ec .pillrow.rel{position:absolute;top:900px;margin:0}
.sh{position:absolute;top:0;bottom:0;width:540px;background:linear-gradient(90deg,#2a1b10,#4a3020 50%,#2a1b10);
 box-shadow:inset 0 0 0 14px #1a0f08}
.sh.l{left:0;background-image:repeating-linear-gradient(180deg,#3b2616 0 46px,#2a1a0e 46px 56px)}
.sh.r{right:0;background-image:repeating-linear-gradient(180deg,#3b2616 0 46px,#2a1a0e 46px 56px)}
.cars{position:absolute;left:110px;right:190px;top:600px;text-align:center;font-size:88px;letter-spacing:-4px}
.car{display:inline-block}
.stamp{position:absolute;left:110px;right:190px;top:780px;text-align:center;font:900 150px Montserrat;color:#ff3b3b;
 -webkit-text-stroke:6px #fff;text-shadow:0 10px 40px rgba(0,0,0,.5)}
.qt{top:470px}
.qa{font:800 62px Montserrat;color:#fff;text-shadow:0 6px 30px rgba(0,0,0,.65)}
.qb{font:900 92px Montserrat;color:var(--gold);text-shadow:0 6px 30px rgba(0,0,0,.65)}
.qc{font:900 84px Montserrat;color:#fff;text-shadow:0 6px 30px rgba(0,0,0,.65)}
.qk{font:italic 700 124px "Playfair Display";color:var(--gold);line-height:1.1;text-shadow:0 10px 40px rgba(0,0,0,.6)}
#caps{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:40;pointer-events:none}
.cg{position:absolute;left:110px;right:200px;bottom:690px;text-align:center;opacity:0;visibility:hidden;overflow:visible;line-height:1.08}
.w{display:inline-block;font:900 60px Montserrat;color:#fff;paint-order:stroke fill;-webkit-text-stroke:10px rgba(0,0,0,.85);
 text-shadow:0 6px 18px rgba(0,0,0,.55);margin:0 6px}
.w.k{color:var(--gold)}
'''

page = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<div id="cam">
{chr(10).join(vid_html)}
</div>
<div id="flash"></div>
<div id="grad"></div>
<div class="ovl">
{chr(10).join(ov_html)}
</div>
<div id="caps" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="8" data-track-kind="captions">
{chr(10).join(cap_html)}
</div>
<audio id="vo" src="assets/audio/vo.m4a" data-start="{O}" data-duration="80.19" data-volume="1" data-track-index="10"></audio>
<audio id="amb" src="assets/audio/ambience.m4a" data-start="0" data-duration="83.00" data-volume="1.25" data-track-index="11"></audio>
{sfx_html}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(vid_js)}
{chr(10).join(ov_js)}
{chr(10).join(cap_js)}
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
'''
open(W + 'hf/venice/index.html', 'w').write(page)
print('groups', len(groups), 'clips', len(clips), 'sfx', len(sfx))
