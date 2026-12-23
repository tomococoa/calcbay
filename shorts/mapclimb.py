"""CalcBay Data – "map climb" Short: countries from lowest to highest, one map per beat.
Each beat: camera flies to the country, the country is filled with its flag, a tier word at the top,
the value + rank at the bottom, a progress scale. Ends on #1 and asks where the viewer's country lands.
Usage: python3 shorts/mapclimb.py <id>   -> shorts/out/<id>.mp4 + <id>.json   (one frame: --at 0,1.2,9 -> <id>-0.png ...)
Ids: SPECS below (hand-made path and tiers) or any id in specs.py (path and tiers chosen automatically, both orders).
Map: Natural Earth 1:50m (public domain). Flags: flag-icons by Panayiotis Lipiridis (MIT). Data: World Bank WDI (CC BY 4.0).
"""
import json, math, os, subprocess, sys, wave, zlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make import font, F_BLACK, F_BOLD, F_REG, W, H, FPS, short_name, SITE, ease, fmt, big
import cairosvg

GEO = f"{HERE}/data/geo/ne50_min.json"
FLAGS = f"{HERE}/data/flags"

SPECS = {
 "life-expectancy-climb": dict(
    ind="SP.DYN.LE00.IN", min_pop=1e6, unit=" yrs", label="LIFE EXPECTANCY", dec=1,
    path=["NGA", "ZAF", "PAK", "PHL", "IDN", "IND", "RUS", "MEX", "BRA", "TUR", "CHN", "USA", "DEU", "GBR",
          "CAN", "FRA", "AUS", "KOR", "ITA", "JPN", "CHE", "KWT", "HKG"],
    tiers=[(0, "WAY TOO SHORT", (255, 84, 84)), (60, "SHORT", (255, 140, 66)), (70, "AVERAGE", (255, 206, 84)),
           (75, "LONG", (170, 230, 110)), (80, "VERY LONG", (90, 220, 150)), (83, "ELITE", (90, 205, 255)),
           (84.5, "LEGENDARY", (255, 205, 60))],
    hook="HOW LONG DO PEOPLE LIVE?", hook2="Find your country",
    title="Countries Ranked by Life Expectancy 🌍 Where does yours land?",
    link="age-calculator", cta="Check your exact age in days"),
}

BEAT, FLY, HOOK_T, OUTRO, B0 = 1.15, 0.38, 0.95, 2.8, 1.75
OCEAN1, OCEAN2 = (10, 26, 52), (18, 48, 86)
LAND, BORDER = (52, 70, 58), (30, 42, 36)
MAP_CY, BOX_W, BOX_H = 830, 760, 700

# ---------- automatic path + tiers for the topics in specs.py ----------
# Countries most viewers can place on a map. The path climbs through ~12 of them and always ends on the real #1.
# Russia and Ukraine are left out on purpose: the map data has to pick a side on Crimea.
KNOWN = ("USA GBR CAN AUS IND DEU FRA ITA ESP JPN KOR CHN BRA MEX TUR ZAF NGA EGY SAU ARG IDN PHL PAK POL SWE NOR NLD GRC "
     "VNM THA IRL PRT CHE COL KEN MAR IRN NZL FIN CHL").split()
AUTO_TIERS = [(1.01, "VERY LOW", (255, 84, 84)), (0.80, "LOW", (255, 140, 66)), (0.55, "AVERAGE", (255, 206, 84)),
              (0.40, "HIGH", (170, 230, 110)), (0.15, "VERY HIGH", (90, 205, 255)), (0.03, "TOP OF THE WORLD", (255, 205, 60))]
ASC_NAMES = {"VERY LOW": "VERY HIGH", "LOW": "HIGH", "AVERAGE": "AVERAGE", "HIGH": "LOW", "VERY HIGH": "VERY LOW", "TOP OF THE WORLD": "LOWEST ON EARTH"}

