"""Tenth batch of CalcBay tools (imported by tools.py)."""

MORE9 = [
# ---------------------------------------------------------------- CD
dict(slug="cd-calculator", name="CD Calculator", cat="money",
 short="Interest and ending balance of a certificate of deposit.",
 title="CD Calculator – Certificate of Deposit Interest & Balance",
 desc="See how much a certificate of deposit earns. Enter the deposit, APY or interest rate, compounding and term in months to get interest and ending balance.",
 h1="CD Calculator",
 lead="Enter your deposit, the rate the bank quotes and the CD term to see the interest earned and the balance at maturity.",
 form="""<div class="row"><div><label for="p">Deposit ($)</label><input id="p" inputmode="decimal" value="10000"></div>
<div><label for="m">Term (months)</label><input id="m" inputmode="numeric" value="18"></div></div>
<div class="row"><div><label for="r">Rate (%)</label><input id="r" inputmode="decimal" value="4"></div>
<div><label for="rt">The rate is</label><select id="rt"><option value="apy">APY (annual percentage yield)</option><option value="nom">Interest rate (before compounding)</option></select></div>
<div><label for="n">Compounding (for an interest rate)</label><select id="n"><option value="365">Daily</option><option value="12">Monthly</option><option value="4">Quarterly</option><option value="2">Semiannually</option><option value="1">Annually</option></select></div></div>""",
 js="""bind(()=>{const P=num('p'),M=num('m'),R=num('r')/100,nom=$('rt').value==='nom',n=+$('n').value;
if(!(P>0&&M>0&&R>=0&&R<5)){$('out').innerHTML='<div>Enter a deposit, a term in months and a rate.</div>';return}
const apy=nom?(1+R/n)**n-1:R,t=M/12,bal=t2=>P*(1+apy)**t2,B=bal(t);
let rows='';for(let y=1;y<t;y++)rows+=`<tr><td>After ${y} year${y>1?'s':''}</td><td>${money(bal(y))}</td></tr>`;
$('out').innerHTML=`<div>Balance at maturity (${fmt(M,0)} months)</div><div class="big">${money(B)}</div><table>
<tr><td>Deposit</td><td>${money(P)}</td></tr>
<tr><td>Interest earned</td><td>${money(B-P)}</td></tr>
<tr><td>APY</td><td>${fmt(apy*100,3)}%</td></tr>
${nom?`<tr><td>Interest rate</td><td>${fmt(R*100,3)}% compounded ${$('n').selectedOptions[0].text.toLowerCase()}</td></tr>`:''}
<tr><td>Total growth over the term</td><td>${fmt((B/P-1)*100,3)}%</td></tr>${rows}</table>`})""",
 content="""<h2>How CD interest is calculated</h2>
<p>A certificate of deposit (CD) pays a fixed rate for a set term. Banks usually advertise the <b>APY</b> (annual percentage yield), which already includes the effect of compounding, and sometimes also an <b>interest rate</b> that is compounded daily, monthly or quarterly. This calculator accepts either:</p>
<ul><li>From an APY: <code>balance = deposit × (1 + APY)<sup>years</sup></code></li>
<li>From an interest rate r compounded n times a year: <code>APY = (1 + r ÷ n)<sup>n</sup> − 1</code>, then the formula above</li></ul>
<p>The term in months is divided by 12 to get years, so an 18-month CD is 1.5 years.</p>
<h3>Worked example: 18-month CD at 4.00% APY</h3><p>A $10,000 deposit at 4.00% APY grows to 10,000 × 1.04<sup>1.5</sup> = <b>$10,605.96</b>, so it earns <b>$605.96</b> in interest. After the first 12 months the balance is $10,400.00. Left for five years at the same APY, the same deposit would reach $12,166.53.</p>
<h3>Worked example: a rate compounded daily</h3><p>Suppose a bank quotes 3.90% compounded daily. The APY is (1 + 0.039 ÷ 365)<sup>365</sup> − 1 = <b>3.977%</b>, so a $10,000, 12-month CD ends at about $10,397.68. Comparing CDs by APY puts offers with different compounding on the same footing.</p>
<h3>Assumptions</h3><ul><li>Interest stays in the CD and compounds until maturity, and the rate does not change.</li><li>No early withdrawal. Banks set their own early withdrawal penalties, often a number of days' or months' interest, which can reduce or wipe out what you earned; read the account terms.</li><li>Taxes are not included. CD interest is generally taxable income in the year it is credited.</li><li>Banks count interest by actual days, so the final cents on a real statement can differ slightly from this estimate.</li></ul>
<h3>Tips</h3><ul><li>US banks must disclose the APY for deposit accounts under the Truth in Savings Act (Regulation DD). The regulation's APY formula is in <a href="https://www.consumerfinance.gov/rules-policy/regulations/1030/a/" rel="nofollow">Appendix A to 12 CFR Part 1030</a> (CFPB).</li><li>CDs at FDIC-insured banks are deposits covered by FDIC insurance, which is $250,000 per depositor, per insured bank, for each account ownership category (<a href="https://www.fdic.gov/resources/deposit-insurance/understanding-deposit-insurance" rel="nofollow">FDIC</a>). Credit union share certificates are covered separately by the NCUA.</li><li>Splitting money across several CDs with different maturity dates (a "ladder") is one way to keep part of your savings coming due regularly.</li></ul>
<p>Want to convert a quoted rate to APY? Use the <a href="../apy-calculator/">APY calculator</a>. For regular deposits instead of one lump sum, try the <a href="../compound-interest-calculator/">compound interest calculator</a>.</p>""",
 faq=[("How much will a $10,000 CD earn?", "It depends on the APY and term. At 4.00% APY, $10,000 earns $400.00 in 12 months and $605.96 in 18 months, assuming the interest stays in the CD."),
      ("Should I compare CDs by APY or interest rate?", "APY includes compounding, so it lets you compare accounts that compound daily, monthly or quarterly on the same basis."),
      ("What happens if I withdraw early?", "Most CDs charge an early withdrawal penalty set by the bank, often several months of interest. Check the account terms before you open the CD."),
      ("Is CD interest taxed?", "Generally yes. CD interest is usually reported as taxable interest income for the year it is credited, even if you leave it in the CD. This calculator shows amounts before tax.")],
 related=["apy-calculator", "compound-interest-calculator", "savings-goal-calculator"]),

# ---------------------------------------------------------------- APY
dict(slug="apy-calculator", name="APY Calculator", cat="money",
 short="Convert an interest rate to APY, APY to a rate, or find APY from interest.",
 title="APY Calculator – Interest Rate to Annual Percentage Yield",
 desc="Convert an interest rate and compounding frequency to APY, turn an APY back into a rate, or find the APY from interest earned over any number of days.",
 h1="APY Calculator",
 lead="Choose what you know: a quoted interest rate, an APY, or the interest an account actually paid. The calculator returns the matching annual percentage yield or rate.",
 form="""<label for="md">What do you know?</label><select id="md"><option value="r">Interest rate and compounding → APY</option><option value="a">APY → interest rate</option><option value="i">Interest earned over a period → APY</option></select>
<div class="row"><div><label for="r">Interest rate or APY (%)</label><input id="r" inputmode="decimal" value="5"></div>
<div><label for="n">Compounding</label><select id="n"><option value="365">Daily</option><option value="12" selected>Monthly</option><option value="4">Quarterly</option><option value="2">Semiannually</option><option value="1">Annually</option></select></div></div>
<div class="row"><div><label for="p">Balance or principal ($)</label><input id="p" inputmode="decimal" value="1000"></div>
<div><label for="i">Interest earned ($, last option)</label><input id="i" inputmode="decimal" value="30.37"></div>
<div><label for="d">Days in period (last option)</label><input id="d" inputmode="numeric" value="182"></div></div>""",
 js="""bind(()=>{const md=$('md').value,R=num('r')/100,n=+$('n').value,P=num('p'),nt=$('n').selectedOptions[0].text.toLowerCase();let h='';
if(md==='i'){const I=num('i'),D=num('d');if(!(P>0&&I>=0&&D>0)){$('out').innerHTML='<div>Enter the principal, interest earned and days.</div>';return}
const apy=(1+I/P)**(365/D)-1;h=`<div>APY from interest earned</div><div class="big">${fmt(apy*100,2)}%</div><table>
<tr><td>Interest ÷ principal</td><td>${fmt(I/P*100,4)}% over ${fmt(D,0)} days</td></tr>
<tr><td>APY (more decimals)</td><td>${fmt(apy*100,4)}%</td></tr>
<tr><td>Equivalent rate compounded ${nt}</td><td>${fmt(n*((1+apy)**(1/n)-1)*100,4)}%</td></tr></table>`}
else{if(!(R>=0&&R<5)){$('out').innerHTML='<div>Enter a rate between 0 and 500%.</div>';return}
const apy=md==='r'?(1+R/n)**n-1:R,rate=md==='r'?R:n*((1+R)**(1/n)-1);
h=md==='r'?`<div>APY for ${fmt(R*100,4)}% compounded ${nt}</div><div class="big">${fmt(apy*100,3)}%</div>`:`<div>Interest rate compounded ${nt} for ${fmt(R*100,4)}% APY</div><div class="big">${fmt(rate*100,3)}%</div>`;
h+=`<table><tr><td>Interest rate</td><td>${fmt(rate*100,4)}%</td></tr><tr><td>APY</td><td>${fmt(apy*100,4)}%</td></tr>
<tr><td>Rate per period (${fmt(n,0)} per year)</td><td>${fmt(rate/n*100,5)}%</td></tr>
${P>0?`<tr><td>Interest on ${money(P)} in one year</td><td>${money(P*apy)}</td></tr>`:''}</table>`}
$('out').innerHTML=h})""",
 content="""<h2>What APY means</h2>
<p>The <b>annual percentage yield (APY)</b> is the percentage a deposit earns in one year once compounding is counted. A savings account or CD may quote an interest rate that is credited daily, monthly or quarterly; because each credit then earns interest of its own, the yield over a year is a little higher than the quoted rate. APY rolls that into one number so different accounts can be compared.</p>
<h3>Formulas</h3><ul><li>Interest rate r compounded n times a year to APY: <code>APY = (1 + r ÷ n)<sup>n</sup> − 1</code></li>
<li>APY back to a rate compounded n times a year: <code>r = n × ((1 + APY)<sup>1/n</sup> − 1)</code></li>
<li>From interest actually earned (the general formula in Regulation DD): <code>APY = (1 + interest ÷ principal)<sup>365 ÷ days in term</sup> − 1</code></li></ul>
<h3>Worked example: 5% compounded at different frequencies</h3><p>A 5.00% rate gives an APY of 5.000% compounded annually, 5.063% semiannually, 5.095% quarterly, <b>5.116% monthly</b> and 5.127% daily. On a $5,000 balance, 5.00% compounded monthly earns about $255.81 in a year, compared with $250.00 with annual compounding.</p>
<h3>Worked example: APY to a rate</h3><p>If an account advertises 4.50% APY and compounds monthly, the underlying rate is 12 × (1.045<sup>1/12</sup> − 1) = <b>4.410%</b>. If it compounds daily, the rate is 4.402%.</p>
<h3>Worked example: interest over a partial year</h3><p>The Consumer Financial Protection Bureau's Regulation DD shows a $1,000 six-month CD earning $30.37 over 182 days. Its APY is (1 + 30.37 ÷ 1,000)<sup>365 ÷ 182</sup> − 1 = <b>6.18%</b>, which matches the example in <a href="https://www.consumerfinance.gov/rules-policy/regulations/1030/a/" rel="nofollow">Appendix A to 12 CFR Part 1030</a>. Those are the calculator's default inputs for the third option.</p>
<h3>APY vs APR</h3><p>APY is used for money you earn on deposits. APR is a different measure used for borrowing; for loans it can include certain fees, so the two numbers are not interchangeable. This calculator works with interest rates and APY only.</p>
<h3>Tips</h3><ul><li>When comparing savings accounts or CDs, compare APY to APY.</li><li>Variable-rate accounts can change their rate, so the APY shown today is not a promise for the whole year.</li><li>Fees charged on an account are not part of the APY formula and reduce what you actually keep.</li></ul>
<p>Ready to see what a CD earns? Try the <a href="../cd-calculator/">CD calculator</a>.</p>""",
 faq=[("What is the APY of 5% compounded monthly?", "(1 + 0.05 ÷ 12)^12 − 1 = 5.116%. Daily compounding gives 5.127% and annual compounding exactly 5.000%."),
      ("Is APY higher than the interest rate?", "When interest is compounded more than once a year, APY is higher than the quoted rate. With annual compounding they are equal."),
      ("How do I calculate APY from the interest I earned?", "Divide the interest by the principal, add 1, raise it to the power of 365 divided by the days in the period, and subtract 1. $30.37 on $1,000 over 182 days is 6.18%."),
      ("What is the difference between APY and APR?", "APY describes what a deposit earns including compounding. APR describes the yearly cost of borrowing and, for loans, can include some fees.")],
 related=["cd-calculator", "compound-interest-calculator", "savings-goal-calculator"]),
]
