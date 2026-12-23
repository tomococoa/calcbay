"""CalcBay Data – Short renderer. Default output is the map format (mapclimb.py); specs with layout="bars" use the old list below.
Usage: python3 shorts/make.py --all | <id> [<id> ...]   -> shorts/out/<id>.mp4 + shorts/out/<id>.json (title/description/tags)
Data: shorts/data/wb/<indicator>.json (refreshed monthly by .github/workflows/shorts-fetch.yml).
"""
import json, math, os, subprocess, sys, statistics, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from specs import SPECS

W, H, FPS = 1080, 1920, 30
F_BLACK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
F_BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
F_REG = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
F_EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
SITE = "https://calcbaytools.com/"
BG1, BG2 = (14, 20, 38), (28, 36, 70)
ACC = (255, 196, 61)          # gold for #1
BAR = [(72, 149, 239), (86, 204, 157), (171, 122, 255), (255, 128, 102)]
T_INTRO, T_STEP, T_HOLD1, T_OUT = 1.3, 1.75, 1.0, 3.6
N = 10
_font = {}
def font(p, s):
    if (p, s) not in _font: _font[(p, s)] = ImageFont.truetype(p, s)
    return _font[(p, s)]

# ---------- data ----------
def load(spec):
    d = json.load(open(f"{HERE}/data/wb/{spec['ind']}.json"))
    cc = json.load(open(f"{HERE}/data/wb/_countries.json"))
    pop = {r["iso3"]: r["value"] for r in json.load(open(f"{HERE}/data/wb/SP.POP.TOTL.json"))["rows"]}
    maxy = max(r["year"] for r in d["rows"])
    rows = [r for r in d["rows"] if r["year"] >= maxy - 2 and pop.get(r["iso3"], 0) >= spec.get("min_pop", 0)]
    rows.sort(key=lambda r: r["value"], reverse=spec["order"] == "desc")
    for i, r in enumerate(rows):
        r["rank"] = i + 1; r["iso2"] = cc[r["iso3"]]["iso2"]; r["name"] = short_name(r["country"])
    top = rows[:N]
    years = sorted({r["year"] for r in top})
    us = next((r for r in rows if r["iso3"] == "USA"), None)
    med = statistics.median(r["value"] for r in rows)
    return dict(top=top, us=us, total=len(rows), median=med, years=years, fetched=d["fetched"], name=d["name"])

RENAME = {"Korea, Rep.": "South Korea", "Korea, Dem. People's Rep.": "North Korea", "Russian Federation": "Russia",
 "Iran, Islamic Rep.": "Iran", "Egypt, Arab Rep.": "Egypt", "Hong Kong SAR, China": "Hong Kong", "Macao SAR, China": "Macao",
 "Venezuela, RB": "Venezuela", "Yemen, Rep.": "Yemen", "Congo, Dem. Rep.": "DR Congo", "Congo, Rep.": "Congo",
 "Gambia, The": "Gambia", "Lao PDR": "Laos", "Kyrgyz Republic": "Kyrgyzstan", "Slovak Republic": "Slovakia",
 "Turkiye": "Türkiye", "Syrian Arab Republic": "Syria", "Viet Nam": "Vietnam", "Bahamas, The": "Bahamas",
 "Micronesia, Fed. Sts.": "Micronesia", "West Bank and Gaza": "Palestine", "Central African Republic": "Central African Rep.",
 "United Arab Emirates": "UAE", "Bosnia and Herzegovina": "Bosnia & Herz.", "Trinidad and Tobago": "Trinidad & Tobago",
 "Puerto Rico (US)": "Puerto Rico", "Cote d'Ivoire": "Côte d'Ivoire", "Sao Tome and Principe": "São Tomé & Príncipe", "Somalia, Fed. Rep.": "Somalia"}
def short_name(n): return RENAME.get(n, n)

def fmt(v, kind, unit=""):
    if kind == "usd": s = f"${v:,.0f}"
    elif kind == "usd_big": s = "$" + big(v)
    elif kind == "pct": s = f"{v:.1f}%"
    elif kind == "years": s = f"{v:.1f} yrs"
    elif kind == "dec1": s = f"{v:.1f}"
    elif kind == "dec2": s = f"{v:.2f}"
    elif kind == "int": s = f"{v:,.0f}"
    elif kind == "big": s = big(v)
    else: s = f"{v:g}"
    return s + unit
