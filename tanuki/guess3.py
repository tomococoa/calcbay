"""Tanuki Tops – "3-choice guess" Short (1080x1920, ~10 s, finished mp4 with generated sound).
  python3 tanuki/guess3.py en|ja <outdir> <id> [<id> ...]     -> <outdir>/<id>-<lang>.mp4 + .json (title, description, caption)
  python3 tanuki/guess3.py en|ja <outdir> <id> --at 0,2,4,9   -> still frames only (check before posting)
Why (numbers of 2026-12-23): 85% of YouTube viewers and nearly all TikTok viewers left in the first second of the Top 10 list
format, while the ones who stayed watched 70-90%. So the question, the three pictures and the running timer are all there
in frame 0, and the answer comes at 2.8 s. English = YouTube. Japanese = TikTok (61-89% of its viewers are in Japan).
Photos: photos/ (CC0 / PD / CC BY only, credited on screen and in the text). Numbers: World Bank WDI (CC BY 4.0).
"""
import json, os, subprocess, sys, wave, zlib
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import spec as S
from guess_topics import TOPICS, JA

W, H, FPS = 1080, 1920, 30
A, GROW, ROW0, ROWD, DUR = 2.8, 3.45, 4.3, 0.5, 9.8      # answer, winner grows, first list row, gap between rows, length
X0, X1, Y0, Y1, GAP = 40, 1040, 480, 1520, 16
YEL, GRN = (255, 214, 10), (34, 211, 138)
EN_FONT = os.path.join(HERE, "..", "stickman", "fonts", "InterDisplay-Black.otf")
JA_FONTS = ["/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", "C:/Windows/Fonts/YuGothB.ttc", "C:/Windows/Fonts/meiryob.ttc"]
_f = {}

def font(size, lang):
    if (size, lang) not in _f:
        p = EN_FONT if lang == "en" else next((p for p in JA_FONTS if os.path.exists(p)), None)
        if not p: raise SystemExit("no Japanese font: apt-get install fonts-noto-cjk")
        _f[(size, lang)] = ImageFont.truetype(p, size)
    return _f[(size, lang)]

def ease(v): v = max(0.0, min(1.0, v)); return 1 - (1 - v) ** 3
def fit(d, s, size, lang, maxw):
    while size > 24 and d.textlength(s, font=font(size, lang)) > maxw: size -= 2
    return font(size, lang)
def put(d, xy, s, f, fill, anchor="lm", sw=5, sc=(0, 0, 0, 210)): d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=sc)

def question(d, q, lang):
    """2 lines at most; *starred* part in yellow; "|" forces the line break (Japanese)."""
    if "|" in q:
        size = 100
        while True:
            f = font(size, lang); lines, on = [], False
            for ln in q.split("|"):
                cur = []
                for part in ln.split("*"):
                    if part: cur.append((part, on))
                    on = not on
                on = not on; lines.append(cur)
            if all(sum(d.textlength(u[0], font=f) for u in l) <= 1000 for l in lines): return lines, f, size
            size -= 4
    seg, on = [], False
    for part in q.split("*"):
        if part: seg.append((part, on))
        on = not on
    if lang == "en": units = [(w + " ", o) for s, o in seg for w in s.split()]
    else: units = [(s, o) for s, o in seg]
    size = 104 if lang == "en" else 100
    while True:
        f = font(size, lang); lines, cur, cw = [], [], 0
        for u in units:
            w = d.textlength(u[0], font=f)
            if cur and cw + w > 1000: lines.append(cur); cur, cw = [], 0
            cur.append(u); cw += w
        lines.append(cur)
        if len(lines) <= 2 and all(sum(d.textlength(u[0], font=f) for u in l) <= 1010 for l in lines): break
        size -= 4
    return lines, f, size

def cover(im, w, h, z=1.0):
    r = max(w / im.width, h / im.height) * z; cw, ch = w / r, h / r
    x, y = (im.width - cw) / 2, (im.height - ch) / 2
    return im.resize((int(w), int(h)), Image.BILINEAR, box=(x, y, x + cw, y + ch))

