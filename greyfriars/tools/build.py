#!/usr/bin/env python3
"""Builds index.html (the HyperFrames composition) for "Greyfriars Bobby".

All timings come from the tightened voiceover transcript (assets/audio/words.json),
so scenes, captions and sound effects land on the spoken words.
"""
import json, html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORDS = json.load(open(ROOT / "assets/audio/words.json"))
VO_END = 89.12
TOTAL = 92.0
XF = 0.4  # crossfade length

def w(i):  # word start
    return WORDS[i]["start"]

# ---------------------------------------------------------------- scenes
# kind: img | vid ; src ; start ; end ; extra (css class / ken burns)
S = []
def scene(id, kind, src, start, end, **kw):
    S.append(dict(id=id, kind=kind, src=src, start=start, end=end, **kw))

scene("s01", "img", "assets/photos/statue1.jpg", 0.0, 7.00, pos="50% 35%", kb=(1.18, 1.05, 0, 0), cls="dim")
scene("s02", "img", "assets/photos/hachiko.jpg", 7.00, 10.00, pos="78% 50%", kb=(1.05, 1.16, -30, 10), cls="mono")
scene("s03", "img", "assets/photos/kirkyard_mem.jpg", 10.00, 12.62, pos="50% 50%", kb=(1.0, 1.22, 0, 0), cls="dark")
scene("s04", "vid", "assets/video/IMG_2517_graded.mp4", 12.62, 15.30, mstart=0.0)
scene("s04b", "vid", "assets/video/IMG_2515_graded.mp4", 15.30, 17.72, mstart=0.0)
scene("s05", "img", "assets/photos/statue_bar.jpg", 17.72, 19.75, pos="62% 50%", kb=(1.12, 1.02, 0, 0))
scene("s06", "vid", "assets/video/IMG_2510_graded.mp4", 19.75, 24.72, mstart=0.0)
scene("s07", "img", "assets/photos/bobby_old.jpg", 24.72, 28.95, pos="45% 50%", kb=(1.15, 1.25, 0, 0), cls="blurbg sepia")
scene("s08", "vid", "assets/video/IMG_2498_graded.mp4", 28.95, 32.32, mstart=0.0, cls="sepia")
scene("s09", "img", "assets/photos/kirkyard1.jpg", 32.32, 37.90, pos="35% 50%", kb=(1.04, 1.16, 40, -10), cls="cold")
scene("s09b", "vid", "assets/video/IMG_2509_graded.mp4", 37.90, 39.90, mstart=1.0, cls="cold")
scene("s10", "img", "assets/photos/monument.jpg", 39.90, 46.05, pos="18% 50%", kb=(1.08, 1.2, 60, 0), cls="cold")
scene("s11", "img", "assets/photos/statue1.jpg", 46.05, 51.05, pos="50% 30%", kb=(1.35, 1.6, 0, 40), cls="bw2color")
scene("s12", "split", None, 51.05, 62.72)
scene("s13", "img", "assets/photos/kirkyard_mem.jpg", 62.72, 68.70, pos="50% 50%", kb=(1.1, 1.1, 0, 0), cls="blurbg")
scene("s14", "img", "assets/photos/statue_bar.jpg", 68.70, 72.20, pos="50% 50%", kb=(1.0, 1.14, 0, 0))
scene("s15", "vid", "assets/video/IMG_2516_graded.mp4", 72.20, 75.45, mstart=0.0)
scene("s16a", "vid", "assets/video/IMG_2527_graded.mp4", 75.45, 77.60, mstart=0.5)
scene("s16", "img", "assets/photos/statue1.jpg", 77.60, 80.30, pos="50% 50%", kb=(1.0, 1.08, 0, 0))
scene("s17", "vid", "assets/video/IMG_2528_graded.mp4", 80.30, 83.10, mstart=1.0)
scene("s18", "vid", "assets/video/IMG_2513_graded.mp4", 83.10, 84.00, mstart=0.4)
scene("s18b", "vid", "assets/video/IMG_2508_graded.mp4", 84.00, 84.62, mstart=3.0)
scene("s18c", "vid", "assets/video/IMG_2525_graded.mp4", 84.62, 85.60, mstart=0.5, cls="warm")
scene("s19", "img", "assets/photos/monument.jpg", 85.60, TOTAL, pos="40% 50%", kb=(1.15, 1.02, 0, 0), cls="warm")

