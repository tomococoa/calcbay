"""Third batch of CalcBay tools (imported by tools.py)."""

MORE2 = [
# ---------------------------------------------------------------- overtime
dict(slug="overtime-pay-calculator", name="Overtime Pay Calculator", cat="money",
 short="Weekly pay with time-and-a-half or double-time hours.",
 title="Overtime Pay Calculator – Time and a Half & Double Time",
 desc="Calculate weekly gross pay with overtime at time and a half or double time. Enter your hourly rate, regular hours and overtime hours.",
 h1="Overtime Pay Calculator",
 lead="Work out your overtime rate and total weekly pay, including double time.",
 form="""<div class="row"><div><label for="rate">Regular hourly rate ($)</label><input id="rate" inputmode="decimal" value="22"></div>
<div><label for="reg">Regular hours</label><input id="reg" inputmode="decimal" value="40"></div></div>
<div class="row"><div><label for="ot">Overtime hours (1.5x)</label><input id="ot" inputmode="decimal" value="8"></div>
<div><label for="dt">Double-time hours (2x)</label><input id="dt" inputmode="decimal" value="0"></div></div>""",
 js="""bind(()=>{const r=num('rate'),h=num('reg')||0,o=num('ot')||0,d=num('dt')||0;const rp=r*h,op=r*1.5*o,dp=r*2*d,t=rp+op+dp;
$('out').innerHTML=`<div>Total weekly pay</div><div class="big">${money(t)}</div><table>
<tr><td>Regular pay</td><td>${money(rp)}</td></tr><tr><td>Overtime rate (1.5x)</td><td>${money(r*1.5)}/h</td></tr><tr><td>Overtime pay</td><td>${money(op)}</td></tr>
<tr><td>Double-time pay</td><td>${money(dp)}</td></tr><tr><td>Total hours</td><td>${fmt(h+o+d,2)}</td></tr><tr><td>Effective hourly rate</td><td>${money(t/(h+o+d))}</td></tr></table>`})""",
 content="""<h2>How overtime pay is calculated</h2>
<p>Time and a half means 1.5 times your regular rate: <code>overtime pay = hourly rate × 1.5 × overtime hours</code>. Double time is 2 times the regular rate. Add these to your regular pay for the week.</p>
<h3>Worked example</h3><p>At $22 an hour, 40 regular hours earn $880. Eight overtime hours at $33 an hour add $264, for a weekly total of <b>$1,144</b>.</p>
<h3>Who gets overtime?</h3><p>Under the federal Fair Labor Standards Act, covered non-exempt employees must receive at least 1.5 times their regular rate for hours worked over 40 in a workweek. Some states have additional rules, such as daily overtime or double time after a certain number of hours in a day. Salaried employees who meet the exemption tests may not be eligible. See the <a href="https://www.dol.gov/agencies/whd/overtime" rel="nofollow">US Department of Labor overtime page</a> for details.</p>
<h3>Gross pay only</h3><p>Results are before taxes and deductions. Overtime is taxed as ordinary wages, though withholding on a larger paycheck can look higher.</p>""",
 faq=[("What is time and a half for $20 an hour?", "Time and a half for $20 an hour is $30 an hour."),
      ("When does overtime start?", "Under federal law, for covered non-exempt employees, after 40 hours in a workweek. Some states also have daily overtime rules."),
      ("What is double time?", "Double time is twice the regular hourly rate. It is required in some states for long workdays and is offered by some employers."),
      ("Is overtime taxed differently?", "Overtime pay is treated as regular wages for tax purposes. Withholding depends on your total paycheck.")],
 related=["hourly-to-salary", "raise-calculator", "time-card-calculator"]),

# ---------------------------------------------------------------- raise
dict(slug="raise-calculator", name="Raise Calculator", cat="money",
 short="New salary and hourly pay after a percentage or dollar raise.",
 title="Raise Calculator – New Salary After a Pay Raise",
 desc="Calculate your new salary and hourly wage after a percentage or dollar raise, plus how much more you earn per year, month and paycheck.",
 h1="Raise Calculator",
 lead="See what a raise means for your yearly, monthly and hourly pay.",
 form="""<div class="row"><div><label for="s">Current annual salary ($)</label><input id="s" inputmode="decimal" value="55000"></div>
<div><label for="v">Raise amount</label><input id="v" inputmode="decimal" value="4"></div></div>
<label for="t">Raise type</label><select id="t"><option value="pct">Percent (%)</option><option value="usd">Dollars per year ($)</option></select>""",
 js="""bind(()=>{const s=num('s'),v=num('v'),pct=$('t').value==='pct';const ns=pct?s*(1+v/100):s+v,inc=ns-s;
$('out').innerHTML=`<div>New annual salary</div><div class="big">${money(ns)}</div><table>
<tr><td>Raise per year</td><td>${money(inc)}</td></tr><tr><td>Raise in percent</td><td>${fmt(inc/s*100,2)}%</td></tr>
<tr><td>Extra per month</td><td>${money(inc/12)}</td></tr><tr><td>Extra per biweekly paycheck</td><td>${money(inc/26)}</td></tr>
<tr><td>New hourly rate (2,080 h)</td><td>${money(ns/2080)}</td></tr></table>`})""",
 content="""<h2>How to calculate a raise</h2>
<p>For a percentage raise: <code>new salary = salary × (1 + raise% ÷ 100)</code>. For a dollar raise, add it to your salary; the percentage is <code>raise ÷ old salary × 100</code>.</p>
<h3>Worked example</h3><p>A 4% raise on $55,000 is $2,200 a year, bringing the salary to <b>$57,200</b>. That is about $183.33 more per month, and the hourly equivalent rises to $27.50 for a 2,080-hour year.</p>
<h3>Raise vs inflation</h3><p>If prices rise faster than your pay, your purchasing power falls even with a raise. Compare your raise percentage with the latest inflation rate to see whether your real income went up.</p>
<h3>Take-home pay</h3><p>The figures here are before tax. The increase in your take-home pay will be smaller after income tax and other deductions.</p>""",
 faq=[("What is a 3% raise on $50,000?", "A 3% raise on $50,000 is $1,500 a year, for a new salary of $51,500."),
      ("How do I calculate my raise percentage?", "Divide the raise amount by your old salary and multiply by 100."),
      ("How much is a raise per paycheck?", "Divide the yearly raise by your number of paychecks: 26 for biweekly or 24 for semi-monthly."),
      ("Is the hourly rate exact?", "It assumes a full-time 2,080-hour year. Use the salary to hourly calculator for other schedules.")],
 related=["salary-to-hourly", "percentage-calculator", "overtime-pay-calculator", "inflation-calculator"]),

# ---------------------------------------------------------------- time card
dict(slug="time-card-calculator", name="Time Card Calculator", cat="time",
 short="Hours worked from clock-in and clock-out times, minus breaks.",
 title="Time Card Calculator – Hours Worked with Breaks & Pay",
 desc="Calculate hours worked from start and end times, subtract unpaid breaks, handle overnight shifts and see total pay. Shows hours in decimal and hours:minutes.",
 h1="Time Card Calculator",
 lead="Enter clock-in and clock-out times to get hours worked, in decimal and hours:minutes.",
 form="""<div class="row"><div><label for="a">Start time</label><input id="a" type="time" value="08:30"></div>
<div><label for="b">End time</label><input id="b" type="time" value="17:15"></div></div>
<div class="row"><div><label for="br">Unpaid break (minutes)</label><input id="br" inputmode="numeric" value="45"></div>
<div><label for="days">Days worked like this</label><input id="days" inputmode="numeric" value="5"></div></div>
<label for="rate">Hourly rate ($, optional)</label><input id="rate" inputmode="decimal" value="20">""",
 js="""const mins=v=>{const[h,m]=v.split(':').map(Number);return h*60+m};const hm=m=>Math.floor(m/60)+':'+String(Math.round(m%60)).padStart(2,'0');
bind(()=>{if(!$('a').value||!$('b').value)return;let d=mins($('b').value)-mins($('a').value);if(d<0)d+=1440;const w=Math.max(0,d-(num('br')||0)),days=Math.max(1,num('days')||1),r=num('rate')||0;
$('out').innerHTML=`<div>Hours worked per day</div><div class="big">${fmt(w/60,2)} h (${hm(w)})</div><table>
<tr><td>Total for ${days} day(s)</td><td>${fmt(w*days/60,2)} h (${hm(w*days)})</td></tr>${d!==mins($('b').value)-mins($('a').value)?'<tr><td>Overnight shift</td><td>Yes</td></tr>':''}
${r?`<tr><td>Pay per day</td><td>${money(w/60*r)}</td></tr><tr><td>Total pay</td><td>${money(w*days/60*r)}</td></tr>`:''}</table>`})""",
 content="""<h2>How to calculate hours worked</h2>
<p>Subtract the start time from the end time, then subtract unpaid breaks. Payroll usually needs hours in decimal form, so divide minutes by 60: 45 minutes is 0.75 hours.</p>
<h3>Worked example</h3><p>Clocking in at 8:30 AM and out at 5:15 PM is 8 hours 45 minutes. Subtract a 45-minute unpaid lunch and you worked <b>8.00 hours</b>. Five such days are 40 hours, or $800 at $20 an hour.</p>
<h3>Overnight shifts</h3><p>If the end time is earlier than the start time, the calculator assumes the shift ended the next day and adds 24 hours. A 10:00 PM to 6:30 AM shift is 8.5 hours before breaks.</p>
<h3>Minutes to decimal hours</h3><p>15 min = 0.25 h · 30 min = 0.5 h · 45 min = 0.75 h · 20 min ≈ 0.33 h · 10 min ≈ 0.17 h. Rounding rules for time clocks vary by employer, so check your company policy.</p>""",
 faq=[("How do I convert minutes to decimal hours?", "Divide the minutes by 60. For example, 45 minutes is 0.75 hours and 20 minutes is about 0.33 hours."),
      ("How many hours is 8:30 to 5:00?", "8 hours 30 minutes, or 8.5 hours, before any unpaid break."),
      ("Does it work for night shifts?", "Yes. If the end time is earlier than the start time, the shift is treated as ending the next day."),
      ("Are breaks paid?", "It depends on the employer and local law. Enter only unpaid break time to subtract it.")],
 related=["overtime-pay-calculator", "days-between-dates", "hourly-to-salary"]),

# ---------------------------------------------------------------- date add/subtract
dict(slug="date-calculator", name="Add or Subtract Days from a Date", cat="time",
 short="Find the date a number of days, weeks or business days from now.",
 title="Date Calculator – Add or Subtract Days, Weeks & Business Days",
 desc="Add or subtract days, weeks, months or business days from any date. Find deadlines like 30 days from today or 90 days from a start date.",
 h1="Date Calculator: Add or Subtract Days",
 lead="Find the date that is a number of days, weeks, months or business days before or after any date.",
 form="""<div class="row"><div><label for="s">Start date</label><input id="s" type="date"></div>
<div><label for="op">Add or subtract</label><select id="op"><option value="1">Add</option><option value="-1">Subtract</option></select></div></div>
<div class="row"><div><label for="n">Amount</label><input id="n" inputmode="numeric" value="90"></div>
<div><label for="u">Unit</label><select id="u"><option value="d">Days</option><option value="b">Business days (Mon–Fri)</option><option value="w">Weeks</option><option value="m">Months</option><option value="y">Years</option></select></div></div>""",
 js="""(function(){$('s').value=(d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'))(new Date())})();
const pd=s=>{const[a,b,c]=s.split('-').map(Number);return new Date(Date.UTC(a,b-1,c))};
bind(()=>{if(!$('s').value)return;const d=pd($('s').value),sg=+$('op').value,n=Math.round(num('n')||0),u=$('u').value;
if(u==='d')d.setUTCDate(d.getUTCDate()+sg*n);else if(u==='w')d.setUTCDate(d.getUTCDate()+sg*7*n);
else if(u==='b'){let k=0;while(k<n){d.setUTCDate(d.getUTCDate()+sg);const w=d.getUTCDay();if(w&&w!==6)k++}}
else{const day=d.getUTCDate();d.setUTCDate(1);d.setUTCMonth(d.getUTCMonth()+sg*n*(u==='y'?12:1));const last=new Date(Date.UTC(d.getUTCFullYear(),d.getUTCMonth()+1,0)).getUTCDate();d.setUTCDate(Math.min(day,last))}
$('out').innerHTML=`<div>Result</div><div class="big">${d.toLocaleDateString('en-US',{weekday:'long',year:'numeric',month:'long',day:'numeric',timeZone:'UTC'})}</div><p class="note">${d.toISOString().slice(0,10)}</p>`})""",
 content="""<h2>How to add days to a date</h2>
<p>Counting forward on a calendar works across month and year boundaries automatically: 90 days after January 15, 2027 is April 15, 2027. The calculator uses real calendar dates, including leap years.</p>
<h3>Business days</h3><p>Business days skip Saturdays and Sundays. 10 business days after Monday, December 7, 2026 is Monday, December 21, 2026. Public holidays are not skipped, because they vary by country and state.</p>
<h3>Adding months</h3><p>Months have different lengths, so adding a month keeps the same day number when possible. If that day does not exist, the result is the last day of the month: one month after January 31 is February 28 (or 29 in a leap year).</p>
<h3>Common uses</h3><ul><li>Deadlines such as 30, 60 or 90 days from a notice date</li><li>Return windows and trial periods</li><li>Due dates counted in business days</li></ul>
<p>For legal or contractual deadlines, check how the rule counts days, since some count calendar days and others exclude holidays or the first day.</p>""",
 faq=[("What is the date 30 days from today?", "Set the start date to today, choose Add, and enter 30 days. The result updates instantly."),
      ("How do business days work?", "Business days count Monday to Friday only. Public holidays are not excluded."),
      ("What happens when I add a month to January 31?", "The result is the last day of February, because February has no 31st."),
      ("Can I count backward?", "Yes. Choose Subtract to find a date in the past.")],
 related=["days-between-dates", "age-calculator", "time-card-calculator"]),

# ---------------------------------------------------------------- fraction
dict(slug="fraction-calculator", name="Fraction Calculator", cat="math",
 short="Add, subtract, multiply and divide fractions, simplified.",
 title="Fraction Calculator – Add, Subtract, Multiply & Divide Fractions",
 desc="Add, subtract, multiply or divide two fractions and get the simplified answer, the mixed number and the decimal, with the steps explained.",
 h1="Fraction Calculator",
 lead="Enter two fractions and an operation to get a simplified answer.",
 form="""<div class="row"><div><label for="a">First fraction numerator / denominator</label><div class="row"><input id="a" inputmode="numeric" value="3"><input id="b" inputmode="numeric" value="4"></div></div>
<div><label for="op">Operation</label><select id="op"><option value="+">+ Add</option><option value="-">− Subtract</option><option value="*">× Multiply</option><option value="/">÷ Divide</option></select></div></div>
<label>Second fraction numerator / denominator</label><div class="row"><input id="c" inputmode="numeric" value="2"><input id="d" inputmode="numeric" value="3"></div>""",
 js="""const gcd=(x,y)=>{x=Math.abs(x);y=Math.abs(y);while(y){[x,y]=[y,x%y]}return x||1};
bind(()=>{const a=Math.round(num('a')),b=Math.round(num('b')),c=Math.round(num('c')),d=Math.round(num('d')),op=$('op').value;
if(!b||!d||(op==='/'&&!c)){$('out').innerHTML='Denominators (and a divisor) cannot be zero.';return}
let n,m;if(op==='+'){n=a*d+c*b;m=b*d}else if(op==='-'){n=a*d-c*b;m=b*d}else if(op==='*'){n=a*c;m=b*d}else{n=a*d;m=b*c}
if(m<0){n=-n;m=-m}const g=gcd(n,m);n/=g;m/=g;const w=Math.trunc(n/m),r=Math.abs(n%m);
$('out').innerHTML=`<div>${a}/${b} ${op.replace('*','×').replace('/','÷')} ${c}/${d} =</div><div class="big">${m===1?n:n+'/'+m}</div><table>
<tr><td>Mixed number</td><td>${m===1||!w?(m===1?n:n+'/'+m):(w+' '+r+'/'+m)}</td></tr><tr><td>Decimal</td><td>${fmt(n/m,6)}</td></tr></table>`})""",
 content="""<h2>How to work with fractions</h2>
<h3>Adding and subtracting</h3><p>Give both fractions a common denominator, then add or subtract the numerators: <code>a/b + c/d = (a×d + c×b) ÷ (b×d)</code>. For 3/4 + 2/3: (9 + 8) ÷ 12 = <b>17/12</b>, which is the mixed number 1 5/12, or about 1.416667.</p>
<h3>Multiplying</h3><p>Multiply the numerators and the denominators: 3/4 × 2/3 = 6/12 = 1/2.</p>
<h3>Dividing</h3><p>Multiply by the reciprocal of the second fraction: 3/4 ÷ 2/3 = 3/4 × 3/2 = 9/8 = 1 1/8.</p>
<h3>Simplifying</h3><p>Divide the numerator and denominator by their greatest common divisor. 6/12 has a greatest common divisor of 6, so it simplifies to 1/2. The calculator always shows the simplified answer.</p>""",
 faq=[("How do I add fractions with different denominators?", "Multiply each numerator by the other fraction's denominator, add them, and put the result over the product of the denominators. Then simplify."),
      ("How do I convert a fraction to a decimal?", "Divide the numerator by the denominator. 3/8 = 0.375."),
      ("What is a mixed number?", "A whole number plus a proper fraction, such as 1 5/12 for 17/12."),
      ("Can I use negative fractions?", "Yes. Enter a negative numerator, and the result keeps the correct sign.")],
 related=["percentage-calculator", "discount-calculator", "days-between-dates", "gpa-calculator"]),

# ---------------------------------------------------------------- fuel cost
dict(slug="fuel-cost-calculator", name="Fuel Cost Calculator", cat="money",
 short="Gas cost of a trip from distance, mpg and price per gallon.",
 title="Fuel Cost Calculator – Trip Gas Cost from MPG & Distance",
 desc="Calculate how much gas a road trip will cost from the distance, your car's fuel economy (mpg) and the price per gallon. Split the cost between passengers.",
 h1="Fuel Cost Calculator",
 lead="Estimate the gas cost of a trip and split it between passengers.",
 form="""<div class="row"><div><label for="mi">Trip distance (miles)</label><input id="mi" inputmode="decimal" value="300"></div>
<div><label for="mpg">Fuel economy (mpg)</label><input id="mpg" inputmode="decimal" value="28"></div></div>
<div class="row"><div><label for="ppg">Gas price ($ per gallon)</label><input id="ppg" inputmode="decimal" value="3.25"></div>
<div><label for="rt">Round trip?</label><select id="rt"><option value="1">One way</option><option value="2">Round trip</option></select></div></div>
<label for="ppl">Split between (people)</label><input id="ppl" inputmode="numeric" value="1">""",
 js="""bind(()=>{const mi=num('mi')*num('rt'),g=mi/num('mpg'),c=g*num('ppg'),p=Math.max(1,Math.round(num('ppl')||1));
$('out').innerHTML=`<div>Fuel cost</div><div class="big">${money(c)}</div><table>
<tr><td>Total miles</td><td>${fmt(mi,1)}</td></tr><tr><td>Gallons needed</td><td>${fmt(g,2)}</td></tr>
<tr><td>Cost per mile</td><td>${money(c/mi)}</td></tr><tr><td>Cost per person</td><td>${money(c/p)}</td></tr></table>`})""",
 content="""<h2>How to calculate fuel cost</h2>
<p>Divide the distance by your car's miles per gallon to get gallons used, then multiply by the price per gallon: <code>cost = miles ÷ mpg × price per gallon</code>.</p>
<h3>Worked example</h3><p>A 300-mile trip in a car that gets 28 mpg uses about 10.71 gallons. At $3.25 a gallon, gas costs about <b>$34.82</b>, or roughly 11.6 cents a mile. A round trip doubles it.</p>
<h3>Getting a realistic mpg</h3><p>Official ratings are measured in test conditions. Highway speed, air conditioning, cargo, cold weather and hills can lower real-world mileage. For the most accurate estimate, use the mpg your car actually gets, which many dashboards display.</p>
<h3>Fuel is not the only cost</h3><p>Tolls, parking, and wear and tear add to the true cost of driving. Fuel is usually the biggest variable cost on a road trip.</p>""",
 faq=[("How much gas will a 500-mile trip use?", "At 25 mpg, about 20 gallons. Multiply by your local gas price for the cost."),
      ("How do I calculate cost per mile?", "Divide the price per gallon by your mpg. At $3.50 and 30 mpg, fuel costs about 11.7 cents a mile."),
      ("Does this work for electric cars?", "Not directly. For an EV, multiply the miles by kWh per mile and your electricity rate."),
      ("How do I split gas money?", "Enter the number of people and the calculator divides the total cost evenly.")],
 related=["auto-loan-calculator", "tip-calculator", "percentage-calculator"]),
]