def auto_spec(s, n=12):
    """s = one dict of specs.py. Optional keys there: hook (<= 26 chars), label (<= 18 chars), yt (YouTube title)."""
    d = json.load(open(f"{HERE}/data/wb/{s['ind']}.json")); mp = s.get("min_pop", 1e6)
    pop = {r["iso3"]: r["value"] for r in json.load(open(f"{HERE}/data/wb/SP.POP.TOTL.json"))["rows"]}
    maxy = max(r["year"] for r in d["rows"]); geo = {f["a3"] for f in json.load(open(GEO))["features"]}
    rows = [r for r in d["rows"] if r["year"] >= maxy - 2 and pop.get(r["iso3"], 0) >= mp]
    rows.sort(key=lambda r: r["value"], reverse=s["order"] == "desc"); order = [r["iso3"] for r in rows]
    if order[0] not in geo: raise SystemExit(f"{s['id']}: #1 {order[0]} is not on the map, use another topic")
    pool = [a for a in order[1:] if a in KNOWN and a in geo]                      # best to worst
    pick = sorted({round(i * (len(pool) - 1) / (n - 2)) for i in range(n - 1)}); path = [pool[i] for i in pick]
    if "USA" in pool and "USA" not in path:                                       # viewers look for the US
        j = min(range(1, len(path) - 1), key=lambda k: abs(order.index(path[k]) - order.index("USA"))); path[j] = "USA"
    path = [order[0]] + sorted(set(path), key=order.index)
    return dict(ind=s["ind"], min_pop=mp, order=s["order"], path=path[::-1], fmt=s["fmt"], unit=s.get("unit", ""), auto=True,
                label=s.get("label", ""), hook=s.get("hook", s["title"].upper() + "?"), hook2="Find your country", sub=s.get("sub", ""), base=s["title"],
                title=s.get("yt", f"{s['title']} 🌍 Where does yours land?"), link=s["link"], cta=s["cta"])

# ---------- data ----------
def load(spec):
    d = json.load(open(f"{HERE}/data/wb/{spec['ind']}.json"))
    cc = json.load(open(f"{HERE}/data/wb/_countries.json"))
    pop = {r["iso3"]: r["value"] for r in json.load(open(f"{HERE}/data/wb/SP.POP.TOTL.json"))["rows"]}
    maxy = max(r["year"] for r in d["rows"])
    rows = [r for r in d["rows"] if r["year"] >= maxy - 2 and pop.get(r["iso3"], 0) >= spec["min_pop"]]
    asc = spec.get("order") == "asc"
    rows.sort(key=lambda r: r["value"] if asc else -r["value"])
    rank = {r["iso3"]: i + 1 for i, r in enumerate(rows)}
    byc = {r["iso3"]: r for r in rows}
    seq = []
    for a3 in spec["path"]:
        r = byc[a3]
        seq.append(dict(a3=a3, iso2=cc[a3]["iso2"].lower(), name=short_name(r["country"]), value=r["value"],
                        rank=rank[a3], year=r["year"]))
    vals = [s["value"] for s in seq]
    assert vals == sorted(vals, reverse=asc), "path must climb towards #1"
    return dict(seq=seq, total=len(rows), years=sorted({s["year"] for s in seq}), name=d["name"])

# ---------- geometry ----------
def load_geo():
    g = json.load(open(GEO)); feats = []
    for f in g["features"]:
        rings = []
        for poly in f["polys"]:
            for k, ring in enumerate(poly):
                a = np.array(ring, dtype=np.float64)
                rings.append(dict(xy=a, hole=k > 0, area=abs(_area(a)), mlon=a[:, 0].mean()))
        feats.append(dict(a3=f["a3"], rings=rings))
    return feats

def _area(a):
    x, y = a[:, 0], a[:, 1]
    return 0.5 * float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))

def wrap_lon(lon, clon):
    return lon + 360 * np.round((clon - lon) / 360)

