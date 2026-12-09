"""Fourth batch of CalcBay tools (imported by tools.py)."""

# CPI-U, U.S. city average, all items, annual averages (1982-84=100), from the U.S. Bureau of Labor Statistics.
# 1913-2020: BLS historical CPI-U table. 2021-2024: average of the 12 monthly values BLS publishes.
# 2025: average of the 11 published months (BLS did not collect October 2025 data).
_CPI_VALUES = """9.9 10.0 10.1 10.9 12.8 15.1 17.3 20.0 17.9 16.8 17.1 17.1 17.5 17.7 17.4 17.1 17.1 16.7 15.2 13.7
13.0 13.4 13.7 13.9 14.4 14.1 13.9 14.0 14.7 16.3 17.3 17.6 18.0 19.5 22.3 24.1 23.8 24.1 26.0 26.5 26.7 26.9 26.8
27.2 28.1 28.9 29.1 29.6 29.9 30.2 30.6 31.0 31.5 32.4 33.4 34.8 36.7 38.8 40.5 41.8 44.4 49.3 53.8 56.9 60.6 65.2
72.6 82.4 90.9 96.5 99.6 103.9 107.6 109.6 113.6 118.3 124.0 130.7 136.2 140.3 144.5 148.2 152.4 156.9 160.5 163.0
166.6 172.2 177.1 179.9 184.0 188.9 195.3 201.6 207.342 215.303 214.537 218.056 224.939 229.594 232.957 236.736
237.017 240.007 245.120 251.107 255.657 258.811 270.970 292.655 304.702 313.689 321.943""".split()
_FIRST, _LAST = 1913, 2025
assert len(_CPI_VALUES) == _LAST - _FIRST + 1


def _year_options(selected):
    return "".join(
        f'<option value="{y}"{" selected" if y == selected else ""}>{y}{"*" if y == 2025 else ""}</option>'
        for y in range(_LAST, _FIRST - 1, -1))


