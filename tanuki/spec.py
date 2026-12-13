"""Tanuki Tops – spec builder.
  python3 tanuki/spec.py list                     -> every topic with [tiktok/youtube] posted marks
  python3 tanuki/spec.py check [id ...]           -> print the top 10 of each topic (sanity check data)
  python3 tanuki/spec.py next  tiktok|youtube     -> JSON spec of the next topic not yet posted there (or NONE)
  python3 tanuki/spec.py js    tiktok|youtube [id] -> tanuki/render.js with that spec filled in, ready for javascript_tool
The video itself is rendered inside the browser page (TikTok Studio / YouTube Studio) by render.js, because
TikTok's page refuses to load files from other sites. Numbers come only from shorts/data/wb (World Bank, CC BY 4.0).
"""
import base64, io, json, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WB = os.path.join(HERE, "..", "shorts", "data", "wb")
sys.path.insert(0, HERE)
from topics import TOPICS

SITE = "https://tomococoa.github.io/calcbay/"
RENAME = {"Korea, Rep.": "South Korea", "Korea, Dem. People's Rep.": "North Korea", "Russian Federation": "Russia",
 "Iran, Islamic Rep.": "Iran", "Egypt, Arab Rep.": "Egypt", "Hong Kong SAR, China": "Hong Kong", "Macao SAR, China": "Macao",
 "Venezuela, RB": "Venezuela", "Yemen, Rep.": "Yemen", "Congo, Dem. Rep.": "DR Congo", "Congo, Rep.": "Congo",
 "Gambia, The": "Gambia", "Lao PDR": "Laos", "Kyrgyz Republic": "Kyrgyzstan", "Slovak Republic": "Slovakia",
 "Turkiye": "Türkiye", "Syrian Arab Republic": "Syria", "Viet Nam": "Vietnam", "Bahamas, The": "Bahamas",
 "Micronesia, Fed. Sts.": "Micronesia", "West Bank and Gaza": "Palestine", "Central African Republic": "Central African Rep.",
 "United Arab Emirates": "UAE", "Bosnia and Herzegovina": "Bosnia & Herz.", "Trinidad and Tobago": "Trinidad & Tobago",
 "Puerto Rico (US)": "Puerto Rico", "Cote d'Ivoire": "Côte d'Ivoire", "Sao Tome and Principe": "São Tomé & Príncipe",
 "Somalia, Fed. Rep.": "Somalia", "St. Martin (French part)": "St. Martin", "Sint Maarten (Dutch part)": "Sint Maarten",
 "Virgin Islands (U.S.)": "US Virgin Islands", "British Virgin Islands": "British Virgin Is.", "Turks and Caicos Islands": "Turks & Caicos",
 "Northern Mariana Islands": "N. Mariana Islands", "St. Vincent and the Grenadines": "St. Vincent & Gren.",
 "Antigua and Barbuda": "Antigua & Barbuda", "Naoero": "Nauru", "St. Kitts and Nevis": "St. Kitts & Nevis", "Papua New Guinea": "Papua New Guinea"}

