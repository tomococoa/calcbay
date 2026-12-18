"""Ninth batch of CalcBay tools (imported by tools.py)."""

MORE8 = [
# ---------------------------------------------------------------- concrete
dict(slug="concrete-calculator", name="Concrete Calculator", cat="home",
 short="Cubic yards and bags of concrete for slabs and columns.",
 title="Concrete Calculator – Cubic Yards & Bags for a Slab",
 desc="Estimate concrete for a slab, footing or round column. Get cubic feet, cubic yards, cubic meters, 80, 60 or 40 lb bags and an optional cost.",
 h1="Concrete Calculator",
 lead="Pick the shape, enter its size, and see how much concrete to order in cubic yards or how many premix bags to buy.",
 form="""<label for="sh">Shape</label><select id="sh"><option value="s">Slab, footing or wall (length × width × thickness)</option><option value="c">Round column or post hole (diameter × depth)</option></select>
<div class="row"><div><label for="l">Length (ft)</label><input id="l" inputmode="decimal" value="10"></div>
<div><label for="w">Width (ft)</label><input id="w" inputmode="decimal" value="12"></div>
<div><label for="t">Thickness (in)</label><input id="t" inputmode="decimal" value="4"></div></div>
<div class="row"><div><label for="d">Column diameter (in)</label><input id="d" inputmode="decimal" value="12"></div>
<div><label for="h">Column depth / height (ft)</label><input id="h" inputmode="decimal" value="4"></div></div>
<div class="row"><div><label for="q">How many</label><input id="q" inputmode="numeric" value="1"></div>
<div><label for="x">Extra for waste (%)</label><input id="x" inputmode="decimal" value="10"></div>
<div><label for="p">Price per cubic yard ($, optional)</label><input id="p" inputmode="decimal" value=""></div></div>""",
 js="""bind(()=>{const sh=$('sh').value,q=Math.max(1,Math.round(num('q')||1));let one=NaN;
if(sh==='s'){const L=num('l'),W=num('w'),T=num('t');if(L>0&&W>0&&T>0)one=L*W*T/12}
else{const D=num('d'),H=num('h');if(D>0&&H>0)one=Math.PI*(D/24)**2*H}
if(!isFinite(one)){$('out').innerHTML='<div>Enter all the measurements for the shape you picked.</div>';return}
const v=one*q,x=Math.max(0,num('x')||0),vt=v*(1+x/100),yd=vt/27,p=num('p'),bag=y=>Math.ceil(vt/y-1e-9);
$('out').innerHTML=`<div>Concrete needed${x?` (with ${fmt(x,2)}% extra)`:''}</div><div class="big">${fmt(yd,2)} cubic yards</div><table>
<tr><td>Volume${q>1?` (${q} × ${fmt(one,2)} cu ft)`:''}</td><td>${fmt(v,2)} cu ft</td></tr>
${x?`<tr><td>With ${fmt(x,2)}% extra</td><td>${fmt(vt,2)} cu ft</td></tr>`:''}
<tr><td>Cubic yards</td><td>${fmt(yd,3)} cu yd</td></tr>
<tr><td>Cubic meters</td><td>${fmt(vt*0.028316846592,3)} m³</td></tr>
<tr><td>80 lb bags (about 0.60 cu ft each)</td><td>${bag(0.6)}</td></tr>
<tr><td>60 lb bags (about 0.45 cu ft each)</td><td>${bag(0.45)}</td></tr>
<tr><td>40 lb bags (about 0.30 cu ft each)</td><td>${bag(0.3)}</td></tr>
${p>0?`<tr><td>Ready-mix cost at ${money(p)}/cu yd</td><td>${money(yd*p)}</td></tr>`:''}</table>`})""",
 content="""<h2>How to calculate concrete</h2>
<p>Concrete is ordered by volume. Ready-mix trucks deliver it by the <b>cubic yard</b> (27 cubic feet), and premix bags list how many cubic feet each bag makes. The steps are:</p>
<ol><li>Work out the volume in cubic feet. Thickness is usually measured in inches, so divide it by 12 first.</li>
<li>Add a little extra for uneven ground, spills and form bulges.</li>
<li>Divide by 27 for cubic yards, or by the bag yield for the number of bags.</li></ol>
<ul><li><b>Slab, footing or wall:</b> <code>cubic feet = length × width × (thickness in inches ÷ 12)</code></li>
<li><b>Round column or post hole:</b> <code>cubic feet = π × (diameter in inches ÷ 24)² × depth in feet</code></li></ul>
<h3>Worked example: a 10 × 12 ft patio slab</h3><p>A slab 10 ft long, 12 ft wide and 4 in thick holds 10 × 12 × 4 ÷ 12 = <b>40 cubic feet</b>. Dividing by 27 gives 1.48 cubic yards (1.133 m³).</p>
<p>With 10% extra the order becomes 44 cubic feet, or <b>1.63 cubic yards</b>. If you mix it yourself, that is 44 ÷ 0.60 = 73.3, so <b>74 bags</b> of 80 lb premix, or 98 bags of 60 lb premix, or 147 bags of 40 lb premix. If a supplier quoted $150 per cubic yard, 1.63 yards would cost about $244.44 before any delivery or short-load fees.</p>
<h3>Worked example: fence post holes</h3><p>A hole 12 in across and 4 ft deep holds π × 0.5² × 4 = 3.14 cubic feet. Four of them need 12.57 cubic feet; with 10% extra that is 13.82 cubic feet, or 24 bags of 80 lb premix. In practice a post takes up some of the hole, so this is a slightly generous estimate.</p>
<h3>About bag yields</h3><p>The bag counts use typical label yields of about 0.60 cu ft for an 80 lb bag, 0.45 cu ft for a 60 lb bag and 0.30 cu ft for a 40 lb bag. Products differ, so check the yield printed on the bag you plan to buy and divide the cubic feet shown above by it if it is different.</p>
<h3>Tips</h3><ul><li>Measure the thickness of the form, not the nominal lumber size, and check several spots if the ground is uneven.</li><li>An extra 5% to 10% is a common allowance; rough or sloped subgrades may need more.</li><li>Ready-mix suppliers often have minimum orders and charge extra for small loads, so bags can make sense for small jobs and a truck for large ones.</li><li>Thickness, base, reinforcement and curing requirements depend on the project and local building codes; follow your plans and local rules.</li></ul>
<p>Need the area first? Use the <a href="../square-footage-calculator/">square footage calculator</a>, then multiply by the thickness here.</p>""",
 faq=[("How many cubic yards are in a 10x10 slab 4 inches thick?", "10 × 10 × 4 ÷ 12 = 33.33 cubic feet, which is 1.23 cubic yards before any extra for waste."),
      ("How many 80 lb bags of concrete make a cubic yard?", "A cubic yard is 27 cubic feet. At about 0.60 cu ft per bag that is 45 bags. Check the yield on your product's bag, as it can differ."),
      ("How do I convert cubic feet to cubic yards?", "Divide by 27, because a cubic yard is 3 ft × 3 ft × 3 ft. 44 cubic feet is 1.63 cubic yards."),
      ("How much extra concrete should I order?", "Many people add 5% to 10% to cover uneven ground and spills. Running short in the middle of a pour is harder to fix than having a little left over.")],
 related=["square-footage-calculator", "paint-calculator", "sales-tax-calculator"]),

# ---------------------------------------------------------------- electricity cost
dict(slug="electricity-cost-calculator", name="Electricity Cost Calculator", cat="home",
 short="What an appliance costs to run per day, month and year.",
 title="Electricity Cost Calculator – Appliance Cost per Month",
 desc="Find what an appliance or device costs to run. Enter watts, hours per day and your electricity rate to see kWh and cost per day, month and year.",
 h1="Electricity Cost Calculator",
 lead="Enter a device's power in watts, how long it runs, and the price you pay per kilowatt-hour to see its energy use and running cost.",
 form="""<div class="row"><div><label for="wt">Power (watts)</label><input id="wt" inputmode="decimal" value="1500"></div>
<div><label for="n">Number of devices</label><input id="n" inputmode="numeric" value="1"></div></div>
<div class="row"><div><label for="hr">Hours used per day</label><input id="hr" inputmode="decimal" value="8"></div>
<div><label for="dm">Days used per month</label><input id="dm" inputmode="decimal" value="30"></div></div>
<div class="row"><div><label for="r">Electricity rate</label><input id="r" inputmode="decimal" value="16"></div>
<div><label for="ru">Rate unit</label><select id="ru"><option value="0.01">cents per kWh</option><option value="1">dollars per kWh</option></select></div></div>""",
 js="""bind(()=>{const W=num('wt'),n=Math.max(1,num('n')||1),H=num('hr'),D=num('dm'),R=num('r')*+$('ru').value;
if(!(W>0&&H>=0&&H<=24&&R>=0&&isFinite(R))){$('out').innerHTML='<div>Enter the watts, hours per day (0–24) and your rate.</div>';return}
const d=W*n*H/1000,dd=D>=0&&D<=31?D:30,m=d*dd,y=m*12;
$('out').innerHTML=`<div>Cost per month (${fmt(dd,2)} days)</div><div class="big">${money(m*R)}</div><table>
<tr><td>Power drawn</td><td>${fmt(W*n/1000,3)} kW</td></tr>
<tr><td>Energy per day of use</td><td>${fmt(d,3)} kWh → ${money(d*R)}</td></tr>
<tr><td>Energy per month</td><td>${fmt(m,2)} kWh → ${money(m*R)}</td></tr>
<tr><td>Energy per year (12 months)</td><td>${fmt(y,1)} kWh → ${money(y*R)}</td></tr>
<tr><td>Cost per hour of use</td><td>${money(W*n/1000*R)}</td></tr></table>`})""",
 content="""<h2>How to calculate the cost of running an appliance</h2>
<p>Electric bills charge for energy in <b>kilowatt-hours (kWh)</b>. One kilowatt-hour is 1,000 watts used for one hour. To find what a device costs:</p>
<ol><li><code>kWh per day = watts × hours per day ÷ 1,000</code></li>
<li><code>kWh per month = kWh per day × days used</code></li>
<li><code>cost = kWh × your price per kWh</code></li></ol>
<h3>Worked example: a space heater</h3><p>A 1,500-watt space heater running 8 hours a day uses 1,500 × 8 ÷ 1,000 = <b>12 kWh per day</b>. At 16 cents per kWh that is 12 × $0.16 = <b>$1.92 a day</b>. Over a 30-day month it uses 360 kWh and costs <b>$57.60</b>. If it ran that way all year it would use 4,380 kWh, about $700.80.</p>
<h3>Worked example: lighting</h3><p>A 10-watt LED bulb on for 5 hours a day uses 0.05 kWh a day, or 18.25 kWh a year. At 16 cents per kWh that is about $2.92 a year. A 60-watt bulb used the same way would cost about $17.52 a year.</p>
<h3>Finding the watts</h3><p>Most devices list their power on a label or nameplate, often on the back or bottom, or in the manual. If a label shows only amps, multiplying amps by volts (for example 120 V in most US homes) gives a rough upper estimate of watts. Many appliances do not draw their full rated power all the time: refrigerators, air conditioners and heaters with thermostats cycle on and off, so their real use can be lower than watts × hours suggests. A plug-in energy meter measures actual kWh if you want a precise number.</p>
<h3>Finding your rate</h3><p>Your electricity rate is on your utility bill, usually in cents per kWh. Bills often add delivery charges, taxes and fixed monthly fees, and some plans charge different rates by time of day or by how much you use. For a quick estimate, divide the total of your bill by the kWh used that month to get an average cost per kWh, and enter it here.</p>
<h3>Tips</h3><ul><li>Devices that run many hours a day, such as heaters, dehumidifiers and older refrigerators, usually matter more than ones with high watts used briefly, like a microwave.</li><li>Standby power adds up: a device drawing 5 watts all day uses 0.12 kWh a day.</li><li>Enter the number of identical devices to total a group, such as several light bulbs.</li></ul>
<p>Comparing driving costs instead? Try the <a href="../fuel-cost-calculator/">fuel cost calculator</a>.</p>""",
 faq=[("How do I calculate kWh from watts?", "Multiply the watts by the hours of use and divide by 1,000. A 1,500-watt heater used for 8 hours uses 12 kWh."),
      ("How much does it cost to run a 1,500 watt heater?", "It uses 1.5 kWh per hour. At 16 cents per kWh that is 24 cents an hour, or $1.92 for 8 hours. Enter your own rate for your cost."),
      ("Where do I find my electricity rate?", "On your electric bill, usually shown in cents per kWh. Dividing the bill total by the kWh used gives an average rate that includes fees."),
      ("Why is my real cost different from the estimate?", "Many appliances cycle on and off, run at lower power settings, or draw standby power, and bills add fees and taxes. A plug-in energy meter shows actual use.")],
 related=["fuel-cost-calculator", "square-footage-calculator", "percentage-calculator"]),
]
