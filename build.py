#!/usr/bin/env python3
"""CalcBay static site generator. Run: python3 build.py  -> writes ./docs"""
import json, os, re, shutil, datetime, hashlib
from tools import TOOLS, CATEGORIES
from related import related_for
from extra_content import EXTRA

BASE = "https://calcbaytools.com"
SITE = "CalcBay"
OUT = os.path.join(os.path.dirname(__file__), "docs")
INDEXNOW_KEY = "2f0afba8c598d6b9f68ed65d33ecaab9"
TODAY = datetime.date.today().isoformat()

# AdSense publisher ID ("pub-" + 16 digits). Empty = no ad code anywhere. Once it is filled in, build.py adds the
# AdSense script to every page except the 404 page and writes docs/ads.txt.
ADSENSE_PUB = ""

# Visitors in the EEA, the UK and Switzerland: ad and analytics cookies stay off until they agree.
# (After AdSense approval, Google's consent message, set in AdSense > Privacy & messaging, asks them and updates this.)
CONSENT_REGIONS = ("AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE IS LI NO GB CH").split()

# Real "last updated" dates: page_dates.json keeps a hash of each page's own content and the day it last changed,
# so rebuilding the site does not put today's date on pages that did not change. Commit this file with docs/.
DATES_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "page_dates.json")
DATES = json.load(open(DATES_FILE)) if os.path.exists(DATES_FILE) else {}


def updated(key, *parts):
    h = hashlib.sha256("\x1f".join(parts).encode()).hexdigest()[:16]
    if DATES.get(key, {}).get("hash") != h:
        DATES[key] = {"hash": h, "date": TODAY}
    return DATES[key]["date"]


def content(t):
    return t["content"].rstrip() + "\n" + EXTRA.get(t["slug"], "")


def tool_date(t):
    return updated(t["slug"], t["title"], t["desc"], t["h1"], t["lead"], t["form"], t["js"], content(t), json.dumps(t["faq"]))

CSS = """
:root{--bg:#f7f8fa;--card:#fff;--ink:#1d2433;--mut:#5b6577;--line:#e3e7ee;--acc:#1f6feb;--acc2:#e8f0fe;--ok:#0f7b4f}
*{box-sizing:border-box}body{margin:0;font:16px/1.65 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--ink)}
a{color:var(--acc)}header.top{background:#fff;border-bottom:1px solid var(--line)}
.wrap{max-width:880px;margin:0 auto;padding:0 18px}
.top .wrap{display:flex;align-items:center;justify-content:space-between;height:58px}
.logo{font-weight:800;font-size:20px;text-decoration:none;color:var(--ink)}.logo span{color:var(--acc)}
nav a{margin-left:16px;text-decoration:none;color:var(--mut);font-size:15px}
h1{font-size:30px;line-height:1.25;margin:28px 0 8px}h2{font-size:22px;margin:34px 0 10px}h3{font-size:18px;margin:22px 0 6px}
.lead{color:var(--mut);margin:0 0 20px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px;box-shadow:0 1px 2px rgba(0,0,0,.03)}
.calc label{display:block;font-weight:600;font-size:14px;margin:12px 0 4px}
.calc input,.calc select{width:100%;padding:11px 12px;font-size:17px;border:1px solid var(--line);border-radius:9px;background:#fff}
.calc input:focus,.calc select:focus{outline:2px solid var(--acc2);border-color:var(--acc)}
.row{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:560px){.row{grid-template-columns:1fr}h1{font-size:25px}}
.result{margin-top:18px;background:var(--acc2);border-radius:11px;padding:16px 18px}
.result .big{font-size:30px;font-weight:800;color:var(--acc)}
.result table{width:100%;border-collapse:collapse;margin-top:8px;font-size:15px}
.result td{padding:5px 0;border-bottom:1px solid rgba(31,111,235,.12)}.result td:last-child{text-align:right;font-weight:700}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.tile{display:block;text-decoration:none;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px}
.tile:hover{border-color:var(--acc)}.tile b{display:block;margin-bottom:4px}.tile small{color:var(--mut)}
.prose p,.prose li{color:#2b3345}.prose code{background:#eef1f6;padding:2px 6px;border-radius:5px}
.faq details{background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:8px 0}.faq summary{font-weight:600;cursor:pointer}
.crumb{font-size:14px;color:var(--mut);margin-top:18px}.crumb a{color:var(--mut)}
footer{margin-top:50px;border-top:1px solid var(--line);background:#fff;padding:24px 0;color:var(--mut);font-size:14px}footer a{color:var(--mut);margin-right:14px}
.related .tile{margin:0}
.more{font-size:15px;margin:12px 0 0}
.prose .tw{overflow-x:auto;margin:10px 0 16px}.prose table{border-collapse:collapse;width:100%;font-size:15px;background:#fff}
.prose th,.prose td{border:1px solid var(--line);padding:7px 10px;text-align:right;white-space:nowrap}.prose th{background:#eef1f6}.prose th:first-child,.prose td:first-child{text-align:left}
.note{font-size:13px;color:var(--mut);margin-top:10px}
"""

