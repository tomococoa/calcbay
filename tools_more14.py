"""Fifteenth batch of CalcBay tools (imported by tools.py)."""

MORE14 = [
# ---------------------------------------------------------------- Pace
dict(slug="pace-calculator", name="Pace Calculator", cat="health",
 short="Running pace per mile or km, finish time or distance.",
 title="Pace Calculator – Running Pace per Mile, Km & Finish Time",
 desc="Find your running pace per mile or kilometer from a distance and time, a finish time from a pace, or how far a pace takes you. 5K to marathon.",
 h1="Pace Calculator",
 lead="Choose what you want to find, pick a race or type your own distance, and enter a time or a pace as minutes:seconds. The calculator shows pace per mile and per kilometer, speed, and the finish time for common race distances at the same even pace.",
 form="""<div class="row"><div><label for="k">I want to find</label><select id="k"><option value="pace">Pace (from distance and time)</option><option value="time">Finish time (from distance and pace)</option><option value="dist">Distance (from time and pace)</option></select></div>
<div><label for="r">Distance</label><select id="r"><option value="c">Other distance (enter below)</option><option value="1mi">1 mile</option><option value="5k">5K</option><option value="10k">10K</option><option value="hm" selected>Half marathon</option><option value="m">Marathon</option></select></div></div>
<div class="row"><div><label for="d">Other distance</label><input id="d" inputmode="decimal" value="3.1"></div>
<div><label for="du">Distance unit</label><select id="du"><option value="mi">Miles</option><option value="km">Kilometers</option></select></div></div>
<div class="row"><div><label for="t">Time (h:mm:ss)</label><input id="t" inputmode="numeric" value="1:55:00"></div>
<div><label for="p">Pace (m:ss)</label><input id="p" inputmode="numeric" value="9:00"></div>
<div><label for="pu">Pace is per</label><select id="pu"><option value="mi">Mile</option><option value="km">Kilometer</option></select></div></div>""",
 js="""bind(()=>{const P=s=>{const a=String(s).trim().split(':').map(x=>x===''?NaN:Number(x));if(a.some(x=>!isFinite(x)||x<0))return NaN;return a.length===1?a[0]*60:a.length===2?a[0]*60+a[1]:a.length===3?a[0]*3600+a[1]*60+a[2]:NaN},
H=s=>{s=Math.round(s);const h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60,z=n=>String(n).padStart(2,'0');return h?h+':'+z(m)+':'+z(x):m+':'+z(x)},
KM=1.609344,k=$('k').value,r=$('r').value,R={'1mi':KM,'5k':5,'10k':10,'hm':21.0975,'m':42.195},bad=m=>{$('out').innerHTML='<div>'+m+'</div>'};
let km=r==='c'?num('d')*($('du').value==='mi'?KM:1):R[r],t=P($('t').value),pk=P($('p').value)/($('pu').value==='mi'?KM:1);
if(k==='pace'){if(!(km>0&&t>0))return bad('Enter a distance and a finish time, for example 1:55:00.');pk=t/km}
else if(k==='time'){if(!(km>0&&pk>0))return bad('Enter a distance and a pace, for example 9:00.');t=pk*km}
else{if(!(t>0&&pk>0))return bad('Enter a finish time and a pace.');km=t/pk}
const mi=km/KM,pm=pk*KM,u=$('pu').value;
const top=k==='pace'?['Pace',H(u==='mi'?pm:pk)+(u==='mi'?' per mile':' per km')]:k==='time'?['Finish time',H(t)]:['Distance',fmt(u==='mi'?mi:km,2)+(u==='mi'?' miles':' km')];
$('out').innerHTML=`<div>${top[0]}</div><div class="big">${top[1]}</div><table>
<tr><td>Distance</td><td>${fmt(mi,2)} mi (${fmt(km,2)} km)</td></tr>
<tr><td>Finish time</td><td>${H(t)}</td></tr>
<tr><td>Pace per mile</td><td>${H(pm)}</td></tr>
<tr><td>Pace per km</td><td>${H(pk)}</td></tr>
<tr><td>Speed</td><td>${fmt(mi/(t/3600),2)} mph (${fmt(km/(t/3600),2)} km/h)</td></tr>
<tr><td>5K at this pace</td><td>${H(pk*5)}</td></tr>
<tr><td>10K at this pace</td><td>${H(pk*10)}</td></tr>
<tr><td>Half marathon at this pace</td><td>${H(pk*21.0975)}</td></tr>
<tr><td>Marathon at this pace</td><td>${H(pk*42.195)}</td></tr></table>`})""",
 content="""<h2>How running pace is calculated</h2>
<p>Pace is the time it takes to cover one mile or one kilometer. It is the number most runners watch, because it turns a goal finish time into something you can check on every split. Pace, time and distance are tied together by one relationship, so any two of them give you the third:</p>
<p><code>Pace = finish time ÷ distance</code></p>
<p><code>Finish time = pace × distance</code></p>
<p><code>Distance = finish time ÷ pace</code></p>
<p>Before dividing, turn the time into seconds (1:55:00 is 6,900 seconds), then turn the answer back into minutes and seconds. A mile is exactly 1.609344 kilometers (<a href="https://www.nist.gov/system/files/documents/2025/12/23/2026_NIST_HB133_AppendixE-20251222.pdf" rel="noopener">NIST Handbook 133, Appendix E</a>), so a pace per mile is the pace per kilometer × 1.609344.</p>
<h3>Race distances used here</h3>
<p>The marathon is 42.195 km, or 26 miles 385 yards (<a href="https://worldathletics.org/disciplines/road-running/marathon" rel="noopener">World Athletics</a>), which is about 26.22 miles. The half marathon is half of that: 21.0975 km, about 13.11 miles. A 5K is 5 km (about 3.11 miles) and a 10K is 10 km (about 6.21 miles).</p>
<h3>Worked examples</h3>
<ul><li><b>Pace from a finish time:</b> a half marathon in 1:55:00 is 6,900 ÷ 21.0975 = 327 seconds per km, a pace of <b>5:27 per km</b> or <b>8:46 per mile</b>. That is a speed of about 6.84 mph (11.01 km/h).</li>
<li><b>Finish time from a pace:</b> a 10K at 9:00 per mile is 540 ÷ 1.609344 × 10 = 3,355 seconds, a finish of <b>55:55</b>. The same pace gives a 5K of 27:58 and a marathon of 3:55:58.</li>
<li><b>Distance from a pace:</b> 45 minutes at 6:00 per km covers 2,700 ÷ 360 = <b>7.5 km</b>, about 4.66 miles.</li></ul>
<p>To break four hours in a marathon, the pace has to be faster than 4 hours ÷ 26.22 miles, which rounds to 9:09 per mile, or 5:41 per km.</p>
<h3>Typing times and paces</h3>
<ul><li>Use colons: <code>1:55:00</code> for 1 hour 55 minutes, <code>27:30</code> for 27 minutes 30 seconds.</li>
<li>A single number is read as minutes, so <code>9</code> means 9:00.</li>
<li>Results are rounded to the nearest second.</li></ul>
<h3>Assumptions</h3>
<ul><li>The race times in the table assume you hold the same pace the whole way. Hills, heat, wind and fatigue usually make longer races slower than an even-pace projection, so treat them as a guide rather than a prediction.</li>
<li>GPS watches often measure a course a little long or short, so your watch pace can differ slightly from the pace worked out from the official distance.</li></ul>
<p>To time a run that crosses midnight or to add up workout time, the <a href="../time-duration-calculator/">time duration calculator</a> may help. For a rough idea of daily energy use, see the <a href="../calorie-calculator/">calorie calculator</a>.</p>""",
 faq=[("How do I calculate my running pace?", "Divide your finish time by the distance. A half marathon in 1:55:00 is 6,900 seconds ÷ 13.11 miles, which is a pace of about 8:46 per mile, or 5:27 per kilometer."),
      ("What pace do I need for a 4-hour marathon?", "A marathon is 42.195 km, about 26.22 miles. Four hours over that distance is about 9:09 per mile or 5:41 per kilometer, held for the whole race."),
      ("How do I convert pace per mile to pace per km?", "Divide the pace per mile by 1.609344. A 9:00 mile pace is 540 ÷ 1.609344 = 336 seconds, or 5:36 per kilometer. To go the other way, multiply by 1.609344."),
      ("How long is a 5K in miles?", "A 5K is 5 kilometers, which is about 3.11 miles. A 10K is about 6.21 miles and a half marathon about 13.11 miles.")],
 related=["time-duration-calculator", "calorie-calculator", "bmi-calculator"]),

# ---------------------------------------------------------------- Cubic feet
dict(slug="cubic-feet-calculator", name="Cubic Feet Calculator", cat="home",
 short="Volume of a box, room or tank in cu ft, cu yd and gallons.",
 title="Cubic Feet Calculator – Box, Room & Cylinder Volume",
 desc="Calculate cubic feet for a box, room or round tank from inches, feet, yards or meters, and convert to cubic yards, cubic meters, gallons and liters.",
 h1="Cubic Feet Calculator",
 lead="Pick a box or a cylinder, choose the unit you measured in and enter the sizes. You can also type a volume you already have to convert it. The result shows cubic feet with cubic inches, cubic yards, cubic meters, US gallons and liters.",
 form="""<div class="row"><div><label for="sh">Shape</label><select id="sh"><option value="b">Box or room (length × width × height)</option><option value="c">Cylinder or round tank (diameter × height)</option><option value="v">I already know the volume</option></select></div>
<div><label for="du">Measured in</label><select id="du"><option value="in">Inches</option><option value="ft" selected>Feet</option><option value="yd">Yards</option><option value="cm">Centimeters</option><option value="m">Meters</option></select></div></div>
<div class="row"><div><label for="l">Length</label><input id="l" inputmode="decimal" value="10"></div>
<div><label for="w">Width</label><input id="w" inputmode="decimal" value="12"></div>
<div><label for="h">Height or depth</label><input id="h" inputmode="decimal" value="8"></div></div>
<div class="row"><div><label for="d">Diameter (cylinder)</label><input id="d" inputmode="decimal" value="2"></div>
<div><label for="q">How many</label><input id="q" inputmode="numeric" value="1"></div></div>
<div class="row"><div><label for="vv">Known volume</label><input id="vv" inputmode="decimal" value="100"></div>
<div><label for="vu">Volume unit</label><select id="vu"><option value="gal">US gallons</option><option value="l">Liters</option><option value="cuin">Cubic inches</option><option value="cuft">Cubic feet</option><option value="cuyd">Cubic yards</option><option value="m3">Cubic meters</option></select></div></div>""",
 js="""bind(()=>{const sh=$('sh').value,F={in:1/12,ft:1,yd:3,cm:1/30.48,m:1/0.3048}[$('du').value],q=Math.max(1,Math.round(num('q')||1)),M3=0.028316846592;let one=NaN;
if(sh==='b'){const L=num('l'),W=num('w'),H=num('h');if(L>0&&W>0&&H>0)one=L*W*H*F**3}
else if(sh==='c'){const D=num('d'),H=num('h');if(D>0&&H>0)one=Math.PI*(D/2)**2*H*F**3}
else{const x=num('vv');if(x>0)one=x*{gal:231/1728,l:0.001/M3,cuin:1/1728,cuft:1,cuyd:27,m3:1/M3}[$('vu').value]}
if(!isFinite(one)){$('out').innerHTML='<div>Enter all the sizes for the shape you picked, above zero.</div>';return}
const v=sh==='v'?one:one*q;
$('out').innerHTML=`<div>Volume</div><div class="big">${fmt(v,2)} cubic feet</div><table>
${sh!=='v'&&q>1?`<tr><td>Each item (of ${q})</td><td>${fmt(one,3)} cu ft</td></tr>`:''}
<tr><td>Cubic feet</td><td>${fmt(v,3)} cu ft</td></tr>
<tr><td>Cubic inches</td><td>${fmt(v*1728,0)} cu in</td></tr>
<tr><td>Cubic yards</td><td>${fmt(v/27,3)} cu yd</td></tr>
<tr><td>Cubic meters</td><td>${fmt(v*M3,3)} m³</td></tr>
<tr><td>US gallons</td><td>${fmt(v*1728/231,1)} gal</td></tr>
<tr><td>Liters</td><td>${fmt(v*M3*1000,1)} L</td></tr></table>`})""",
 content="""<h2>How to calculate cubic feet</h2>
<p>Cubic feet measure how much space something takes up: a moving box, a room, a storage unit, a fish tank or a raised bed. One cubic foot is a cube 1 foot on each side. The steps are the same for any job:</p>
<ol><li>Measure every side in the same unit.</li>
<li>Work out the volume with the formula for the shape.</li>
<li>Convert to cubic feet, then to any other unit you need.</li></ol>
<ul><li><b>Box or room:</b> <code>volume = length × width × height</code></li>
<li><b>Cylinder or round tank:</b> <code>volume = π × (diameter ÷ 2)² × height</code></li></ul>
<h3>Converting units</h3>
<p>These conversion factors are exact by definition, from the tables of the National Institute of Standards and Technology (<a href="https://www.nist.gov/system/files/documents/2025/12/23/2026_NIST_HB133_AppendixE-20251222.pdf" rel="noopener">NIST Handbook 133, Appendix E</a>):</p>
<table><tr><th>Unit</th><th>Equals</th></tr>
<tr><td>1 foot</td><td>12 inches = 0.3048 meter</td></tr>
<tr><td>1 cubic foot</td><td>1,728 cubic inches = 0.028316846592 cubic meter</td></tr>
<tr><td>1 cubic yard</td><td>27 cubic feet</td></tr>
<tr><td>1 US gallon</td><td>231 cubic inches</td></tr></table>
<p>From those, one cubic foot holds 1,728 ÷ 231 ≈ 7.48 US gallons or about 28.32 liters, and one cubic yard holds about 201.97 gallons. Measurements in inches are divided by 1,728 (12 × 12 × 12) to give cubic feet, not by 12.</p>
<h3>Worked examples</h3>
<ul><li><b>A room</b> 10 ft long, 12 ft wide and 8 ft high holds 10 × 12 × 8 = <b>960 cubic feet</b>. That is 35.56 cubic yards or 27.18 cubic meters.</li>
<li><b>Moving boxes</b> measuring 18 × 12 × 16 inches are 3,456 cubic inches each, which is 3,456 ÷ 1,728 = <b>2 cubic feet</b>. Five of them take 10 cubic feet.</li>
<li><b>A round tank</b> 24 inches across and 36 inches tall holds π × 12² × 36 = 16,286 cubic inches, which is <b>9.42 cubic feet</b> or about 70.5 US gallons.</li></ul>
<h3>Tips for measuring</h3>
<ul><li>For storage and moving, measure the outside of boxes and furniture. For how much a container holds, measure the inside.</li>
<li>For an L-shaped room or an odd shape, split it into boxes, work out each one and add them up.</li>
<li>A tank's gallons are its full volume. The amount you can actually fill is usually a little less.</li></ul>
<h3>Assumptions</h3>
<ul><li>Gallons are US liquid gallons. A UK (imperial) gallon is larger, so the gallon figure will not match a UK label.</li>
<li>Shapes are treated as perfect boxes and cylinders, with straight sides.</li></ul>
<p>For bulk materials ordered by the cubic yard, the <a href="../concrete-calculator/">concrete calculator</a> adds waste and bag counts. For floor area only, use the <a href="../square-footage-calculator/">square footage calculator</a>.</p>""",
 faq=[("How do I calculate cubic feet?", "Multiply length × width × height, with all three in feet. A room 10 ft by 12 ft by 8 ft is 960 cubic feet. If you measured in inches, multiply the three sizes and divide by 1,728."),
      ("How many gallons are in a cubic foot?", "About 7.48 US gallons. A US gallon is exactly 231 cubic inches and a cubic foot is 1,728 cubic inches, so 1,728 ÷ 231 ≈ 7.48."),
      ("How do I convert cubic feet to cubic yards?", "Divide by 27, because a cubic yard is 3 ft × 3 ft × 3 ft. 960 cubic feet is 960 ÷ 27 ≈ 35.56 cubic yards."),
      ("How do I find the volume of a round tank?", "Multiply π by the radius squared and by the height. A tank 24 inches across and 36 inches tall holds about 9.42 cubic feet, or roughly 70.5 US gallons.")],
 related=["concrete-calculator", "square-footage-calculator", "paint-calculator"]),
]