def cam_for(feat):
    """Center + zoom fitting the biggest outer ring (mainland) of a country."""
    outer = [r for r in feat["rings"] if not r["hole"]]
    main = max(outer, key=lambda r: r["area"])
    clon = main["mlon"]
    xy = main["xy"].copy(); xy[:, 0] = wrap_lon(xy[:, 0], clon)
    lon0, lon1 = xy[:, 0].min(), xy[:, 0].max(); lat0, lat1 = xy[:, 1].min(), xy[:, 1].max()
    clat = (lat0 + lat1) / 2; clon = (lon0 + lon1) / 2
    k = math.cos(math.radians(clat))
    w = max((lon1 - lon0) * k, 0.3); h = max(lat1 - lat0, 0.3)
    s = min(BOX_W / w, BOX_H / h)
    s = min(s, 650)               # tiny places: still show neighbours
    s = max(s, 4)
    return np.array([clon, clat, math.log(s)])

def project(xy, cam):
    clon, clat, ls = cam; s = math.exp(ls); k = math.cos(math.radians(clat))
    lon = xy[:, 0] + 360 * round((clon - float(xy[:, 0].mean())) / 360)   # whole ring, never split
    x = W / 2 + (lon - clon) * k * s
    y = MAP_CY - (xy[:, 1] - clat) * s
    return np.stack([x, y], 1)

# ---------- assets ----------
_flagimg = {}
def flag_img(iso2, w, h):
    key = (iso2, w, h)
    if key not in _flagimg:
        src = f"{FLAGS}/{iso2}.svg"
        tmp = f"/tmp/flag_{iso2}.png"
        if not os.path.exists(tmp):
            cairosvg.svg2png(url=src, write_to=tmp, output_width=1600)
        im = Image.open(tmp).convert("RGB")
        r = max(w / im.width, h / im.height)
        im = im.resize((max(1, int(im.width * r) + 1), max(1, int(im.height * r) + 1)), Image.LANCZOS)
        x0 = (im.width - w) // 2; y0 = (im.height - h) // 2
        _flagimg[key] = im.crop((x0, y0, x0 + w, y0 + h))
    return _flagimg[key]

def ocean_base():
    g = np.linspace(0, 1, H)[:, None, None]
    arr = np.array(OCEAN1) * (1 - g) + np.array(OCEAN2) * g
    arr = arr * np.ones((1, W, 1))
    yy, xx = np.mgrid[0:H, 0:W]
    vign = 1 - 0.35 * (((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - MAP_CY) / (H * 0.6)) ** 2)
    rng = np.random.default_rng(3)
    noise = rng.normal(0, 3, (H, W, 1))
    return np.clip(arr * vign[:, :, None] + noise, 0, 255).astype(np.uint8)

