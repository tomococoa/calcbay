"""Thirteenth batch of CalcBay tools (imported by tools.py)."""

MORE12 = [
# ---------------------------------------------------------------- Markup
dict(slug="markup-calculator", name="Markup Calculator", cat="money",
 short="Selling price from cost, with markup and margin side by side.",
 title="Markup Calculator – Price From Cost, Markup vs Margin",
 desc="Find a selling price from cost and markup, or from a target margin. Shows profit per unit, markup percent and gross margin side by side.",
 h1="Markup Calculator",
 lead="Enter what an item costs you, then a markup, a target margin or a selling price. The calculator fills in the rest: the price, the profit on each sale, the markup percent and the gross margin.",
 form="""<div class="row"><div><label for="c">Cost per item ($)</label><input id="c" inputmode="decimal" value="40"></div>
<div><label for="k">I know the</label><select id="k"><option value="mu">Markup %</option><option value="mg">Gross margin %</option><option value="pr">Selling price $</option></select></div>
<div><label for="v">Value</label><input id="v" inputmode="decimal" value="50"></div></div>
<div class="row"><div><label for="q">Quantity (optional)</label><input id="q" inputmode="decimal" value="1"></div></div>""",
 js="""bind(()=>{const c=num('c'),k=$('k').value,v=num('v'),q=Math.max(0,num('q')||1);
if(!(c>0)||!isFinite(v)){$('out').innerHTML='<div>Enter a cost above zero and a value.</div>';return}
let p;if(k==='mu')p=c*(1+v/100);else if(k==='mg'){if(!(v<100)){$('out').innerHTML='<div>A gross margin must be below 100%: at 100% the item would have to cost nothing.</div>';return}p=c/(1-v/100)}else p=v;
if(!(p>0)){$('out').innerHTML='<div>The selling price must be above zero.</div>';return}
const g=p-c,mu=g/c*100,mg=g/p*100;
$('out').innerHTML=`<div>Selling price</div><div class="big">${money(p)}</div><table>
<tr><td>Cost</td><td>${money(c)}</td></tr>
<tr><td>Selling price</td><td>${money(p)}</td></tr>
<tr><td>${g>=0?'Profit':'Loss'} per item</td><td>${money(Math.abs(g))}</td></tr>
<tr><td>Markup (profit ÷ cost)</td><td>${fmt(mu,2)}%</td></tr>
<tr><td>Gross margin (profit ÷ price)</td><td>${fmt(mg,2)}%</td></tr>
${q!==1?`<tr><td>Revenue for ${fmt(q,0)} items</td><td>${money(p*q)}</td></tr><tr><td>${g>=0?'Profit':'Loss'} for ${fmt(q,0)} items</td><td>${money(Math.abs(g*q))}</td></tr>`:''}</table>`})""",
 content="""<h2>Markup and margin: the two formulas</h2>
<p>Markup and gross margin both describe the same profit on a sale, but they divide it by different numbers. Markup compares the profit with what the item <i>cost you</i>. Margin compares the profit with what the customer <i>paid</i>. Because the price is always larger than the cost when you make a profit, the margin percent is always smaller than the markup percent for the same sale.</p>
<p><code>Profit = selling price − cost</code></p>
<p><code>Markup % = profit ÷ cost × 100</code></p>
<p><code>Gross margin % = profit ÷ selling price × 100</code></p>
<p>To set a price, run the formulas the other way:</p>
<ul><li>From a markup: <code>price = cost × (1 + markup ÷ 100)</code></li>
<li>From a target margin: <code>price = cost ÷ (1 − margin ÷ 100)</code></li></ul>
<h3>Worked example</h3>
<p>An item costs you $40.</p>
<ul><li>With a <b>50% markup</b>, the price is 40 × 1.5 = <b>$60</b>. The profit is $20, which is 20 ÷ 60 = <b>33.33%</b> of the price. So a 50% markup gives a 33.33% margin.</li>
<li>If you want a <b>50% margin</b> instead, the price is 40 ÷ (1 − 0.5) = <b>$80</b>. The profit is $40, which is a <b>100% markup</b> on cost.</li>
<li>If you already sell it for <b>$52</b>, the profit is $12: a markup of 12 ÷ 40 = <b>30%</b> and a margin of 12 ÷ 52 = <b>23.08%</b>.</li></ul>
<p>The gap between the two numbers grows as prices rise. Mixing them up is a common pricing slip: adding a 30% "margin" as if it were a markup gives a margin of only 23.08%, not 30%.</p>
<h3>Converting between markup and margin</h3>
<ul><li><code>Margin = markup ÷ (1 + markup)</code>. A 25% markup is 0.25 ÷ 1.25 = a 20% margin.</li>
<li><code>Markup = margin ÷ (1 − margin)</code>. A 30% margin is 0.3 ÷ 0.7 = a 42.86% markup.</li></ul>
<h3>What to put in "cost"</h3>
<p>Use the full cost of getting one item ready to sell: the purchase price plus freight in, packaging and any per-item fees you pay. Rent, wages and other costs that don't change with each sale are better handled with a break-even calculation, because they have to be spread over everything you sell.</p>
<h3>Assumptions</h3>
<ul><li>Margin here means gross margin per item. It does not subtract overhead, so it is not the same as net profit.</li>
<li>Sales tax is not part of the price. If you collect tax, it goes on top of the selling price shown.</li>
<li>A margin of 100% or more is not possible for an item with a cost, so the calculator stops at values below 100%.</li></ul>
<p>To see how many sales cover your fixed costs, use the <a href="../break-even-calculator/">break-even calculator</a>. To check a sale price after a discount, try the <a href="../discount-calculator/">discount calculator</a>.</p>""",
 faq=[("What is the difference between markup and margin?", "Markup is profit divided by cost. Margin is profit divided by the selling price. An item that costs $40 and sells for $60 has a 50% markup and a 33.33% margin."),
      ("How do I calculate a selling price from a markup?", "Multiply the cost by one plus the markup as a decimal. A $40 cost with a 50% markup is 40 × 1.5 = $60."),
      ("How do I price an item for a target margin?", "Divide the cost by one minus the margin as a decimal. For a 50% margin on a $40 cost, the price is 40 ÷ 0.5 = $80."),
      ("Can a markup be more than 100%?", "Yes. A markup of 100% doubles the cost, and higher markups are common for low-cost items. Margin is different: it always stays below 100% when the item has a cost.")],
 related=["break-even-calculator", "discount-calculator", "percentage-calculator"]),

# ---------------------------------------------------------------- Mileage reimbursement
dict(slug="mileage-reimbursement-calculator", name="Mileage Reimbursement Calculator", cat="money",
 short="Miles × rate, with 2026 IRS standard mileage rates.",
 title="Mileage Reimbursement Calculator – 2026 IRS Rates",
 desc="Work out mileage reimbursement from miles driven and a per-mile rate. Includes the 2026 IRS standard mileage rates, round trips, tolls and parking.",
 h1="Mileage Reimbursement Calculator",
 lead="Enter the miles for one trip, how many trips you made and the rate per mile. Pick a 2026 IRS standard mileage rate or type the rate your employer uses. Tolls and parking can be added on top.",
 form="""<div class="row"><div><label for="mi">Miles per trip (one way)</label><input id="mi" inputmode="decimal" value="18"></div>
<div><label for="rt">Round trip?</label><select id="rt"><option value="2">Yes, count both ways</option><option value="1">No, one way only</option></select></div>
<div><label for="tr">Number of trips</label><input id="tr" inputmode="decimal" value="12"></div></div>
<div class="row"><div><label for="rate">Rate per mile</label><select id="rate">
<option value="76">IRS business, Jul–Dec 2026: 76¢</option>
<option value="72.5">IRS business, Jan–Jun 2026: 72.5¢</option>
<option value="23.5">IRS medical or military moving, Jul–Dec 2026: 23.5¢</option>
<option value="20.5">IRS medical or military moving, Jan–Jun 2026: 20.5¢</option>
<option value="14">IRS charitable, 2026: 14¢</option>
<option value="70">IRS business, 2025: 70¢</option>
<option value="c">Other rate (enter below)</option></select></div>
<div><label for="cr">Other rate (cents per mile)</label><input id="cr" inputmode="decimal" value="65"></div>
<div><label for="tp">Tolls and parking ($)</label><input id="tp" inputmode="decimal" value="24"></div></div>""",
 js="""bind(()=>{const m=num('mi'),t=num('tr'),w=+$('rt').value,s=$('rate').value,r=(s==='c'?num('cr'):+s)/100,x=Math.max(0,num('tp')||0);
if(!(m>0&&t>0)||!(r>=0)){$('out').innerHTML='<div>Enter the miles, the number of trips and a rate.</div>';return}
const M=m*w*t,a=M*r;
$('out').innerHTML=`<div>Total reimbursement</div><div class="big">${money(a+x)}</div><table>
<tr><td>Total miles</td><td>${fmt(M,1)}</td></tr>
<tr><td>Rate per mile</td><td>${money(r)}</td></tr>
<tr><td>Mileage amount</td><td>${money(a)}</td></tr>
<tr><td>Tolls and parking</td><td>${money(x)}</td></tr>
<tr><td>Per trip</td><td>${money((a+x)/t)}</td></tr>
<tr><td>Same miles at 76¢</td><td>${money(M*0.76)}</td></tr>
<tr><td>Same miles at 72.5¢</td><td>${money(M*0.725)}</td></tr></table>`})""",
 content="""<h2>How mileage reimbursement is calculated</h2>
<p>Mileage reimbursement pays you back for using your own car for work by a fixed amount for each mile driven. The rate is meant to cover gas, wear and tear, insurance and depreciation together, so you don't have to track each of those costs.</p>
<p><code>Mileage amount = miles per trip × 2 (if round trip) × number of trips × rate per mile</code></p>
<p><code>Total = mileage amount + tolls + parking</code></p>
<p>Tolls and parking fees for business trips are usually paid back separately because the per-mile rate does not include them.</p>
<h3>2026 IRS standard mileage rates</h3>
<p>The IRS set the 2026 rates in Notice 2026-10 and raised the business, medical and moving rates from July 1, 2026 in Announcement 2026-11, citing higher fuel prices (<a href="https://www.irs.gov/tax-professionals/standard-mileage-rates" rel="noopener">IRS standard mileage rates</a>; <a href="https://www.irs.gov/irb/2026-29_irb" rel="noopener">Internal Revenue Bulletin 2026-29</a>).</p>
<table><tr><th>Use of the car</th><th>Jan 1 – Jun 30, 2026</th><th>Jul 1 – Dec 31, 2026</th></tr>
<tr><td>Business</td><td>72.5¢ per mile</td><td>76¢ per mile</td></tr>
<tr><td>Medical, and moving for certain active-duty military</td><td>20.5¢ per mile</td><td>23.5¢ per mile</td></tr>
<tr><td>Charitable</td><td>14¢ per mile</td><td>14¢ per mile</td></tr></table>
<p>For comparison, the 2025 business rate was 70¢ per mile. The charitable rate is set in the tax code rather than by the IRS each year, which is why it did not change. Use the rate for the date of each trip: miles driven in June 2026 use 72.5¢ and miles driven in July use 76¢.</p>
<h3>Worked example</h3>
<p>You drive 18 miles each way to visit a client site, 12 times in a month, and pay $24 in parking.</p>
<ul><li>Total miles: 18 × 2 × 12 = <b>432 miles</b></li>
<li>At 76¢: 432 × 0.76 = <b>$328.32</b></li>
<li>With parking: 328.32 + 24 = <b>$352.32</b></li></ul>
<p>The same 432 miles in the first half of 2026, at 72.5¢, come to $313.20, which is $15.12 less. If a log covers both halves of the year, split it at July 1: 100 miles in June and 150 in July give 100 × 0.725 + 150 × 0.76 = $186.50.</p>
<h3>Employer rates and the IRS rate</h3>
<p>The IRS rates are optional figures for working out a deductible car cost. Employers are free to pay a different rate, and many use the IRS business rate as their own. If your employer has a written rate, choose "Other rate" and enter it in cents. Whether a payment is taxable to you depends on your employer's plan and records, so check with your payroll team or a tax professional for your situation.</p>
<h3>Keeping a mileage log</h3>
<ul><li>Write down the date, the start and end point, the purpose and the miles for each trip.</li>
<li>Your regular commute between home and your usual workplace is generally not business mileage.</li>
<li>Keep toll and parking receipts with the log.</li></ul>
<h3>Assumptions</h3><ul><li>Every trip has the same length. For trips of different lengths, add up the miles and enter them as one trip.</li><li>Only one rate applies to all the miles entered.</li></ul>
<p>To estimate what the gas for a trip actually costs, use the <a href="../fuel-cost-calculator/">fuel cost calculator</a>.</p>""",
 faq=[("What is the IRS mileage rate for 2026?", "For business driving it is 72.5 cents per mile from January 1 to June 30, 2026, and 76 cents per mile from July 1 to December 31, 2026. The medical and military moving rate is 20.5 cents, then 23.5 cents, and the charitable rate is 14 cents all year."),
      ("How do I calculate mileage reimbursement?", "Multiply the miles driven by the rate per mile, then add tolls and parking. 432 miles at 76 cents is $328.32, and $24 of parking brings it to $352.32."),
      ("Does my employer have to use the IRS rate?", "The IRS rate is a standard figure, not a required payment rate. Employers can set their own rate, so check your company's policy."),
      ("Does the mileage rate include gas?", "Yes. The per-mile rate is meant to cover gas, maintenance, insurance and depreciation together. Tolls and parking are not included and are usually added separately.")],
 related=["fuel-cost-calculator", "auto-loan-calculator", "time-card-calculator"]),
]