def big(v):
    for d, s in ((1e12, "T"), (1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(v) >= d: return f"{v/d:.2f}{s}" if v/d < 10 else f"{v/d:.1f}{s}" if v/d < 100 else f"{v/d:.0f}{s}"
    return f"{v:,.0f}"

# ---------- drawing ----------
_flag = {}
def flag(iso2, size=58):
    if (iso2, size) in _flag: return _flag[(iso2, size)]
    im = Image.new("RGBA", (160, 136), (0, 0, 0, 0))
    ch = "".join(chr(0x1F1E6 + ord(c) - 65) for c in iso2.upper()) if len(iso2) == 2 and iso2.isalpha() else "🏳"
    ImageDraw.Draw(im).text((0, 0), ch, font=font(F_EMOJI, 109), embedded_color=True)
    bb = im.getbbox() or (0, 0, 1, 1); im = im.crop(bb)
    im = im.resize((int(im.width * size / im.height), size), Image.LANCZOS)
    _flag[(iso2, size)] = im; return im

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def bg():
    g = np.linspace(0, 1, H)[:, None]
    arr = (np.array(BG1) * (1 - g) + np.array(BG2) * g)[:, None, :].repeat(W, 1)
    return Image.fromarray(arr.astype(np.uint8)[:, :, 0, :] if arr.ndim == 4 else arr.astype(np.uint8))

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3

ROW_Y0, ROW_H, X0, X1 = 520, 92, 50, 905   # keep clear of Shorts right-side buttons and bottom caption

def render(spec, D, out_mp4):
    base = Image.new("RGB", (W, H)); base.paste(Image.fromarray(np.uint8(
        np.array(BG1) + (np.array(BG2) - np.array(BG1)) * np.linspace(0, 1, H)[:, None, None] * np.ones((1, W, 1)))))
    d0 = ImageDraw.Draw(base)
    d0.text((X0, 70), "CALCBAY DATA", font=font(F_BOLD, 34), fill=(140, 160, 210))
    d0.text((X0 + d0.textlength("CALCBAY DATA  ", font=font(F_BOLD, 34)), 70), "· World in numbers", font=font(F_REG, 34), fill=(110, 125, 170))
    tf = font(F_BLACK, 76)
    lines = wrap(d0, f"Top 10: {spec['title']}", tf, W - 2 * X0)
    y = 140
    for ln in lines: d0.text((X0, y), ln, font=tf, fill=(255, 255, 255)); y += 88
    yr = D["years"]; ytxt = str(yr[-1]) if len(yr) == 1 else f"{yr[0]}–{yr[-1]}"
    sub = (spec.get("sub", "") + " · " if spec.get("sub") else "") + f"data year {ytxt}"
    d0.text((X0, y + 8), sub, font=font(F_REG, 34), fill=(170, 185, 220))
    d0.text((X0, y + 52), "Source: World Bank WDI (CC BY 4.0)", font=font(F_REG, 28), fill=(110, 125, 170))
    top = D["top"]; vmax = max(abs(r["value"]) for r in top) or 1
    n_frames = int((T_INTRO + N * T_STEP + T_HOLD1 + T_OUT) * FPS)
    reveal_t = [T_INTRO + i * T_STEP for i in range(N)]   # i=0 reveals rank 10
    foot_t = reveal_t[-1] + T_HOLD1
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", out_mp4 + ".wav", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-shortest",
                          "-movflags", "+faststart", out_mp4], stdin=subprocess.PIPE)
    nf, vf, rf = font(F_BOLD, 40), font(F_BLACK, 40), font(F_BLACK, 34)
    for fi in range(n_frames):
        t = fi / FPS; im = base.copy(); d = ImageDraw.Draw(im, "RGBA")
        if t < T_INTRO + 0.2:  # intro teaser
            a = int(255 * min(1, t / 0.3) * (1 - ease((t - T_INTRO + 0.2) / 0.4) if t > T_INTRO - 0.2 else 1))
            msg = "Guess #1 before it shows up"
            d.text(((W - d.textlength(msg, font=font(F_BOLD, 46))) / 2, 1000), msg, font=font(F_BOLD, 46), fill=(255, 255, 255, max(0, a)))
        for i, rt in enumerate(reveal_t):
            if t < rt: break
            r = top[N - 1 - i]; k = ease((t - rt) / 0.45); rank = r["rank"]
            yy = ROW_Y0 + (rank - 1) * ROW_H
            slide = int((1 - k) * 80)
            frac = 0.12 + 0.88 * abs(r["value"]) / vmax
            col = ACC if rank == 1 else BAR[rank % len(BAR)]
            full = X1 - X0 - 70
            bw = int(full * frac * ease((t - rt) / 0.8))
            alpha = int(235 * k)
            d.rounded_rectangle((X0 + 70 + slide, yy + 8, X0 + 70 + slide + full, yy + ROW_H - 8), radius=18, fill=col + (int(70 * k),))
            d.rounded_rectangle((X0 + 70 + slide, yy + 8, X0 + 70 + slide + max(bw, 24), yy + ROW_H - 8), radius=18, fill=col + (alpha,))
            rc = ACC if rank == 1 else (255, 255, 255)
            d.text((X0 + slide, yy + 22), f"{rank}", font=rf, fill=rc + (int(255 * k),))
            fl = flag(r["iso2"], 52); im.paste(fl, (X0 + 88 + slide, yy + 20), fl) if k > 0.3 else None
            tx = X0 + 88 + fl.width + 16 + slide
            name = r["name"]; tc = (255, 255, 255); sc = (10, 14, 28, int(200 * k))
            val = fmt(r["value"] * min(1, ease((t - rt) / 0.8)) if spec["fmt"] not in ("dec2",) else r["value"], spec["fmt"], spec.get("unit", ""))
            val_final = fmt(r["value"], spec["fmt"], spec.get("unit", ""))
            vw = d.textlength(val_final, font=vf)
            while d.textlength(name, font=nf) > X1 - 24 - vw - tx - 20 and len(name) > 4: name = name[:-2].rstrip() + "…" if not name.endswith("…") else name[:-2] + "…"
            d.text((tx, yy + 24), name, font=nf, fill=tc + (int(255 * k),), stroke_width=3, stroke_fill=sc)
            d.text((X1 - 24 - vw + slide, yy + 24), val, font=vf, fill=tc + (int(255 * k),), stroke_width=3, stroke_fill=sc)
            if rank == 1 and t > rt:  # glow pulse on #1
                g = int(120 * max(0, 1 - (t - rt) / 1.2))
                if g: d.rounded_rectangle((X0 - 10, yy, X1 + 10, yy + ROW_H), radius=22, outline=ACC + (g,), width=6)
        if t >= foot_t:
            k = ease((t - foot_t) / 0.5); fy = ROW_Y0 + N * ROW_H + 30 + int((1 - k) * 40); a = int(255 * k)
            us = D["us"]
            if us and us["rank"] > N:
                fl = flag("US", 44); im.paste(fl, (X0, fy + 4), fl)
                d.text((X0 + fl.width + 14, fy), f"United States: #{us['rank']} of {D['total']} · {fmt(us['value'], spec['fmt'], spec.get('unit',''))}",
                       font=font(F_BOLD, 40), fill=(255, 255, 255, a)); fy += 64
            d.text((X0, fy), f"World median: {fmt(D['median'], spec['fmt'], spec.get('unit',''))}", font=font(F_REG, 38), fill=(170, 185, 220, a))
            fy += 70
            if t >= foot_t + 1.0:
                k2 = ease((t - foot_t - 1.0) / 0.5)
                d.text((X0, fy), "Free calculators → link in description", font=font(F_BOLD, 38), fill=ACC + (int(255 * k2),))
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    return reveal_t, foot_t, n_frames / FPS