JS = """
window.$=id=>document.getElementById(id);
window.num=id=>{const v=parseFloat(String($(id).value).replace(/,/g,''));return isFinite(v)?v:NaN};
window.money=v=>isFinite(v)?v.toLocaleString('en-US',{style:'currency',currency:'USD'}):'—';
window.fmt=(v,d=2)=>isFinite(v)?v.toLocaleString('en-US',{maximumFractionDigits:d}):'—';
window.bind=(fn)=>{document.querySelectorAll('.calc input,.calc select').forEach(e=>{e.addEventListener('input',fn);e.addEventListener('change',fn)});fn()};
"""


def head_scripts(ads):
    consent = json.dumps({"ad_storage": "denied", "ad_user_data": "denied", "ad_personalization": "denied",
                          "analytics_storage": "denied", "region": CONSENT_REGIONS, "wait_for_update": 500}, separators=(",", ":"))
    out = (f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{consent});</script>"
           "<script async src=\"https://www.googletagmanager.com/gtag/js?id=G-VL9S5NE377\"></script>"
           "<script>gtag('js',new Date());gtag('config','G-VL9S5NE377');</script>")
    if ads and ADSENSE_PUB:
        out += f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-{ADSENSE_PUB}" crossorigin="anonymous"></script>'
    return out


def page(title, desc, path, body, jsonld=None, ads=True):
    canon = f"{BASE}/{path}"
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j)}</script>' for j in (jsonld or []))
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{head_scripts(ads)}
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{canon}"><link rel="stylesheet" href="{BASE}/assets/style.css">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='22' fill='%231f6feb'/><text x='50' y='70' font-size='60' text-anchor='middle' fill='white' font-family='Arial' font-weight='bold'>C</text></svg>">
{ld}<script src="{BASE}/assets/app.js"></script></head><body>
<header class="top"><div class="wrap"><a class="logo" href="{BASE}/">Calc<span>Bay</span></a>
<nav><a href="{BASE}/#tools">All tools</a><a href="{BASE}/about/">About</a></nav></div></header>
<main class="wrap">{body}</main>
<footer><div class="wrap"><a href="{BASE}/about/">About</a><a href="{BASE}/privacy/">Privacy Policy</a><a href="{BASE}/terms/">Terms</a><a href="{BASE}/contact/">Contact</a>
<p>&copy; {datetime.date.today().year} {SITE}. Free online calculators. Results are estimates for informational purposes only and are not financial, medical or legal advice.</p></div></footer>
</body></html>"""


def write(path, html):
    full = os.path.join(OUT, path, "index.html") if not path.endswith((".xml", ".txt", ".css", ".js")) else os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)


def tool_page(t):
    faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    rel = related_for(t, TOOLS)
    rel_html = "".join(f'<a class="tile" href="{BASE}/{x["slug"]}/"><b>{x["name"]}</b><small>{x["short"]}</small></a>' for x in rel)
    body = f"""<div class="crumb"><a href="{BASE}/">Home</a> › {CATEGORIES[t['cat']]}</div>