# ---------------------------------------------------------------- sfx
SFX = [
    ("impact", 0.00, 0.55), ("pop", w(6) - 0.05, 0.5), ("pop", w(7) - 0.05, 0.5),
    ("whoosh", 6.75, 0.55), ("pop", 9.25, 0.6),
    ("impact", w(34) - 0.02, 0.9), ("whimper", 11.9, 0.35),
    ("whoosh", 12.35, 0.6), ("pop", w(45), 0.45),
    ("riser", w(49) - 2.0, 0.6), ("impact", w(49) - 0.02, 0.45),
    ("whoosh", 19.5, 0.45), ("pop", w(56), 0.45), ("pop", w(62), 0.4),
    ("whoosh", 24.45, 0.4), ("pop", w(72), 0.4),
    ("whoosh", 28.7, 0.4), ("riser", 30.3, 0.35),
    ("pop", w(92), 0.45), ("whimper", 43.2, 0.3),
    ("riser", 44.1, 0.4), ("whoosh", 50.8, 0.45),
    ("pop", w(138), 0.45), ("pop", w(146), 0.45),
    ("whoosh", 62.45, 0.45), ("riser", 66.7, 0.45), ("impact", 68.66, 0.35),
    ("pop", w(177), 0.45), ("whoosh", 71.95, 0.5), ("pop", w(189), 0.45),
    ("whoosh", 75.2, 0.45), ("shutter", w(194) - 0.02, 0.9),
    ("whoosh", 80.05, 0.45), ("whoosh", 82.65, 0.35), ("whoosh", 84.75, 0.35),
    ("riser", 85.5, 0.35), ("impact", 89.3, 0.4),
]
SFX_LEN = {"impact": 3.03, "pop": 0.52, "riser": 2.03, "shutter": 1.04, "whimper": 3.03, "whoosh": 1.22}

# ---------------------------------------------------------------- captions
def chunks():
    out, cur = [], []
    for i, x in enumerate(WORDS):
        cur.append(i)
        t = x["text"]
        nxt = WORDS[i + 1] if i + 1 < len(WORDS) else None
        brk = t[-1] in ".,!?…" or len(cur) >= 3
        if nxt and nxt["start"] - x["end"] > 0.35:
            brk = True
        if brk:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def clean(t):
    return t.rstrip(",.!?…")

# words that get the accent colour
ACCENT = {"Hachiko", "Scotland", "sebak", "kubur", "Greyfriars", "Bobby", "Skye", "Terrier", "1800-an",
          "John", "Gray", "polis", "meninggal", "Kirkyard", "bertahun-tahun", "setia", "Shibuya",
          "kesetiaannya", "hati", "patung", "singgah", "travel", "sejarah", "Edinburgh", "Jepun"}