def land_texture():
    rng = np.random.default_rng(7)
    small = rng.normal(0, 1, (H // 24, W // 24))
    big = np.array(Image.fromarray(((small - small.min()) / np.ptp(small) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), dtype=np.float32) / 255
    fine = rng.normal(0, 1, (H, W))
    base = np.array(LAND, dtype=np.float32)
    tint = np.stack([big * 18 - 9, big * 14 - 7, big * 6 - 3], 2)
    arr = base + tint + fine[:, :, None] * 4
    return np.clip(arr, 0, 255).astype(np.uint8)

# ---------- frame ----------
def draw_map(feats, cam, target, flag_alpha, pop, dim):
    ocean = Image.fromarray(OCEAN_ARR)
    landmask = Image.new("L", (W, H), 0); lm = ImageDraw.Draw(landmask)
    border = Image.new("L", (W, H), 0); bd = ImageDraw.Draw(border)
    tmask = Image.new("L", (W * 2, H * 2), 0); tm = ImageDraw.Draw(tmask)
    s = math.exp(cam[2]); main_bb = None; main_area = -1
    for f in feats:
        is_t = f["a3"] == target
        for r in f["rings"]:
            if r["area"] * s * s < 2 and not is_t: continue
            p = project(r["xy"], cam)
            if p[:, 0].max() < -50 or p[:, 0].min() > W + 50 or p[:, 1].max() < -50 or p[:, 1].min() > H + 50: continue
            pts = [tuple(q) for q in p]
            if len(pts) < 3: continue
            lm.polygon(pts, fill=0 if r["hole"] else 255)
            bd.line(pts + [pts[0]], fill=255, width=2)
            if is_t:
                c = np.array([W / 2, MAP_CY]); p2 = (c + (p - c) * pop) * 2
                if not r["hole"] and r["area"] > main_area:
                    main_area = r["area"]; q = p2 / 2; MAIN_C[0] = _centroid(q); main_bb = (int(q[:, 0].min()), int(q[:, 1].min()), int(q[:, 0].max()) + 1, int(q[:, 1].max()) + 1)
                tm.polygon([tuple(q) for q in p2], fill=0 if r["hole"] else 255)
    land = Image.fromarray(LAND_ARR)
    if dim: land = Image.blend(land, Image.new("RGB", (W, H), (20, 28, 30)), dim)
    im = Image.composite(land, ocean, landmask)
    im.paste((24, 34, 30), (0, 0), border.point(lambda v: v * 0.8))
    if flag_alpha > 0:
        tmask = tmask.resize((W, H), Image.LANCZOS)
        bb = tmask.getbbox()
        if bb:
            # shadow
            sh = tmask.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.65 * flag_alpha))
            im.paste((0, 0, 0), (10, 16), sh)
            fw, fh = bb[2] - bb[0], bb[3] - bb[1]
            mb = main_bb or bb
            mb = (max(mb[0], -W), max(mb[1], -H), min(mb[2], 2 * W), min(mb[3], 2 * H))
            fl = flag_img(CUR_ISO2[0], max(mb[2] - mb[0], 4), max(mb[3] - mb[1], 4))
            layer = Image.new("RGB", (W, H), fl.getpixel((0, 0)))
            if CUR_ISO2[0] == "jp":   # white land + red sun on the main island
                cx, cy = MAIN_C[0]; rr = 0.11 * max(mb[2] - mb[0], mb[3] - mb[1])
                ImageDraw.Draw(layer).ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(188, 0, 45))
            else:
                layer.paste(fl, (mb[0], mb[1]))
            a = tmask.point(lambda v: int(v * flag_alpha))
            im.paste(layer, (0, 0), a)
            # white outline
            edge = tmask.filter(ImageFilter.MaxFilter(7))
            ring = Image.fromarray(np.clip(np.array(edge, dtype=np.int16) - np.array(tmask, dtype=np.int16), 0, 255).astype(np.uint8))
            im.paste((255, 255, 255), (0, 0), ring.point(lambda v: int(v * flag_alpha)))
            if fw < 160 and fh < 160:
                cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2; rr = max(fw, fh) / 2 + 40
                dd = ImageDraw.Draw(im); dd.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(255, 214, 90), width=6)
    return im

def text_c(d, y, txt, f, fill, stroke=6, sc=(0, 0, 0, 200), cx=W // 2 - 40):
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc)

def fit_font(d, txt, path, size, maxw):
    while size > 30 and d.textlength(txt, font=font(path, size)) > maxw: size -= 4
    return font(path, size)

def value_text(spec, v): return fmt(v, spec["fmt"], spec["unit"]) if spec.get("auto") else f"{v:.{spec['dec']}f}"

def tier(spec, v, share=None):
    """share = rank / number of countries (automatic tiers); hand-made specs use the value thresholds."""
    if spec.get("auto"):
        t = AUTO_TIERS[0]
        for x in AUTO_TIERS:
            if share <= x[0]: t = x
        return (t[0], ASC_NAMES[t[1]] if spec["order"] == "asc" else t[1], t[2])
    t = spec["tiers"][0]
    for th, name, col in spec["tiers"]:
        if v >= th: t = (th, name, col)
    return t