<h1>{t['h1']}</h1><p class="lead">{t['lead']}</p>
<div class="card calc">{t['form']}<div class="result" id="out"></div></div>
<script>{t['js']}</script>
<article class="prose">{content(t)}</article>
<h2>Frequently asked questions</h2><div class="faq">{faq_html}</div>
<h2>Related calculators</h2><div class="grid related">{rel_html}</div>
<p class="more"><a href="{BASE}/#{t['cat']}">More {CATEGORIES[t['cat']].lower().replace('&', '&amp;')} calculators</a> · <a href="{BASE}/#tools">All calculators</a></p>
<p class="note">Last updated {tool_date(t)}.</p>"""
    ld = [
        {"@context": "https://schema.org", "@type": "WebApplication", "name": t["name"], "url": f"{BASE}/{t['slug']}/",
         "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]},
    ]
    return page(t["title"], t["desc"], f"{t['slug']}/", body, ld)


def home():
    sections = ""
    for key, label in CATEGORIES.items():
        tiles = "".join(f'<a class="tile" href="{BASE}/{t["slug"]}/"><b>{t["name"]}</b><small>{t["short"]}</small></a>' for t in TOOLS if t["cat"] == key)
        if tiles:
            sections += f"<h2 id=\"{key}\">{label}</h2><div class=\"grid\">{tiles}</div>"
    body = f"""<h1>Free online calculators that just work</h1>
<p class="lead">Fast, private, no sign-up. Every calculation runs in your browser, nothing is sent to a server. Clear formulas and worked examples on every page.</p>
<div id="tools">{sections}</div>
{HOME_TEXT}"""
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": f"{BASE}/"}]
    return page(f"{SITE} – Free Online Calculators (Salary, Loan, Interest, Dates)", "Free, fast online calculators: salary to hourly, loan payment, compound interest, percentage, tip, age and date calculators. No sign-up, works on any device.", "", body, ld)


HOME_TEXT = f"""<div class="prose"><h2>How to use CalcBay</h2>
<p>Pick a calculator, type your own numbers and read the answer: it updates as you type, so there is no button to press. Each calculator opens with sample values, so you can see what a finished calculation looks like before you change anything.</p>
<p>Below every calculator you will find the formula in plain words, an example worked through step by step, the assumptions behind the result and answers to common questions. If you only want the number, stop at the top. If you want to check it or explain it to someone else, keep reading.</p>
<h2>Which calculator do I need?</h2>
<ul><li><b>Comparing job offers or pay:</b> start with <a href="{BASE}/salary-to-hourly/">salary to hourly</a>, then add extra hours with <a href="{BASE}/overtime-pay-calculator/">overtime pay</a>.</li>
<li><b>Borrowing money:</b> use the <a href="{BASE}/mortgage-calculator/">mortgage</a> or <a href="{BASE}/auto-loan-calculator/">auto loan</a> calculator for a home or car, and <a href="{BASE}/loan-payment-calculator/">loan payment</a> for other fixed-rate loans.</li>
<li><b>Getting out of card debt:</b> <a href="{BASE}/credit-card-payoff-calculator/">credit card payoff</a> shows how long a payment will take and what it costs in interest.</li>
<li><b>Saving:</b> <a href="{BASE}/savings-goal-calculator/">savings goal</a> starts from a target amount, and <a href="{BASE}/compound-interest-calculator/">compound interest</a> starts from what you can deposit.</li>
<li><b>Planning around dates:</b> <a href="{BASE}/days-between-dates/">days between dates</a> measures a gap, and <a href="{BASE}/date-calculator/">add or subtract days</a> finds a deadline.</li>
<li><b>Home projects:</b> measure the room with <a href="{BASE}/square-footage-calculator/">square footage</a> before you estimate <a href="{BASE}/paint-calculator/">paint</a> or <a href="{BASE}/concrete-calculator/">concrete</a>.</li></ul></div>"""

STATIC = {
    "about": ("About CalcBay", "About CalcBay, a collection of free, fast online calculators.",
              """<h1>About CalcBay</h1><div class="prose"><p>CalcBay is a small collection of free online calculators for everyday money, time and math questions. Each tool is built to load fast, work well on a phone, and show the formula it uses, so you can check the math yourself.</p>