def data(t):
    d = json.load(open(os.path.join(S.WB, t["ind"] + ".json"))); cc = json.load(open(os.path.join(S.WB, "_countries.json")))
    pop = {r["iso3"]: r["value"] for r in json.load(open(os.path.join(S.WB, "SP.POP.TOTL.json")))["rows"]}
    maxy = max(r["year"] for r in d["rows"])
    if maxy < 2023: raise SystemExit(t["id"] + ": data too old")
    rows = [r for r in d["rows"] if r["year"] >= maxy - 2 and r["iso3"] in cc and pop.get(r["iso3"], 0) >= t["min_pop"]]
    rows.sort(key=lambda r: r["value"], reverse=t["order"] == "desc")
    out = [dict(rank=i + 1, name=S.RENAME.get(r["country"], r["country"]), v=r["value"], year=r["year"]) for i, r in enumerate(rows)]
    by = {r["name"]: r for r in out}
    if out[0]["name"] not in t["choices"]: raise SystemExit(f"{t['id']}: #1 is {out[0]['name']}, not one of the choices")
    for c in t["choices"]:
        if c not in by: raise SystemExit(f"{t['id']}: no data for {c}")
    return d["name"], out, by

def render(t, lang, outdir, at=None):
    L = t[lang]; ind_name, rows, by = data(t); unit = t.get("unit_ja", t["unit"]) if lang == "ja" else t["unit"]
    nm = (lambda n: JA[n]) if lang == "ja" else (lambda n: n)
    val = lambda v: f"{v:.3f}{unit}" if t["fmt"] == "dec3" else S.fmt(v, t["fmt"], unit)
    extra = [by[c] for c in t["choices"] if by[c]["rank"] > 5]
    listed = rows[1:5 - min(len(extra), 2)] + sorted(extra, key=lambda r: r["rank"])[:2]   # #2.. plus the wrong choices
    if val(rows[0]["v"]) == val(rows[1]["v"]): raise SystemExit(t["id"] + ": #1 and #2 look the same")
    credits = json.load(open(os.path.join(S.PHOTOS, "credits.json"))); ph = []
    for c in t["choices"]:
        k = credits[c]
        if not S.license_ok(k["license"]) or t["id"] in k.get("skip_topics", []): raise SystemExit(c + ": photo not usable")
        ph.append(ImageEnhance.Color(Image.open(os.path.join(S.PHOTOS, k["file"])).convert("RGB")).enhance(1.15))
    win = t["choices"].index(rows[0]["name"]); ch = (Y1 - Y0 - 2 * GAP) / 3
    bg = Image.new("RGB", (W, H)); g = np.linspace(0, 1, H)[:, None, None]
    bg = Image.fromarray(np.uint8((np.array((22, 30, 64)) * (1 - g) + np.array((6, 8, 18)) * g) * np.ones((1, W, 1))))
    d0 = ImageDraw.Draw(bg, "RGBA"); lines, qf, qs = question(d0, L["q"], lang); lh = int(qs * 1.16); y = 265 - (len(lines) - 1) * lh / 2
    for l in lines:
        ws = [d0.textlength(u[0], font=qf) for u in l]; x = W / 2 - (sum(ws) - (d0.textlength(" ", font=qf) if lang == "en" else 0)) / 2
        for u, w_ in zip(l, ws): put(d0, (x, y), u[0].rstrip() if lang == "en" else u[0], qf, YEL if u[1] else (255, 255, 255), sw=6); x += w_
        y += lh
    ytxt = sorted({r["year"] for r in [rows[0]] + listed}); ytxt = str(ytxt[-1]) if len(ytxt) == 1 else f"{ytxt[0]}–{ytxt[-1]}"
    put(d0, (W / 2, 1560), L["sub"], fit(d0, L["sub"], 32, lang, 880), (205, 214, 235), "mm", 3)
    src = ("Source: World Bank WDI " if lang == "en" else "出典: 世界銀行 WDI ") + ytxt + " (CC BY 4.0)"
    put(d0, (W / 2, 1604), src, font(26, lang), (150, 162, 190), "mm", 2)
    rr = lambda w, h: _mask(int(w), int(h))

    def card(im, i, x, y, w, h, z, bright):
        p = cover(ph[i], w, h, z)
        if bright != 1: p = ImageEnhance.Brightness(p).enhance(bright)
        im.paste(p, (int(x), int(y)), rr(w, h))

    def frame(tm):
        im = bg.copy(); d = ImageDraw.Draw(im, "RGBA")
        if tm < A:   # timer runs from frame 0
            k = 1 - tm / A
            d.rounded_rectangle((X0, 430, X1, 456), 13, fill=(255, 255, 255, 50)); d.rounded_rectangle((X0, 430, X0 + max(26, (X1 - X0) * k), 456), 13, fill=YEL + (255,) if k > 0.35 else (255, 92, 92, 255))
        gk = ease((tm - GROW) / 0.45); order = [i for i in range(3) if i != win] + [win]
        for i in order:
            y = Y0 + i * (ch + GAP); x, w, h = X0, X1 - X0, ch; z = 1.04 + 0.035 * tm; br = 0.92
            if tm >= A and i != win:
                if gk >= 1: continue
                br = 0.92 - 0.62 * ease((tm - A) / 0.25)
            if i == win and gk > 0: y, h = y + (Y0 - y) * gk, ch + (Y1 - Y0 - ch) * gk
            if i == win and A <= tm < GROW: s = 14 * np.sin(np.pi * min(1, (tm - A) / 0.4)); x, y, w, h = x - s, y - s, w + 2 * s, h + 2 * s
            card(im, i, x, y, w, h, z, br); d = ImageDraw.Draw(im, "RGBA")
            c = t["choices"][i]
            if i == win and tm >= A: d.rounded_rectangle((x, y, x + w, y + h), 34, outline=GRN + (255,), width=10)
            if i == win and gk > 0: d.rounded_rectangle((x, y, x + w, y + h), 34, fill=(0, 0, 0, int(105 * gk)))
            if not (i == win and gk > 0.3):
                a = 255 if not (tm >= A and i != win) else 120; cy = y + h / 2
                d.ellipse((x + 34, cy - 66, x + 166, cy + 66), fill=(GRN if i == win and tm >= A else YEL) + (a,))
                d.text((x + 100, cy), "ABC"[i], font=font(92, "en"), fill=(15, 20, 35, a), anchor="mm")
                put(d, (x + 200, cy), nm(c), fit(d, nm(c), 112, lang, 700), (255, 255, 255, a), sw=8)
            k = credits[c]; cr = f"Photo: {k['author']}, {k['license']}, Wikimedia Commons"
            put(d, (x + 30, y + h - 26), cr, fit(d, cr, 22, "en" if cr.isascii() else lang, 860), (255, 255, 255, 190), sw=2)
        if gk > 0.3:
            a = int(255 * ease((tm - GROW - 0.15) / 0.3)); n1 = nm(rows[0]["name"])
            put(d, (W / 2, Y0 + 95), "#1 " + n1 if lang == "en" else "1位 " + n1, fit(d, "#1 " + n1 + "  ", 118, lang, 900), (255, 255, 255, a), "mm", 8)
            v = rows[0]["v"]; vv = v * ease((tm - GROW - 0.15) / 0.8) if t["fmt"] in ("int", "usd", "dec1") and v > 20 else v
            put(d, (W / 2, Y0 + 265), val(v) if tm > GROW + 1 else val(vv), fit(d, val(v), 176, "en" if val(v).isascii() or "²" in val(v) else lang, 900), YEL + (a,), "mm", 9)
            for j, r in enumerate(listed):
                k = ease((tm - ROW0 - j * ROWD) / 0.3)
                if k <= 0: continue
                yy = Y0 + 380 + j * 126; xx = X0 + 40 + (1 - k) * 120; mine = r["name"] in t["choices"]; al = int(255 * k)
                d.rounded_rectangle((xx, yy, xx + 920, yy + 112), 26, fill=(12, 16, 32, int(205 * k)), outline=YEL + (al,) if mine else None, width=5)
                put(d, (xx + 30, yy + 56), f"#{r['rank']}" if lang == "en" else f"{r['rank']}位", fit(d, "#188", 54, lang, 130), (170, 182, 210, al), sw=0)
                vs = val(r["v"]); vf = fit(d, vs, 62, lang, 300); vw = d.textlength(vs, font=vf)
                put(d, (xx + 170, yy + 56), nm(r["name"]), fit(d, nm(r["name"]), 58, lang, 690 - vw), (255, 255, 255, al), sw=0)
                put(d, (xx + 890, yy + 56), vs, vf, YEL + (al,), "rm", 0)
        e = ease((tm - 7.0) / 0.35)
        if e > 0:
            s = "Which did you pick: A, B or C?" if lang == "en" else "A・B・C、どれを選んだ?"
            d.rounded_rectangle((X0 + 60, 1374, X1 - 60, 1474), 50, fill=YEL + (int(255 * e),)); d.text((W / 2, 1424), s, font=fit(d, s, 52, lang, 800), fill=(15, 20, 35, int(255 * e)), anchor="mm")
        return im

    base = os.path.join(outdir, f"{t['id']}-{lang}")
    if at is not None:
        for tm in at: frame(tm).save(f"{base}-{tm:g}.png")
        return
    wav = base + ".wav"; sound(wav, zlib.crc32(t["id"].encode()))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", base + ".mp4"], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close()
    if p.wait(): raise SystemExit("ffmpeg failed")
    os.remove(wav); json.dump(meta(t, lang, rows, listed, ind_name, val, nm, ytxt, credits), open(base + ".json", "w"), ensure_ascii=False, indent=1); print("ok", base + ".mp4")

