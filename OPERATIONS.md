# CalcBay operations (read this first in every automated run)

Site: https://calcbaytools.com/ (GitHub Pages, branch `main`, folder `/docs`)
Owner rule: Claude does everything. The owner only does sign-ups that need personal info. Do not ask the owner questions.
Goal: English-language free calculators for US/global users, monetized with Google AdSense (not yet applied).

## How the site is built
- `tools.py` + `tools_more.py` + `tools_more2.py` (new batches may go in a new tools_moreN.py imported at the end of tools.py) = every calculator (dict per tool). `build.py` = generator. Run `python3 build.py` → rewrites `docs/` (sitemap, home page tiles, related links are automatic).
- Never edit files in `docs/` by hand. Never delete `docs/google69ba3af76edd0354.html` (Search Console ownership; build.py writes it).
- IndexNow: every push to main that changes `docs/` runs `.github/workflows/indexnow.yml`, which tells Bing and other IndexNow engines about the changed pages. The key file `docs/<INDEXNOW_KEY>.txt` is written by build.py; keep INDEXNOW_KEY in build.py and the workflow the same.
- Each tool needs: slug, name, cat (money / math / time / health / school / home — add to CATEGORIES if new), short, title (≤ 60 chars, main keyword first), desc (120–155 chars), h1, lead, form, js, content (350–600 words: formula, worked example with real numbers, assumptions, tips), faq (4 Q&A), related (3 existing slugs).
- Related links: every tool page shows 4 related tools as tiles (name + short) and a link to its category on the home page. Curated lists live in `related.py` (RELATED); add the new tool there with 4 slugs (and add it to 1–2 existing tools' lists). A tool missing from RELATED still gets 4 links automatically (its own `related`, then same category, then others).
- `extra_content.py`: longer explanations and tables for the first 20 tools, appended to `content` by build.py. All figures in it are computed in code; keep it that way.
- `page_dates.json`: build.py keeps a hash and the real last-changed date of every page there ("Last updated" and sitemap lastmod). Always commit it together with `docs/`. Never set dates by hand.
- JS helpers in assets/app.js: `$`, `num`, `money`, `fmt`, `bind`. Output goes in `#out`.

## Design (rebuilt 2026-12-24; keep it when adding tools)
- `theme.py` = all CSS and shared JS (search, reset/copy/print, unit switch, phone answer bar, charts, home page quick calculator). `theme_art.py` = icons and illustrations, all drawn for this site. `viz.py` = chart under each result. `offers.py` = partner cards and ad slots. `static/fonts/` = self-hosted fonts (OFL). Do not add a second stylesheet or inline styles; change `theme.py`.
- A new tool works without extra steps: it gets its category icon, 3 next-step cards and 4 more tools automatically. For the full look also add: an icon in `theme_art.py`, a one-line action in `related.NEXT_TEXT`, a home section in `MONEY_GROUPS` (build.py, money tools only; missing ones are still listed), and a chart in `viz.py` if the result has parts, a trend or a comparison. Charts read the result table, so they never do their own rates or rules.
- Result markup expected in `#out`: a label `<div>`, a `<div class="big">` answer, then a table of label/value rows.
- Field labels: write units in the label as `Home price ($)`, `APR (%)`, `Term (months)`; the build moves them into the field. Mark unit-system fields `(US)` / `(metric)` and use `<select id="u">` with `us` / `m`.
- Never use these ids for a tool field: `find-top`, `find-home`, `out`, `viz`, `say`, `main`, `faq`, `next-steps`.
- Check pages at 375 px wide: no sideways scrolling. Wide tables are wrapped by the build.

## Earning places (offers.py)
- Partner cards sit directly under the result. Add a dict to `OFFERS` (id, partner, url, tools, art, title, text, button). Only use links the owner has been issued by a programme they joined. Nothing is shown while the list is empty.
- The build adds the "Sponsored" tag, the disclosure line, `rel="sponsored nofollow noopener"` and the `affiliate_click` event. Never remove them. Only claims stated on the partner's own site; no "best", no fake urgency, no buttons that look like part of the calculator.
- `tools_more13.py` (time-clock-software-cost) compares list prices of Buddy Punch, Homebase and Clockify. Once a week, open the three pricing pages linked there. If a price or plan changed, edit APPS and CHECKED and rebuild; if nothing changed, only update CHECKED. Keep all three apps treated alike.
- That page alone carries the January 2027 Buddy Punch link (`?sharedid=jan2027`). Never put it on another page. After 2027-02-28 (US Central) set its url in offers.py back to the normal link.
- Ad slots appear only when `ADSENSE_PUB` and the slot id are both set. Never add an empty ad box, never place ads next to inputs or buttons, never add arrows or text asking for clicks.
- Commit: `git -c user.name=tomococoa -c user.email=tomococoa@users.noreply.github.com commit`; push: `git -c push.negotiate=true push origin main`.

## Quality rules (AdSense approval depends on these)
- Every number in examples must be computed by running the formula (node or python), never guessed.
- Facts that change (tax brackets, limits, rates set by law) only from official sources (IRS, SSA, BLS, CDC, NIH, etc.) fetched with WebFetch; cite the source URL in the content. If unsure, do not publish that fact.
- Original wording only. No copying from other calculator sites. No "best", "#1", guaranteed results.
- No medical, legal or investment advice wording; keep the footer disclaimer.
- Test before push: run every new tool in headless Chromium (Playwright, route BASE URL to local docs/ files as in tests/run.py), confirm `#out` shows a number and there are no page errors.

## Tool queue (top = next). Mark [x] when published.
- [x] salary-to-hourly, hourly-to-salary, loan-payment-calculator, compound-interest-calculator, percentage-calculator, tip-calculator, age-calculator, days-between-dates (2026-12-07)
- [x] mortgage-calculator (P&I + property tax + insurance + PMI, amortization summary)
- [x] auto-loan-calculator (price, down payment, trade-in, sales tax)
- [x] credit-card-payoff-calculator (months to pay off / payment for a target date)
- [x] savings-goal-calculator (monthly deposit needed)
- [x] retirement-savings-calculator (future value of 401k contributions + employer match)
- [x] inflation-calculator (CPI-based; use BLS CPI-U annual averages, cite BLS)
- [x] discount-calculator (sale price, stacked discounts)
- [x] sales-tax-calculator (add/remove tax, any rate)
- [x] overtime-pay-calculator
- [x] raise-calculator (percentage raise → new salary/hourly)
- [x] bmi-calculator (CDC adult categories, cite CDC)
- [x] calorie-calculator (Mifflin-St Jeor BMR + activity; general info only)
- [x] gpa-calculator
- [x] grade-calculator (final exam needed)
- [x] time-duration-calculator (hours between two times, payroll style)
- [x] time-card-calculator (weekly time sheet)
- [x] date-calculator (add/subtract days) (add days/weeks/business days to a date)
- [x] fraction-calculator
- [x] ratio-calculator
- [x] square-footage-calculator
- [x] paint-calculator
- [x] concrete-calculator (cubic yards, bags)
- [x] fuel-cost-calculator (trip cost, mpg)
- [x] electricity-cost-calculator (watts × hours × rate)
- [x] cd-calculator, apy-calculator
- [x] simple-interest-calculator
- [x] rent-vs-buy-calculator
- [x] debt-to-income-calculator
- [x] break-even-calculator (units/sales to break even, contribution margin)
- [x] markup-calculator (markup vs margin, price from cost)
- [x] mileage-reimbursement-calculator (miles × rate; IRS standard mileage rate, cite IRS)
- [x] pace-calculator (running pace per mile/km, finish time)
- [x] cubic-feet-calculator (box/room volume, cu ft ↔ cu yd ↔ gallons)
- [x] mulch-calculator (bags or cubic yards for a bed at a depth)
- [x] unit-price-calculator (price per oz/lb comparison between package sizes)
- [ ] roi-calculator (return on investment %, annualized)
- [ ] scientific-notation-calculator (convert, multiply/divide)
- [ ] average-calculator (mean, median, mode, range)
- [ ] mpg-calculator (miles per gallon from a fill-up, L/100 km, cost per mile)
- [ ] net-worth-calculator (assets minus liabilities, by category)
- [ ] home-affordability-calculator (price from income, down payment, rate and a DTI target)
- [ ] gravel-calculator (cubic yards and tons for an area at a depth)
- [ ] tile-calculator (tiles and boxes for a floor or wall, waste %)
- [ ] standard-deviation-calculator (sample vs population, variance)
- [ ] weighted-average-calculator (values × weights)
- [ ] roof-pitch-calculator (rise/run, angle, rafter length, roof area factor)
- [ ] car-depreciation-calculator (value after N years at a yearly rate)
- [ ] freelance-hourly-rate-calculator (rate from target income, expenses, billable hours)
- (when the queue runs low, add new ideas here: long-tail US calculators people search for, avoid duplicates)

## AdSense
- DONE (2026-12-21): CalcBay moved to its own domain https://calcbaytools.com (bought at onamae.com, DNS at onamae.com; docs/CNAME). Old github.io URLs redirect. Next: AdSense application on calcbaytools.com.
- (history) IMPORTANT (2026-12-08): github.io is on the Public Suffix List, so AdSense would review all of tomococoa.github.io (other Japanese sites share it, root page is empty). Plan: move CalcBay to its own .com domain (Cloudflare Registrar, about $11/yr) BEFORE applying. The owner said to do the domain later. When the 20-tools + indexed condition is met, the 【要対応】 report must say: first buy the CalcBay domain (Claude sends candidates and steps), then apply to AdSense.
- Status: not applied. Apply when the site has ≥ 20 tools and is indexed (check WebSearch `site:calcbaytools.com`), around late December 2026.
- The application needs the owner's name, address and bank details: Claude does NOT enter these. When ready, report 【要対応】 asking the owner to start the AdSense application together with Claude in the Claude desktop app.
- When the owner sends the publisher ID ("pub-" + 16 digits): put it in `ADSENSE_PUB` in build.py and rebuild. That adds the AdSense script to every page except 404 and writes `docs/ads.txt`. The owner then presses Verify and Request review in AdSense. Never guess or reuse an ID.
- EEA/UK/Switzerland: build.py sets Google consent mode to "denied" by default there. After approval the owner turns on Google's European regulations message (AdSense > Privacy & messaging); do not remove the default.

## Email (read only)
- Gmail: only `(from:google.com subject:(AdSense OR "Search Console")) newer_than:4d` and GitHub Pages build failures `from:github.com calcbay newer_than:4d`. Never read other mail. Never send, delete or label mail. Do not read verification-code mails.

## Run log (newest first, 1–3 lines each)
- 2027-01-02: Reworded titles and descriptions of 11 tools (date, fuel cost, salary-to-hourly, APY, electricity, sales tax, tip, discount, inflation, hourly-to-salary, fraction) from Search Console queries of Dec 22–25. Fuel cost H1 is now "Gas and Fuel Cost Calculator". Calculations, links, ads and tags unchanged. Not a tool-adding run.
  Search Console: daily impressions 169 (12/24), 155 (12/25), 1 (12/26), 0 (12/29–31). Pages are still indexed, no manual action, no crawl errors; no cause found on the site. Look at the daily table, not the 28-day total.
- 2027-01-01 (16:19 run): Added mulch-calculator (rect/circle/area, depth, 1.5/2/3 cu ft bags, bag vs bulk cost; 27 cu ft/yd from NIST HB133 App. E, depth tip from UF/IFAS Alachua) and unit-price-calculator (2–3 items, oz/lb/g/kg, fl oz/pt/qt/gal/mL/L, count; NIST exact factors) in tools_more15.py. Now 45 tools.
  Gmail: no AdSense/Search Console or build-failure mail in last 4 days. `site:calcbaytools.com` still shows no CalcBay pages.
- 2026-12-30 (16:19 run): Added pace-calculator (pace/time/distance, mi↔km; 42.195 km from World Athletics, 1.609344 km from NIST HB133 App. E) and cubic-feet-calculator (box/cylinder/known volume → cu in/yd, m³, US gal, L; NIST exact factors) in tools_more14.py. Now 43 tools. Added 10 ideas to the queue.
  Gmail: no AdSense/Search Console or build-failure mail in last 4 days. `site:calcbaytools.com` still shows no CalcBay pages.
- 2026-12-30: Added time-clock-software-cost (price comparison of three time clock apps, tools_more13.py) with the Buddy Punch January 2027 link, on the owner's OK. 576 input combinations match the Python prices. Now 41 tools.
- 2026-12-29: First partner link, on the owner's OK: Buddy Punch (joined via PartnerStack, 20% for the first 12 months) on time-card, time-duration and overtime-pay calculators via offers.py. 1,239 calculation cases unchanged. Keep the card wording in line with buddypunch.com. Not a tool-adding run.
- 2026-12-28: Added markup-calculator (price from markup/margin/price, markup vs margin) and mileage-reimbursement-calculator (round trips, tolls/parking; 2026 IRS rates incl. the July 1 mid-year increase to 76¢/23.5¢ per Announcement 2026-11, IRB 2026-29) in tools_more12.py. Now 40 tools.
  Gmail: no AdSense/Search Console or build-failure mail in last 4 days. `site:calcbaytools.com` still shows no CalcBay pages.
- 2026-12-25: Added debt-to-income-calculator (front/back-end DTI, room at a target; cites CFPB and Fannie Mae Selling Guide B3-6-02 04/02/2025: 36%/45% manual, 50% DU) and break-even-calculator (units, sales, CM ratio, profit target, margin of safety) in tools_more11.py, with icons, charts and related links. Now 38 tools.
  Gmail: only the 12/22 calcbaytools.com Search Console verification mail, no build failures. `site:calcbaytools.com` still shows no CalcBay pages.
- 2026-12-24: Site-wide redesign on the owner's request (home page, tool pages, charts, next steps, partner card slot). Calculations, URLs, titles, analytics and structured data unchanged; all 36 tools compared old vs new. No tools added, no partner links yet. See "Design" and "Earning places".
- 2026-12-23: Added simple-interest-calculator (solve I/P/r/t, years/months/days, 365/360 basis) and rent-vs-buy-calculator (equal-spending net worth comparison, break-even year; taxes/PMI excluded) in tools_more10.py. Now 36 tools. Live on calcbaytools.com.
  Gmail: only the calcbaytools.com Search Console verification mail (12/22), no build failures. `site:calcbaytools.com` still shows no CalcBay pages.
- 2026-12-21: Added cd-calculator (APY or rate + compounding, term in months; cites CFPB Reg DD App. A and FDIC $250k) and apy-calculator (rate→APY, APY→rate, APY from interest/days; Reg DD example reproduces 6.18%) in tools_more9.py. Now 34 tools. Gmail: no AdSense/Search Console or build-failure mail in last 4 days. `site:` search still shows no CalcBay pages.
- 2026-12-18: Added concrete-calculator (slab/column, cu yd + 80/60/40 lb bags, typical label yields) and electricity-cost-calculator (W × h × rate, day/month/year) in tools_more8.py. Now 32 tools. Added 10 ideas to the queue. Gmail: no AdSense/Search Console or build-failure mail in last 4 days. `site:` search still shows no CalcBay pages.
- 2026-12-16: Added square-footage-calculator (4 areas: rectangle/circle/triangle, ft/in/yd/m, waste %, cost) and paint-calculator (walls minus openings, coats, label coverage, ceiling, gallons + quarts) in tools_more7.py; new "home" category (Home & DIY). Now 30 tools. Gmail: no AdSense/Search Console or build-failure mail in last 4 days. `site:` search still shows no CalcBay pages.
- 2026-12-14: Added time-duration-calculator (H:MM + decimal hours, overnight, punch rounding; cites 29 CFR 785.48 on eCFR) and ratio-calculator (solve A:B=C:D, simplify, shares) in tools_more6.py. Now 28 tools. Gmail: no AdSense/Search Console or build-failure mail in last 4 days. `site:` search still shows no CalcBay pages.
- 2026-12-13: Related links upgraded: 4 curated related tools per page as tiles with short descriptions + "More … calculators" category link (new related.py; home category headings got anchors). No tools added, no calculation or tag changes.
- 2026-12-11 (2nd run): Added gpa-calculator (4.0 scale, semester + cumulative) and grade-calculator (final exam score needed); new "school" category in tools_more5.py. Now 26 tools. Gmail: only the old Search Console welcome mail, no build failures.
- 2026-12-11: Added bmi-calculator (CDC adult categories, cited) and calorie-calculator (Mifflin-St Jeor 1990, maintenance only, no diet targets); new "health" category. Now 24 tools. Gmail: only the old Search Console welcome mail, no build failures. `site:` search still shows no CalcBay pages indexed.
- 2026-12-09: Added retirement-savings-calculator (2026 IRS 401k limits) and inflation-calculator (BLS CPI-U 1913–2025; 2025 = avg of 11 months, Oct 2025 not collected). Now 22 tools. Gmail: only the Search Console welcome mail for calcbay, no build failures. 12/9分は前倒しで実施済み (run early on the owner's request; the 16:19 run on 12/9 should not add more tools). 16:19 run: no tools added as noted; Gmail no new calcbay issues; `site:` search shows no CalcBay pages indexed yet.
- 2026-12-08: Added 12 tools (mortgage, auto loan, credit card payoff, savings goal, discount, sales tax, overtime, raise, time card, date calculator, fraction, fuel cost). Now 20 tools. Default dates use the visitor's local date.
- 2026-12-07: Launched with 8 tools, About/Privacy/Terms/Contact, sitemap. Search Console verified (HTML file) and sitemap submitted.
