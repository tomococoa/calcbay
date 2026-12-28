#!/usr/bin/env python3
"""CalcBay static site generator. Run: python3 build.py  -> writes ./docs"""
import json, os, re, shutil, datetime, hashlib
from tools import TOOLS, CATEGORIES
from related import related_for, next_for, more_for, NEXT_TEXT
from extra_content import EXTRA
from theme import CSS, JS, CHARTS, HOME_JS
from theme_art import ICONS, ART, sprite, icon_id, art_for
from viz import VIZ
from offers import offers_for, offer_card, ad_slot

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

ROOT = os.path.dirname(os.path.abspath(__file__))
# Changes whenever the design files change, so browsers never mix an old style sheet with a new page.
VERSION = hashlib.sha256("".join([CSS, JS, CHARTS, HOME_JS, repr(ICONS), repr(ART)]).encode()).hexdigest()[:8]
NAV = [("money", "Money"), ("home", "Home & DIY"), ("math", "Math"), ("time", "Dates"), ("school", "School"), ("health", "Health")]
SEARCH_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg>'
LOGO = '<svg viewBox="0 0 34 34" aria-hidden="true"><rect width="34" height="34" rx="9" fill="#07364a"/><circle cx="17" cy="14" r="6.5" fill="#ffc145"/><path fill="#00918f" d="M0 20c5-3.5 9-3.5 14 0s9 3.5 14 0c2-1.4 4-2.2 6-2.400V25a9 9 0 0 1-9 9H9a9 9 0 0 1-9-9z"/><path stroke="#fff" stroke-width="2.4" stroke-linecap="round" d="M11 28h12"/></svg>'
FAVICON = "data:image/svg+xml," + LOGO.replace("<svg ", "<svg xmlns='http://www.w3.org/2000/svg' ").replace('"', "'").replace("#", "%23").replace("<", "%3C").replace(">", "%3E")


def icon(name):
    return f'<svg class="ic" aria-hidden="true"><use href="{BASE}/assets/icons.svg?v={VERSION}#{name}"></use></svg>'


def find_box(id_, text):
    return (f'<div class="find">{SEARCH_ICON}<form role="search" onsubmit="return false"><label class="sr" for="{id_}">Search calculators</label>'
            f'<input id="{id_}" type="search" placeholder="{text}" autocomplete="off" spellcheck="false"></form></div>')


def app_js():
    """Search words also cover the page title, so "gas" or "401k" finds the right tool."""
    rows = [[t["slug"], t["name"], t["short"], t["cat"], icon_id(t), re.sub(r"[^a-z0-9 ]", "", (t["title"] + " " + t["desc"] + " " + t["slug"].replace("-", " ")).lower())] for t in TOOLS]
    return JS.replace("__TOOLS__", json.dumps(rows, ensure_ascii=False, separators=(",", ":"))).replace("__BASE__", BASE).replace("__V__", VERSION)


UNITS = {"ft": "ft", "in": "in", "miles": "miles", "mpg": "mpg", "minutes": "min", "watts": "watts", "months": "months", "years": "years"}


def dress_form(form):
    """Put the unit in the field ($ in front, % or ft behind). The label keeps the full wording for screen readers."""
    def fix(m):
        label, unit, tag, attrs = m[2], m[3], m[1], m[4]
        head = re.split(r"[ ,]", unit)[0]
        rest = unit[len(head):].strip(" ,")
        if unit.startswith("$") or unit.startswith("%"):
            cls, mark = ("pre", '<i class="a" aria-hidden="true">$</i>') if head == "$" else ("suf", '<i class="z" aria-hidden="true">%</i>')
            shown = f'{label}<span class="sr"> {head}</span>' + (f" ({rest})" if rest else "")
        elif unit in UNITS:
            cls, mark = ("suf w" if len(UNITS[unit]) > 3 else "suf"), f'<i class="z" aria-hidden="true">{UNITS[unit]}</i>'
            shown = f'{label}<span class="sr"> ({unit})</span>'
        else:
            return m[0]
        return f'<label for="{tag}">{shown}</label><span class="f {cls}">{mark}<input id="{tag}" {attrs}></span>'
    return re.sub(r'<label for="(\w+)">([^<(]+?) \(([^()]*)\)</label><input id="\1" ([^>]*)>', fix, form)


