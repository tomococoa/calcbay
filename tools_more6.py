"""Seventh batch of CalcBay tools (imported by tools.py)."""

MORE6 = [
# ---------------------------------------------------------------- time duration
dict(slug="time-duration-calculator", name="Time Duration Calculator", cat="time",
 short="Hours and minutes between two times, in H:MM and decimal hours.",
 title="Time Duration Calculator – Hours Between Two Times",
 desc="Find the hours and minutes between two clock times, including overnight spans. Get H:MM, decimal hours and total minutes, with optional punch rounding.",
 h1="Time Duration Calculator",
 lead="Enter a start time and an end time to see how long the span is, in hours and minutes and in decimal hours for payroll.",
 form="""<div class="row"><div><label for="a">Start time</label><input id="a" type="time" step="1" value="09:15"></div>
<div><label for="b">End time</label><input id="b" type="time" step="1" value="17:40"></div></div>
<div class="row"><div><label for="day">End time is on</label><select id="day"><option value="auto">Auto (next day if earlier)</option><option value="0">The same day</option><option value="1">The next day</option><option value="2">Two days later</option></select></div>
<div><label for="br">Subtract a break (minutes)</label><input id="br" inputmode="numeric" value="30"></div></div>
<label for="rnd">Round start and end times to</label><select id="rnd"><option value="0">No rounding</option><option value="300">Nearest 5 minutes</option><option value="360">Nearest 6 minutes (0.1 hour)</option><option value="900">Nearest 15 minutes (quarter hour)</option></select>""",
 js="""const sec=v=>{const p=v.split(':').map(Number);return p[0]*3600+p[1]*60+(p[2]||0)};
const clock=s=>{s=((s%86400)+86400)%86400;const h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;return (h%12||12)+':'+String(m).padStart(2,'0')+(x?':'+String(x).padStart(2,'0'):'')+(h<12?' AM':' PM')};
const dur=s=>{const h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=Math.round(s%60);return h+':'+String(m).padStart(2,'0')+(x?':'+String(x).padStart(2,'0'):'')};
bind(()=>{if(!$('a').value||!$('b').value)return;const inc=+$('rnd').value,r=s=>inc?Math.round(s/inc)*inc:s;
let s=r(sec($('a').value)),e=r(sec($('b').value));const dv=$('day').value;
if(dv==='auto'){if(e<s)e+=86400}else e+=86400*(+dv);
const gross=e-s;if(gross<0){$('out').innerHTML='<div>The end time is before the start time on the same day. Choose "The next day" or check the times.</div>';return}
const brk=Math.max(0,num('br')||0)*60,net=Math.max(0,gross-brk),h=Math.floor(net/3600),m=Math.floor(net%3600/60);
$('out').innerHTML=`<div>Time between ${clock(s)} and ${clock(e)}${e>=86400?' (+'+Math.floor(e/86400)+' day)':''}${brk?' minus break':''}</div>
<div class="big">${h} h ${m} min</div><table>
<tr><td>Hours:minutes</td><td>${dur(net)}</td></tr>
<tr><td>Decimal hours</td><td>${fmt(net/3600,4)}</td></tr>
<tr><td>Total minutes</td><td>${fmt(net/60,2)}</td></tr>
<tr><td>Total seconds</td><td>${fmt(net,0)}</td></tr>
${brk?`<tr><td>Span before break</td><td>${dur(gross)} (${fmt(gross/3600,4)} h)</td></tr>`:''}
${inc?`<tr><td>Rounded start / end</td><td>${clock(s)} / ${clock(e)}</td></tr>`:''}</table>`})""",
 content="""<h2>How to calculate the time between two times</h2>
<p>Convert both times to minutes after midnight, subtract the start from the end, and convert back to hours and minutes. If the end time is earlier than the start time, the span crosses midnight, so add 24 hours (1,440 minutes) before subtracting:</p>
<p><code>duration = end − start (+ 24 h if the end is on the next day)</code></p>
<p>Payroll and invoicing usually need <b>decimal hours</b> rather than hours and minutes. Divide the minutes by 60 and add them to the whole hours: 7 hours 55 minutes is 7 + 55 ÷ 60 = 7.9167 hours.</p>
<h3>Worked example</h3><p>A shift runs from 9:15 AM to 5:40 PM. From 9:15 to 5:15 is 8 hours, and 5:15 to 5:40 adds 25 minutes, so the span is 8 hours 25 minutes. Taking off a 30-minute unpaid lunch leaves <b>7 hours 55 minutes</b>, which is <b>7.9167 decimal hours</b> or 475 minutes.</p>
<h3>Overnight example</h3><p>From 10:45 PM to 7:10 AM the end time is "earlier" than the start, so the calculator moves it to the next day. The span is 8 hours 25 minutes (8.4167 hours). With a 30-minute break it becomes 7.9167 hours, the same as the day shift above.</p>
<h3>Rounding punch times</h3><p>Some employers round each clock-in and clock-out to the nearest 5 minutes, tenth of an hour (6 minutes) or quarter hour (15 minutes). The calculator rounds the start and end times first, then measures the span. In the day-shift example:</p>
<table><tr><th>Rounding</th><th>Start</th><th>End</th><th>Worked (after 30-min break)</th></tr>
<tr><td>None</td><td>9:15 AM</td><td>5:40 PM</td><td>7:55 (7.9167 h)</td></tr>
<tr><td>Nearest 6 minutes</td><td>9:18 AM</td><td>5:42 PM</td><td>7:54 (7.9 h)</td></tr>
<tr><td>Nearest 15 minutes</td><td>9:15 AM</td><td>5:45 PM</td><td>8:00 (8.0 h)</td></tr></table>
<p>Under the U.S. Department of Labor's rule on recording working time, rounding to the nearest 5 minutes, tenth or quarter hour is accepted only when it averages out over time and does not leave employees underpaid for time actually worked (<a href="https://www.ecfr.gov/current/title-29/subtitle-B/chapter-V/subchapter-B/part-785/subpart-D/section-785.48" rel="nofollow">29 CFR 785.48</a>). State rules and company policies can be stricter, so treat the rounded figure as an estimate.</p>
<h3>Minutes to decimal hours</h3><p>5 min = 0.0833 h · 6 min = 0.1 h · 10 min = 0.1667 h · 15 min = 0.25 h · 20 min = 0.3333 h · 30 min = 0.5 h · 45 min = 0.75 h. Multiply decimal hours by an hourly rate to get pay; 7.9167 hours at $18 an hour is $142.50.</p>
<h3>Assumptions and tips</h3><ul><li>Times are wall-clock times. A daylight saving time change during the span adds or removes an hour that this calculator does not account for.</li><li>"Auto" assumes a span shorter than 24 hours. For longer spans, pick "The next day" or "Two days later".</li><li>For a full week of shifts with pay totals, use the <a href="../time-card-calculator/">time card calculator</a>; for hours over 40, see the <a href="../overtime-pay-calculator/">overtime pay calculator</a>.</li></ul>""",
 faq=[("How do I calculate hours between two times?", "Subtract the start time from the end time. If the end time is earlier, add 24 hours first because the span crosses midnight. Then subtract any unpaid break."),
      ("How do I convert hours and minutes to decimal hours?", "Divide the minutes by 60 and add the result to the hours. For example, 7 hours 55 minutes is 7.9167 hours and 8 hours 15 minutes is 8.25 hours."),
      ("How many hours is 9 AM to 5 PM?", "8 hours, or 7.5 hours if a 30-minute unpaid lunch is taken out."),
      ("Does the calculator handle seconds?", "Yes. Most browsers let you type seconds into the time boxes, and the result then shows hours, minutes and seconds.")],
 related=["time-card-calculator", "overtime-pay-calculator", "hourly-to-salary"]),

# ---------------------------------------------------------------- ratio
dict(slug="ratio-calculator", name="Ratio Calculator", cat="math",
 short="Solve A:B = C:D for the missing value and simplify ratios.",
 title="Ratio Calculator – Solve Proportions & Simplify Ratios",
 desc="Solve a proportion A:B = C:D for any missing value, simplify a ratio to lowest terms, and see it as 1:n and as percentage shares. Works with decimals.",
 h1="Ratio Calculator",
 lead="Fill in three of the four boxes in A : B = C : D and leave one empty to find the missing value, or fill in only A and B to simplify a ratio.",
 form="""<div class="row"><div><label for="a">A</label><input id="a" inputmode="decimal" value="3"></div>
<div><label for="b">B</label><input id="b" inputmode="decimal" value="4"></div></div>
<p class="note">is the same ratio as</p>
<div class="row"><div><label for="c">C</label><input id="c" inputmode="decimal" value="15"></div>
<div><label for="d">D</label><input id="d" inputmode="decimal" value="" placeholder="leave empty to solve"></div></div>""",
 js="""const gcd=(x,y)=>{while(y){[x,y]=[y,x%y]}return x};
const simp=(x,y)=>{let k=1;while(k<1e6&&(Math.abs(Math.round(x*k)-x*k)>1e-9||Math.abs(Math.round(y*k)-y*k)>1e-9))k*=10;
let p=Math.round(x*k),q=Math.round(y*k);const g=gcd(Math.abs(p),Math.abs(q))||1;return fmt(p/g,0)+' : '+fmt(q/g,0)};
bind(()=>{const v={a:num('a'),b:num('b'),c:num('c'),d:num('d')},miss=Object.keys(v).filter(k=>!isFinite(v[k]));
let head='',big='';
if(miss.length===2&&isFinite(v.a)&&isFinite(v.b)&&v.a&&v.b){const t=v.a+v.b;$('out').innerHTML=`<div>${fmt(v.a,6)} : ${fmt(v.b,6)} in lowest terms</div><div class="big">${simp(v.a,v.b)}</div><table>
<tr><td>As 1 : n</td><td>1 : ${fmt(v.b/v.a,4)}</td></tr><tr><td>As n : 1</td><td>${fmt(v.a/v.b,4)} : 1</td></tr>
${t?`<tr><td>Shares of the total</td><td>A ${fmt(v.a/t*100,2)}% · B ${fmt(v.b/t*100,2)}%</td></tr>`:''}</table><p class="note">Fill in C or D to solve a proportion.</p>`;return}
if(miss.length>1){$('out').innerHTML='<div>Fill in at least three of the four boxes, or just A and B to simplify.</div>';return}
if(miss.length===1){const k=miss[0],{a,b,c,d}=v;let x;
if(k==='a')x=b*c/d;else if(k==='b')x=a*d/c;else if(k==='c')x=a*d/b;else x=b*c/a;
if(!isFinite(x)){$('out').innerHTML='<div>The value you divide by cannot be zero.</div>';return}
v[k]=x;head=k.toUpperCase()+' =';big=fmt(x,6)}
else{const l=v.a*v.d,r=v.b*v.c,eq=Math.abs(l-r)<=1e-9*Math.max(1,Math.abs(l),Math.abs(r));head='A : B and C : D are';big=eq?'Equal':'Not equal'}
const {a,b,c,d}=v,t=a+b;
$('out').innerHTML=`<div>${head}</div><div class="big">${big}</div><table>
<tr><td>Proportion</td><td>${fmt(a,6)} : ${fmt(b,6)} = ${fmt(c,6)} : ${fmt(d,6)}</td></tr>
<tr><td>A : B in lowest terms</td><td>${a&&b?simp(a,b):'—'}</td></tr>
<tr><td>A : B as 1 : n</td><td>${a?'1 : '+fmt(b/a,4):'—'}</td></tr>
<tr><td>A : B as n : 1</td><td>${b?fmt(a/b,4)+' : 1':'—'}</td></tr>
<tr><td>Cross products (A×D, B×C)</td><td>${fmt(a*d,6)}, ${fmt(b*c,6)}</td></tr>
${t?`<tr><td>Shares of the total</td><td>A ${fmt(a/t*100,2)}% · B ${fmt(b/t*100,2)}%</td></tr>`:''}</table>`})""",
 content="""<h2>How to solve a ratio</h2>
<p>A ratio compares two amounts. Saying A : B = C : D means the two ratios are equivalent, so A ÷ B = C ÷ D. Multiplying both sides out gives the cross-product rule:</p>
<p><code>A × D = B × C</code></p>
<p>That lets you solve for any one missing value. For a missing D, <code>D = B × C ÷ A</code>; for a missing A, <code>A = B × C ÷ D</code>; and so on. The calculator does this for whichever box you leave empty.</p>
<h3>Worked example: scaling a ratio</h3><p>With 3 : 4 = 15 : D, the cross products give 3 × D = 4 × 15 = 60, so <b>D = 20</b>. You can check it: 3 ÷ 4 = 0.75 and 15 ÷ 20 = 0.75.</p>
<h3>Worked example: a recipe</h3><p>A bread recipe uses 3 cups of flour to 2 cups of water. If you have 7.5 cups of flour, the water needed is 2 × 7.5 ÷ 3 = <b>5 cups</b>. Enter A = 3, B = 2, C = 7.5 and leave D empty.</p>
<h3>Worked example: screen size</h3><p>A 16 : 9 screen that is 1,920 pixels wide is 9 × 1,920 ÷ 16 = <b>1,080 pixels</b> tall, which is why 1920 × 1080 is called a 16:9 resolution.</p>
<h3>Simplifying a ratio</h3><p>To write a ratio in lowest terms, divide both numbers by their greatest common divisor. For 24 : 36 the greatest common divisor is 12, so the ratio simplifies to <b>2 : 3</b>. Decimal ratios are first scaled to whole numbers: 1.5 : 2.5 becomes 15 : 25, which simplifies to 3 : 5.</p>
<h3>Splitting an amount by a ratio</h3><p>To share an amount in the ratio A : B, divide it by A + B and multiply by each part. Splitting $1,200 in the ratio 3 : 5 gives 1,200 × 3 ÷ 8 = <b>$450</b> and 1,200 × 5 ÷ 8 = <b>$750</b>. The "shares of the total" row shows these parts as percentages: 3 : 4 is 42.86% and 57.14%.</p>
<h3>Ratios, fractions and percentages</h3><p>A ratio of 3 : 4 is not the same as the fraction 3/4 of a whole. In 3 : 4 there are 7 parts in total, so A is 3/7 of the whole, or about 42.86%. The ratio 3 : 4 does equal the fraction 3/4 when you are comparing A directly with B. For work with fractions, try the <a href="../fraction-calculator/">fraction calculator</a>; for percent changes, the <a href="../percentage-calculator/">percentage calculator</a>.</p>
<h3>Tips</h3><ul><li>Keep units the same on both sides: cups to cups, inches to inches.</li><li>A ratio with 1 on one side (such as 1 : 1.33) is handy for comparing several mixes quickly.</li><li>Results are shown to six decimal places; round to what makes sense for your measuring tools.</li></ul>""",
 faq=[("How do I find the missing number in a ratio?", "Use cross multiplication. In A : B = C : D, A × D equals B × C, so divide the known cross product by the remaining value. For 3 : 4 = 15 : D, D = 4 × 15 ÷ 3 = 20."),
      ("How do I simplify a ratio?", "Divide both parts by their greatest common divisor. 24 : 36 divided by 12 is 2 : 3."),
      ("How do I split an amount by a ratio?", "Add the parts of the ratio, divide the amount by that sum, then multiply by each part. $1,200 split 3 : 5 is $450 and $750."),
      ("Can a ratio have decimals?", "Yes. The calculator accepts decimals and, when simplifying, scales them to whole numbers first, so 1.5 : 2.5 becomes 3 : 5.")],
 related=["fraction-calculator", "percentage-calculator", "discount-calculator"]),
]
