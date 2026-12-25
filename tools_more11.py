"""Twelfth batch of CalcBay tools (imported by tools.py)."""

MORE11 = [
# ---------------------------------------------------------------- Debt-to-income
dict(slug="debt-to-income-calculator", name="Debt-to-Income Ratio Calculator", cat="money",
 short="Front-end and back-end DTI from income and monthly debts.",
 title="Debt-to-Income Ratio Calculator – Front-End and Back-End DTI",
 desc="Find your debt-to-income ratio from gross income and monthly debts. Shows front-end (housing) and back-end DTI and the payment room left at a target.",
 h1="Debt-to-Income Ratio Calculator",
 lead="Enter your gross income before taxes and the minimum monthly payments on your debts. The calculator shows your housing ratio, your total debt-to-income ratio and how much payment room is left under a target you choose.",
 form="""<div class="row"><div><label for="inc">Gross income before taxes ($)</label><input id="inc" inputmode="decimal" value="78000"></div>
<div><label for="per">Income period</label><select id="per"><option value="y">Per year</option><option value="m">Per month</option></select></div>
<div><label for="oi">Other gross income ($ per month)</label><input id="oi" inputmode="decimal" value="0"></div></div>
<h3>Monthly debt payments</h3>
<div class="row"><div><label for="hs">Rent or mortgage payment ($)</label><input id="hs" inputmode="decimal" value="1650"></div>
<div><label for="al">Auto loans ($)</label><input id="al" inputmode="decimal" value="420"></div>
<div><label for="sl">Student loans ($)</label><input id="sl" inputmode="decimal" value="230"></div></div>
<div class="row"><div><label for="cc">Credit card minimum payments ($)</label><input id="cc" inputmode="decimal" value="95"></div>
<div><label for="pl">Personal loans ($)</label><input id="pl" inputmode="decimal" value="0"></div>
<div><label for="od">Other debts, e.g. support or lease ($)</label><input id="od" inputmode="decimal" value="0"></div></div>
<div class="row"><div><label for="tg">Target DTI (%)</label><input id="tg" inputmode="decimal" value="36"></div></div>""",
 js="""bind(()=>{const g=k=>Math.max(0,num(k)||0),inc=(($('per').value==='y'?g('inc')/12:g('inc'))+g('oi')),h=g('hs'),o=g('al')+g('sl')+g('cc')+g('pl')+g('od'),d=h+o,T=num('tg')/100;
if(!(inc>0)){$('out').innerHTML='<div>Enter your gross income to see the ratio.</div>';return}
const room=inc*T-d,hm=inc*T-o,need=T>0?d/T:NaN;
$('out').innerHTML=`<div>Debt-to-income ratio (back-end)</div><div class="big">${fmt(d/inc*100,2)}%</div><table>
<tr><td>Gross monthly income</td><td>${money(inc)}</td></tr>
<tr><td>Housing payment</td><td>${money(h)}</td></tr>
<tr><td>Other monthly debts</td><td>${money(o)}</td></tr>
<tr><td>Total monthly debts</td><td>${money(d)}</td></tr>
<tr><td>Front-end ratio (housing only)</td><td>${fmt(h/inc*100,2)}%</td></tr>
<tr><td>Back-end ratio (all debts)</td><td>${fmt(d/inc*100,2)}%</td></tr>
<tr><td>Left after debt payments</td><td>${money(Math.max(0,inc-d))}</td></tr>
${T>0?`<tr><td>${room>=0?'Payment room under':'Over the'} ${fmt(T*100,2)}%${room>=0?'':' target by'}</td><td>${money(Math.abs(room))} per month</td></tr>
<tr><td>Largest housing payment at ${fmt(T*100,2)}%</td><td>${hm>0?money(hm):'None (other debts use it all)'}</td></tr>
<tr><td>Monthly income needed for ${fmt(T*100,2)}%</td><td>${money(need)}</td></tr>`:''}</table>`})""",
 content="""<h2>How the debt-to-income ratio works</h2>
<p>Your debt-to-income ratio (DTI) compares the money you owe each month with the money you earn before taxes. The Consumer Financial Protection Bureau describes it as all your monthly debt payments divided by your gross monthly income (<a href="https://www.consumerfinance.gov/ask-cfpb/what-is-a-debt-to-income-ratio-why-is-the-43-debt-to-income-ratio-important-en-1791/" rel="noopener">CFPB</a>). Lenders use it to judge whether a new payment would fit in your budget.</p>
<p><code>DTI = total monthly debt payments ÷ gross monthly income × 100</code></p>
<p>Mortgage lenders often look at two versions:</p>
<ul><li><b>Front-end ratio</b>: only the housing payment (rent, or the mortgage payment with property tax, insurance and any HOA dues) divided by gross income.</li>
<li><b>Back-end ratio</b>: housing plus every other required debt payment, such as car loans, student loans, minimum credit card payments, personal loans, leases and court-ordered support. When people say "DTI" without a qualifier, they usually mean this one.</li></ul>
<h3>Worked example</h3>
<p>Suppose you earn $78,000 a year before taxes. That is 78,000 ÷ 12 = <b>$6,500</b> a month. Your monthly payments are $1,650 for housing, $420 for a car loan, $230 for student loans and $95 in credit card minimums.</p>
<ul><li>Total debts: 1,650 + 420 + 230 + 95 = <b>$2,395</b></li>
<li>Back-end DTI: 2,395 ÷ 6,500 = <b>36.85%</b></li>
<li>Front-end ratio: 1,650 ÷ 6,500 = <b>25.38%</b></li></ul>
<p>With a 36% target, the payments that fit are 6,500 × 0.36 = $2,340, so this budget is $55 over the target. The other debts take $745, which leaves room for a housing payment of up to $1,595 at 36%. To reach 36% without changing the debts, gross income would need to be about $6,652.78 a month.</p>
<h3>What counts and what doesn't</h3>
<p>Use the required minimum payment for each debt, not what you choose to pay. Everyday costs such as groceries, utilities, phone plans, gas and insurance premiums that are not part of the housing payment are usually left out, because they are not debts. Income means gross pay before taxes and deductions, plus other steady income you can document.</p>
<h3>How lenders use the number</h3>
<p>Different loan products and lenders set different limits. As one published example, Fannie Mae's Selling Guide (section B3-6-02, dated 04/02/2025) sets a maximum total DTI of 36% for manually underwritten loans, which can go up to 45% when the borrower meets the credit score and reserve requirements in its Eligibility Matrix, and a maximum of 50% for loans underwritten through its Desktop Underwriter system (<a href="https://selling-guide.fanniemae.com/sel/b3-6-02/debt-income-ratios" rel="noopener">Fannie Mae Selling Guide</a>). Other loan programs and lenders use their own rules, so treat any target here as a reference point, not an approval test.</p>
<h3>Ways the ratio goes down</h3>
<ul><li>Paying off a debt removes its whole payment from the total, which can move the ratio more than a partial payment on a larger balance.</li>
<li>Avoiding new monthly payments before applying for a loan keeps the total steady.</li>
<li>Higher documented income lowers the ratio even if the debts stay the same.</li></ul>
<h3>Assumptions</h3><ul><li>Annual income is divided by 12. Payments are the monthly amounts you enter.</li><li>The calculator does not look at credit scores, savings or the type of loan, which lenders also consider.</li></ul>
<p>To estimate a full house payment for the housing line, use the <a href="../mortgage-calculator/">mortgage calculator</a>. To see how fast a card balance could be cleared, try the <a href="../credit-card-payoff-calculator/">credit card payoff calculator</a>.</p>""",
 faq=[("How do you calculate debt-to-income ratio?", "Add up your required monthly debt payments and divide by your gross monthly income, then multiply by 100. $2,395 of debts on $6,500 of monthly income is a DTI of 36.85%."),
      ("What is the difference between front-end and back-end DTI?", "The front-end ratio counts only the housing payment. The back-end ratio counts housing plus all other monthly debt payments, such as car, student and credit card payments."),
      ("Do I use gross or net income?", "Gross income: what you earn before taxes and other deductions. Using take-home pay would make the ratio look higher than the one lenders calculate."),
      ("Are utilities and groceries part of DTI?", "Usually not. DTI counts debt payments such as loans, credit card minimums, leases and support payments, not everyday living costs.")],
 related=["mortgage-calculator", "loan-payment-calculator", "credit-card-payoff-calculator"]),

# ---------------------------------------------------------------- Break-even
dict(slug="break-even-calculator", name="Break-Even Calculator", cat="money",
 short="Units and sales needed to cover fixed costs.",
 title="Break-Even Calculator – Units, Sales and Contribution Margin",
 desc="Find the break-even point in units and sales from fixed costs, price and variable cost. Shows contribution margin and sales needed for a profit goal.",
 h1="Break-Even Calculator",
 lead="Enter your fixed costs for a period, the price you charge per unit and the variable cost of each unit. The calculator finds how many units you must sell to cover your costs, and how many more you need for a profit goal.",
 form="""<div class="row"><div><label for="fc">Fixed costs for the period ($)</label><input id="fc" inputmode="decimal" value="12000"></div>
<div><label for="pr">Price per unit ($)</label><input id="pr" inputmode="decimal" value="45"></div>
<div><label for="vc">Variable cost per unit ($)</label><input id="vc" inputmode="decimal" value="18"></div></div>
<div class="row"><div><label for="tp">Target profit ($, optional)</label><input id="tp" inputmode="decimal" value="5000"></div>
<div><label for="eu">Expected units sold (optional)</label><input id="eu" inputmode="decimal" value="600"></div></div>""",
 js="""bind(()=>{const F=num('fc'),p=num('pr'),v=num('vc'),P=Math.max(0,num('tp')||0),u=Math.max(0,num('eu')||0),cm=p-v;
if(!(F>=0&&p>0&&v>=0)){$('out').innerHTML='<div>Enter fixed costs, a price and a variable cost.</div>';return}
if(!(cm>0)){$('out').innerHTML='<div>The price must be higher than the variable cost per unit, or each sale loses money and there is no break-even point.</div>';return}
const be=F/cm,beu=Math.ceil(be-1e-9),r=cm/p;
let rows=P>0?`<tr><td>Units for ${money(P)} profit</td><td>${fmt(Math.ceil((F+P)/cm-1e-9),0)} units</td></tr><tr><td>Sales for ${money(P)} profit</td><td>${money((F+P)/r)}</td></tr>`:'';
if(u>0)rows+=`<tr><td>Sales at ${fmt(u,0)} units</td><td>${money(u*p)}</td></tr><tr><td>${u*cm-F>=0?'Profit':'Loss'} at ${fmt(u,0)} units</td><td>${money(Math.abs(u*cm-F))}</td></tr><tr><td>Margin of safety at ${fmt(u,0)} units</td><td>${u>be?fmt((u-be)/u*100,2)+'%':'None (below break-even)'}</td></tr><tr><td>Break-even price at ${fmt(u,0)} units</td><td>${money(v+F/u)}</td></tr>`;
$('out').innerHTML=`<div>Break-even point</div><div class="big">${fmt(beu,0)} units</div><table>
<tr><td>Break-even sales</td><td>${money(F/r)}</td></tr>
<tr><td>Exact break-even units</td><td>${fmt(be,2)}</td></tr>
<tr><td>Contribution margin per unit</td><td>${money(cm)}</td></tr>
<tr><td>Contribution margin ratio</td><td>${fmt(r*100,2)}%</td></tr>
<tr><td>Fixed costs</td><td>${money(F)}</td></tr>
<tr><td>Price per unit</td><td>${money(p)}</td></tr>
<tr><td>Variable cost per unit</td><td>${money(v)}</td></tr>${rows}</table>`})""",
 content="""<h2>The break-even formula</h2>
<p>A business breaks even when sales cover every cost and profit is exactly zero. Each unit you sell brings in its price but also uses up its variable cost (materials, packaging, payment fees, shipping, commission). What is left over is the <b>contribution margin</b>, and that is the money that pays the fixed costs (rent, salaries, insurance, software) that stay the same however much you sell.</p>
<p><code>Contribution margin per unit = price − variable cost per unit</code></p>
<p><code>Break-even units = fixed costs ÷ contribution margin per unit</code></p>
<p><code>Break-even sales ($) = fixed costs ÷ contribution margin ratio</code>, where the ratio is the contribution margin divided by the price.</p>
<p>For a profit goal, add the goal to the fixed costs: <code>units needed = (fixed costs + target profit) ÷ contribution margin</code>.</p>
<h3>Worked example</h3>
<p>A small shop has $12,000 of fixed costs a month. It sells a product for $45 that costs $18 to make and ship.</p>
<ul><li>Contribution margin: 45 − 18 = <b>$27</b> per unit, a ratio of 27 ÷ 45 = <b>60%</b>.</li>
<li>Break-even units: 12,000 ÷ 27 = 444.44, so the shop needs to sell <b>445 units</b> (you can't sell part of one). The 445th unit puts it $15 into profit.</li>
<li>Break-even sales: 12,000 ÷ 0.60 = <b>$20,000</b>.</li>
<li>For a $5,000 monthly profit: (12,000 + 5,000) ÷ 27 = 629.63, so <b>630 units</b>, or about $28,333.33 in sales.</li></ul>
<p>If the shop expects to sell 600 units, sales are 600 × 45 = $27,000 and profit is 600 × 27 − 12,000 = <b>$4,200</b>. The margin of safety, how far sales could fall before reaching break-even, is (600 − 444.44) ÷ 600 = <b>25.93%</b>. At that volume, the lowest price that still covers costs is 18 + 12,000 ÷ 600 = $38.</p>
<h3>Choosing the numbers</h3>
<ul><li>Keep the period consistent: monthly fixed costs give monthly break-even units.</li>
<li>Count a cost as variable only if it rises with each unit sold. A cost you pay regardless of sales is fixed.</li>
<li>If you sell several products, use an average price and an average variable cost weighted by your usual sales mix.</li></ul>
<h3>Assumptions and limits</h3>
<ul><li>Price and variable cost per unit stay the same at every volume. In practice, discounts, bulk buying or overtime can change them.</li>
<li>Fixed costs stay fixed within the range you look at. A second location or extra staff would add a new step.</li>
<li>Taxes on profit are not included. The result is a planning estimate, not a forecast of what you will sell.</li></ul>
<p>To set a price from a cost and a margin, use the <a href="../percentage-calculator/">percentage calculator</a>. To see how a price change affects each sale, the <a href="../discount-calculator/">discount calculator</a> shows the new price.</p>""",
 faq=[("How do you calculate the break-even point?", "Divide fixed costs by the contribution margin per unit (price minus variable cost). $12,000 of fixed costs with a $27 margin per unit breaks even at 444.44, so 445 units."),
      ("What is contribution margin?", "It is the part of each sale left after variable costs, available to pay fixed costs and then provide profit. As a ratio, it is the contribution margin divided by the price."),
      ("How do I find break-even sales in dollars?", "Divide fixed costs by the contribution margin ratio. With $12,000 of fixed costs and a 60% ratio, break-even sales are $20,000."),
      ("What if my price is lower than my variable cost?", "Then every sale loses money and more volume only makes the loss larger, so there is no break-even point. The price has to be raised or the variable cost cut.")],
 related=["percentage-calculator", "discount-calculator", "sales-tax-calculator"]),
]