# ---------------------------------------------------------------- html
h = []
A = h.append
A("""<!doctype html>
<html lang="ms" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>Greyfriars Bobby</title>
<script src="assets/gsap.min.js"></script>
<style>
%FONTS%
:root{--ink:#fff;--gold:#f3c969;--accent:#ffd54a;--serif:'Playfair Display',Georgia,serif;--sans:'Montserrat','Inter',sans-serif}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;font-family:var(--sans)}
.clip{position:absolute;inset:0}
.layer{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;will-change:transform,opacity}
.dim{filter:brightness(.72) contrast(1.1) saturate(.85)}
.mono{filter:grayscale(.85) brightness(.78) contrast(1.12)}
.dark{filter:grayscale(1) brightness(.55) contrast(1.35)}
.sepia{filter:sepia(.85) contrast(1.15) brightness(.85) saturate(.9)}
.cold{filter:saturate(.62) brightness(.88) contrast(1.1) hue-rotate(-6deg)}
.warm{filter:saturate(.95) brightness(.78) contrast(1.06) sepia(.15)}
.blurbg{filter:blur(18px) brightness(.45) saturate(.7);transform:scale(1.15)}
.bw2color{filter:grayscale(1) brightness(.78) contrast(1.12)}
/* overlays */
.shade{position:absolute;inset:0;pointer-events:none}
#vignette{background:radial-gradient(ellipse 85% 70% at 50% 45%,rgba(0,0,0,0) 45%,rgba(0,0,0,.42) 100%);z-index:900}
#grad{background:linear-gradient(180deg,rgba(0,0,0,.45) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 62%,rgba(0,0,0,.6) 100%);z-index:899}
#grain{position:absolute;left:-256px;top:-256px;width:1592px;height:2432px;background:url(assets/photos/grain.png) repeat;opacity:.07;mix-blend-mode:overlay;z-index:901;pointer-events:none}
#flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:950;pointer-events:none}
#black{position:absolute;inset:0;background:#000;opacity:0;z-index:960;pointer-events:none}
/* type */
.title{position:absolute;left:0;right:0;text-align:center;color:#fff;z-index:700;text-shadow:0 2px 4px rgba(0,0,0,.5),0 6px 40px rgba(0,0,0,.85)}
.kicker{font:800 34px/1 var(--sans);letter-spacing:.42em;text-transform:uppercase;color:var(--gold)}
.big{font:800 118px/1.02 var(--serif);letter-spacing:-.01em}
.mid{font:800 84px/1.05 var(--serif)}
.ital{font:500 italic 64px/1.2 var(--serif);color:#f5ecd9}
.band{background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.55) 22%,rgba(0,0,0,.55) 78%,rgba(0,0,0,0));padding:46px 0}
.rule{display:block;width:160px;height:4px;background:var(--gold);margin:28px auto 0;transform-origin:50% 50%}
.tag{position:absolute;left:70px;z-index:720;display:flex;align-items:center;gap:18px;padding:18px 30px 18px 22px;background:rgba(10,10,12,.55);border-left:6px solid var(--gold);backdrop-filter:blur(6px);color:#fff;font:800 34px/1 var(--sans);letter-spacing:.14em;text-transform:uppercase}
.tag .pin{width:26px;height:26px;border-radius:50% 50% 50% 0;background:var(--gold);transform:rotate(-45deg)}
.tag small{display:block;font:600 28px/1.3 var(--sans);letter-spacing:.06em;color:#ddd;text-transform:none;margin-top:6px}
.polaroid{position:absolute;z-index:650;background:#f6f1e7;padding:22px 22px 86px;box-shadow:0 30px 70px rgba(0,0,0,.55),0 6px 16px rgba(0,0,0,.35);will-change:transform}
.polaroid img{display:block;width:100%;height:100%;object-fit:cover}
.polaroid .cap{position:absolute;left:0;right:0;bottom:22px;text-align:center;font:800 34px/1 var(--sans);letter-spacing:.2em;color:#222;text-transform:uppercase}
.polaroid .cap i{font:500 italic 30px var(--serif);letter-spacing:0;text-transform:none;color:#555}
.strike{position:absolute;left:150px;width:780px;height:10px;background:#e53935;top:50%;transform-origin:0 50%;border-radius:5px;box-shadow:0 0 18px rgba(229,57,53,.7)}
.chip{display:inline-block;margin:22px 10px 0;padding:14px 28px;border:2px solid rgba(255,255,255,.85);border-radius:60px;font:800 32px/1 var(--sans);letter-spacing:.16em;color:#fff;background:rgba(0,0,0,.35)}
/* split */
.half{position:absolute;left:0;width:1080px;height:960px;overflow:hidden}
.half img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.half .lbl{position:absolute;left:60px;bottom:56px;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.8)}
.half .lbl b{display:block;font:800 92px/1 var(--serif)}
.half .lbl span{display:block;margin-top:12px;font:800 28px/1 var(--sans);letter-spacing:.3em;color:var(--gold)}
.vs{position:absolute;left:470px;top:890px;width:140px;height:140px;border-radius:50%;background:var(--gold);color:#111;font:900 50px/140px var(--sans);text-align:center;z-index:30;box-shadow:0 10px 40px rgba(0,0,0,.6)}
/* viewfinder */
.vf{position:absolute;inset:180px 90px 420px;z-index:710;pointer-events:none}
.vf i{position:absolute;width:110px;height:110px;border-color:#fff;border-style:solid;border-width:0}
.vf i:nth-child(1){left:0;top:0;border-left-width:8px;border-top-width:8px}
.vf i:nth-child(2){right:0;top:0;border-right-width:8px;border-top-width:8px}
.vf i:nth-child(3){left:0;bottom:0;border-left-width:8px;border-bottom-width:8px}
.vf i:nth-child(4){right:0;bottom:0;border-right-width:8px;border-bottom-width:8px}
.vf .rec{position:absolute;right:40px;top:40px;font:800 30px var(--sans);color:#fff;letter-spacing:.2em}
.vf .rec:before{content:'';display:inline-block;width:22px;height:22px;border-radius:50%;background:#e53935;margin-right:14px;vertical-align:-2px}
/* captions */
.cap-line{position:absolute;left:60px;right:60px;top:1380px;text-align:center;z-index:800;font:900 66px/1.18 var(--sans);color:#fff;text-transform:uppercase;letter-spacing:.01em;
  text-shadow:0 0 2px #000,0 4px 0 rgba(0,0,0,.55),0 8px 26px rgba(0,0,0,.75)}
.cap-line .wd{display:inline-block;margin:0 .14em;opacity:.38;transform-origin:50% 80%}
.cap-line .wd.acc{color:var(--accent)}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="%TOTAL%" data-width="1080" data-height="1920">
""".replace("%TOTAL%", f"{TOTAL}").replace("%FONTS%", (ROOT/"assets/fonts/fonts.css").read_text()))