def with_ids(html):
    """Give every h2/h3 an id and return (html, [(id, text, level)]) for the table of contents."""
    seen, heads = set(), []

    def fix(m):
        text = re.sub(r"<[^>]+>", "", m[2]).strip()
        base = re.sub(r"[^a-z0-9]+", "-", re.sub(r"&\w+;", "", text.lower())).strip("-") or "part"
        i, n = base, 2
        while i in seen:
            i, n = f"{base}-{n}", n + 1
        seen.add(i)
        heads.append((i, text, m[1]))
        return f'<h{m[1]} id="{i}">{m[2]}</h{m[1]}>'
    return re.sub(r"<h([23])>(.*?)</h\1>", fix, html, flags=re.S), heads


def wrap_tables(html):
    return re.sub(r'(?<!<div class="tw">)(<table>.*?</table>)', r'<div class="tw">\1</div>', html, flags=re.S)


def head_scripts(ads):
    consent = json.dumps({"ad_storage": "denied", "ad_user_data": "denied", "ad_personalization": "denied",
                          "analytics_storage": "denied", "region": CONSENT_REGIONS, "wait_for_update": 500}, separators=(",", ":"))
    out = (f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{consent});</script>"
           "<script async src=\"https://www.googletagmanager.com/gtag/js?id=G-VL9S5NE377\"></script>"
           "<script>gtag('js',new Date());gtag('config','G-VL9S5NE377');</script>")
    if ads and ADSENSE_PUB:
        out += f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-{ADSENSE_PUB}" crossorigin="anonymous"></script>'
    return out


def tile(t):
    return f'<a class="tile" data-c="{t["cat"]}" href="{BASE}/{t["slug"]}/">{icon(icon_id(t))}<span><b>{t["name"]}</b><small>{t["short"]}</small></span></a>'


def footer():
    def group(key):
        items = [t for t in TOOLS if t["cat"] == key]
        links = "".join(f'<li><a href="{BASE}/{t["slug"]}/">{short_name(t)}</a></li>' for t in items[:12])
        if len(items) > 12:
            links += f'<li><a href="{BASE}/#{key}">All {len(items)} money calculators</a></li>'
        return f'<div{" class=wide" if len(items) > 8 else ""}><b>{esc(CATEGORIES[key])}</b><ul>{links}</ul></div>'
    cols = "".join(group(k) for k in ("money", "math", "time", "home"))
    cols += "".join(group(k) for k in CATEGORIES if k not in ("money", "math", "time", "home"))
    return f"""<footer class="foot"><div class="wrap"><div class="cols">{cols}</div>
<div class="legal"><a href="{BASE}/about/">About</a><a href="{BASE}/about/#how-the-site-is-paid-for">How the site is paid for</a><a href="{BASE}/privacy/">Privacy Policy</a><a href="{BASE}/terms/">Terms</a><a href="{BASE}/contact/">Contact</a>
<p>&copy; {datetime.date.today().year} {SITE}. Free online calculators. Results are estimates for informational purposes only and are not financial, medical or legal advice.</p></div></div></footer>"""


def esc(x):
    return x.replace("&", "&amp;")


def short_name(t):
    return t["name"].replace(" Calculator", "")


