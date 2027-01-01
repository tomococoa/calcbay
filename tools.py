"""Tool definitions for CalcBay. Each tool: slug, name, cat, title, desc, h1, lead, short, form, js, content, faq, related."""

CATEGORIES = {"money": "Money & Work", "math": "Math", "time": "Dates & Time", "health": "Health", "school": "School & Grades", "home": "Home & DIY"}

TOOLS = [
# ---------------------------------------------------------------- salary to hourly
dict(slug="salary-to-hourly", name="Salary to Hourly Calculator", cat="money",
 short="Convert an annual salary into hourly, daily, weekly and monthly pay.",
 title="Salary to Hourly Calculator – Convert Annual Salary to Hourly Wage",
 desc="Convert your annual salary to an hourly wage, plus daily, weekly, biweekly and monthly pay. Adjust hours per week, weeks per year and paid time off.",
 h1="Salary to Hourly Calculator",
 lead="Enter your yearly salary to see what it works out to per hour, day, week, paycheck and month.",
 form="""<div class="row"><div><label for="sal">Annual salary ($)</label><input id="sal" inputmode="decimal" value="60000"></div>
<div><label for="hpw">Hours per week</label><input id="hpw" inputmode="decimal" value="40"></div></div>
<div class="row"><div><label for="wpy">Weeks worked per year</label><input id="wpy" inputmode="decimal" value="52"></div>
<div><label for="dpw">Days per week</label><input id="dpw" inputmode="decimal" value="5"></div></div>""",
 js="""bind(()=>{const s=num('sal'),h=num('hpw'),w=num('wpy'),d=num('dpw');const hrs=h*w;const hr=s/hrs;
$('out').innerHTML=`<div>Hourly wage</div><div class="big">${money(hr)}</div><table>
<tr><td>Daily (${fmt(h/d,1)} h)</td><td>${money(hr*h/d)}</td></tr><tr><td>Weekly</td><td>${money(hr*h)}</td></tr>
<tr><td>Biweekly paycheck</td><td>${money(s/26)}</td></tr><tr><td>Semi-monthly paycheck</td><td>${money(s/24)}</td></tr>
<tr><td>Monthly</td><td>${money(s/12)}</td></tr><tr><td>Hours worked per year</td><td>${fmt(hrs,0)}</td></tr></table>`})""",
 content="""<h2>How to convert salary to hourly pay</h2>
<p>The formula is simple: <code>hourly wage = annual salary ÷ (hours per week × weeks per year)</code>. A standard full-time schedule is 40 hours a week for 52 weeks, which is 2,080 hours a year. So a $60,000 salary works out to $60,000 ÷ 2,080 = <b>$28.85 per hour</b>.</p>
<h3>Quick rule of thumb</h3><p>For a 40-hour week, divide the salary by 2,000 and you get a close estimate. $50,000 is about $25 an hour, $80,000 is about $40 an hour. The exact figure is a little lower because there are 2,080 work hours, not 2,000.</p>
<h3>What about vacation and holidays?</h3><p>If your salary is paid all year, including paid vacation and holidays, use 52 weeks. If you want to know what you earn per hour you actually work, lower the weeks. For example, with three weeks of paid leave and ten holidays, you work about 47 weeks, so $60,000 equals about $31.91 per hour actually worked.</p>
<h3>Biweekly vs semi-monthly paychecks</h3><p>Biweekly pay means 26 paychecks a year (every other week). Semi-monthly means 24 paychecks (for example on the 15th and the last day of the month). The yearly total is the same, but each semi-monthly check is slightly larger.</p>
<h3>Gross vs take-home pay</h3><p>These numbers are gross pay, before taxes, retirement contributions and insurance premiums. Take-home pay is usually 20% to 35% lower depending on where you live and your deductions.</p>""",
 faq=[("How much is $50,000 a year per hour?", "At 40 hours a week for 52 weeks (2,080 hours), $50,000 a year is about $24.04 per hour."),
      ("How many work hours are in a year?", "A full-time schedule of 40 hours a week for 52 weeks equals 2,080 hours a year."),
      ("Does this include taxes?", "No. The results are gross pay before income tax, Social Security, Medicare and other deductions."),
      ("How do I account for unpaid time off?", "Reduce the number of weeks worked per year. For example, enter 50 weeks if you take two weeks of unpaid leave.")],
 related=["hourly-to-salary", "percentage-calculator", "loan-payment-calculator"]),

# ---------------------------------------------------------------- hourly to salary
dict(slug="hourly-to-salary", name="Hourly to Salary Calculator", cat="money",
 short="Turn an hourly wage into yearly, monthly and weekly income, with overtime.",
 title="Hourly to Salary Calculator – Hourly Wage to Annual Income (with Overtime)",
 desc="Convert an hourly wage to annual salary, monthly and weekly income. Includes overtime at 1.5x and adjustable hours and weeks per year.",
 h1="Hourly to Salary Calculator",
 lead="Enter your hourly rate and schedule to see your yearly, monthly and weekly income, including overtime.",
 form="""<div class="row"><div><label for="rate">Hourly wage ($)</label><input id="rate" inputmode="decimal" value="25"></div>
<div><label for="hpw">Regular hours per week</label><input id="hpw" inputmode="decimal" value="40"></div></div>
<div class="row"><div><label for="ot">Overtime hours per week</label><input id="ot" inputmode="decimal" value="0"></div>
<div><label for="otm">Overtime multiplier</label><input id="otm" inputmode="decimal" value="1.5"></div></div>
<label for="wpy">Weeks worked per year</label><input id="wpy" inputmode="decimal" value="52">""",
 js="""bind(()=>{const r=num('rate'),h=num('hpw'),o=num('ot')||0,m=num('otm')||1.5,w=num('wpy');const wk=r*h+r*m*o;const yr=wk*w;
$('out').innerHTML=`<div>Annual income</div><div class="big">${money(yr)}</div><table>
<tr><td>Monthly</td><td>${money(yr/12)}</td></tr><tr><td>Biweekly</td><td>${money(yr/26)}</td></tr><tr><td>Weekly</td><td>${money(wk)}</td></tr>
<tr><td>Overtime pay per week</td><td>${money(r*m*o)}</td></tr><tr><td>Overtime rate</td><td>${money(r*m)}/h</td></tr></table>`})""",
 content="""<h2>How to convert an hourly wage to a yearly salary</h2>
<p>Multiply your hourly rate by the hours you work in a week, then by the weeks you work in a year: <code>annual income = hourly wage × hours per week × weeks per year</code>. At $25 an hour, 40 hours a week and 52 weeks, that is $25 × 40 × 52 = <b>$52,000 a year</b>.</p>
<h3>Quick rule of thumb</h3><p>Double the hourly rate and add three zeros. $20 an hour is roughly $40,000 a year, $30 an hour is roughly $60,000. This works because 2,080 hours is close to 2,000.</p>
<h3>Including overtime</h3><p>In the United States, non-exempt employees generally earn at least 1.5 times their regular rate for hours over 40 in a workweek. Enter your average weekly overtime hours and the calculator adds them at the multiplier you choose. Five overtime hours a week at $25 adds $187.50 a week, or $9,750 a year.</p>
<h3>Part-time and seasonal work</h3><p>Change the hours per week or weeks per year to match your real schedule. Someone working 25 hours a week at $18 for 48 weeks earns $21,600 a year.</p>
<h3>Gross income only</h3><p>These are gross earnings before taxes and deductions. Your take-home pay will be lower.</p>""",
 faq=[("How much is $20 an hour annually?", "At 40 hours a week for 52 weeks, $20 an hour is $41,600 a year before taxes."),
      ("How much is $25 an hour a month?", "$25 an hour at 40 hours a week is $52,000 a year, or about $4,333 a month."),
      ("What is time and a half?", "Time and a half is 1.5 times your regular hourly rate, commonly paid for overtime hours."),
      ("Should I use 52 weeks?", "Use 52 if you are paid for every week, including holidays and vacation. Use fewer weeks if some time off is unpaid.")],
 related=["salary-to-hourly", "tip-calculator", "percentage-calculator"]),

# ---------------------------------------------------------------- loan payment
dict(slug="loan-payment-calculator", name="Loan Payment Calculator", cat="money",
 short="Monthly payment, total interest and payoff for any fixed-rate loan.",
 title="Loan Payment Calculator – Monthly Payment & Total Interest",
 desc="Calculate the monthly payment, total interest and total cost of a fixed-rate loan. Works for car loans, personal loans and mortgages.",
 h1="Loan Payment Calculator",
 lead="Find your monthly payment and how much interest you will pay over the life of a fixed-rate loan.",
 form="""<div class="row"><div><label for="p">Loan amount ($)</label><input id="p" inputmode="decimal" value="25000"></div>
<div><label for="r">Interest rate (APR %)</label><input id="r" inputmode="decimal" value="7.5"></div></div>
<div class="row"><div><label for="n">Loan term</label><input id="n" inputmode="decimal" value="5"></div>
<div><label for="u">Term unit</label><select id="u"><option value="12">Years</option><option value="1">Months</option></select></div></div>""",
 js="""bind(()=>{const P=num('p'),R=num('r')/100/12,n=Math.round(num('n')*num('u'));const pay=R===0?P/n:P*R/(1-Math.pow(1+R,-n));const tot=pay*n;
$('out').innerHTML=`<div>Monthly payment</div><div class="big">${money(pay)}</div><table>
<tr><td>Number of payments</td><td>${fmt(n,0)}</td></tr><tr><td>Total interest</td><td>${money(tot-P)}</td></tr><tr><td>Total paid</td><td>${money(tot)}</td></tr></table>`})""",
 content="""<h2>How the monthly payment is calculated</h2>
<p>Fixed-rate loans use the standard amortization formula: <code>M = P × r ÷ (1 − (1 + r)<sup>−n</sup>)</code>, where P is the amount borrowed, r is the monthly interest rate (APR ÷ 12) and n is the number of monthly payments.</p>
<h3>Worked example</h3><p>Borrowing $25,000 at 7.5% APR for 5 years: r = 0.075 ÷ 12 = 0.00625 and n = 60. The monthly payment is about <b>$500.95</b>. Over 60 payments you pay about $30,057, so the loan costs about $5,057 in interest.</p>
<h3>Shorter term vs lower payment</h3><p>A longer term lowers the monthly payment but increases total interest. The same $25,000 at 7.5% over 7 years costs about $383 a month but roughly $7,210 in interest, more than $2,000 extra.</p>
<h3>What is not included</h3><p>This calculator covers principal and interest only. Mortgages usually add property tax, homeowners insurance and sometimes mortgage insurance. Car loans may include fees or taxes rolled into the balance; add them to the loan amount to include them.</p>
<h3>APR vs interest rate</h3><p>APR includes certain fees, so it can be slightly higher than the note rate. For comparing offers, use the APR each lender quotes.</p>""",
 faq=[("What is the monthly payment on a $25,000 loan?", "At 7.5% APR over 5 years, the payment is about $501 a month. Change the rate and term above for your exact figure."),
      ("Does this work for mortgages?", "Yes, for principal and interest. Enter the term in years (for example 30). Taxes and insurance are not included."),
      ("What if the interest rate is 0%?", "With 0% interest the payment is simply the loan amount divided by the number of payments."),
      ("How can I pay less interest?", "Choose a shorter term, make extra principal payments, or find a lower rate.")],
 related=["mortgage-calculator", "auto-loan-calculator", "credit-card-payoff-calculator"]),

# ---------------------------------------------------------------- compound interest
dict(slug="compound-interest-calculator", name="Compound Interest Calculator", cat="money",
 short="See how savings grow with compounding and monthly contributions.",
 title="Compound Interest Calculator – With Monthly Contributions",
 desc="Calculate how your savings or investments grow with compound interest and regular monthly contributions. Choose compounding frequency and years.",
 h1="Compound Interest Calculator",
 lead="Estimate how much your money will grow with compound interest and regular monthly deposits.",
 form="""<div class="row"><div><label for="p">Initial deposit ($)</label><input id="p" inputmode="decimal" value="10000"></div>
<div><label for="c">Monthly contribution ($)</label><input id="c" inputmode="decimal" value="200"></div></div>
<div class="row"><div><label for="r">Annual interest rate (%)</label><input id="r" inputmode="decimal" value="6"></div>
<div><label for="t">Years</label><input id="t" inputmode="decimal" value="20"></div></div>
<label for="n">Compounding</label><select id="n"><option value="12">Monthly</option><option value="4">Quarterly</option><option value="1">Annually</option><option value="365">Daily</option></select>""",
 js="""bind(()=>{const P=num('p'),C=num('c')||0,r=num('r')/100,t=num('t'),n=num('n');const months=Math.round(t*12);let b=P;const er=Math.pow(1+r/n,n/12)-1;
for(let i=0;i<months;i++){b=b*(1+er)+C}const dep=P+C*months;
$('out').innerHTML=`<div>Future value</div><div class="big">${money(b)}</div><table>
<tr><td>Total deposits</td><td>${money(dep)}</td></tr><tr><td>Interest earned</td><td>${money(b-dep)}</td></tr><tr><td>Effective annual rate</td><td>${fmt((Math.pow(1+r/n,n)-1)*100,3)}%</td></tr></table>`})""",
 content="""<h2>The compound interest formula</h2>
<p>For a single deposit, compound interest is <code>A = P(1 + r/n)<sup>nt</sup></code>, where P is the starting amount, r the annual rate, n the number of compounding periods per year and t the number of years. This calculator also adds a deposit at the end of every month and grows it at the same rate.</p>
<h3>Worked example</h3><p>Starting with $10,000, adding $200 a month at 6% compounded monthly for 20 years gives about <b>$125,500</b>. You deposit $58,000 in total, so roughly $67,500 is interest. That is the power of compounding: in later years, interest earns more interest.</p>
<h3>The Rule of 72</h3><p>To estimate how long it takes money to double, divide 72 by the annual rate. At 6%, money doubles in about 12 years; at 8%, about 9 years.</p>
<h3>Does compounding frequency matter?</h3><p>A little. At 6%, annual compounding gives an effective rate of 6.000%, monthly gives 6.168% and daily 6.183%. Time and the rate matter far more than frequency.</p>
<h3>Real returns</h3><p>Investment returns are not guaranteed and vary year to year. Inflation also reduces purchasing power, so consider using a rate after inflation for a more conservative estimate.</p>""",
 faq=[("How much will $10,000 grow in 20 years?", "At 6% compounded monthly with no additions, $10,000 grows to about $33,100 in 20 years."),
      ("What is the difference between simple and compound interest?", "Simple interest is paid only on the original amount. Compound interest is also paid on interest already earned, so the balance grows faster."),
      ("When are monthly contributions added?", "This calculator adds each contribution at the end of the month."),
      ("What rate should I use?", "Use your savings account APY for savings, or a conservative long-term return estimate for investments.")],
 related=["savings-goal-calculator", "loan-payment-calculator", "hourly-to-salary", "retirement-savings-calculator"]),

# ---------------------------------------------------------------- percentage
dict(slug="percentage-calculator", name="Percentage Calculator", cat="math",
 short="X% of Y, X is what % of Y, and percentage change in one place.",
 title="Percentage Calculator – What Is X% of Y, Percent Change & More",
 desc="Free percentage calculator: find X% of a number, what percent one number is of another, and percentage increase or decrease.",
 h1="Percentage Calculator",
 lead="Three common percentage questions, solved instantly as you type.",
 form="""<label>What is <input id="a1" inputmode="decimal" value="15" style="width:90px;display:inline-block"> % of <input id="b1" inputmode="decimal" value="80" style="width:120px;display:inline-block"> ?</label>
<label style="margin-top:16px"><input id="a2" inputmode="decimal" value="12" style="width:110px;display:inline-block"> is what % of <input id="b2" inputmode="decimal" value="48" style="width:120px;display:inline-block"> ?</label>
<label style="margin-top:16px">Percent change from <input id="a3" inputmode="decimal" value="50" style="width:110px;display:inline-block"> to <input id="b3" inputmode="decimal" value="65" style="width:110px;display:inline-block"></label>""",
 js="""bind(()=>{const r1=num('a1')/100*num('b1'),r2=num('a2')/num('b2')*100,a=num('a3'),r3=(num('b3')-a)/Math.abs(a)*100;
$('out').innerHTML=`<table><tr><td>${fmt(num('a1'),4)}% of ${fmt(num('b1'),4)}</td><td>${fmt(r1,4)}</td></tr>
<tr><td>${fmt(num('a2'),4)} is this % of ${fmt(num('b2'),4)}</td><td>${fmt(r2,4)}%</td></tr>
<tr><td>Change from ${fmt(a,4)} to ${fmt(num('b3'),4)}</td><td>${isFinite(r3)?(r3>=0?'+':'')+fmt(r3,4)+'%':'—'}</td></tr></table>`})""",
 content="""<h2>How to calculate percentages</h2>
<h3>1. What is X% of Y?</h3><p>Multiply Y by X and divide by 100: <code>X ÷ 100 × Y</code>. 15% of 80 is 0.15 × 80 = <b>12</b>.</p>
<h3>2. X is what percent of Y?</h3><p>Divide X by Y and multiply by 100: <code>X ÷ Y × 100</code>. 12 is 12 ÷ 48 × 100 = <b>25%</b> of 48.</p>
<h3>3. Percentage increase or decrease</h3><p>Subtract the old value from the new value, divide by the old value, then multiply by 100: <code>(new − old) ÷ |old| × 100</code>. Going from 50 to 65 is a <b>30% increase</b>; from 65 to 50 is a 23.08% decrease.</p>
<h3>Percent change is not symmetric</h3><p>A 50% drop followed by a 50% gain does not get you back to where you started. $100 falls to $50, then rises to $75. To recover from a 50% loss you need a 100% gain.</p>
<h3>Percentage points vs percent</h3><p>If a rate rises from 4% to 5%, it increased by 1 percentage point, which is a 25% relative increase. News reports often mix these up.</p>""",
 faq=[("How do I calculate 20% of a number?", "Multiply the number by 0.2. For example, 20% of 150 is 30."),
      ("How do I find a percentage of a total?", "Divide the part by the total and multiply by 100."),
      ("How do I calculate a percentage increase?", "Subtract the original value from the new value, divide by the original value and multiply by 100."),
      ("What is a percentage point?", "A percentage point is the simple difference between two percentages, such as 4% to 5% being one percentage point.")],
 related=["discount-calculator", "sales-tax-calculator", "tip-calculator", "grade-calculator"]),

# ---------------------------------------------------------------- tip
dict(slug="tip-calculator", name="Tip Calculator", cat="money",
 short="Tip amount and split the bill between any number of people.",
 title="Tip Calculator – Calculate Tip & Split the Bill",
 desc="Quickly calculate the tip and total for any bill, then split it evenly between friends. Choose any tip percentage and round up per person.",
 h1="Tip Calculator",
 lead="Work out the tip, the total and what each person owes.",
 form="""<div class="row"><div><label for="b">Bill amount ($)</label><input id="b" inputmode="decimal" value="86.40"></div>
<div><label for="t">Tip (%)</label><select id="t"><option>10</option><option>15</option><option selected>18</option><option>20</option><option>22</option><option>25</option></select></div></div>
<div class="row"><div><label for="p">Number of people</label><input id="p" inputmode="numeric" value="2"></div>
<div><label for="rd">Round per person</label><select id="rd"><option value="0">No rounding</option><option value="1">Round up to $1</option></select></div></div>""",
 js="""bind(()=>{const b=num('b'),t=num('t'),p=Math.max(1,Math.round(num('p')));const tip=b*t/100;let each=(b+tip)/p;if($('rd').value==='1')each=Math.ceil(each);
$('out').innerHTML=`<div>Each person pays</div><div class="big">${money(each)}</div><table>
<tr><td>Tip (${t}%)</td><td>${money(tip)}</td></tr><tr><td>Total with tip</td><td>${money(b+tip)}</td></tr><tr><td>Total if rounded</td><td>${money(each*p)}</td></tr></table>`})""",
 content="""<h2>How to calculate a tip</h2>
<p>Multiply the bill by the tip percentage: <code>tip = bill × tip% ÷ 100</code>. An 18% tip on $86.40 is $15.55, for a total of $101.95. Split two ways, each person pays about $50.98.</p>
<h3>Fast mental math</h3><p>For 10%, move the decimal point one place left ($86.40 becomes $8.64). For 20%, double that ($17.28). For 15%, take 10% and add half of it ($8.64 + $4.32 = $12.96).</p>
<h3>How much to tip in the US</h3><p>Customary tips for sit-down restaurant service in the United States are around 15% to 20%, with 18% to 20% common for good service. Some people tip on the pre-tax amount; others tip on the total. For takeout, delivery, ride-share and other services, customs vary, so use the percentage you are comfortable with.</p>
<h3>Splitting the bill fairly</h3><p>An even split is easiest, but if orders differ a lot, each person can calculate a tip on their own share. Rounding up per person makes it easy to pay in cash and adds a small extra to the tip.</p>""",
 faq=[("How much is a 20% tip on $50?", "A 20% tip on $50 is $10, for a total of $60."),
      ("Should I tip on the total before or after tax?", "Either is common. Tipping on the pre-tax amount is traditional; tipping on the total is simpler and slightly more generous."),
      ("How do I split a bill with a tip?", "Add the tip to the bill and divide the total by the number of people."),
      ("What is a standard tip at a restaurant?", "In the US, 15% to 20% is typical for table service.")],
 related=["percentage-calculator", "hourly-to-salary", "age-calculator"]),

# ---------------------------------------------------------------- age
dict(slug="age-calculator", name="Age Calculator", cat="time",
 short="Exact age in years, months and days, plus days until your next birthday.",
 title="Age Calculator – Exact Age in Years, Months & Days",
 desc="Calculate exact age in years, months and days from a date of birth, plus total days lived and days until the next birthday.",
 h1="Age Calculator",
 lead="Enter a date of birth to get an exact age in years, months and days.",
 form="""<div class="row"><div><label for="dob">Date of birth</label><input id="dob" type="date" value="1990-06-15"></div>
<div><label for="at">Age on date</label><input id="at" type="date"></div></div>""",
 js="""(function(){$('at').value=(d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'))(new Date())})();
const pd=s=>{const[a,b,c]=s.split('-').map(Number);return new Date(Date.UTC(a,b-1,c))};
bind(()=>{if(!$('dob').value||!$('at').value){$('out').innerHTML='Enter both dates.';return}const d=pd($('dob').value),a=pd($('at').value);if(a<d){$('out').innerHTML='The second date must be after the date of birth.';return}
let y=a.getUTCFullYear()-d.getUTCFullYear(),m=a.getUTCMonth()-d.getUTCMonth(),dd=a.getUTCDate()-d.getUTCDate();
if(dd<0){m--;dd+=new Date(Date.UTC(a.getUTCFullYear(),a.getUTCMonth(),0)).getUTCDate()}if(m<0){y--;m+=12}
const days=Math.round((a-d)/864e5);let nb=new Date(Date.UTC(a.getUTCFullYear(),d.getUTCMonth(),d.getUTCDate()));if(nb<=a)nb=new Date(Date.UTC(a.getUTCFullYear()+1,d.getUTCMonth(),d.getUTCDate()));
$('out').innerHTML=`<div>Age</div><div class="big">${y} years, ${m} months, ${dd} days</div><table>
<tr><td>Total months</td><td>${fmt(y*12+m,0)}</td></tr><tr><td>Total weeks</td><td>${fmt(Math.floor(days/7),0)}</td></tr><tr><td>Total days</td><td>${fmt(days,0)}</td></tr>
<tr><td>Days until next birthday</td><td>${fmt(Math.round((nb-a)/864e5),0)}</td></tr></table>`})""",
 content="""<h2>How age is calculated</h2>
<p>Age is counted in completed years, then completed months, then remaining days. The calculator subtracts the birth date from the target date. If the day of the month has not been reached yet, it borrows the number of days in the previous month; if the month has not been reached yet, it borrows 12 months from the years.</p>
<h3>Example</h3><p>Someone born on June 15, 1990 is 36 years, 5 months and 22 days old on December 7, 2026.</p>
<h3>Leap-year birthdays</h3><p>People born on February 29 have a calendar birthday only every four years. In common years many people celebrate on February 28 or March 1, and legal rules vary by country. This calculator counts the birthday as reached on March 1 in non-leap years when computing days until the next birthday.</p>
<h3>Age in other units</h3><p>Total days lived is the exact number of calendar days between the two dates. Weeks are total days divided by seven, rounded down.</p>""",
 faq=[("How do I calculate my exact age?", "Subtract your birth date from today's date in years, then months, then days, borrowing from the larger unit when needed. The calculator does this automatically."),
      ("Can I calculate age on a past or future date?", "Yes. Change the 'Age on date' field to any date after the date of birth."),
      ("How many days old am I?", "The 'Total days' row shows the exact number of days between your birth date and the selected date."),
      ("Does this work for leap years?", "Yes. All calculations use real calendar dates, including leap years.")],
 related=["days-between-dates", "percentage-calculator", "tip-calculator", "bmi-calculator"]),

# ---------------------------------------------------------------- days between dates
dict(slug="days-between-dates", name="Days Between Dates Calculator", cat="time",
 short="Count calendar days, weekdays and weeks between two dates.",
 title="Days Between Dates Calculator – Count Days, Weekdays & Weeks",
 desc="Count the number of days between two dates, including business days (weekdays), weeks and months. Option to include the end date.",
 h1="Days Between Dates Calculator",
 lead="Count calendar days and business days between any two dates.",
 form="""<div class="row"><div><label for="s">Start date</label><input id="s" type="date" value="2026-01-01"></div>
<div><label for="e">End date</label><input id="e" type="date" value="2026-12-31"></div></div>
<label for="inc">Include end date?</label><select id="inc"><option value="0">No (difference)</option><option value="1">Yes (count both days)</option></select>""",
 js="""const pd=s=>{const[a,b,c]=s.split('-').map(Number);return new Date(Date.UTC(a,b-1,c))};
bind(()=>{if(!$('s').value||!$('e').value)return;let s=pd($('s').value),e=pd($('e').value),neg=e<s;if(neg)[s,e]=[e,s];const inc=+$('inc').value;
const days=Math.round((e-s)/864e5)+inc;let wd=0;const d=new Date(s);for(let i=0;i<days;i++){const w=d.getUTCDay();if(w!==0&&w!==6)wd++;d.setUTCDate(d.getUTCDate()+1)}
$('out').innerHTML=`<div>${neg?'End date is before start date. ':''}Days between</div><div class="big">${fmt(days,0)} days</div><table>
<tr><td>Weekdays (Mon–Fri)</td><td>${fmt(wd,0)}</td></tr><tr><td>Weekend days</td><td>${fmt(days-wd,0)}</td></tr>
<tr><td>Weeks</td><td>${Math.floor(days/7)} weeks ${days%7} days</td></tr><tr><td>Approx. months</td><td>${fmt(days/30.4375,2)}</td></tr></table>`})""",
 content="""<h2>How to count the days between two dates</h2>
<p>The number of days between two dates is the difference between them on the calendar. From January 1 to December 31, 2026 is 364 days. If you count both the start and the end day, for example for a hotel stay or a project that includes both days, it is 365 days.</p>
<h3>Business days</h3><p>Weekdays are counted as Monday to Friday. Public holidays are not removed automatically, because they differ by country and state; subtract them yourself if needed. In 2026, January 1 to December 31 contains 261 weekdays (counting both days).</p>
<h3>Should I include the end date?</h3><p>Choose 'No' for the difference between dates, such as how many days until an event or how long ago something happened. Choose 'Yes' when both days count, such as total days of a vacation or a contract period.</p>
<h3>Months are approximate</h3><p>Months have 28 to 31 days, so converting days to months uses the average month length of 30.4375 days.</p>""",
 faq=[("How many days are there between two dates?", "Subtract the earlier date from the later date. The calculator does this using real calendar days, including leap years."),
      ("How many business days are between two dates?", "The weekdays row counts Monday to Friday. Public holidays are not excluded."),
      ("How many days until a specific date?", "Set the start date to today and the end date to your target date, with 'Include end date' set to No."),
      ("Does it handle leap years?", "Yes. February 29 is counted automatically in leap years.")],
 related=["age-calculator", "percentage-calculator", "compound-interest-calculator"]),
]

from tools_more import MORE
TOOLS += MORE
from tools_more2 import MORE2
TOOLS += MORE2
from tools_more3 import MORE3
TOOLS += MORE3
from tools_more4 import MORE4
TOOLS += MORE4
from tools_more5 import MORE5
TOOLS += MORE5
from tools_more6 import MORE6
TOOLS += MORE6
from tools_more7 import MORE7
TOOLS += MORE7
from tools_more8 import MORE8
TOOLS += MORE8
from tools_more9 import MORE9
TOOLS += MORE9
from tools_more10 import MORE10
TOOLS += MORE10
from tools_more11 import MORE11
TOOLS += MORE11
from tools_more12 import MORE12
TOOLS += MORE12
from tools_more13 import MORE13
TOOLS += MORE13
from tools_more14 import MORE14
TOOLS += MORE14
from tools_more15 import MORE15
TOOLS += MORE15