CUR_ISO2 = [""]
MAIN_C = [(0, 0)]

def _centroid(q):
    x, y = q[:, 0], q[:, 1]; c = x * np.roll(y, -1) - np.roll(x, -1) * y; a = c.sum() / 2
    if abs(a) < 1e-6: return (float(x.mean()), float(y.mean()))
    return (float(((x + np.roll(x, -1)) * c).sum() / (6 * a)), float(((y + np.roll(y, -1)) * c).sum() / (6 * a)))

def starts(n):
    return [0.0] + [B0 + (k - 1) * BEAT for k in range(1, n)]

def render(spec, D, out, at=None):
    feats = load_geo(); fby = {f["a3"]: f for f in feats}
    seq = D["seq"]; n = len(seq)
    cams = [cam_for(fby[s["a3"]]) for s in seq]
    t_beats = starts(n)            # beat i starts; country shown from frame 0
    dur = t_beats[-1] + BEAT + OUTRO
    auto = spec.get("auto"); span = seq[-1]["value"] - seq[0]["value"]
    vmin, vmax = (seq[0]["value"] - span * 0.05, seq[-1]["value"] + span * 0.01) if auto else (seq[0]["value"] - 2, seq[-1]["value"] + 0.6)
    p = None if at else subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", out + ".wav", "-c:v", "libx264", "-preset", "medium",
                          "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest",
                          "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    yr = D["years"]; ytxt = str(yr[-1]) if len(yr) == 1 else f"{yr[0]}–{yr[-1]}"
    for fi in ([int(a * FPS) for a in at] if at else range(int(dur * FPS))):
        t = fi / FPS
        i = max(j for j in range(n) if t_beats[j] <= t); lt = t - t_beats[i]
        end = t_beats[-1] + BEAT; outro = t >= end; ot = t - end
        if i > 0 and lt < FLY and not outro:
            k = ease(lt / FLY); cam = cams[i - 1] * (1 - k) + cams[i] * k
            # zoom out a little mid-flight for a "fly" feel
            cam = cam.copy(); cam[2] -= 0.35 * math.sin(math.pi * lt / FLY)
            fa = ease((lt - FLY * 0.55) / (FLY * 0.45)); pop = 1
        else:
            cam = cams[i].copy(); pop = 1 + 0.06 * max(0, 1 - (lt - FLY) / 0.25) if i > 0 and not outro else 1
            fa = 1
            if not outro: cam[2] += 0.04 * (lt - (FLY if i else 0))   # slow push-in
            else: cam[2] += 0.04 * (BEAT - FLY) + 0.03 * ot
        s = seq[i]; CUR_ISO2[0] = s["iso2"]
        im = draw_map(feats, cam, s["a3"], fa, pop, 0.25)
        d = ImageDraw.Draw(im, "RGBA")
        # top band
        d.rectangle((0, 0, W, 360), fill=(0, 0, 0, 70))
        th, tname, tcol = tier(spec, s["value"], s["rank"] / D["total"])
        if t < HOOK_T:
            k = min(1, t / 0.15)
            k = 1 if auto else k                       # readable in the very first frame (92% swiped away in second 1)
            if auto:
                w_ = spec["hook"].split(); cut = min(range(1, len(w_)), key=lambda c: abs(len(" ".join(w_[:c])) - len(" ".join(w_[c:]))))
                two = [" ".join(w_[:cut]), " ".join(w_[cut:])]; f = min((fit_font(d, x, F_BLACK, 128, 900) for x in two), key=lambda f: f.size)
                text_c(d, 50, two[0], f, (255, 255, 255, 255), stroke=8); text_c(d, 50 + int(f.size * 1.08), two[1], f, (255, 214, 90, 255), stroke=8)
            else:
                text_c(d, 130, spec["hook"], fit_font(d, spec["hook"], F_BLACK, 92, 860), (255, 255, 255, int(255 * k)))
                text_c(d, 250, spec["hook2"], font(F_BOLD, 52), (255, 214, 90, int(255 * k)))
        elif not outro:
            kk = ease((lt - (FLY if i else 0)) / 0.22) if lt >= (FLY if i else 0) else 0
            if i == 0: kk = ease((t - HOOK_T) / 0.22)
            if kk > 0:
                f = fit_font(d, tname, F_BLACK, int(118 * (0.85 + 0.15 * kk)), 880)
                text_c(d, 150 + int((1 - kk) * 30), tname, f, tcol + (int(255 * kk),), stroke=8)
        # bottom block
        if not outro:
            ka = 1 if i == 0 else ease((lt - FLY * 0.6) / 0.25)
            a = int(255 * ka)
            d.rectangle((0, 1290, W, 1600), fill=(0, 0, 0, int(95 * ka)))
            text_c(d, 1308, s["name"].upper(), fit_font(d, s["name"].upper(), F_BLACK, 84, 860), (255, 255, 255, a))
            val = value_text(spec, s["value"])
            line = f"{spec['label']}: {val}" if spec["label"] else val
            text_c(d, 1410, line, fit_font(d, line, F_BLACK, 62, 860), tcol + (a,))
            text_c(d, 1490, f"#{s['rank']} of {D['total']} countries", font(F_BOLD, 40), (220, 228, 245, a), stroke=4)
        # progress scale (always)
        x0, x1, yb = 90, 830, 1570
        d.rounded_rectangle((x0, yb, x1, yb + 14), radius=7, fill=(255, 255, 255, 60))
        for th_, _, col_ in spec.get("tiers", []):
            if vmin < th_ < vmax:
                xx = x0 + (th_ - vmin) / (vmax - vmin) * (x1 - x0); d.line((xx, yb - 4, xx, yb + 18), fill=col_ + (180,), width=3)
        cur = s["value"] if (outro or i == 0 or lt >= FLY) else seq[i - 1]["value"] + (s["value"] - seq[i - 1]["value"]) * ease(lt / FLY)
        xx = x0 + (cur - vmin) / (vmax - vmin) * (x1 - x0)
        d.rounded_rectangle((x0, yb, xx, yb + 14), radius=7, fill=tier(spec, cur, s["rank"] / D["total"])[2] + (230,))
        d.ellipse((xx - 15, yb - 8, xx + 15, yb + 22), fill=(255, 255, 255, 255), outline=(0, 0, 0, 160), width=3)
        lo, hi = (value_text(spec, seq[0]["value"]), value_text(spec, seq[-1]["value"])) if auto else (f"{vmin + 2:.0f}", f"{seq[-1]['value']:.0f}")
        d.text((x0, yb + 26), lo, font=font(F_BOLD, 28), fill=(200, 210, 230, 200))
        lw = d.textlength(hi, font=font(F_BOLD, 28))
        d.text((x1 - lw, yb + 26), hi, font=font(F_BOLD, 28), fill=(200, 210, 230, 200))
        # small credits
        d.text((40, 372), f"CALCBAY DATA · World Bank WDI {ytxt} (CC BY 4.0)", font=font(F_REG, 26), fill=(220, 230, 250, 170))
        if spec.get("sub"): d.text((40, 406), spec["sub"], font=font(F_BOLD, 30), fill=(235, 240, 255, 215))
        if outro:
            k = ease(ot / 0.4)
            d.rectangle((0, 0, W, H), fill=(0, 0, 0, int(80 * k)))
            text_c(d, 140, "#1 IN THE WORLD", font(F_BLACK, 96), (255, 205, 60, int(255 * k)), stroke=8)
            text_c(d, 1300, s["name"].upper(), fit_font(d, s["name"].upper(), F_BLACK, 96, 860), (255, 255, 255, int(255 * k)))
            vt = value_text(spec, s["value"]) if auto else f"{s['value']:.{spec['dec']}f}{spec['unit']}"
            text_c(d, 1415, vt, font(F_BLACK, 80), (255, 205, 60, int(255 * k)))
            if ot > 0.9:
                k2 = ease((ot - 0.9) / 0.4)
                text_c(d, 1498, "Where does YOUR country land?", fit_font(d, "Where does YOUR country land?", F_BLACK, 48, 860),
                       (255, 255, 255, int(255 * k2)), stroke=5)
        if at: im.save(out.replace(".mp4", f"-{fi / FPS:g}.png")); continue
        p.stdin.write(im.tobytes())
        if fi % 60 == 0: print(f"  frame {fi}/{int(dur*FPS)}", flush=True)
    if at: return
    p.stdin.close(); p.wait()
    return t_beats, dur