# --- scenes
z = 10
for sc in S:
    z += 1
    st = max(0.0, sc["start"] - (XF if sc["start"] > 0 else 0))
    du = round(sc["end"] - st + 0.02, 3)
    sc["st"], sc["du"], sc["z"] = st, du, z
    cls = sc.get("cls", "")
    if sc["kind"] == "img":
        A(f'<img id="{sc["id"]}" class="clip layer {cls}" src="{sc["src"]}" style="object-position:{sc["pos"]};z-index:{z}" '
          f'data-start="{st:.3f}" data-duration="{du}" data-track-index="1" alt="" />')
    elif sc["kind"] == "vid":
        A(f'<video id="{sc["id"]}" class="clip layer {cls}" src="{sc["src"]}" style="z-index:{z}" muted playsinline preload="auto" '
          f'data-start="{st:.3f}" data-duration="{du}" data-media-start="{sc["mstart"]}" data-track-index="1"></video>')
    elif sc["kind"] == "split":
        A(f'<div id="{sc["id"]}" class="clip" style="z-index:{z};background:#000" data-start="{st:.3f}" data-duration="{du}" data-track-index="1">'
          '<div class="half" id="sTop" style="top:0"><img id="sTopImg" src="assets/photos/hachiko.jpg" style="object-position:80% 50%" alt=""/>'
          '<div class="lbl"><b>Hachiko</b><span>SHIBUYA · JEPUN</span></div></div>'
          '<div class="half" id="sBot" style="top:960px"><img id="sBotImg" src="assets/photos/statue1.jpg" style="object-position:50% 40%" alt=""/>'
          '<div class="lbl" style="bottom:auto;top:110px;left:auto;right:60px;text-align:right"><b>Bobby</b><span>EDINBURGH · SCOTLAND</span></div></div>'
          '<div class="vs" id="vs">VS</div></div>')

# --- overlay elements (direct children, timed)
def el(id, start, end, inner, cls="title", style="", z=None):
    zz = f"z-index:{z};" if z else ""
    if "title" in cls: style = "left:0;right:0;" + style
    A(f'<div id="{id}" class="clip {cls}" style="inset:auto;{zz}{style}" data-start="{start:.3f}" data-duration="{end-start:.3f}" data-track-index="2">{inner}</div>')

# HOOK: floating title + floating polaroids
el("hookTitle", 0.0, 6.9, '<div class="kicker">Kisah benar · Edinburgh</div><div class="big" style="margin-top:26px">Hachiko<br/>versi Scotland</div><span class="rule"></span>', style="top:250px")
el("polHachi", w(6) - 0.1, 6.95, '<div class="polaroid" style="position:relative;width:440px;height:560px"><img src="assets/photos/hachiko.jpg" style="object-position:80% 50%"/><div class="cap">Jepun</div></div>',
   cls="", style="left:70px;top:820px;", z=660)
el("polBobby", w(7) - 0.1, 6.95, '<div class="polaroid" style="position:relative;width:440px;height:560px"><img src="assets/photos/bobby_old.jpg"/><div class="cap">Scotland</div></div>',
   cls="", style="left:570px;top:760px;", z=661)
# s02 strike
el("stesen", 7.1, 10.0, '<div class="kicker">Bukan di</div><div class="mid" style="margin-top:18px;position:relative">Stesen<br/>Kereta Api<div class="strike" id="strk" style="left:120px;width:600px;top:46%"></div></div>', style="top:420px")
# s03 KUBUR slam
el("kubur", w(34) - 0.05, 12.62, '<div class="kicker" style="color:#ddd">tapi di kawasan</div><div class="big" style="font-size:210px;margin-top:20px;letter-spacing:.04em">KUBUR</div>', style="top:470px")
# s04 location tag
el("tagEd", w(45) - 0.1, 17.7, '<span class="pin"></span><div>Edinburgh<small>Scotland, United Kingdom</small></div>', cls="tag", style="top:300px")
# s05 Greyfriars Bobby title
el("gbTitle", w(49) - 0.05, 19.75, '<div class="kicker">Nama dia</div><div class="big" id="gbName" style="margin-top:24px">Greyfriars<br/>Bobby</div><span class="rule"></span>', cls="title band", style="top:290px")
# s06 skye polaroid
el("polSkye", 20.6, 24.7, '<div class="polaroid" style="position:relative;width:500px;height:470px"><img src="assets/photos/skye.jpg" style="object-position:40% 50%"/><div class="cap">Skye Terrier</div></div>',
   cls="", style="left:70px;top:170px;", z=660)