_m = {}
def _mask(w, h):
    if (w, h) not in _m:
        if len(_m) > 60: _m.clear()
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=255); _m[(w, h)] = m
    return _m[(w, h)]

def meta(t, lang, rows, listed, ind_name, val, nm, ytxt, credits):
    cs = t["choices"]; long, short = [], []
    for c in cs:
        k = credits[c]; long.append(f"{c}: “{k['title'].rsplit('.', 1)[0]}” by {k['author']}, {k['license']} – {k['source']}"); short.append(f"{nm(c)} – {k['author']}, {k['license']}")
    L = t[lang]; top = [] if lang == "ja" else [f"#{r['rank']} {nm(r['name'])} – {val(r['v'])}" for r in rows[:10]]
    if lang == "en":
        desc = "\n".join([f"{L['title']}", "Pick A, B or C before the timer runs out, then tell us in the comments 🦝", "", f"Top 10 ({L['sub']}):"] + top + ["",
            f"Data: World Bank, World Development Indicators – “{ind_name}”, licensed CC BY 4.0 (data.worldbank.org). Latest available year per country ({ytxt}); figures rounded.", "",
            "Photos via Wikimedia Commons (cropped, color adjusted, text added):"] + long + ["", f"🧮 Free everyday calculators: {S.SITE}", "", "#shorts #quiz #geography #funfacts"])
        return dict(id=t["id"], lang=lang, title=(L["title"] + " #shorts")[:100], description=desc,
                    caption=f"{L['title']} Pick before the timer ends! Data: World Bank {ytxt}. #quiz #geography #funfacts #didyouknow #guess Photos (Wikimedia Commons): " + "; ".join(short))
    return dict(id=t["id"], lang=lang, title=L["title"], description="",
                caption=f"{L['title']} 3秒で選んで、どれにしたかコメントで教えて🦝 データ:世界銀行 {ytxt} {L['tags']} 写真(Wikimedia Commons): " + "; ".join(short))