def page(title, desc, path, body, jsonld=None, ads=True, scripts="", head=""):
    canon = f"{BASE}/{path}"
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j)}</script>' for j in (jsonld or []))
    nav = "".join(f'<a href="{BASE}/#{k}">{esc(n)}</a>' for k, n in NAV)
    menu = "".join(f'<a data-c="{k}" href="{BASE}/#{k}">{icon("cat-" + k)}{esc(CATEGORIES[k])}</a>' for k, n in NAV)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{head_scripts(ads)}
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{canon}"><link rel="preload" href="{BASE}/assets/fonts/figtree.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{BASE}/assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{BASE}/assets/style.css?v={VERSION}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}"><meta property="og:site_name" content="{SITE}"><meta name="theme-color" content="#07364a">
<link rel="icon" href="{FAVICON}">
{ld}<script src="{BASE}/assets/app.js?v={VERSION}"></script>{head}</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="logo" href="{BASE}/">{LOGO}<span>Calc<span>Bay</span></span></a>
<nav class="nav" aria-label="Categories">{nav}</nav>
<button class="ib fbtn" type="button" aria-label="Search calculators">{SEARCH_ICON}</button>{find_box("find-top", "Find a calculator")}
<details class="menu"><summary class="ib" aria-label="Menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></summary><nav aria-label="Categories menu">{menu}</nav></details></div></header>
<main id="main">{body}</main>
{footer()}{scripts}
</body></html>"""


def write(path, html):
    full = os.path.join(OUT, path, "index.html") if not path.endswith((".xml", ".txt", ".css", ".js", ".svg")) else os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)


def tool_page(t):
    text, heads = with_ids(wrap_tables(content(t)))
    toc = "".join(f'<li><a href="#{i}">{x}</a></li>' for i, x, _ in heads) + '<li><a href="#faq">Common questions</a></li>'
    faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    steps = "".join(f'<a data-c="{x["cat"]}" data-next="{x["slug"]}" href="{BASE}/{x["slug"]}/">{icon(icon_id(x))}<span><b>{NEXT_TEXT.get(x["slug"], x["short"].rstrip("."))}</b><small>{x["name"]}</small></span></a>' for x in next_for(t, TOOLS))
    offer = "".join(offer_card(o, BASE, VERSION) for o in offers_for(t["slug"]))
    more = "".join(tile(x) for x in more_for(t, TOOLS))
    side_ad = ad_slot("side", ADSENSE_PUB)
    cat = esc(CATEGORIES[t["cat"]])
    chart = f"<script>viz(()=>{VIZ[t['slug']]})</script>" if t["slug"] in VIZ else ""
    body = f"""<div class="band" data-c="{t['cat']}"><div class="wrap"><div class="crumb"><a href="{BASE}/">Home</a> › <a href="{BASE}/#{t['cat']}">{cat}</a></div>