# ---------- audio (procedurally generated, no third-party music) ----------
def audio(path, reveal_t, foot_t, dur, seed):
    sr = 44100; t = np.arange(int(sr * dur)) / sr; rng = np.random.default_rng(seed)
    roots = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 246.94, 293.66], [164.81, 207.65, 246.94]]
    rng.shuffle(roots); seg = 2 * 60 / 96 * 4 / 2
    pad = np.zeros_like(t)
    for i, ch in enumerate(roots * 20):
        a, b = int(i * seg * sr), int((i + 1) * seg * sr)
        if a >= len(t): break
        tt = t[a:b] - t[a]; env = np.minimum(1, tt / 0.4) * np.minimum(1, (seg - tt) / 0.4)
        pad[a:b] += sum(np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt) for f in ch) * env * 0.05
    beat = 60 / 96
    for bt in np.arange(0, dur, beat / 2):  # soft hi-hat
        a = int(bt * sr); n = int(0.04 * sr)
        if a + n < len(t): pad[a:a + n] += rng.normal(0, 1, n) * np.exp(-np.arange(n) / (0.008 * sr)) * 0.025
    for i, rt in enumerate(reveal_t):  # pluck per reveal, rising pitch
        f = 440 * 2 ** (i / 12); a = int(rt * sr); n = int(0.35 * sr); tt = np.arange(n) / sr
        if a + n < len(t): pad[a:a + n] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 9) * (0.22 if i < N - 1 else 0.35)
    a = int(reveal_t[-1] * sr); n = int(1.2 * sr); tt = np.arange(n) / sr
    pad[a:a + n] += sum(np.sin(2 * np.pi * f * tt) for f in (523.25, 659.25, 783.99)) * np.exp(-tt * 2.5) * 0.12
    fade = np.minimum(1, (dur - t) / 0.6); pad *= fade
    x = np.int16(np.clip(pad / max(1e-6, np.abs(pad).max()) * 0.8, -1, 1) * 32767)
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes())