el("chip1800", w(56) - 0.1, 24.7, '<span class="chip">BAKA SKYE TERRIER</span><span class="chip">SEKITAR 1800-AN</span>', style="top:1180px")
# s07 old photo caption + name card
el("polOld", 24.8, 28.95, '<div class="polaroid" style="position:relative;width:620px;height:860px"><img src="assets/photos/bobby_old.jpg" style="filter:sepia(.4) contrast(1.1)"/><div class="cap"><i>gambar lama · dipercayai Bobby</i></div></div>', cls="", style="left:230px;top:430px;", z=660)
el("nameJG", w(72) - 0.1, 28.97, '<div class="kicker">Tuan Bobby</div><div class="mid" style="margin-top:18px">John Gray</div><span class="rule"></span>', style="top:300px")
el("polis", w(80) - 0.4, 32.3, '<div class="kicker">Anggota</div><div class="mid" style="margin-top:18px">Polis Edinburgh</div>', style="top:330px")
# s09 kirkyard tag + dip
el("tagGK", w(92) - 0.1, 37.9, '<span class="pin"></span><div>Greyfriars Kirkyard<small>Tanah perkuburan bersejarah</small></div>', cls="tag", style="top:300px")
el("rip", 33.0, 36.0, '<div class="ital">Sampailah satu hari…</div>', style="top:420px")
# s10
el("tahun", w(112) - 0.2, 46.0, '<div class="ital" style="font-size:78px">bertahun-tahun…</div>', style="top:420px")
# s11
el("setia", w(118), 51.05, '<div class="kicker">masih</div><div class="big" style="margin-top:18px">setia.</div>', style="top:330px")
# s13 two dogs
el("polL", 62.8, 68.7, '<div class="polaroid" style="position:relative;width:440px;height:560px"><img src="assets/photos/hachiko.jpg" style="object-position:80% 50%"/><div class="cap">Jepun</div></div>', cls="", style="left:70px;top:640px;", z=660)
el("polR", 62.8, 68.7, '<div class="polaroid" style="position:relative;width:440px;height:560px"><img src="assets/photos/statue1.jpg" style="object-position:50% 40%"/><div class="cap">Scotland</div></div>', cls="", style="left:570px;top:600px;", z=661)
el("duaTitle", 62.75, 68.7, '<div class="mid" style="font-size:76px">Dua anjing.<br/>Dua negara.</div><div class="ital" style="font-size:48px;margin-top:16px;color:var(--gold)">satu kisah yang menyentuh hati</div>', style="top:230px")
# s14
el("tagStatue", w(176) - 0.1, 72.2, '<span class="pin"></span><div>Patung Greyfriars Bobby<small>Edinburgh, Scotland</small></div>', cls="tag", style="top:300px")
# s15
el("singgah", w(189) - 0.5, 75.45, '<div class="kicker">Datang Scotland?</div><div class="mid" style="margin-top:18px">Jangan lupa<br/>singgah!</div>', style="top:300px")
# s16 viewfinder
el("vf", 75.5, 80.3, '<div class="vf" style="position:absolute;inset:0"><i></i><i></i><i></i><i></i><div class="rec">REC</div></div>', cls="", style="left:90px;top:200px;width:900px;height:1180px;", z=710)
# outro words
el("o1", w(213) - 0.1, w(214) - 0.05, '<div class="mid">Bangunan</div>', cls="title band", style="top:340px")
el("o2", w(214) - 0.05, w(217) - 0.05, '<div class="mid">Gunung</div>', cls="title band", style="top:340px")
el("o3", w(217) - 0.3, 85.6, '<div class="mid">Tempat cantik</div>', cls="title band", style="top:340px")
el("endCard", 85.7, TOTAL, '<div class="kicker">Inilah menariknya travel</div><div class="mid" style="margin-top:30px;font-size:80px">Kenal sejarah<br/>&amp; cerita<br/>sesebuah negara.</div><span class="rule"></span>', style="top:520px")

# --- captions
CAPS = chunks()
for ci, ch in enumerate(CAPS):
    a = WORDS[ch[0]]["start"] - 0.08
    nxt = WORDS[CAPS[ci + 1][0]]["start"] - 0.08 if ci + 1 < len(CAPS) else WORDS[ch[-1]]["end"] + 0.4
    b = min(nxt, WORDS[ch[-1]]["end"] + 0.6)
    spans = "".join(
        f'<span class="wd{" acc" if clean(WORDS[i]["text"]) in ACCENT else ""}" id="w{i}">{html.escape(clean(WORDS[i]["text"]))}</span>' for i in ch)
    A(f'<div id="c{ci}" class="clip cap-line" style="inset:auto;left:60px;right:60px;top:1380px" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="3">{spans}</div>')