<p>All calculations run locally in your browser. We do not ask you to sign up, and the numbers you type are not sent to or stored on our servers.</p>
<h2>How we build our calculators</h2><p>Every calculator uses standard, published formulas (for example the standard amortization formula for loans and the compound interest formula A = P(1 + r/n)<sup>nt</sup>). Each page explains the formula, its assumptions and a worked example. When rules change, for example the number of work hours used in salary conversions, we update the explanation.</p>
<p>The figures in our examples and tables are computed with the same formulas the calculators use. Where a page relies on an official rule or data set, such as federal overtime rules, IRS contribution limits or the Consumer Price Index, it links to the agency that publishes it. The date at the bottom of each calculator page shows when that page last changed.</p>
<h2>How the site is paid for</h2><p>CalcBay is free to use. We plan to cover its costs with advertising. Advertisers have no say in how the calculators work or what the explanations say. Our <a href="https://calcbaytools.com/privacy/">privacy policy</a> explains how advertising and analytics use cookies.</p>
<h2>Corrections</h2><p>If a result looks wrong, please tell us through the <a href="https://calcbaytools.com/contact/">contact page</a>, with the calculator's name and the numbers you entered if they are not private.</p>
<h2>Limitations</h2><p>Results are estimates for general information. They are not financial, tax, legal or medical advice. For decisions that matter, confirm figures with a qualified professional or the relevant institution.</p></div>"""),
    "privacy": ("Privacy Policy – CalcBay", "CalcBay privacy policy: what data is collected, cookies and advertising.",
                """<h1>Privacy Policy</h1><div class="prose"><p>This policy explains how CalcBay (calcbaytools.com) handles information.</p>
