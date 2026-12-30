"""Fourteenth batch of CalcBay tools (imported by tools.py): time clock software cost comparison.

PRICES are list prices, billed monthly, read on each company's own pricing page on CHECKED. Every figure on the page
(calculator, tables, examples) comes from this block, so a price change is one edit here plus `python3 build.py`.
"""
import json

CHECKED = "December 30, 2026"
# need codes: g = phone clock-in with a location check, k = shared tablet, o = overtime tools, t = time off tracking
# Each plan: name, what the page lists for it, base per month, per person, per location, max people, max locations.
APPS = [
    dict(app="Buddy Punch", plans=[
        dict(n="Starter", has="got", base=19, person=5.99, loc=0, maxp=0, maxl=0),
        dict(n="Pro", has="gkot", base=19, person=7.99, loc=0, maxp=0, maxl=0)]),
    dict(app="Homebase", plans=[
        dict(n="Basic", has="k", base=0, person=0, loc=0, maxp=10, maxl=1),
        dict(n="Essentials", has="gk", base=0, person=0, loc=30, maxp=0, maxl=0),
        dict(n="Plus", has="gkot", base=0, person=0, loc=70, maxp=0, maxl=0)]),
    dict(app="Clockify", plans=[
        dict(n="Free", has="", base=0, person=0, loc=0, maxp=5, maxl=0),
        dict(n="Basic", has="k", base=0, person=4.99, loc=0, maxp=0, maxl=0),
        dict(n="Standard", has="kot", base=0, person=6.99, loc=0, maxp=0, maxl=0),
        dict(n="Pro", has="gkot", base=0, person=9.99, loc=0, maxp=0, maxl=0)]),
]


def pick(app, people, locations, needs):
    """Cheapest listed plan that has every need and room for the team -> (plan name, monthly price)."""
    best = None
    for p in app["plans"]:
        if all(x in p["has"] for x in needs) and not (p["maxp"] and people > p["maxp"]) and not (p["maxl"] and locations > p["maxl"]):
            c = round(p["base"] + p["person"] * people + p["loc"] * locations, 2)
            if best is None or c < best[1]:
                best = (p["n"], c)
    return best


def _m(v):
    return "$0" if v == 0 else f"${v:,.2f}"


def _table(needs, rows):
    head = "".join(f"<th>{a['app']}</th>" for a in APPS)
    body = ""
    for people, loc in rows:
        cells = "".join("<td>{1} ({0})</td>".format(*(lambda r: (r[0], _m(r[1])))(pick(a, people, loc, needs))) for a in APPS)
        body += f"<tr><td>{people} people, {loc} location{'s' if loc > 1 else ''}</td>{cells}</tr>"
    return f"<table><tr><th>Team</th>{head}</tr>{body}</table>"


_bp, _hb, _cl = (pick(a, 10, 1, "go") for a in APPS)
# Largest team for which Buddy Punch Starter costs less than Homebase Plus, for 1 and 2 locations.
_x1, _x2 = (max(n for n in range(1, 500) if pick(APPS[0], n, L, "go")[1] < pick(APPS[1], n, L, "go")[1]) for L in (1, 2))