# global overlays (span whole film)
A(f'<div id="grad" class="clip shade" data-start="0" data-duration="{TOTAL}"></div>')
A(f'<div id="vignette" class="clip shade" data-start="0" data-duration="{TOTAL}"></div>')
A(f'<div id="grain" class="clip" style="inset:auto" data-start="0" data-duration="{TOTAL}"></div>')
A(f'<div id="flash" class="clip" style="inset:0" data-start="0" data-duration="{TOTAL}"></div>')
A(f'<div id="black" class="clip" style="inset:0" data-start="0" data-duration="{TOTAL}"></div>')

# --- audio
A(f'<audio id="vo" src="assets/audio/vo_tight.wav" data-start="0" data-duration="{VO_END}" data-volume="1"></audio>')
A(f'<audio id="music" src="assets/audio/music.mp3" data-start="0" data-duration="{TOTAL}" data-volume="0.26" data-fade-in="0.8" data-fade-out="3.5"></audio>')
for k, (name, t, vol) in enumerate(SFX):
    t = max(0.0, t)
    d = min(SFX_LEN[name], TOTAL - t)
    A(f'<audio id="fx{k}" src="assets/sfx/{name}.mp3" data-start="{t:.3f}" data-duration="{d:.3f}" data-volume="{vol}"></audio>')

# ---------------------------------------------------------------- GSAP
J = []
J.append("const tl = gsap.timeline({ paused: true });")
J.append("const E='power3.out';")
# scenes: crossfade in + ken burns
for sc in S:
    sid, st, en = sc["id"], sc["st"], sc["end"]
    if sc["start"] > 0:
        J.append(f"tl.fromTo('#{sid}',{{opacity:0}},{{opacity:1,duration:{XF},ease:'sine.inOut'}},{st:.3f});")
    if sc["kind"] == "img" and "kb" in sc:
        s0, s1, x1, y1 = sc["kb"]
        J.append(f"tl.fromTo('#{sid}',{{scale:{s0},x:0,y:0}},{{scale:{s1},x:{x1},y:{y1},duration:{en-st:.3f},ease:'none'}},{st:.3f});")
    if sc["kind"] == "vid":
        J.append(f"tl.fromTo('#{sid}',{{scale:1.06}},{{scale:1.0,duration:{en-st:.3f},ease:'none'}},{st:.3f});")
# bw -> color on s11
J.append("tl.fromTo('#s11',{filter:'grayscale(1) brightness(.75) contrast(1.12)'},{filter:'grayscale(0) brightness(.85) contrast(1.08)',duration:4.6,ease:'sine.inOut'},46.1);")
# split screen
J.append("tl.fromTo('#sTop',{yPercent:-100},{yPercent:0,duration:.7,ease:'expo.out'},50.75);")
J.append("tl.fromTo('#sBot',{yPercent:100},{yPercent:0,duration:.7,ease:'expo.out'},50.85);")
J.append("tl.fromTo('#vs',{scale:0,rotation:-90},{scale:1,rotation:0,duration:.5,ease:'back.out(2)'},51.4);")
J.append("tl.fromTo('#sTopImg',{scale:1.05},{scale:1.18,duration:12,ease:'none'},50.75);")
J.append("tl.fromTo('#sBotImg',{scale:1.18},{scale:1.05,duration:12,ease:'none'},50.75);")
J.append(f"tl.to('#sBot',{{opacity:.35,duration:.4}},{w(138)-0.1:.3f});tl.to('#sBot',{{opacity:1,duration:.4}},{w(146)-0.1:.3f});tl.to('#sTop',{{opacity:.35,duration:.4}},{w(146)-0.1:.3f});tl.to('#sTop',{{opacity:1,duration:.4}},61.6);")
# generic title in/out
def title_in(id, t, dur_out_at=None, y=40):
    J.append(f"tl.fromTo('#{id}',{{opacity:0,y:{y},filter:'blur(10px)'}},{{opacity:1,y:0,filter:'blur(0px)',duration:.6,ease:E}},{t:.3f});")
    if dur_out_at:
        J.append(f"tl.to('#{id}',{{opacity:0,y:-20,duration:.35,ease:'power2.in'}},{dur_out_at:.3f});")