<h1>{t['h1']}</h1><p class="lead">{t['lead']}</p><span class="big-ic">{icon(icon_id(t))}</span></div></div>
<div class="wrap"><div class="calcbox"><div class="calc"><h2>Your numbers</h2><form autocomplete="off" onsubmit="return false">{dress_form(t['form'])}</form>
<div class="acts"><button type="button" class="reset">Reset</button><button type="button" class="copy">Copy result</button><button type="button" class="print">Print</button></div></div>
<div class="out"><div class="result" id="out"></div><div class="viz" id="viz"></div></div></div>
<button class="mini" type="button" aria-label="Go to the result"></button><div class="sr" id="say" role="status"></div>
<script>{t['js']}</script>{chart}
<section class="next" aria-labelledby="next-steps">{offer}<h2 id="next-steps">What to work out next</h2><div class="steps">{steps}</div></section>{ad_slot("below_steps", ADSENSE_PUB)}
<div class="body"><div><article class="prose">{text}</article>{ad_slot("article", ADSENSE_PUB)}
<section class="faq"><h2 id="faq">Frequently asked questions</h2>{faq_html}</section>
<p class="note">Last updated {tool_date(t)}. Results are estimates.</p></div>
<aside class="side"><details class="toc" open><summary>On this page</summary><ul>{toc}</ul></details>{side_ad}</aside></div>
<section class="rel"><h2>More calculators</h2><div class="grid">{more}</div>
<p class="more"><a href="{BASE}/#{t['cat']}">All {cat.lower()} calculators</a></p></section></div>"""
    ld = [
        {"@context": "https://schema.org", "@type": "WebApplication", "name": t["name"], "url": f"{BASE}/{t['slug']}/",
         "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE}/"},
            {"@type": "ListItem", "position": 2, "name": t["name"], "item": f"{BASE}/{t['slug']}/"}]},
    ]
    return page(t["title"], t["desc"], f"{t['slug']}/", body, ld, head=f'<script src="{BASE}/assets/charts.js?v={VERSION}"></script>')


# Sub-headings inside the big money section. A money tool that is not listed lands in the last group.
MONEY_GROUPS = [
    ("Pay and work", ["salary-to-hourly", "hourly-to-salary", "overtime-pay-calculator", "raise-calculator", "mileage-reimbursement-calculator"]),
    ("Loans and home buying", ["mortgage-calculator", "rent-vs-buy-calculator", "auto-loan-calculator", "loan-payment-calculator", "credit-card-payoff-calculator", "debt-to-income-calculator"]),
    ("Saving and retirement", ["savings-goal-calculator", "compound-interest-calculator", "retirement-savings-calculator", "cd-calculator", "apy-calculator", "simple-interest-calculator"]),
    ("Everyday spending and prices", []),
]
# Picture cards on the home page: (slug, heading, one line)
FEATURED = [
    ("mortgage-calculator", "What would the house cost each month?", "Principal, interest, property tax, insurance and PMI in one payment."),
    ("compound-interest-calculator", "What could my savings grow into?", "Add monthly deposits and see how much of the balance is interest."),
    ("salary-to-hourly", "What does my salary pay per hour?", "Hourly, daily, weekly and per paycheck, for your own schedule."),
    ("auto-loan-calculator", "Can I afford the car payment?", "Includes the down payment, trade-in and sales tax."),
    ("credit-card-payoff-calculator", "When will the card be paid off?", "Compare your current payment with a debt-free date."),
    ("paint-calculator", "How much paint do I need?", "Gallons for the walls and ceiling, minus doors and windows."),
]


def home():
    by = {t["slug"]: t for t in TOOLS}
    count = {k: sum(t["cat"] == k for t in TOOLS) for k in CATEGORIES}
    cats = "".join(f'<a data-c="{k}" href="#{k}">{icon("cat-" + k)}<span>{esc(CATEGORIES[k])}</span><small>{count[k]} calculators</small></a>' for k, _ in NAV if count.get(k))
    feat = "".join(f'<a href="{BASE}/{s}/"><img src="{BASE}/assets/art/{art_for(by[s])}.svg?v={VERSION}" alt="" width="320" height="180" loading="lazy"><div><h3>{h}</h3><p>{p}</p><span>{by[s]["name"]}</span></div></a>' for s, h, p in FEATURED if s in by)
    sections = ""
    for key in [k for k, _ in NAV] + [k for k in CATEGORIES if k not in dict(NAV)]:
        tools = [t for t in TOOLS if t["cat"] == key]
        if not tools:
            continue
        if key == "money":
            listed = {x for _, g in MONEY_GROUPS for x in g}
            grids = ""
            for name, slugs in MONEY_GROUPS:
                group = [by[x] for x in slugs if x in by] or [t for t in tools if t["slug"] not in listed]
                grids += f'<h4>{name}</h4><div class="grid">{"".join(map(tile, group))}</div>'
        else:
            grids = f'<div class="grid">{"".join(map(tile, tools))}</div>'
        sections += f'<section class="cat" id="{key}" data-c="{key}"><h3>{icon("cat-" + key)}{esc(CATEGORIES[key])}</h3>{grids}</section>'
    body = f"""<div class="hero"><div class="wrap"><div><h1>Free calculators for pay, loans and everyday math</h1>