MORE13 = [
dict(slug="time-clock-software-cost", name="Time Clock Software Cost", cat="time",
 short="Compare monthly prices of three time clock apps for your team.",
 title="Time Clock Software Cost: 3 Apps Compared by Team Size",
 desc="See what Buddy Punch, Homebase and Clockify would cost per month for your team size, locations and must-have features, using their published list prices.",
 h1="Time Clock Software Cost: 3 Apps Compared",
 lead="Enter your team size and the features you need. The calculator finds the lowest-priced plan at Buddy Punch, Homebase and Clockify that lists all of them, and what it costs each month.",
 form="""<div class="row"><div><label for="n">People who clock in</label><input id="n" inputmode="numeric" value="10"></div>
<div><label for="l">Work locations</label><input id="l" inputmode="numeric" value="1"></div></div>
<div class="row"><div><label for="ng">Clock in by phone, with a location check</label><select id="ng"><option value="1">Need it</option><option value="0">Not needed</option></select></div>
<div><label for="no">Overtime rules or reports</label><select id="no"><option value="1">Need it</option><option value="0">Not needed</option></select></div></div>
<div class="row"><div><label for="nk">Clock in on one shared tablet</label><select id="nk"><option value="0">Not needed</option><option value="1">Need it</option></select></div>
<div><label for="nt">Time off tracking</label><select id="nt"><option value="0">Not needed</option><option value="1">Need it</option></select></div></div>""",
 js="const APPS=" + json.dumps([dict(a=a["app"], p=[[p["n"], p["has"], p["base"], p["person"], p["loc"], p["maxp"], p["maxl"]] for p in a["plans"]]) for a in APPS], separators=(",", ":")) + """;
bind(()=>{const n=Math.floor(num('n')),l=Math.floor(num('l'));if(!(n>=1&&l>=1)){$('out').innerHTML='<div>Enter at least one person and one location.</div>';return}
const need=['g','o','k','t'].filter(x=>$('n'+x).value==='1');
const r=APPS.map(a=>{let b=null;a.p.forEach(p=>{if(!need.every(x=>p[1].includes(x))||(p[5]&&n>p[5])||(p[6]&&l>p[6]))return;const c=Math.round((p[2]+p[3]*n+p[4]*l)*100)/100;if(!b||c<b.c)b={a:a.a,p:p[0],c}});return b}).sort((x,y)=>x.c-y.c);
const lo=r[0].c,w=r.filter(x=>x.c===lo);
$('out').innerHTML=`<div>Lowest list price per month</div><div class="big">${money(lo)}</div><table>
${r.map(x=>`<tr><td>${x.a} ${x.p}</td><td>${money(x.c)}</td></tr>`).join('')}
<tr><td>Lowest price per person</td><td>${money(lo/n)}</td></tr>
<tr><td>Lowest price for 12 months</td><td>${money(lo*12)}</td></tr></table><p class="note">${w.map(x=>x.a+' '+x.p).join(' and ')} ${w.length>1?'have':'has'} the lowest list price for these choices. Billed monthly, before tax and without payroll.</p>`})""",
 content=f"""<h2>How the three apps charge</h2>
<p>Prices are list prices for month-to-month billing, read on each company's own pricing page on {CHECKED}. We have not tested the apps, so this page compares what the companies publish: price and listed features. CalcBay can earn a commission from Buddy Punch if you sign up through the link on this page. We have no such link for Homebase or Clockify, and the calculator treats all three the same way.</p>
<ul><li><b>Buddy Punch</b> charges a $19 monthly base fee plus a price per person: $5.99 on Starter and $7.99 on Pro. Administrators are free. There is no free plan, but there is a 14-day trial with no credit card. (<a href="https://buddypunch.com/pricing/" rel="nofollow">Buddy Punch pricing</a>)</li>
<li><b>Homebase</b> charges per location, not per person: $30 on Essentials and a regular price of $70 on Plus. Basic is free for one location and up to 10 employees. (<a href="https://www.joinhomebase.com/pricing" rel="nofollow">Homebase pricing</a>)</li>
<li><b>Clockify</b> charges per person with no base fee: $4.99 on Basic, $6.99 on Standard and $9.99 on Pro. It is free for up to 5 users. Every active user takes a paid seat, managers included, so count them too. (<a href="https://clockify.me/pricing" rel="nofollow">Clockify pricing</a>)</li></ul>
<h3>Which plan has which feature</h3>
<table><tr><th>Feature</th><th>Buddy Punch</th><th>Homebase</th><th>Clockify</th></tr>
<tr><td>Phone clock-in with location</td><td>Starter</td><td>Essentials</td><td>Pro</td></tr>
<tr><td>Shared tablet</td><td>Pro</td><td>Basic</td><td>Basic</td></tr>
<tr><td>Overtime rules or reports</td><td>Starter</td><td>Plus</td><td>Standard</td></tr>
<tr><td>Time off tracking</td><td>Starter</td><td>Plus</td><td>Standard</td></tr></table>
<p>Each cell is the lowest plan that lists the feature. The features are similar, not identical. For example, Buddy Punch records the location with each punch, while Homebase describes a location-based clock-in on its phone app.</p>
<h3>Worked example</h3>
<p>A shop has 10 people at one location and needs phone clock-in with a location check and overtime tools. Buddy Punch {_bp[0]} is $19 + 10 × $5.99 = <b>{_m(_bp[1])}</b>. Homebase {_hb[0]} is 1 × $70 = <b>{_m(_hb[1])}</b>. Clockify {_cl[0]} is 10 × $9.99 = <b>{_m(_cl[1])}</b>.</p>
<h2>Team size and locations change the answer</h2>
<p>These are the prices with phone clock-in, a location check and overtime tools:</p>
{_table("go", [(5, 1), (8, 1), (10, 1), (25, 1), (15, 2), (20, 2)])}
<p>A price per person suits a small team, and a price per location suits many people in one place. With these two features, Buddy Punch Starter costs less than Homebase Plus for up to {_x1} people at one location, or up to {_x2} people spread over two.</p>
<h3>When a free plan is enough</h3>
<p>If you only need start and end times, set every feature to “Not needed”. Homebase Basic then covers up to 10 people at one location and Clockify Free covers up to 5 people, both at $0:</p>
{_table("", [(5, 1), (10, 1), (15, 1), (25, 1)])}
<p>One limit to check first: Homebase Basic lists timesheet storage of up to 90 days, so download your records before they expire.</p>
<h2>Do you need an app at all?</h2>
<p>Federal law does not require one. The U.S. Department of Labor says that employers may use any timekeeping method they choose, as long as it is complete and accurate. Time cards and similar records should be kept for two years, and payroll records for at least three. (<a href="https://www.dol.gov/agencies/whd/fact-sheets/21-flsa-recordkeeping" rel="nofollow">DOL Fact Sheet 21</a>) State rules can ask for more.</p>
<p>For a few people with steady hours, a paper sheet and our <a href="https://calcbaytools.com/time-card-calculator/">time card calculator</a> can do the job. An app starts to pay off when the adding up takes longer than it is worth. If totaling time cards takes 3 hours a month and that time is worth $25 an hour, it costs you $75 a month, which you can compare with the prices above.</p>
<h3>What to check before you sign up</h3>
<ul><li><b>Payroll:</b> make sure the app exports to the payroll service you use. Buddy Punch and Homebase sell their own payroll as a paid extra.</li><li><b>Overtime:</b> test one real week and compare it with the <a href="https://calcbaytools.com/overtime-pay-calculator/">overtime pay calculator</a>.</li><li><b>Records:</b> ask how long timesheets are kept and how to download them.</li><li><b>Annual billing:</b> it is cheaper per month at all three, but you pay for the year up front.</li></ul>""",
 faq=[("How much does time clock software cost per month?", f"For 10 people at one location with phone clock-in and overtime tools, list prices run from {_m(min(_bp[1], _hb[1], _cl[1]))} to {_m(max(_bp[1], _hb[1], _cl[1]))} a month across these three apps. Basic time tracking can be free for small teams."),
      ("Is there a free time clock app for employees?", "Homebase Basic is free for one location and up to 10 employees, and Clockify is free for up to 5 users. Both leave out some features, such as location checks and overtime tools. Buddy Punch has a 14-day free trial but no free plan."),
      ("Is it better to pay per person or per location?", "Per person usually costs less for a small team or for a team spread over several sites. Per location usually costs less when many people work in one place."),
      ("Does the law require a time clock?", "Federal law does not require a time clock. Employers must keep complete and accurate records of hours worked for employees covered by minimum wage and overtime rules, and can choose the method.")],
 related=["time-card-calculator", "overtime-pay-calculator", "time-duration-calculator"]),
]
