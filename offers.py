"""Everything that earns money on CalcBay: partner (affiliate) offers and AdSense slots.

Nothing here shows on the site until it is filled in, on purpose. Google does not allow ads on screens that look
unfinished, so there must never be an empty ad box, a "your ad here" text or a link to a programme we have not joined.

HOW TO ADD AN OFFER (after the owner has joined the programme and has the link):
  add a dict to OFFERS and run build.py. The card appears right under the result of every tool it lists, with a
  picture, a "Sponsored" tag, the disclosure line and rel="sponsored". Clicks are counted in Analytics as affiliate_click.

Rules (keep them, they protect the account and the readers):
  - Only programmes the owner has joined, with the link the programme gave.
  - "text" says what the reader gets and why it fits this calculator. No "best", no invented ratings, reviews,
    prices or savings. A price or rate goes in only if it is checked against the partner's own page every week.
  - The button says where it goes ("See Buddy Punch plans"), never "Continue" or "Get my result".
  - Money, credit and insurance offers: use the partner's approved wording and required disclosures.
"""

# dict(id="buddy-punch", partner="Buddy Punch", url="https://...", tools=["time-card-calculator"], art="clock",
#      title="Tired of adding up time cards?", text="Buddy Punch records clock-ins and totals the hours for payroll.",
#      button="See Buddy Punch plans")
OFFERS = [
    # Joined 2026-12-25; wording checked against buddypunch.com 2026-12-29.
    dict(id="buddy-punch", partner="Buddy Punch", url="https://try.buddypunch.com/m1prf90x2bi5",
         tools=["time-card-calculator", "time-duration-calculator", "overtime-pay-calculator"], art="clock",
         title="Adding up hours for a whole team?",
         text="Buddy Punch is an online time clock. Employees clock in on a computer, phone or tablet, and it fills in their timesheets and works out overtime.",
         button="Visit Buddy Punch"),
    # January 2027 offer (30% on sign-ups Jan 1 to Feb 28, 2027, US Central). The jan2027 link may be used on this page
    # ONLY; the three calculators above keep the normal link. After Feb 28, 2027 change this url to the normal link.
    dict(id="buddy-punch-jan2027", partner="Buddy Punch", url="https://try.buddypunch.com/m1prf90x2bi5?sharedid=jan2027",
         tools=["time-clock-software-cost"], art="clock",
         title="Want to try one with your own team?",
         text="Buddy Punch records the location with each punch and works out overtime on its Starter plan. The 14-day trial needs no credit card.",
         button="Visit Buddy Punch"),
]

# AdSense ad unit IDs (10 digits each), created by the owner after approval. ADSENSE_PUB itself is in build.py.
# below_steps: under the next-step cards / article: end of the explanation / side: right column on wide screens.
AD_SLOTS = {"below_steps": "", "article": "", "side": ""}


def offers_for(slug):
    """At most one offer per page, the first one that lists the tool."""
    return [o for o in OFFERS if slug in o["tools"] and o.get("url")][:1]


def offer_card(o, base, version):
    return (f'<aside class="offer" aria-label="Sponsored offer from {o["partner"]}"><img src="{base}/assets/art/{o["art"]}.svg?v={version}" alt="" width="320" height="180" loading="lazy">'
            f'<div><span class="tag">Sponsored</span><h3>{o["title"]}</h3><p>{o["text"]}</p>'
            f'<p class="dis">Affiliate link: CalcBay may earn a commission if you buy, at no extra cost to you.</p></div>'
            f'<a class="btn sun" href="{o["url"]}" rel="sponsored nofollow noopener" target="_blank" data-offer="{o["id"]}" data-place="after_result">{o["button"]}</a></aside>')


def ad_slot(name, pub):
    if not (pub and AD_SLOTS.get(name)):
        return ""
    return (f'<div class="ad"><span>Advertisements</span><ins class="adsbygoogle" style="display:block" data-ad-client="ca-{pub}" data-ad-slot="{AD_SLOTS[name]}" '
            'data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({})</script></div>')