<p class="lead">Type your numbers and the answer updates right away, with the formula and a worked example underneath. No sign-up.</p>
{find_box("find-home", "Try: mortgage, tip, dates")}
<p class="try">Start&nbsp;with<a href="{BASE}/mortgage-calculator/">Mortgage</a><a href="{BASE}/salary-to-hourly/">Salary to hourly</a><a href="{BASE}/percentage-calculator/">Percentage</a></p></div>
<div class="demo"><div class="tabs" role="tablist" aria-label="Quick calculators"><button type="button" role="tab" aria-selected="true" data-k="loan">Loan</button><button type="button" role="tab" aria-selected="false" tabindex="-1" data-k="save">Savings</button><button type="button" role="tab" aria-selected="false" tabindex="-1" data-k="pay">Pay</button></div>
<div class="k" id="dm-k">Monthly payment</div><div class="v" id="dm-v" aria-live="polite">$500.95</div><div id="dm-bar"></div><div id="dm-in"></div>
<a class="btn sun" href="{BASE}/loan-payment-calculator/">Open the full loan calculator</a></div></div>
<svg class="shore" viewBox="0 0 1440 74" preserveAspectRatio="none" aria-hidden="true"><path fill="#0b4d66" d="M0 30c180-34 360-34 540 0s360 34 540 0 270-28 360-14v58H0z"/><path fill="#f4f8f9" d="M0 52c200-26 380-26 580 0s380 22 560-4c120-16 220-12 300 0v26H0z"/></svg></div>
<div class="wrap"><nav class="cats" aria-label="Browse by topic">{cats}</nav>
<section class="sec"><h2>Start with your question</h2><div class="feat">{feat}</div></section>
<section class="sec" id="tools"><h2>All {len(TOOLS)} calculators</h2>{sections}</section></div>
{HOME_TEXT}"""
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": f"{BASE}/"}]
    return page(f"{SITE} – Free Online Calculators (Salary, Loan, Interest, Dates)", "Free, fast online calculators: salary to hourly, loan payment, compound interest, percentage, tip, age and date calculators. No sign-up, works on any device.", "", body, ld,
                scripts=f'<script src="{BASE}/assets/home.js?v={VERSION}"></script>')


HOME_TEXT = f"""<section class="guide"><div class="wrap sec"><h2>Which calculator do I need?</h2><div class="cols">
<div data-c="money"><h3>Comparing job offers or pay</h3><p>Start with <a href="{BASE}/salary-to-hourly/">salary to hourly</a>, then add extra hours with <a href="{BASE}/overtime-pay-calculator/">overtime pay</a>.</p></div>
<div data-c="time"><h3>Borrowing money</h3><p>Use the <a href="{BASE}/mortgage-calculator/">mortgage</a> or <a href="{BASE}/auto-loan-calculator/">auto loan</a> calculator for a home or car, and <a href="{BASE}/loan-payment-calculator/">loan payment</a> for other fixed-rate loans.</p></div>
<div data-c="health"><h3>Getting out of card debt</h3><p><a href="{BASE}/credit-card-payoff-calculator/">Credit card payoff</a> shows how long a payment will take and what it costs in interest.</p></div>
<div data-c="home"><h3>Saving</h3><p><a href="{BASE}/savings-goal-calculator/">Savings goal</a> starts from a target amount, and <a href="{BASE}/compound-interest-calculator/">compound interest</a> starts from what you can deposit.</p></div>
<div data-c="math"><h3>Planning around dates</h3><p><a href="{BASE}/days-between-dates/">Days between dates</a> measures a gap, and <a href="{BASE}/date-calculator/">add or subtract days</a> finds a deadline.</p></div>
<div data-c="school"><h3>Home projects</h3><p>Measure the room with <a href="{BASE}/square-footage-calculator/">square footage</a> before you estimate <a href="{BASE}/paint-calculator/">paint</a> or <a href="{BASE}/concrete-calculator/">concrete</a>.</p></div>
</div></div></section>
<div class="wrap"><section class="sec how"><div><h2>How to use CalcBay</h2>
<p>Pick a calculator, type your own numbers and read the answer: it updates as you type, so there is no button to press. Each calculator opens with sample values, so you can see what a finished calculation looks like before you change anything.</p>
<p>Below every calculator you will find the formula in plain words, an example worked through step by step, the assumptions behind the result and answers to common questions. If you only want the number, stop at the top. If you want to check it or explain it to someone else, keep reading.</p></div>
<ul class="proof"><li data-c="math">{icon("cat-math")}<span><b>The formula is on the page</b>Every calculator shows how the number was worked out, with an example you can follow.</span></li>
<li data-c="money">{icon("credit-card-payoff-calculator")}<span><b>Your numbers stay with you</b>The math runs in your browser. What you type is not sent to us.</span></li>
<li data-c="time">{icon("loan-payment-calculator")}<span><b>Official sources where rules apply</b>Pages that rely on a rule or data set link to the agency behind it, such as the IRS, BLS or CDC.</span></li></ul></section></div>"""

STATIC = {
    "about": ("About CalcBay", "About CalcBay, a collection of free, fast online calculators.",
              """<h1>About CalcBay</h1><div class="prose"><p>CalcBay is a small collection of free online calculators for everyday money, time and math questions. Each tool is built to load fast, work well on a phone, and show the formula it uses, so you can check the math yourself.</p>