def big(v):
    for d, s in ((1e12, "T"), (1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(v) >= d: return f"{v/d:.2f}{s}" if v/d < 10 else f"{v/d:.1f}{s}" if v/d < 100 else f"{v/d:.0f}{s}"
    return f"{v:,.0f}"

def fmt(v, kind, unit=""):
    if kind == "pct": s = f"{v:.1f}%"
    elif kind == "signed_pct": s = f"{v:+.2f}%"
    elif kind == "dec1": s = f"{v:.1f}"
    elif kind == "dec2": s = f"{v:.2f}"
    elif kind == "int": s = f"{v:,.0f}"
    elif kind == "big": s = big(v)
    elif kind == "usd": s = f"${v:,.0f}"
    elif kind == "km2": s = (f"{v:,.1f}" if v < 100 else f"{v:,.0f}") + " km²"
    else: s = f"{v:g}"
    return s + unit

def load(t):
    d = json.load(open(os.path.join(WB, t["ind"] + ".json")))
    cc = json.load(open(os.path.join(WB, "_countries.json")))
    pop = {r["iso3"]: r["value"] for r in json.load(open(os.path.join(WB, "SP.POP.TOTL.json")))["rows"]}
    maxy = max(r["year"] for r in d["rows"])
    rows = [r for r in d["rows"] if r["year"] >= maxy - 2 and r["iso3"] in cc and pop.get(r["iso3"], 0) >= t.get("min_pop", 0)
            and r["value"] >= t.get("min_value", -1e18)]
    if maxy < 2023: raise SystemExit(f"{t['id']}: latest data year {maxy} is too old, skip this topic")
    rows.sort(key=lambda r: r["value"], reverse=t["order"] == "desc")
    top = rows[:10]
    years = sorted({r["year"] for r in top})
    med = statistics.median(r["value"] for r in rows)
    return d, top, years, med, len(rows)

PHOTOS = os.path.join(HERE, "photos")
# Only licences that allow use in a video without share-alike conditions. CC BY-SA photos stay in credits.json but are
# skipped unless TT_ALLOW_SA=1 (a video that adapts a BY-SA photo may itself have to carry BY-SA). Keep the library BY-SA free.
def license_ok(lic):
    if lic.startswith("CC0") or lic.lower().startswith(("public domain", "pd")): return True
    if re.fullmatch(r"CC BY \d(\.\d)?", lic): return True
    return os.environ.get("TT_ALLOW_SA") == "1" and re.fullmatch(r"CC BY-SA \d(\.\d)?", lic) is not None

def photos_for(rows, topic_id=""):
    p = os.path.join(PHOTOS, "credits.json")
    if not os.path.exists(p): return {}, {}, []
    cr = json.load(open(p)); uris, short, lines = {}, {}, []
    from PIL import Image
    for _, name, _ in rows:
        c = cr.get(name)
        if not c or topic_id in c.get("skip_topics", []) or not license_ok(c["license"]) or not os.path.exists(os.path.join(PHOTOS, c["file"])): continue
        im = Image.open(os.path.join(PHOTOS, c["file"])).convert("RGB"); im.thumbnail((1200, 1200))
        b = io.BytesIO(); im.save(b, "JPEG", quality=80)
        uris[name] = "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
        short[name] = f"{c['author']}, {c['license']}, Wikimedia Commons"
        m = re.fullmatch(r"CC BY (\d(?:\.\d)?)", c["license"])
        lic = f"{c['license']} (creativecommons.org/licenses/by/{m.group(1)}/)" if m else c["license"]
        lines.append(f"{name}: “{c['title'].rsplit('.', 1)[0]}” by {c['author']}, {lic} – {c['source']}")
    return uris, short, lines

def build(t, platform):
    d, top, years, med, total = load(t)
    ytxt = str(years[-1]) if len(years) == 1 else f"{years[0]}–{years[-1]}"
    rows = [[i + 1, RENAME.get(r["country"], r["country"]), fmt(r["value"], t["fmt"], t.get("unit", ""))] for i, r in enumerate(top)]
    lines = [f"#{n} {name} – {v}" for n, name, v in rows]
    if rows[0][2] == rows[1][2]:
        raise SystemExit(f"{t['id']}: #1 and #2 tie ({rows[0][2]}), a 'guess #1' video does not work - drop or change this topic")
    one = rows[0]
    caption = (f"{t['q']} Guess before #1 shows up 🦝 Answer: {one[1]} ({one[2]}). "
               f"Data: World Bank {ytxt}. #top10 #ranking #geography #funfacts #didyouknow")
    yt_title = f"{t['q']} 🌍 {t['title']} Top 10 #shorts"
    if len(yt_title) > 100: yt_title = f"{t['title']} – Top 10 #shorts"
    photos, pcred, plines = photos_for(rows, t["id"])
    yt_desc = "\n".join([f"{t['title']}: the top 10 countries, counted down from #10 to #1 ({t['sub']}).",
        "Did you guess #1? Tell us in the comments 🦝", ""] + lines + ["",
        f"Median of all {total} countries in the data: {fmt(med, t['fmt'], t.get('unit', ''))}.", "",
        f"🧮 Free everyday calculators: {SITE}", "",
        f"Data: World Bank, World Development Indicators – “{d['name']}”, licensed CC BY 4.0 (data.worldbank.org). "
        + (f"Countries with fewer than {big(t['min_pop'])} people are excluded. " if t.get("min_pop") else "")
        + f"Latest available year per country ({ytxt}); figures rounded.", ""]
        + (["Photos via Wikimedia Commons (cropped, darkened, text added):"] + plines + [""] if plines else []) + [
        "New Top 10 every day. Follow Tanuki Tops!", "#shorts #top10 #ranking #geography #funfacts"])
    return dict(id=t["id"], platform=platform, audio=platform == "youtube", q=t["q"], title=t["title"], sub=t["sub"],
                year=ytxt, src="Source: World Bank WDI (CC BY 4.0) · " + ytxt, rows=rows,
                caption=caption + (" Photos: " + "; ".join(f"{n} – {c}" for n, c in pcred.items()) if pcred else ""),
                yt_title=yt_title, yt_desc=yt_desc, photos=photos, credits=pcred)

def posted():
    p = os.path.join(HERE, "posted.json")
    return json.load(open(p)) if os.path.exists(p) else {"tiktok": [], "youtube": []}

def next_topic(platform):
    done = {x["id"] for x in posted().get(platform, [])}
    return next((t for t in TOPICS if t["id"] not in done), None)

if __name__ == "__main__":
    a = sys.argv[1:] or ["list"]
    if a[0] == "list":
        P = posted(); tk = {x["id"] for x in P["tiktok"]}; yt = {x["id"] for x in P["youtube"]}
        for t in TOPICS: print(("T" if t["id"] in tk else "-") + ("Y" if t["id"] in yt else "-"), t["id"])
    elif a[0] == "check":
        for t in TOPICS:
            if a[1:] and t["id"] not in a[1:]: continue
            s = build(t, "youtube"); print(f"\n== {t['id']} ({s['year']}) {t['q']}")
            for n, name, v in s["rows"]: print(f"  {n:>2} {name:<24} {v}")
    elif a[0] in ("next", "js"):
        plat = a[1]
        t = next(x for x in TOPICS if x["id"] == a[2]) if len(a) > 2 else next_topic(plat)
        if not t: print("NONE"); sys.exit(0)
        s = build(t, plat)
        if a[0] == "next": print(json.dumps(s, ensure_ascii=False, indent=1))
        else:
            js = open(os.path.join(HERE, "render.js"), encoding="utf8").read()
            print(js.replace("__SPEC__", json.dumps(s, ensure_ascii=False)))