def meta(spec, D):
    yr = D["years"]; ytxt = str(yr[-1]) if len(yr) == 1 else f"{yr[0]}–{yr[-1]}"
    lines = [f"#{r['rank']} {r['name']} – {fmt(r['value'], spec['fmt'], spec.get('unit',''))}" for r in D["top"]]
    us = D["us"]
    desc = [f"{spec['title']}: the top 10, ranked with the latest World Bank data ({ytxt}).", ""] + lines + [""]
    if us: desc.append(f"United States: #{us['rank']} of {D['total']} ({fmt(us['value'], spec['fmt'], spec.get('unit',''))}).")
    desc += [f"World median: {fmt(D['median'], spec['fmt'], spec.get('unit',''))}.", "",
             f"🧮 {spec['cta']}: {SITE}{spec['link']}/", f"More free calculators: {SITE}", "",
             f"Data: World Bank, World Development Indicators – “{D['name']}”, licensed CC BY 4.0 (data.worldbank.org). "
             + ("Countries with fewer than 1 million people are excluded. " if spec.get("min_pop") else "")
             + "Latest available year per country; figures rounded.", "",
             "#shorts #data #ranking #top10 #worldbank #countries"]
    title = f"{spec['title']}: Top 10 ({ytxt}) #shorts"
    if len(title) > 100: title = f"{spec['title']} – Top 10 #shorts"
    tags = ["data", "ranking", "top 10", "countries", "world bank", "statistics", spec["title"].lower()]
    return dict(id=spec["id"], title=title, description="\n".join(desc), tags=tags, link=spec["link"])

def make(spec):
    os.makedirs(f"{HERE}/out", exist_ok=True); D = load(spec); out = f"{HERE}/out/{spec['id']}.mp4"
    reveal_t = [T_INTRO + i * T_STEP for i in range(N)]; foot_t = reveal_t[-1] + T_HOLD1
    dur = T_INTRO + N * T_STEP + T_HOLD1 + T_OUT
    audio(out + ".wav", reveal_t, foot_t, dur, seed=__import__("zlib").crc32(spec["id"].encode()))
    render(spec, D, out); os.remove(out + ".wav")
    m = meta(spec, D); json.dump(m, open(f"{HERE}/out/{spec['id']}.json", "w"), indent=1, ensure_ascii=False)
    print("ok", spec["id"], m["title"])

if __name__ == "__main__":
    ids = sys.argv[1:]
    for s in SPECS:
        if "--all" in ids or s["id"] in ids:
            # Map format is the default since 2026-12-23: the bar list (layout="bars") kept only 7.5% of viewers past the first second.
            if s.get("layout") == "bars": make(s)
            else: subprocess.run([sys.executable, f"{HERE}/mapclimb.py", s["id"]], check=True)