<p>All calculations run locally in your browser. We do not ask you to sign up, and the numbers you type are not sent to or stored on our servers.</p>
<h2>How we build our calculators</h2><p>Every calculator uses standard, published formulas (for example the standard amortization formula for loans and the compound interest formula A = P(1 + r/n)<sup>nt</sup>). Each page explains the formula, its assumptions and a worked example. When rules change, for example the number of work hours used in salary conversions, we update the explanation.</p>
<p>The figures in our examples and tables are computed with the same formulas the calculators use. Where a page relies on an official rule or data set, such as federal overtime rules, IRS contribution limits or the Consumer Price Index, it links to the agency that publishes it. The date at the bottom of each calculator page shows when that page last changed.</p>
<h2>How the site is paid for</h2><p>CalcBay is free to use. We plan to cover its costs with advertising and with affiliate links, which can earn us a commission when a reader buys through them at no extra cost. Ads and affiliate offers are always labeled, sit apart from the results, and never change a calculation. Advertisers and partners have no say in how the calculators work or what the explanations say. Our <a href="https://calcbaytools.com/privacy/">privacy policy</a> explains how advertising and analytics use cookies.</p>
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
    write("assets/app.js", app_js().strip())
    write("assets/charts.js", CHARTS.strip())
    write("assets/home.js", HOME_JS.strip())
    write("assets/icons.svg", sprite(TOOLS, CATEGORIES))
    for name, svg in ART.items():
        write(f"assets/art/{name}.svg", svg)
    shutil.copytree(os.path.join(ROOT, "static", "fonts"), os.path.join(OUT, "assets", "fonts"))
    write("", home())
    old = dict(DATES)
    urls = [(f"{BASE}/", updated("home", re.sub(r"<head>.*?</head>", "", home(), flags=re.S)))]
    for t in TOOLS:
        write(f"{t['slug']}/", tool_page(t))
        urls.append((f"{BASE}/{t['slug']}/", tool_date(t)))
    for slug, (title, desc, body) in STATIC.items():
        date = updated(slug, title, desc, body)
        write(f"{slug}/", page(title, desc, f"{slug}/", f'<div class="wrap plain">{with_ids(body.replace("{DATE}", date))[0]}</div>'))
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
        f.write(page("Page not found – CalcBay", "Page not found.", "404.html", f'<div class="wrap plain"><h1>Page not found</h1><p>That address does not match a CalcBay page. Search above, or <a href="{BASE}/">see all calculators</a>.</p></div>', ads=False))
    print(f"built {len(urls)} pages")


if __name__ == "__main__":
    main()