# hook floating
title_in("hookTitle", 0.15, 6.5)
J.append("tl.fromTo('#hookTitle .rule',{scaleX:0},{scaleX:1,duration:.8,ease:E},0.6);")
J.append("tl.to('#hookTitle',{y:'-=18',duration:1.4,ease:'sine.inOut',yoyo:true,repeat:3},0.8);")
for pid, t, rot, dx in (("polHachi", w(6) - 0.1, -7, -260), ("polBobby", w(7) - 0.1, 6, 260)):
    J.append(f"tl.fromTo('#{pid}',{{opacity:0,x:{dx},rotation:{rot*3},scale:.8}},{{opacity:1,x:0,rotation:{rot},scale:1,duration:.8,ease:'back.out(1.4)'}},{t:.3f});")
    J.append(f"tl.to('#{pid}',{{y:'-=26',rotation:'+={-rot/3:.1f}',duration:1.4,ease:'sine.inOut',yoyo:true,repeat:3}},{t+0.8:.3f});")
    J.append(f"tl.to('#{pid}',{{opacity:0,scale:.92,duration:.35}},6.55);")
# stesen strike
title_in("stesen", 7.15, 9.75)
J.append("tl.fromTo('#strk',{scaleX:0},{scaleX:1,duration:.35,ease:'power4.out'},9.25);")
# KUBUR slam
J.append(f"tl.fromTo('#kubur',{{opacity:0,scale:1.9}},{{opacity:1,scale:1,duration:.28,ease:'power4.out'}},{w(34)-0.05:.3f});")
J.append(f"tl.fromTo('#kubur',{{x:-14}},{{x:0,duration:.35,ease:'elastic.out(1,0.3)'}},{w(34)+0.2:.3f});")
J.append(f"tl.to('#kubur',{{opacity:0,duration:.3}},12.3);")
# tags
for tid, t, out in (("tagEd", w(45) - 0.1, 17.4), ("tagGK", w(92) - 0.1, 39.6), ("tagStatue", w(176) - 0.1, 71.95)):
    J.append(f"tl.fromTo('#{tid}',{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.55,ease:E}},{t:.3f});tl.to('#{tid}',{{opacity:0,x:-40,duration:.3}},{out:.3f});")
# GB title
J.append(f"tl.fromTo('#gbTitle',{{opacity:0}},{{opacity:1,duration:.3}},{w(49)-0.05:.3f});")
J.append(f"tl.fromTo('#gbName',{{scale:1.25,filter:'blur(14px)'}},{{scale:1,filter:'blur(0px)',duration:1.1,ease:'expo.out'}},{w(49)-0.05:.3f});")
J.append(f"tl.fromTo('#gbTitle .rule',{{scaleX:0}},{{scaleX:1,duration:.8,ease:E}},{w(49)+0.3:.3f});")
J.append("tl.to('#gbTitle',{opacity:0,duration:.3},19.45);")
# skye polaroid floating
J.append("tl.fromTo('#polSkye',{opacity:0,y:120,rotation:-10,scale:.85},{opacity:1,y:0,rotation:-3,scale:1,duration:.9,ease:'back.out(1.3)'},19.85);")
J.append("tl.to('#polSkye',{y:'-=22',rotation:'+=2.5',duration:1.15,ease:'sine.inOut',yoyo:true,repeat:2},20.75);")
J.append("tl.to('#polSkye',{opacity:0,y:-60,duration:.4},24.35);")
J.append(f"tl.fromTo('#chip1800 .chip',{{opacity:0,y:30}},{{opacity:1,y:0,duration:.45,stagger:.18,ease:E}},{w(56)-0.1:.3f});tl.to('#chip1800',{{opacity:0,duration:.3}},24.4);")
J.append("tl.fromTo('#polOld',{opacity:0,y:100,rotation:8,scale:.9},{opacity:1,y:0,rotation:2,scale:1,duration:.9,ease:'back.out(1.3)'},24.8);")
J.append("tl.to('#polOld',{y:'-=20',rotation:'-=2',duration:1.3,ease:'sine.inOut',yoyo:true,repeat:1},25.7);")
J.append("tl.to('#polOld',{opacity:0,duration:.35},28.55);")
title_in("nameJG", w(72) - 0.1, 28.62)
J.append(f"tl.fromTo('#nameJG .rule',{{scaleX:0}},{{scaleX:1,duration:.7,ease:E}},{w(72)+0.2:.3f});")
title_in("polis", w(80) - 0.4, 32.0)
title_in("rip", 33.0, 35.7)
title_in("tahun", w(112) - 0.2, 45.7)
title_in("setia", w(118), 50.7)
# two dogs
for pid, rot, dx in (("polL", -6, -300), ("polR", 6, 300)):
    J.append(f"tl.fromTo('#{pid}',{{opacity:0,x:{dx},rotation:{rot*3}}},{{opacity:1,x:0,rotation:{rot},duration:.9,ease:'back.out(1.3)'}},62.8);")
    J.append(f"tl.to('#{pid}',{{y:'-=24',rotation:'+={-rot/3:.1f}',duration:1.5,ease:'sine.inOut',yoyo:true,repeat:3}},63.7);")
    J.append(f"tl.to('#{pid}',{{opacity:0,duration:.35}},68.35);")
