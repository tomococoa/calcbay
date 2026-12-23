"""Eleventh batch of CalcBay tools (imported by tools.py)."""

MORE10 = [
# ---------------------------------------------------------------- Simple interest
dict(slug="simple-interest-calculator", name="Simple Interest Calculator", cat="money",
 short="Interest, principal, rate or time with I = P × r × t.",
 title="Simple Interest Calculator – Interest, Principal, Rate, Time",
 desc="Find simple interest with I = P × r × t, or solve for the principal, rate or time. Works in years, months or days, with a 365- or 360-day year.",
 h1="Simple Interest Calculator",
 lead="Choose what you want to find, fill in the other three values, and the calculator applies the simple interest formula I = P × r × t.",
 form="""<label for="sv">Solve for</label><select id="sv"><option value="i">Interest (I)</option><option value="p">Principal (P)</option><option value="r">Interest rate (r)</option><option value="t">Time (t)</option></select>
<div class="row"><div><label for="p">Principal ($)</label><input id="p" inputmode="decimal" value="5000"></div>
<div><label for="r">Annual interest rate (%)</label><input id="r" inputmode="decimal" value="6"></div>
<div><label for="i">Interest ($, when solving for P, r or t)</label><input id="i" inputmode="decimal" value="900"></div></div>
<div class="row"><div><label for="t">Time</label><input id="t" inputmode="decimal" value="3"></div>
<div><label for="u">Time unit</label><select id="u"><option value="y">Years</option><option value="m">Months</option><option value="d">Days</option></select></div>
<div><label for="b">Days in a year (for days)</label><select id="b"><option value="365">365 (actual/365)</option><option value="360">360 (banker's year)</option></select></div></div>""",
 js="""bind(()=>{const sv=$('sv').value,u=$('u').value,B=+$('b').value,div=u==='y'?1:u==='m'?12:B,un=u==='y'?'years':u==='m'?'months':'days';
let P=num('p'),r=num('r')/100,I=num('i'),T=num('t'),t=T/div,ok=true;
if(sv==='i'){ok=P>0&&r>=0&&t>0;I=P*r*t}
else if(sv==='p'){ok=I>=0&&r>0&&t>0;P=I/(r*t)}
else if(sv==='r'){ok=P>0&&I>=0&&t>0;r=I/(P*t)}
else{ok=P>0&&I>=0&&r>0;t=I/(P*r);T=t*div}
if(!ok||!isFinite(I+P+r+t)){$('out').innerHTML='<div>Fill in the three known values with positive numbers.</div>';return}
const lab={i:'Simple interest',p:'Principal needed',r:'Annual interest rate',t:'Time needed'}[sv],
big=sv==='i'?money(I):sv==='p'?money(P):sv==='r'?fmt(r*100,4)+'%':fmt(T,2)+' '+un;
let rows='';if(sv==='i'&&u==='y'&&T>1&&T<=30)for(let y=1;y<=Math.floor(T);y++)rows+=`<tr><td>Balance after ${y} year${y>1?'s':''}</td><td>${money(P*(1+r*y))}</td></tr>`;
const cm=P*(1+r/12)**(12*t)-P;
$('out').innerHTML=`<div>${lab}</div><div class="big">${big}</div><table>
<tr><td>Principal (P)</td><td>${money(P)}</td></tr>
<tr><td>Rate (r)</td><td>${fmt(r*100,4)}% per year</td></tr>
<tr><td>Time (t)</td><td>${fmt(T,2)} ${un} = ${fmt(t,4)} years</td></tr>
<tr><td>Interest (I)</td><td>${money(I)}</td></tr>
<tr><td>Total (P + I)</td><td>${money(P+I)}</td></tr>
<tr><td>Interest per year</td><td>${money(P*r)}</td></tr>${rows}
<tr><td>For comparison: compounded monthly</td><td>${money(cm)} interest</td></tr></table>`})""",
 content="""<h2>The simple interest formula</h2>
<p>Simple interest is charged or earned only on the original amount, the <b>principal</b>. Interest does not get added to the balance and earn more interest, so the amount grows in a straight line. The formula is:</p>
<p><code>I = P × r × t</code></p>
<ul><li><b>I</b> = interest in dollars</li><li><b>P</b> = principal</li><li><b>r</b> = annual interest rate as a decimal (6% = 0.06)</li><li><b>t</b> = time in years (18 months = 1.5 years; 90 days = 90 ÷ 365)</li></ul>
<p>Rearranged, the same formula solves for any missing value: <code>P = I ÷ (r × t)</code>, <code>r = I ÷ (P × t)</code> and <code>t = I ÷ (P × r)</code>. The total you pay back or receive is <code>A = P × (1 + r × t)</code>.</p>
<h3>Worked example: interest on $5,000</h3><p>$5,000 at 6% simple interest for 3 years earns 5,000 × 0.06 × 3 = <b>$900.00</b>, for a total of $5,900.00. The balance grows by the same $300.00 every year. If the same rate were compounded monthly instead, the interest over 3 years would be $983.40, which is $83.40 more.</p>
<h3>Worked example: a loan counted in days</h3><p>A 90-day, $10,000 loan at 8% costs 10,000 × 0.08 × 90 ÷ 365 = <b>$197.26</b> if the lender uses a 365-day year. Some commercial loans use a 360-day "banker's year", which turns the same loan into 10,000 × 0.08 × 90 ÷ 360 = $200.00. The loan agreement says which day count applies.</p>
<h3>Worked examples: solving for the other values</h3><ul><li><b>Rate:</b> $450 of interest on $3,000 over 2.5 years means r = 450 ÷ (3,000 × 2.5) = 0.06, or <b>6%</b> a year.</li><li><b>Time:</b> $8,000 at 5% earns $1,000 in t = 1,000 ÷ (8,000 × 0.05) = <b>2.5 years</b>.</li><li><b>Principal:</b> to earn $300 in 2 years at 4%, you need P = 300 ÷ (0.04 × 2) = <b>$3,750</b>.</li></ul>
<h3>Simple vs compound interest</h3><p>With compound interest, each period's interest is added to the balance and earns interest itself, so the total grows faster the longer the money stays. For one year or less the gap is usually small; over many years it becomes large. Savings accounts and CDs normally compound, while simple interest shows up in short-term loans, some notes and bonds paying fixed coupons, and textbook problems.</p>
<h3>Assumptions</h3><ul><li>The rate is a fixed annual rate and the principal does not change during the term (no payments, deposits or withdrawals).</li><li>Fees, taxes and penalties are not included.</li><li>Months are counted as twelfths of a year; days use the 365 or 360 basis you choose.</li></ul>
<p>For interest that compounds, use the <a href="../compound-interest-calculator/">compound interest calculator</a>. For a loan paid in equal monthly installments, use the <a href="../loan-payment-calculator/">loan payment calculator</a>.</p>""",
 faq=[("How do you calculate simple interest?", "Multiply the principal by the annual rate (as a decimal) and by the time in years: I = P × r × t. $5,000 at 6% for 3 years is $900."),
      ("How do I use months or days in the formula?", "Convert the time to years first: divide months by 12, and days by 365 (or by 360 if the agreement uses a banker's year)."),
      ("What is the difference between simple and compound interest?", "Simple interest is figured on the original principal only. Compound interest is also figured on interest already earned, so it grows faster over time."),
      ("How do I find the interest rate from the interest paid?", "Divide the interest by the principal times the years: r = I ÷ (P × t). $450 on $3,000 over 2.5 years is 6% a year.")],
 related=["compound-interest-calculator", "loan-payment-calculator", "apy-calculator"]),

# ---------------------------------------------------------------- Rent vs buy
dict(slug="rent-vs-buy-calculator", name="Rent vs Buy Calculator", cat="money",
 short="Compare the wealth you'd have after renting or buying a home.",
 title="Rent vs Buy Calculator – Compare Renting and Buying a Home",
 desc="Compare renting and buying a home over the years you plan to stay: mortgage, taxes, upkeep, rent increases, home value and returns on cash not spent.",
 h1="Rent vs Buy Calculator",
 lead="Enter the home you might buy, the rent you would pay instead and how long you expect to stay. The calculator estimates where each choice leaves you at the end, counting what the renter could earn on money not spent on the home.",
 form="""<h3>Buying</h3>
<div class="row"><div><label for="hp">Home price ($)</label><input id="hp" inputmode="decimal" value="400000"></div>
<div><label for="dp">Down payment (%)</label><input id="dp" inputmode="decimal" value="20"></div>
<div><label for="mr">Mortgage rate (%)</label><input id="mr" inputmode="decimal" value="6.5"></div>
<div><label for="mt">Loan term (years)</label><select id="mt"><option value="30">30</option><option value="20">20</option><option value="15">15</option></select></div></div>
<div class="row"><div><label for="tx">Property tax (% of value per year)</label><input id="tx" inputmode="decimal" value="1.1"></div>
<div><label for="hi">Home insurance ($ per year)</label><input id="hi" inputmode="decimal" value="1800"></div>
<div><label for="mn">Maintenance (% of value per year)</label><input id="mn" inputmode="decimal" value="1"></div>
<div><label for="hoa">HOA fee ($ per month)</label><input id="hoa" inputmode="decimal" value="0"></div></div>
<div class="row"><div><label for="cc">Closing costs to buy (% of price)</label><input id="cc" inputmode="decimal" value="3"></div>
<div><label for="sc">Selling costs (% of sale price)</label><input id="sc" inputmode="decimal" value="6"></div>
<div><label for="ap">Home value growth (% per year)</label><input id="ap" inputmode="decimal" value="3"></div></div>
<h3>Renting</h3>
<div class="row"><div><label for="rn">Monthly rent ($)</label><input id="rn" inputmode="decimal" value="2200"></div>
<div><label for="ri">Rent increase (% per year)</label><input id="ri" inputmode="decimal" value="3"></div>
<div><label for="rin">Renters insurance ($ per month)</label><input id="rin" inputmode="decimal" value="20"></div></div>
<h3>Both</h3>
<div class="row"><div><label for="yr">Years you plan to stay</label><input id="yr" inputmode="numeric" value="7"></div>
<div><label for="iv">Return on invested savings (% per year)</label><input id="iv" inputmode="decimal" value="5"></div></div>""",
 js="""bind(()=>{const price=num('hp'),dP=num('dp'),rate=num('mr'),term=+$('mt').value,tx=num('tx'),ins=num('hi'),mn=num('mn'),hoa=num('hoa'),cc=num('cc'),sc=num('sc'),ap=num('ap'),rent=num('rn'),ri=num('ri'),rin=num('rin'),Y=Math.round(num('yr')),iv=num('iv');
if(!(price>0&&dP>=0&&dP<=100&&rate>=0&&rent>0&&Y>=1&&Y<=30&&[tx,ins,mn,hoa,cc,sc,rin].every(v=>v>=0)&&isFinite(ap+ri+iv))){$('out').innerHTML='<div>Enter a home price, rent, and a stay of 1 to 30 years.</div>';return}
const down=price*dP/100,close=price*cc/100,loan=price-down,i=rate/1200,n=term*12,pmt=loan<=0?0:(i===0?loan/n:loan*i/(1-(1+i)**-n)),
g=(1+iv/100)**(1/12)-1,vg=(1+ap/100)**(1/12);
let bal=loan,rentP=down+close,buyP=0,val=price,R=rent,buyOut=down+close,rentOut=0,intP=0,m1=0,r1=0,be=0,res=[];
for(let y=1;y<=30;y++){for(let m=0;m<12;m++){const k=(y-1)*12+m;let p=0;
if(k<n&&bal>0){const it=bal*i;intP+=it;p=Math.min(pmt,bal+it);bal=bal+it-p}
const bm=p+val*(tx+mn)/1200+ins/12+hoa,rm=R+rin;if(k===0){m1=bm;r1=rm}
buyOut+=bm;rentOut+=rm;rentP*=1+g;buyP*=1+g;if(bm>rm)rentP+=bm-rm;else buyP+=rm-bm;val*=vg}
R*=1+ri/100;const eq=val*(1-sc/100)-Math.max(bal,0);res.push({val,bal,eq,b:eq+buyP,r:rentP,buyOut,rentOut,buyP,intP});if(!be&&eq+buyP>=rentP)be=y}
const e=res[Y-1],d=e.b-e.r,ahead=d>=0?'Buying':'Renting';
let rows='';for(const y of [1,3,5,7,10,15,20,30])rows+=`<tr><td>Year ${y}</td><td>${money(res[y-1].b)}</td><td>${money(res[y-1].r)}</td></tr>`;
$('out').innerHTML=`<div>After ${Y} year${Y>1?'s':''}, ${ahead.toLowerCase()} leaves you ahead by</div><div class="big">${money(Math.abs(d))}</div>
<div>${be?`Buying catches up with renting in year ${be} with these inputs.`:'With these inputs buying does not catch up with renting within 30 years.'}</div><table>
<tr><td></td><td>Buy</td><td>Rent</td></tr>
<tr><td>First-month cost</td><td>${money(m1)}</td><td>${money(r1)}</td></tr>
<tr><td>Cash at the start</td><td>${money(down+close)}</td><td>${money(0)} (invested instead: ${money(down+close)})</td></tr>
<tr><td>Total paid over ${Y} years (incl. start)</td><td>${money(e.buyOut)}</td><td>${money(e.rentOut)}</td></tr>
<tr><td>Home value at the end</td><td>${money(e.val)}</td><td>—</td></tr>
<tr><td>Mortgage balance left</td><td>${money(e.bal)}</td><td>—</td></tr>
<tr><td>Home equity after selling costs</td><td>${money(e.eq)}</td><td>—</td></tr>
<tr><td>Investments from money not spent</td><td>${money(e.buyP)}</td><td>${money(e.r)}</td></tr>
<tr><td><b>Ending net worth from this choice</b></td><td><b>${money(e.b)}</b></td><td><b>${money(e.r)}</b></td></tr>
<tr><td>Monthly principal &amp; interest</td><td>${money(pmt)}</td><td>—</td></tr></table>
<table><tr><td>End of</td><td>Buy net worth</td><td>Rent net worth</td></tr>${rows}</table>`})""",
 content="""<h2>How this rent vs buy comparison works</h2>
<p>Buying and renting are hard to compare month by month: a buyer pays a large amount up front and builds equity, while a renter keeps that cash but owns nothing at the end. This calculator compares the two fairly by asking a single question: <b>if both people spend the same total amount of money each month, who has more at the end?</b></p>
<ul><li>The <b>buyer</b> pays the down payment and closing costs, then each month the mortgage principal and interest, property tax, home insurance, maintenance and any HOA fee. At the end, the home is sold: the buyer keeps the sale price minus selling costs minus the loan balance still owed.</li>
<li>The <b>renter</b> pays rent and renters insurance. The renter invests the cash the buyer put down at the start, and in any month where owning costs more than renting, the renter invests the difference. If renting ever costs more, the buyer invests the difference instead.</li>
<li>Investments grow at the return you enter, compounded monthly. The home's value grows at the rate you enter, and property tax and maintenance are figured as a percentage of its current value. Rent rises once a year.</li></ul>
<p>The headline is the difference in ending net worth between the two paths. The year-by-year table shows when, if ever, buying catches up.</p>
<h3>Worked example</h3><p>Take a $400,000 home with 20% down ($80,000), a 30-year mortgage at 6.5%, property tax of 1.1% and maintenance of 1% of the home's value per year, $1,800 a year of insurance, 3% closing costs, 6% selling costs and 3% yearly growth in home value. The other option is $2,200 rent rising 3% a year plus $20 of renters insurance, with savings earning 5% a year.</p>
<ul><li>Monthly principal and interest on the $320,000 loan: <b>$2,022.62</b>. Adding tax, maintenance and insurance, the first month of owning costs $2,872.62, compared with $2,220.00 to rent.</li>
<li>After 7 years the home is worth about $491,950 and the loan balance is about $289,332, so equity after 6% selling costs is <b>$173,100.59</b>.</li>
<li>The renter's $92,000 starting cash plus the monthly savings grows to <b>$182,455.12</b>.</li>
<li>Renting is ahead by <b>$9,354.53</b> after 7 years. With the same inputs, buying catches up in year 9; by year 10 the buyer is ahead by $12,532.76.</li></ul>
<p>The result swings a lot with the inputs. How long you stay matters most, because closing and selling costs are paid once and need years of equity growth to recover. Home value growth, the rent level and the return on savings come next.</p>
<h3>What is left out</h3><ul><li>Income taxes: the mortgage interest and property tax deductions, the tax treatment of a home sale, and taxes on investment gains are not included. Whether any of these apply depends on your own situation.</li>
<li>Private mortgage insurance (PMI), which lenders usually require with less than 20% down. The <a href="../mortgage-calculator/">mortgage calculator</a> can add it to the monthly payment.</li>
<li>Moving costs, furniture, renovations, and changes in insurance or HOA fees over time.</li>
<li>Risk. Home prices, rents and investment returns are not guaranteed and can fall. The figures here are estimates for comparing scenarios, not a prediction or a recommendation.</li></ul>
<h3>Tips</h3><ul><li>Try a few home value growth rates, including 0%, to see how sensitive the answer is.</li><li>Use the rent for a home that is similar to the one you would buy, so the comparison is like for like.</li><li>Compare the full monthly cost of owning with the <a href="../mortgage-calculator/">mortgage calculator</a>, and plan the down payment with the <a href="../savings-goal-calculator/">savings goal calculator</a>.</li></ul>""",
 faq=[("Is it cheaper to rent or buy?", "It depends on how long you stay, home price growth, rent increases, the mortgage rate and what your savings could earn. In the example on this page, renting is ahead after 7 years and buying catches up in year 9."),
      ("Why does the renter invest the down payment?", "To compare fairly, both paths start with the same cash. The buyer puts it into the home; the renter keeps it invested, and it grows at the return you enter."),
      ("What is the break-even year?", "It is the first year in which the buyer's home equity after selling costs, plus any savings, is at least as large as the renter's investments. Before that year, renting leaves you with more."),
      ("Does this include tax deductions?", "No. Mortgage interest and property tax deductions, taxes on a home sale and taxes on investment gains depend on personal circumstances and are not included.")],
 related=["mortgage-calculator", "loan-payment-calculator", "savings-goal-calculator"]),
]