def sound(path, seed):
    """Everything is generated here: ticking clock, riser, answer chime, soft beat. No third-party audio."""
    sr = 44100; t = np.arange(int(sr * DUR)) / sr; o = np.zeros_like(t); rng = np.random.default_rng(seed)
    def add(at, y): a = int(at * sr); n = min(len(y), len(o) - a); o[a:a + n] += y[:n] if n > 0 else 0
    tt = np.arange(int(.09 * sr)) / sr
    for i in range(int(A / 0.4)): add(i * 0.4, np.sin(2 * np.pi * (1250 if i % 2 else 950) * tt) * np.exp(-tt * 70) * 0.5)
    r = np.arange(int(A * sr)) / sr; add(0, np.sin(2 * np.pi * (180 * r + 70 * r * r)) * (r / A) ** 2 * 0.10)
    c = np.arange(int(1.6 * sr)) / sr
    for j, f in enumerate((523.25, 659.25, 783.99, 1046.5)): add(A + j * 0.06, np.sin(2 * np.pi * f * c) * np.exp(-c * 3.2) * 0.24)
    roots = [130.81, 98.0, 110.0, 87.31]; rng.shuffle(roots); b = 0.5; k = 0; x = A + 0.5
    while x < DUR - 0.3:
        q = np.arange(int(.2 * sr)) / sr
        if k % 2 == 0: add(x, np.sin(2 * np.pi * (52 + 80 * np.exp(-q * 30)) * q) * np.exp(-q * 13) * 0.42)
        h = np.arange(int(.03 * sr)) / sr; add(x + b / 2, rng.normal(0, 1, len(h)) * np.exp(-h * 160) * 0.07)
        s = np.arange(int(.45 * sr)) / sr; f = roots[(k // 4) % 4] * (2, 3, 4, 3)[k % 4]; add(x, np.sin(2 * np.pi * f * s) * np.exp(-s * 6) * 0.17); x += b; k += 1
    for j in range(4): p = np.arange(int(.12 * sr)) / sr; add(ROW0 + j * ROWD, np.sin(2 * np.pi * (520 + 90 * j) * p) * np.exp(-p * 30) * 0.22)
    o *= np.minimum(1, (DUR - t) / 0.25); v = np.int16(np.clip(o / np.abs(o).max() * 0.85, -1, 1) * 32767)
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(v.tobytes())

if __name__ == "__main__":
    lang, outdir, a = sys.argv[1], sys.argv[2], sys.argv[3:]; at = None
    if "--at" in a: i = a.index("--at"); at = [float(v) for v in a[i + 1].split(",")]; a = a[:i]
    os.makedirs(outdir, exist_ok=True)
    for x in a: render(next(t for t in TOPICS if t["id"] == x), lang, outdir, at)