MORE3 = [
# ---------------------------------------------------------------- retirement savings
dict(slug="retirement-savings-calculator", name="Retirement Savings Calculator", cat="money",
 short="Project your 401(k) balance with raises and an employer match.",
 title="Retirement Calculator – 401(k) Growth with Employer Match",
 desc="Project what your 401(k) or retirement account could grow to by retirement, including your contributions, an employer match, salary raises and inflation.",
 h1="Retirement Savings Calculator",
 lead="See how your current balance, yearly contributions and an employer match could add up by the age you plan to retire.",
 form="""<div class="row"><div><label for="age">Current age</label><input id="age" inputmode="numeric" value="35"></div>
<div><label for="ret">Retirement age</label><input id="ret" inputmode="numeric" value="65"></div></div>
<div class="row"><div><label for="bal">Current balance ($)</label><input id="bal" inputmode="decimal" value="50000"></div>
<div><label for="sal">Annual salary ($)</label><input id="sal" inputmode="decimal" value="75000"></div></div>
<div class="row"><div><label for="c">Your contribution (% of salary)</label><input id="c" inputmode="decimal" value="10"></div>
<div><label for="raise">Salary increase per year (%)</label><input id="raise" inputmode="decimal" value="2"></div></div>
<div class="row"><div><label for="mr">Employer match (% of your contribution)</label><input id="mr" inputmode="decimal" value="50"></div>
<div><label for="mcap">Match limit (% of salary)</label><input id="mcap" inputmode="decimal" value="6"></div></div>
<div class="row"><div><label for="r">Annual return (%)</label><input id="r" inputmode="decimal" value="6"></div>
<div><label for="inf">Inflation (%)</label><input id="inf" inputmode="decimal" value="2.5"></div></div>""",
 js="""bind(()=>{const age=Math.round(num('age')),N=Math.round(num('ret'))-age,S=num('sal'),c=num('c')/100,g=(num('raise')||0)/100,
mr=(num('mr')||0)/100,mc=(num('mcap')||0)/100,r=num('r')/100,inf=(num('inf')||0)/100,b0=num('bal')||0;
if(!(N>0)||!(S>=0)||!isFinite(c)||!isFinite(r)){$('out').innerHTML='<div>Enter a retirement age above your current age.</div>';return}
let b=b0,E=0,M=0;for(let i=0;i<N;i++){const s=S*Math.pow(1+g,i),e=s*c,m=s*Math.min(c,mc)*mr;b=b*(1+r)+e+m;E+=e;M+=m}
const e1=S*c,lim=age>=60&&age<=63?35750:age>=50?32500:24500;
$('out').innerHTML=`<div>Estimated balance at age ${age+N}</div><div class="big">${money(b)}</div><table>
<tr><td>In today's dollars (after ${fmt(inf*100,2)}% inflation)</td><td>${money(b/Math.pow(1+inf,N))}</td></tr>
<tr><td>Years of saving</td><td>${N}</td></tr><tr><td>Starting balance</td><td>${money(b0)}</td></tr>
<tr><td>Your contributions</td><td>${money(E)}</td></tr><tr><td>Employer match</td><td>${money(M)}</td></tr>
<tr><td>Investment growth</td><td>${money(b-b0-E-M)}</td></tr>
<tr><td>Your contribution this year</td><td>${money(e1)}</td></tr><tr><td>Employer match this year</td><td>${money(S*Math.min(c,mc)*mr)}</td></tr></table>
${e1>lim?`<p>Your contribution this year is above the 2026 IRS employee limit for your age (${money(lim)} including catch-up). Amounts above the limit cannot go into a 401(k).</p>`:''}`})""",
 content="""<h2>How the retirement projection works</h2>
<p>The calculator steps through each year until retirement. Every year the balance earns the annual return, and then your contribution and your employer's match are added: <code>balance = balance × (1 + return) + your contribution + match</code>. Your salary grows by the yearly raise you enter, so your contributions grow with it.</p>
<h3>How an employer match is calculated</h3><p>A common formula is "50% of what you contribute, up to 6% of salary." That means the employer adds half of your contribution, but only on the first 6% of pay. On a $75,000 salary, contributing 10% puts $7,500 into the plan; the match is 50% of 6% of salary, or <b>$2,250</b>. Contributing less than the match limit leaves part of the match unused. Enter your own plan's formula in the two match fields.</p>
<h3>Worked example</h3><p>A 35-year-old with $50,000 saved and a $75,000 salary contributes 10% with the match above. With 2% yearly raises and a 6% average annual return, the account reaches about <b>$1,245,631</b> at 65. Over those 30 years they contribute $304,260.59, the employer adds $91,278.18, and investment growth supplies about $800,092. With 2.5% yearly inflation, that balance is worth about <b>$593,846</b> in today's dollars. With a 0% return, the same contributions would add up to only $445,538.77, which shows how much of a long-term balance comes from compounding.</p>
<h3>2026 contribution limits</h3><p>For 2026 the IRS limit on employee contributions to a 401(k), 403(b) and most 457 plans is $24,500. Workers age 50 and over can add a catch-up contribution of $8,000, and workers age 60 to 63 have a higher catch-up limit of $11,250. Employer matching contributions are counted separately from this employee limit. The calculator warns you if this year's contribution is above the limit for your age. Limits are adjusted for inflation, so check the current year's figures. Source: <a href="https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500" rel="noopener">IRS, 401(k) limit increases to $24,500 for 2026</a>.</p>
<h3>Assumptions and limits</h3><ul><li>The return is treated as the same every year. Real investment returns go up and down, and can be negative.</li><li>Contributions are added once a year at the end of the year, which slightly understates growth compared with deposits each paycheck.</li><li>Fees, taxes, vesting schedules and withdrawals are not included.</li><li>The "today's dollars" figure divides the result by the inflation you enter, compounded over the years.</li></ul>
<p>This is a projection for planning, not a prediction or financial advice.</p>""",
 faq=[("How much will my 401(k) be worth when I retire?", "It depends on your balance, contributions, match, return and years left. Enter your numbers above to see one projection, then try lower returns to see a range."),
      ("What does a 50% match up to 6% mean?", "Your employer adds 50 cents for each dollar you contribute, on contributions up to 6% of your salary, so the most it adds is 3% of salary."),
      ("What is the 401(k) contribution limit for 2026?", "The IRS employee limit is $24,500 for 2026, plus an $8,000 catch-up at age 50 and over, or $11,250 for ages 60 to 63."),
      ("Why show the balance in today's dollars?", "Prices rise over time, so a future dollar buys less. Adjusting for inflation shows what the balance would be worth at today's prices.")],
 related=["compound-interest-calculator", "savings-goal-calculator", "raise-calculator", "inflation-calculator"]),

# ---------------------------------------------------------------- inflation
dict(slug="inflation-calculator", name="Inflation Calculator", cat="money",
 short="What a dollar amount from one year is worth in another, using CPI.",
 title="Inflation Calculator – Value of the Dollar by Year (CPI)",
 desc="Find what an amount of money from one year is worth in another year using U.S. CPI-U data from 1913 to 2025. See total and average yearly inflation.",
 h1="Inflation Calculator",
 lead="Enter an amount and two years to see the equivalent value based on the U.S. Consumer Price Index.",
 form=f"""<label for="amt">Amount ($)</label><input id="amt" inputmode="decimal" value="100">
<div class="row"><div><label for="from">In the year</label><select id="from">{_year_options(2000)}</select></div>
<div><label for="to">Is worth in the year</label><select id="to">{_year_options(2025)}</select></div></div>""",
 js="""const CPI='""" + " ".join(_CPI_VALUES) + """'.split(' ').map(Number),Y0=1913;
bind(()=>{const a=num('amt'),f=+$('from').value,t=+$('to').value,cf=CPI[f-Y0],ct=CPI[t-Y0],v=a*ct/cf,n=Math.abs(t-f);
const avg=n?(Math.pow(Math.max(ct,cf)/Math.min(ct,cf),1/n)-1)*100:0;
$('out').innerHTML=`<div>${money(a)} in ${f} equals</div><div class="big">${money(v)} in ${t}</div><table>
<tr><td>Total price change</td><td>${fmt((ct/cf-1)*100,2)}%</td></tr><tr><td>Average per year</td><td>${fmt(avg,2)}%</td></tr>
<tr><td>CPI-U ${f}</td><td>${CPI[f-Y0]}</td></tr><tr><td>CPI-U ${t}</td><td>${CPI[t-Y0]}</td></tr>
<tr><td>Buying power of $1 from ${f} in ${t}</td><td>${money(cf/ct)}</td></tr></table>
${f===2025||t===2025?'<p>* 2025 is the average of the 11 months BLS published; October 2025 data was not collected.</p>':''}`})""",
 content="""<h2>How the inflation calculator works</h2>
<p>The calculator uses the Consumer Price Index for All Urban Consumers (CPI-U), published by the U.S. Bureau of Labor Statistics (BLS). The CPI tracks the average price of a basket of goods and services. To move an amount from one year to another, multiply it by the ratio of the two years' index values: <code>value in year B = amount × CPI(B) ÷ CPI(A)</code>.</p>
<h3>Worked examples</h3><p>The CPI-U annual average was 172.2 in 2000 and 321.943 in 2025. So $100 in 2000 had about the same buying power as <b>$186.96</b> in 2025, a total increase of 86.96%, or about 2.53% a year on average. Over a shorter, faster period, $1,000 in 2020 (index 258.811) equals about <b>$1,243.93</b> in 2025, an average of about 4.46% a year. Going back much further, $1 in 1970 equals about $8.30 in 2025.</p>
<h3>Comparing a raise with inflation</h3><p>Inflation is a useful yardstick for pay. If your salary was $50,000 in 2020, the same buying power in 2025 takes about $62,196.54, because prices rose about 24.39% over those five years. A salary that grew less than that lost purchasing power, even though the number on the paycheck went up. The same idea works for rent, tuition, or the price of anything you remember paying years ago.</p>
<h3>Why prices rose faster in some years</h3><p>Inflation is not steady. Prices fell in parts of the early 1930s, climbed quickly in the late 1970s and early 1980s, and rose sharply again in 2021 and 2022. The average yearly rate shown above smooths these swings into a single figure for the period you choose.</p>
<h3>Going backward in time</h3><p>You can also pick a later "from" year and an earlier "to" year. For example, $1,000 in 2025 had the buying power of about $803.90 in 2020 dollars.</p>
<h3>About the data</h3><ul><li>Values are annual averages of the CPI-U, U.S. city average, all items, not seasonally adjusted (1982–84 = 100).</li><li>1913–2020 come from the BLS historical CPI-U table. 2021–2025 are the averages of the monthly index values BLS publishes. BLS did not collect October 2025 data because of the 2025 lapse in appropriations, so the 2025 figure here averages the other 11 months and may differ slightly from an official annual value.</li><li>The CPI is an average for urban consumers across the country. Your own inflation depends on where you live and what you buy.</li></ul>
<p>Sources: <a href="https://www.bls.gov/cpi/tables/supplemental-files/historical-cpi-u-202101.pdf" rel="noopener">BLS historical CPI-U table</a> and <a href="https://www.bls.gov/regions/mid-atlantic/data/consumerpriceindexhistorical_us_table.htm" rel="noopener">BLS CPI-U monthly index values</a>.</p>""",
 faq=[("How much is $100 from 2000 worth today?", "Using the CPI-U annual averages, $100 in 2000 is about $186.96 in 2025 dollars."),
      ("What is CPI-U?", "The Consumer Price Index for All Urban Consumers, the most widely quoted U.S. inflation measure, published monthly by the Bureau of Labor Statistics."),
      ("Why does my result differ from other inflation calculators?", "Some use monthly values instead of annual averages, or a different index. Small differences are normal."),
      ("Can I use this to adjust a salary for inflation?", "Yes. Enter the old salary and the two years to see the equivalent salary at the later year's prices.")],
 related=["compound-interest-calculator", "raise-calculator", "retirement-savings-calculator"]),
]