# ---------- audio (generated in code) ----------
def audio(path, t_beats, dur, seed):
    sr = 44100; t = np.arange(int(sr * dur)) / sr; rng = np.random.default_rng(seed)
    bpm = 60 / BEAT * 2; beat = 60 / bpm
    out = np.zeros_like(t)
    prog = [[110.0, 164.81, 220.0, 261.63], [87.31, 130.81, 174.61, 220.0], [130.81, 196.0, 261.63, 329.63], [98.0, 146.83, 196.0, 246.94]]
    bar = beat * 4
    for j in range(int(dur / bar) + 1):  # pad
        ch = prog[j % 4]; a = int(j * bar * sr); b = min(len(t), int((j + 1) * bar * sr))
        if a >= len(t): break
        tt = t[a:b] - t[a]; env = np.minimum(1, tt / 0.15) * np.exp(-tt * 0.6)
        out[a:b] += sum(np.sin(2 * np.pi * f * tt) * (0.6 if f < 120 else 1) for f in ch) * env * 0.05
    for k_, bt in enumerate(np.arange(0, dur, beat)):  # kick + hat
        a = int(bt * sr); n = int(0.18 * sr)
        if a + n >= len(t): break
        tt = np.arange(n) / sr
        if k_ % 2 == 0: out[a:a + n] += np.sin(2 * np.pi * (55 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14) * 0.35
        m = int(0.03 * sr); ah = a + int(beat / 2 * sr)
        if ah + m < len(t): out[ah:ah + m] += rng.normal(0, 1, m) * np.exp(-np.arange(m) / (0.006 * sr)) * 0.05
    for i, tb in enumerate(t_beats):  # whoosh + rising pluck per country
        if i > 0:
            a = int(tb * sr); n = int(FLY * sr)
            if a + n < len(t):
                wn = rng.normal(0, 1, n); env = np.sin(np.linspace(0, np.pi, n)) ** 2
                wn = np.convolve(wn, np.ones(12) / 12, mode="same"); out[a:a + n] += wn * env * 0.10
        f = 330 * 2 ** (i / 12 * 0.75); a = int((tb + (FLY if i else 0)) * sr); n = int(0.4 * sr); tt = np.arange(n) / sr
        if a + n < len(t): out[a:a + n] += (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 8) * 0.22
    a = int((t_beats[-1] + BEAT) * sr); n = min(len(t) - a, int(2.4 * sr)); tt = np.arange(n) / sr
    out[a:a + n] += sum(np.sin(2 * np.pi * f * tt) for f in (523.25, 659.25, 783.99, 1046.5)) * np.exp(-tt * 1.6) * 0.12
    out *= np.minimum(1, (dur - t) / 0.5)
    x = np.int16(np.clip(out / max(1e-6, np.abs(out).max()) * 0.85, -1, 1) * 32767)
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes())