title_in("duaTitle", 62.85, 68.35)
title_in("singgah", w(189) - 0.5, 75.15)
J.append("tl.fromTo('#vf',{opacity:0,scale:1.12},{opacity:1,scale:1,duration:.45,ease:E},75.55);tl.to('#vf',{opacity:0,duration:.3},80.0);")
J.append("tl.to('#vf .rec',{opacity:.2,duration:.5,yoyo:true,repeat:7,ease:'steps(1)'},75.6);")
for oid, t in (("o1", w(213) - 0.1), ("o2", w(214) - 0.05), ("o3", w(217) - 0.05)):
    J.append(f"tl.fromTo('#{oid}',{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:.3,ease:'power3.out'}},{t:.3f});")
title_in("endCard", 85.45)
J.append("tl.fromTo('#endCard .rule',{scaleX:0},{scaleX:1,duration:1,ease:E},86.2);")
# flashes on impacts / shutter
J.append("tl.fromTo('#flash',{opacity:0},{opacity:0,duration:0.01},0);")
for t, a in ((0.0, .0), (w(34) - 0.02, .55), (w(49) - 0.02, .35), (w(194) - 0.02, .9)):
    if a:
        J.append(f"tl.fromTo('#flash',{{opacity:{a}}},{{opacity:0,duration:.45,ease:'power2.out'}},{t:.3f});")
# opening fade from black and ending fade to black
J.append("tl.fromTo('#black',{opacity:1},{opacity:0,duration:.6,ease:'sine.out'},0);")
J.append(f"tl.fromTo('#black',{{opacity:0}},{{opacity:1,duration:1.4,ease:'sine.in'}},{TOTAL-1.5:.3f});")
# dip to black for death beat
J.append("tl.to('#black',{opacity:.85,duration:.25},32.0);tl.to('#black',{opacity:0,duration:.6},32.35);")
# grain jitter (deterministic stepped motion)
J.append(f"tl.fromTo('#grain',{{x:0,y:0}},{{x:256,y:192,duration:{TOTAL},ease:'steps({int(TOTAL*12)})'}},0);")
# camera micro-shake on KUBUR
J.append(f"tl.fromTo('#s03',{{y:0}},{{y:12,duration:.05,yoyo:true,repeat:5,ease:'none'}},{w(34):.3f});")
# captions karaoke
for ci, ch in enumerate(CAPS):
    a = WORDS[ch[0]]["start"] - 0.08
    J.append(f"tl.fromTo('#c{ci}',{{y:18,opacity:0}},{{y:0,opacity:1,duration:.18,ease:'power2.out'}},{a:.3f});")
    for i in ch:
        J.append(f"tl.fromTo('#w{i}',{{opacity:.38,scale:1}},{{opacity:1,scale:1.08,duration:.08,ease:'power1.out'}},{WORDS[i]['start']:.3f});"
                 f"tl.to('#w{i}',{{scale:1,duration:.15}},{WORDS[i]['start']+0.1:.3f});")
J.append("window.__timelines = window.__timelines || {};")
J.append('window.__timelines["main"] = tl;')
J.append("tl.seek(0);")

A("</div>")
stmts = []
for line in J:
    stmts += [x if x.startswith("tl.") or not x.strip() else x for x in re.split(r";(?=tl\.)", line)]
pat = re.compile(r"^tl\.fromTo\('([^']+)',(\{.*?\}),\{(.*)\},([\d.]+)\);?$")
first = {}
for k, st in enumerate(stmts):
    m = pat.match(st)
    if m:
        tg, pos = m.group(1), float(m.group(4))
        if tg not in first or pos < first[tg][1]: first[tg] = (k, pos)
for k, st in enumerate(stmts):
    m = pat.match(st)
    if m and first[m.group(1)][0] != k:
        stmts[k] = f"tl.fromTo('{m.group(1)}',{m.group(2)},{{{m.group(3)},immediateRender:false}},{m.group(4)});"
    elif st and not st.endswith(";"):
        stmts[k] = st + ";"
A("<script>\n" + "\n".join(stmts) + "\n</script>")
A("</body>\n</html>\n")
(ROOT / "index.html").write_text("\n".join(h))
print("wrote index.html", len(S), "scenes", len(CAPS), "caption chunks", len(SFX), "sfx")