<h2>Calculator inputs</h2><p>All calculations run in your browser. The values you enter are not transmitted to or stored by us.</p>
<h2>Hosting and logs</h2><p>This site is hosted on GitHub Pages. GitHub may collect technical information such as IP addresses in server logs for security and operation. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="nofollow">GitHub privacy statement</a> for details.</p>
<h2>Advertising and cookies</h2><p>We may use third-party advertising, including Google AdSense, to keep the site free. When ads are shown:</p>
<ul><li>Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this website or other websites.</li>
<li>Google's use of advertising cookies enables it and its partners to serve ads to you based on your visits to this site and/or other sites on the Internet.</li>
<li>Third parties may place and read cookies on your browser, or use web beacons or IP addresses to collect information, as a result of ads being served on this site.</li></ul>
<p>You may opt out of personalized advertising from Google in <a href="https://www.google.com/settings/ads" rel="nofollow">Google Ads Settings</a>. You can opt out of some other vendors' use of cookies for personalized advertising at <a href="https://www.aboutads.info/choices/" rel="nofollow">www.aboutads.info/choices</a>.</p>
<h2>Analytics</h2><p>We use Google Analytics to understand which pages are useful. It uses cookies and collects information such as the pages viewed, the approximate location and the type of device. We only look at totals and do not use the data to identify you. The numbers you type into a calculator are not sent to Google Analytics.</p>
<p>Google explains how it uses this information here: <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow">How Google uses information from sites or apps that use our services</a>.</p>
<h2>Your choices, including visitors in Europe</h2><p>You can block or delete cookies in your browser settings, and the calculators will still work. If you visit from the European Economic Area, the United Kingdom or Switzerland, advertising and analytics cookies are switched off by default and are used only if you agree to them.</p>
<h2>Children</h2><p>This site is not directed to children under 13 and we do not knowingly collect personal information from children.</p>
<h2>Changes</h2><p>We may update this policy. The latest version is always on this page.</p><p>Last updated: {DATE}</p></div>"""),
    "terms": ("Terms of Use – CalcBay", "Terms of use for CalcBay calculators.",
              """<h1>Terms of Use</h1><div class="prose"><p>By using CalcBay you agree to these terms.</p><h2>Information only</h2><p>Calculators and articles are provided for general information and educational purposes. Results are estimates and may not reflect your exact situation. They are not professional financial, tax, legal or medical advice.</p><h2>No warranty</h2><p>The site is provided "as is" without warranties of any kind. We are not liable for decisions made based on results from this site.</p><h2>Changes</h2><p>We may change or remove tools and these terms at any time.</p></div>"""),
    "contact": ("Contact – CalcBay", "How to contact CalcBay or report a calculation problem.",
                """<h1>Contact</h1><div class="prose"><p>Found a bug, a wrong result or have an idea for a new calculator? Please open an issue on our public project page:</p><p><a href="https://github.com/tomococoa/calcbay/issues">github.com/tomococoa/calcbay/issues</a></p><p>Please do not include personal or financial information in your message.</p></div>"""),
}


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets"))
    # temporary hosting of Shorts files for the YouTube upload step (see shorts/OPERATIONS.md); not linked anywhere
    if os.path.isdir("shorts/upload"):
        shutil.copytree("shorts/upload", os.path.join(OUT, "v"))
    write("assets/style.css", CSS.strip())
    write("assets/app.js", JS.strip())
    write("", home())
    old = dict(DATES)
    urls = [(f"{BASE}/", updated("home", re.sub(r"<head>.*?</head>", "", home(), flags=re.S)))]
    for t in TOOLS:
        write(f"{t['slug']}/", tool_page(t))
        urls.append((f"{BASE}/{t['slug']}/", tool_date(t)))
    for slug, (title, desc, body) in STATIC.items():
        date = updated(slug, title, desc, body)
        write(f"{slug}/", page(title, desc, f"{slug}/", body.replace("{DATE}", date)))
        urls.append((f"{BASE}/{slug}/", date))
    for gone in set(old) - {"home", *STATIC, *(t["slug"] for t in TOOLS)}:
        DATES.pop(gone, None)
    with open(DATES_FILE, "w") as f:
        json.dump(DATES, f, indent=1, sort_keys=True)
        f.write("\n")
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(
        f"<url><loc>{u}</loc><lastmod>{d}</lastmod></url>" for u, d in urls) + "</urlset>"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    if ADSENSE_PUB:
        write("ads.txt", f"google.com, {ADSENSE_PUB}, DIRECT, f08c47fec0942fa0\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    # Custom domain for GitHub Pages (rmtree above deletes docs/, so write it every build)
    with open(os.path.join(OUT, "CNAME"), "w") as f:
        f.write(BASE.split("://", 1)[1] + "\n")
    # Google Search Console ownership file (keep)
    with open(os.path.join(OUT, "google69ba3af76edd0354.html"), "w") as f:
        f.write("google-site-verification: google69ba3af76edd0354.html")
    # IndexNow key (Bing etc.; see .github/workflows/indexnow.yml). Keep in sync with the workflow.
    with open(os.path.join(OUT, INDEXNOW_KEY + ".txt"), "w") as f:
        f.write(INDEXNOW_KEY)
    with open(os.path.join(OUT, "404.html"), "w") as f:
        f.write(page("Page not found – CalcBay", "Page not found.", "404.html", f'<h1>Page not found</h1><p><a href="{BASE}/">Go to all calculators</a></p>', ads=False))
    print(f"built {len(urls)} pages")


if __name__ == "__main__":
    main()