def meta(sid, spec, D):
    yr = D["years"]; ytxt = str(yr[-1]) if len(yr) == 1 else f"{yr[0]}–{yr[-1]}"
    seq = D["seq"]
    if spec.get("auto"):
        what = spec["base"] + (f" ({spec['sub']})" if spec["sub"] else "")
        desc = [f"{what}: {len(seq)} well-known countries climbing to the #1 in the world (World Bank, {ytxt}). "
                f"Ranks are out of {D['total']} countries. Where does yours land? Tell us in the comments.", ""]
        desc += [f"#{s['rank']} {s['name']} – {value_text(spec, s['value'])}" for s in reversed(seq)]
        desc += ["", f"🧮 {spec['cta']}: {SITE}{spec['link']}/", f"More free calculators: {SITE}", "",
                 f"Data: World Bank, World Development Indicators – “{D['name']}”, CC BY 4.0 (data.worldbank.org). "
                 + (f"Countries with fewer than {big(spec['min_pop'])} people are excluded. " if spec["min_pop"] else "") + "Latest available year per country; figures rounded.",
                 "Map: Natural Earth (public domain). Flags: flag-icons by Panayiotis Lipiridis (MIT License).", "", "#countries #geography #data #ranking #shorts"]
        return dict(id=sid, title=spec["title"][:100], description="\n".join(desc), tags=["countries", "geography", "data", "ranking", "world bank", "map"], link=spec["link"])
    lines = [f"#{s['rank']} {s['name']} – {s['value']:.{spec['dec']}f}{spec['unit']}" for s in reversed(seq)]
    desc = [f"{len(seq)} countries, from the shortest to the longest life expectancy (World Bank, {ytxt}). "
            f"Ranks are out of {D['total']} countries with 1M+ people. Where does yours land? Tell us in the comments.", ""] + lines + ["",
            f"🧮 {spec['cta']}: {SITE}{spec['link']}/", f"More free calculators: {SITE}", "",
            f"Data: World Bank, World Development Indicators – “{D['name']}”, CC BY 4.0 (data.worldbank.org). "
            "Countries with fewer than 1 million people are excluded. Figures rounded.",
            "Map: Natural Earth (public domain). Flags: flag-icons by Panayiotis Lipiridis (MIT License).", "",
            "#lifeexpectancy #countries #geography #data #shorts"]
    tags = ["life expectancy", "countries", "geography", "data", "ranking", "world bank", "map"]
    return dict(id=sid, title=spec["title"], description="\n".join(desc), tags=tags, link=spec["link"])

