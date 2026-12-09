"""Second batch of CalcBay tools (imported by tools.py)."""

MORE = [
# ---------------------------------------------------------------- mortgage
dict(slug="mortgage-calculator", name="Mortgage Calculator", cat="money",
 short="Monthly house payment with taxes, insurance and PMI.",
 title="Mortgage Calculator – Monthly Payment with Taxes, Insurance & PMI",
 desc="Estimate your monthly mortgage payment including principal, interest, property tax, homeowners insurance and PMI. See total interest over the loan.",
 h1="Mortgage Calculator",
 lead="Estimate the full monthly payment on a home: principal and interest plus property tax, insurance and PMI.",
 form="""<div class="row"><div><label for="price">Home price ($)</label><input id="price" inputmode="decimal" value="400000"></div>
<div><label for="down">Down payment (%)</label><input id="down" inputmode="decimal" value="20"></div></div>
<div class="row"><div><label for="rate">Interest rate (%)</label><input id="rate" inputmode="decimal" value="6.5"></div>
<div><label for="term">Loan term</label><select id="term"><option value="30">30 years</option><option value="20">20 years</option><option value="15">15 years</option><option value="10">10 years</option></select></div></div>
<div class="row"><div><label for="tax">Property tax (% of price per year)</label><input id="tax" inputmode="decimal" value="1.1"></div>
<div><label for="ins">Home insurance ($ per year)</label><input id="ins" inputmode="decimal" value="1800"></div></div>
<div class="row"><div><label for="pmi">PMI rate (% of loan per year, if down &lt; 20%)</label><input id="pmi" inputmode="decimal" value="0.5"></div>
<div><label for="hoa">HOA fees ($ per month)</label><input id="hoa" inputmode="decimal" value="0"></div></div>""",
 js="""bind(()=>{const pr=num('price'),dp=num('down')/100,L=pr*(1-dp),r=num('rate')/100/12,n=num('term')*12;
const pi=r?L*r/(1-Math.pow(1+r,-n)):L/n,tx=pr*num('tax')/100/12,ins=(num('ins')||0)/12,pmi=dp<0.2?L*(num('pmi')||0)/100/12:0,hoa=num('hoa')||0;
$('out').innerHTML=`<div>Estimated monthly payment</div><div class="big">${money(pi+tx+ins+pmi+hoa)}</div><table>
<tr><td>Principal &amp; interest</td><td>${money(pi)}</td></tr><tr><td>Property tax</td><td>${money(tx)}</td></tr><tr><td>Home insurance</td><td>${money(ins)}</td></tr>
<tr><td>PMI</td><td>${money(pmi)}</td></tr><tr><td>HOA</td><td>${money(hoa)}</td></tr><tr><td>Loan amount</td><td>${money(L)}</td></tr>
<tr><td>Total interest over the loan</td><td>${money(pi*n-L)}</td></tr></table>`})""",
 content="""<h2>What goes into a mortgage payment</h2>
<p>Lenders often describe a house payment as PITI: <b>p</b>rincipal, <b>i</b>nterest, <b>t</b>axes and <b>i</b>nsurance. Principal and interest come from the amortization formula <code>M = L × r ÷ (1 − (1 + r)<sup>−n</sup>)</code>, where L is the loan amount, r the monthly rate and n the number of months. Taxes and insurance are usually collected monthly into an escrow account.</p>
<h3>Worked example</h3><p>A $400,000 home with 20% down leaves a $320,000 loan. At 6.5% for 30 years, principal and interest is about <b>$2,022.62</b> a month. Add property tax at 1.1% ($366.67 a month) and $1,800 a year of insurance ($150 a month) and the total is about <b>$2,539.28</b>. Over 30 years you would pay roughly $408,000 in interest.</p>
<h3>What is PMI?</h3><p>Private mortgage insurance is usually required on conventional loans when the down payment is under 20%. It protects the lender, not you. With 10% down on the same home, the loan is $360,000, principal and interest rises to about $2,275.44, and PMI at 0.5% a year adds about $150 a month. PMI can typically be removed once you reach 20% equity.</p>
<h3>15-year vs 30-year</h3><p>A shorter term means a higher monthly payment but far less interest, and 15-year loans often carry a lower rate as well. Try both terms above to compare.</p>
<h3>Estimates only</h3><p>Property tax rates, insurance costs and PMI vary widely by location, credit score and lender. Use your lender's Loan Estimate for exact figures.</p>""",
 faq=[("What is included in a mortgage payment?", "Usually principal, interest, property tax and homeowners insurance, plus PMI or HOA fees when they apply."),
      ("How much is the payment on a $320,000 mortgage?", "At 6.5% for 30 years, principal and interest is about $2,023 a month, before taxes and insurance."),
      ("When is PMI required?", "On most conventional loans PMI applies when the down payment is less than 20% of the home price."),
      ("Does a bigger down payment lower my payment?", "Yes. It reduces the loan amount and can remove PMI, lowering the monthly payment and total interest.")],
 related=["loan-payment-calculator", "compound-interest-calculator", "salary-to-hourly"]),

# ---------------------------------------------------------------- auto loan
dict(slug="auto-loan-calculator", name="Auto Loan Calculator", cat="money",
 short="Car payment with down payment, trade-in and sales tax.",
 title="Auto Loan Calculator – Car Payment with Trade-In & Sales Tax",
 desc="Calculate your monthly car payment including down payment, trade-in value and sales tax. See the amount financed and total interest on the auto loan.",
 h1="Auto Loan Calculator",
 lead="Work out your monthly car payment, the amount you finance and the interest you will pay.",
 form="""<div class="row"><div><label for="price">Vehicle price ($)</label><input id="price" inputmode="decimal" value="35000"></div>
<div><label for="down">Down payment ($)</label><input id="down" inputmode="decimal" value="5000"></div></div>
<div class="row"><div><label for="trade">Trade-in value ($)</label><input id="trade" inputmode="decimal" value="8000"></div>
<div><label for="tax">Sales tax (%)</label><input id="tax" inputmode="decimal" value="6"></div></div>
<div class="row"><div><label for="rate">Interest rate (APR %)</label><input id="rate" inputmode="decimal" value="6.9"></div>
<div><label for="n">Term (months)</label><select id="n"><option>36</option><option>48</option><option selected>60</option><option>72</option><option>84</option></select></div></div>
<label for="mode">Sales tax applies to</label><select id="mode"><option value="1">Price minus trade-in</option><option value="0">Full price</option></select>""",
 js="""bind(()=>{const p=num('price'),d=num('down')||0,t=num('trade')||0,base=$('mode').value==='1'?Math.max(0,p-t):p,tax=base*num('tax')/100;const L=Math.max(0,p-d-t+tax),r=num('rate')/100/12,n=num('n');
const m=r?L*r/(1-Math.pow(1+r,-n)):L/n;
$('out').innerHTML=`<div>Monthly payment</div><div class="big">${money(m)}</div><table>
<tr><td>Sales tax</td><td>${money(tax)}</td></tr><tr><td>Amount financed</td><td>${money(L)}</td></tr>
<tr><td>Total interest</td><td>${money(m*n-L)}</td></tr><tr><td>Total of payments</td><td>${money(m*n)}</td></tr></table>`})""",
 content="""<h2>How a car payment is calculated</h2>
<p>First find the amount financed: <code>price − down payment − trade-in + sales tax</code> (plus any fees you roll in). Then apply the standard loan formula <code>M = L × r ÷ (1 − (1 + r)<sup>−n</sup>)</code> with the monthly rate r and number of months n.</p>
<h3>Worked example</h3><p>A $35,000 car with $5,000 down and an $8,000 trade-in, in a state that charges 6% tax on the price minus the trade-in: tax is 6% of $27,000 = $1,620, so you finance $23,620. At 6.9% APR for 60 months the payment is about <b>$466.59</b>, and total interest is about $4,375.</p>
<h3>Sales tax and trade-ins</h3><p>Many US states tax only the difference between the vehicle price and your trade-in, which can save hundreds of dollars. Some states tax the full price. Choose the option that matches your state, and check your state's motor vehicle agency for title, registration and dealer fees.</p>
<h3>Longer terms cost more</h3><p>A 72- or 84-month loan lowers the payment but increases interest and raises the chance you owe more than the car is worth. Compare terms above before you sign.</p>""",
 faq=[("How much is a car payment on $25,000?", "At 6.9% APR for 60 months, a $25,000 loan is about $494 a month."),
      ("Is sales tax included in the auto loan?", "Often, yes. If you roll tax into the loan, it is part of the amount financed, as this calculator assumes."),
      ("Does a trade-in reduce sales tax?", "In many states, yes: tax is charged on the price minus the trade-in value. Some states tax the full price."),
      ("What loan term should I choose?", "Shorter terms cost less in total interest. Longer terms lower the payment but cost more overall.")],
 related=["loan-payment-calculator", "sales-tax-calculator", "mortgage-calculator"]),

# ---------------------------------------------------------------- credit card payoff
dict(slug="credit-card-payoff-calculator", name="Credit Card Payoff Calculator", cat="money",
 short="How long to pay off a card, or what to pay to be debt-free by a date.",
 title="Credit Card Payoff Calculator – Months to Pay Off & Interest",
 desc="See how many months it takes to pay off a credit card balance and how much interest you will pay, or find the monthly payment to be debt-free by a target date.",
 h1="Credit Card Payoff Calculator",
 lead="Find out how long your balance will take to pay off, and how much interest it will cost.",
 form="""<div class="row"><div><label for="b">Card balance ($)</label><input id="b" inputmode="decimal" value="6000"></div>
<div><label for="apr">APR (%)</label><input id="apr" inputmode="decimal" value="22.99"></div></div>
<div class="row"><div><label for="p">Monthly payment ($)</label><input id="p" inputmode="decimal" value="200"></div>
<div><label for="goal">Or: pay off in (months)</label><input id="goal" inputmode="numeric" value="24"></div></div>""",
 js="""bind(()=>{const B=num('b'),r=num('apr')/100/12,P=num('p'),g=Math.round(num('goal'));let html='';
if(P<=B*r){html=`<div>With this payment</div><div class="big">Never paid off</div><p>The payment does not cover the monthly interest of ${money(B*r)}. Pay more than that to reduce the balance.</p>`}
else{let b=B,n=0,i=0;while(b>0.005&&n<1200){const it=b*r;i+=it;b=b+it-P;n++}
html=`<div>Time to pay off</div><div class="big">${n} months</div><table><tr><td>Years</td><td>${fmt(n/12,1)}</td></tr><tr><td>Total interest</td><td>${money(i)}</td></tr><tr><td>Total paid</td><td>${money(B+i)}</td></tr></table>`}
if(g>0){const need=r?B*r/(1-Math.pow(1+r,-g)):B/g;html+=`<table><tr><td>Payment to be debt-free in ${g} months</td><td>${money(need)}</td></tr><tr><td>Interest with that plan</td><td>${money(need*g-B)}</td></tr></table>`}
$('out').innerHTML=html})""",
 content="""<h2>How credit card payoff works</h2>
<p>Each month the card charges interest of about APR ÷ 12 on the balance, and your payment first covers that interest; the rest reduces the balance. The calculator repeats this month by month until the balance reaches zero, assuming no new purchases and a fixed APR.</p>
<h3>Worked example</h3><p>A $6,000 balance at 22.99% APR with $200 monthly payments takes <b>46 months</b> to pay off (the last payment is smaller), and costs about <b>$3,012</b> in interest. To be debt-free in 24 months instead, you would pay about $314.21 a month.</p>
<h3>Why minimum payments take so long</h3><p>Minimum payments are often a small percentage of the balance, so most of each payment goes to interest. If your payment is not larger than the monthly interest, the balance never goes down.</p>
<h3>Ways to pay less interest</h3><ul><li>Pay more than the minimum, even a little.</li><li>Pay off the highest-APR card first (the avalanche method) to save the most interest.</li><li>Consider a lower-rate option such as a balance transfer, but check transfer fees and when the promotional rate ends.</li></ul>""",
 faq=[("How long will it take to pay off $5,000 on a credit card?", "At 22.99% APR and $200 a month, about 35 months. Enter your own numbers above for an exact estimate."),
      ("Why is my balance not going down?", "If your payment is close to the monthly interest charge, very little goes to principal. Increase the payment to make progress."),
      ("Does this include new purchases?", "No. It assumes no new charges and a constant APR."),
      ("What is the avalanche method?", "Paying extra on the card with the highest APR first while paying minimums on others. It minimizes total interest.")],
 related=["loan-payment-calculator", "savings-goal-calculator", "percentage-calculator"]),

# ---------------------------------------------------------------- savings goal
dict(slug="savings-goal-calculator", name="Savings Goal Calculator", cat="money",
 short="How much to save each month to reach a goal by a date.",
 title="Savings Goal Calculator – How Much to Save Per Month",
 desc="Find out how much you need to save each month to reach a savings goal by a target date, including interest earned and what you already have saved.",
 h1="Savings Goal Calculator",
 lead="Enter a goal and a deadline to see the monthly deposit you need, including interest.",
 form="""<div class="row"><div><label for="goal">Savings goal ($)</label><input id="goal" inputmode="decimal" value="20000"></div>
<div><label for="have">Already saved ($)</label><input id="have" inputmode="decimal" value="2000"></div></div>
<div class="row"><div><label for="yrs">Time to reach goal (years)</label><input id="yrs" inputmode="decimal" value="3"></div>
<div><label for="rate">Interest rate / APY (%)</label><input id="rate" inputmode="decimal" value="4.5"></div></div>""",
 js="""bind(()=>{const FV=num('goal'),PV=num('have')||0,n=Math.round(num('yrs')*12),r=num('rate')/100/12;const g=Math.pow(1+r,n);
let d=r?(FV-PV*g)*r/(g-1):(FV-PV)/n;d=Math.max(0,d);const dep=PV+d*n;
$('out').innerHTML=`<div>Save each month</div><div class="big">${money(d)}</div><table>
<tr><td>Months</td><td>${n}</td></tr><tr><td>Total you deposit</td><td>${money(dep)}</td></tr><tr><td>Interest earned</td><td>${money(Math.max(0,FV-dep))}</td></tr></table>${d===0?'<p>Your current savings will reach the goal with interest alone.</p>':''}`})""",
 content="""<h2>The monthly savings formula</h2>
<p>The deposit needed is <code>d = (goal − saved × (1 + r)<sup>n</sup>) × r ÷ ((1 + r)<sup>n</sup> − 1)</code>, where r is the monthly interest rate and n the number of months. It accounts for interest on what you already have and on each deposit, assuming deposits at the end of each month.</p>
<h3>Worked example</h3><p>To reach $20,000 in 3 years with $2,000 already saved and 4.5% interest, you need to save about <b>$460.44 a month</b>. You deposit $18,576 in total and interest covers the rest.</p>
<h3>Tips for reaching a goal</h3><ul><li>Automate a transfer on payday so saving happens first.</li><li>Keep short-term goals in an insured savings account rather than investments that can fall in value.</li><li>Review the plan when your rate changes, since savings rates move with the market.</li></ul>
<h3>Assumptions</h3><p>The rate is treated as constant and compounded monthly. Real savings rates change over time, so treat the result as a target, not a guarantee.</p>""",
 faq=[("How much should I save a month to have $10,000 in 2 years?", "With nothing saved and 4% interest, about $401 a month. With no interest, $416.67."),
      ("Does the calculator include interest?", "Yes. It includes interest on your current savings and on each monthly deposit."),
      ("What if I already have enough?", "If your current savings will grow to the goal on their own, the calculator shows $0 a month."),
      ("Is APY the same as interest rate?", "APY includes compounding. For monthly compounding the difference is small, so either gives a close estimate.")],
 related=["compound-interest-calculator", "credit-card-payoff-calculator", "salary-to-hourly", "retirement-savings-calculator"]),

# ---------------------------------------------------------------- discount
dict(slug="discount-calculator", name="Discount Calculator", cat="math",
 short="Sale price after a percent off, including stacked discounts.",
 title="Discount Calculator – Sale Price, Percent Off & Stacked Discounts",
 desc="Calculate the sale price after a percentage discount, how much you save, and the real total discount when two discounts are stacked (like 25% + 10% off).",
 h1="Discount Calculator",
 lead="See the final price after a discount, and what stacked discounts really add up to.",
 form="""<div class="row"><div><label for="p">Original price ($)</label><input id="p" inputmode="decimal" value="120"></div>
<div><label for="d1">Discount (%)</label><input id="d1" inputmode="decimal" value="25"></div></div>
<div class="row"><div><label for="d2">Extra discount (%) (optional)</label><input id="d2" inputmode="decimal" value="10"></div>
<div><label for="tx">Sales tax (%) (optional)</label><input id="tx" inputmode="decimal" value="0"></div></div>""",
 js="""bind(()=>{const p=num('p'),a=(num('d1')||0)/100,b=(num('d2')||0)/100,t=(num('tx')||0)/100;const f=p*(1-a)*(1-b);
$('out').innerHTML=`<div>Sale price</div><div class="big">${money(f)}</div><table>
<tr><td>You save</td><td>${money(p-f)}</td></tr><tr><td>Total discount</td><td>${fmt((1-f/p)*100,2)}%</td></tr>
<tr><td>Price with tax</td><td>${money(f*(1+t))}</td></tr></table>`})""",
 content="""<h2>How to calculate a discount</h2>
<p>Multiply the price by (1 − discount ÷ 100): <code>sale price = price × (1 − d/100)</code>. 25% off $120 is $120 × 0.75 = $90.</p>
<h3>Stacked discounts are not added together</h3><p>An extra discount applies to the already-reduced price. 25% off and then another 10% off $120 gives $120 × 0.75 × 0.90 = <b>$81</b>, a total saving of $39, or 32.5%, not 35%. The order of the two discounts does not change the result.</p>
<h3>Quick mental math</h3><p>For 10% off, move the decimal one place and subtract. For 20% off, take 10% twice. For 25% off, take a quarter away. For 30% off, take 10% three times.</p>
<h3>Sales tax</h3><p>In most US states sales tax is charged on the discounted price. Enter your local rate to see the checkout total.</p>""",
 faq=[("How do I calculate 30% off?", "Multiply the price by 0.70. For example, 30% off $50 is $35."),
      ("Is 20% off plus 20% off the same as 40% off?", "No. It equals 36% off, because the second 20% applies to the already-reduced price."),
      ("How do I find the original price from the sale price?", "Divide the sale price by (1 − discount/100). $60 after 25% off was originally $80."),
      ("Is sales tax charged before or after the discount?", "Usually after: tax is applied to the discounted price.")],
 related=["percentage-calculator", "sales-tax-calculator", "tip-calculator"]),

# ---------------------------------------------------------------- sales tax
dict(slug="sales-tax-calculator", name="Sales Tax Calculator", cat="money",
 short="Add sales tax to a price, or find the pre-tax price from a total.",
 title="Sales Tax Calculator – Add or Remove Sales Tax from a Price",
 desc="Add sales tax to a price or work backward from a tax-inclusive total to the pre-tax price. Enter any state or local sales tax rate.",
 h1="Sales Tax Calculator",
 lead="Add tax to a price, or remove tax from a total to find the price before tax.",
 form="""<div class="row"><div><label for="a">Amount ($)</label><input id="a" inputmode="decimal" value="49.99"></div>
<div><label for="r">Sales tax rate (%)</label><input id="r" inputmode="decimal" value="8.25"></div></div>
<label for="m">The amount is</label><select id="m"><option value="add">Before tax (add tax)</option><option value="rem">Including tax (remove tax)</option></select>""",
 js="""bind(()=>{const a=num('a'),r=num('r')/100,add=$('m').value==='add';const pre=add?a:a/(1+r),tax=pre*r;
$('out').innerHTML=`<div>${add?'Total with tax':'Price before tax'}</div><div class="big">${money(add?pre+tax:pre)}</div><table>
<tr><td>Price before tax</td><td>${money(pre)}</td></tr><tr><td>Sales tax</td><td>${money(tax)}</td></tr><tr><td>Total</td><td>${money(pre+tax)}</td></tr></table>`})""",
 content="""<h2>How to add sales tax</h2>
<p>Multiply the price by the rate to get the tax, then add it: <code>total = price × (1 + rate/100)</code>. A $49.99 item at 8.25% has $4.12 of tax, for a total of $54.11.</p>
<h2>How to remove sales tax</h2>
<p>To find the price before tax from a receipt total, divide by (1 + rate/100): <code>price = total ÷ (1 + rate/100)</code>. A $108.25 total at 8.25% was $100.00 before tax. Subtracting 8.25% of the total would be wrong, because the tax was calculated on the smaller pre-tax price.</p>
<h3>Finding your rate</h3><p>US sales tax is set by states, and many counties and cities add their own local rate, so the combined rate depends on the exact location of the sale. Check your state's department of revenue for the current combined rate. Some states have no statewide sales tax, and many exempt certain items such as groceries or prescription drugs.</p>""",
 faq=[("How do I calculate sales tax?", "Multiply the price by the tax rate as a decimal. 7% tax on $80 is 0.07 × 80 = $5.60."),
      ("How do I get the price before tax from a total?", "Divide the total by 1 plus the rate. At 6%, a $53 total was $50 before tax."),
      ("Why is my rate different from the state rate?", "Counties and cities can add local sales taxes on top of the state rate."),
      ("Are all items taxed the same?", "No. Many states exempt or reduce tax on items such as groceries and medicine.")],
 related=["discount-calculator", "auto-loan-calculator", "percentage-calculator"]),
]