def make(sid, at=None):
    if sid in SPECS: spec = SPECS[sid]
    else:
        from specs import SPECS as TOPICS
        spec = auto_spec(next(t for t in TOPICS if t["id"] == sid))
    os.makedirs(f"{HERE}/out", exist_ok=True); D = load(spec)
    out = f"{HERE}/out/{sid}.mp4"
    miss = [s["iso2"] for s in D["seq"] if not os.path.exists(f"{FLAGS}/{s['iso2']}.svg")]
    if miss: raise SystemExit(f"{sid}: flags missing: {miss}. Copy them from the npm package flag-icons (flags/4x3, MIT) into shorts/data/flags/")
    if at: return render(spec, D, out, at)
    n = len(D["seq"]); t_beats = starts(n); dur = t_beats[-1] + BEAT + OUTRO
    audio(out + ".wav", t_beats, dur, seed=zlib.crc32(sid.encode()))
    render(spec, D, out); os.remove(out + ".wav")
    m = meta(sid, spec, D); json.dump(m, open(f"{HERE}/out/{sid}.json", "w"), indent=1, ensure_ascii=False)
    print("ok", sid, m["title"])

OCEAN_ARR = ocean_base()
LAND_ARR = land_texture()

if __name__ == "__main__":
    a = sys.argv[1:]; at = None
    if "--at" in a: k = a.index("--at"); at = [float(v) for v in a[k + 1].split(",")]; a = a[:k]
    for sid in a: make(sid, at)
