"""Sixteenth batch of CalcBay tools (imported by tools.py)."""

MORE15 = [
# ---------------------------------------------------------------- Mulch
dict(slug="mulch-calculator", name="Mulch Calculator", cat="home",
 short="Bags or cubic yards of mulch for a bed at any depth.",
 title="Mulch Calculator – Cubic Yards & Bags for a Garden Bed",
 desc="Work out how much mulch you need for a garden bed: cubic feet, cubic yards and the number of 1.5, 2 or 3 cu ft bags at the depth you choose, plus cost.",
 h1="Mulch Calculator",
 lead="Pick the shape of the bed, enter its size in feet and the depth you want in inches. The calculator shows the volume in cubic feet and cubic yards, how many bags to buy in each common size, and what the mulch costs by the bag or in bulk.",
 form="""<div class="row"><div><label for="sh">Bed shape</label><select id="sh"><option value="r">Rectangle or square</option><option value="c">Circle (around a tree)</option><option value="a">I know the area</option></select></div>
<div><label for="dp">Depth (in)</label><input id="dp" inputmode="decimal" value="3"></div></div>
<div class="row"><div><label for="l">Length (ft)</label><input id="l" inputmode="decimal" value="20"></div>
<div><label for="w">Width (ft)</label><input id="w" inputmode="decimal" value="10"></div>
<div><label for="dm">Diameter (ft)</label><input id="dm" inputmode="decimal" value="8"></div>
<div><label for="ar">Area (sq ft)</label><input id="ar" inputmode="decimal" value="200"></div></div>
<div class="row"><div><label for="bs">Bag size</label><select id="bs"><option value="1.5">1.5 cu ft</option><option value="2" selected>2 cu ft</option><option value="3">3 cu ft</option></select></div>
<div><label for="bp">Price per bag ($)</label><input id="bp" inputmode="decimal" value="4.50"></div>
<div><label for="yp">Bulk price per cubic yard ($)</label><input id="yp" inputmode="decimal" value="40"></div></div>""",
 js="""bind(()=>{const sh=$('sh').value,d=num('dp');let a=NaN;
if(sh==='r'){const L=num('l'),W=num('w');if(L>0&&W>0)a=L*W}else if(sh==='c'){const D=num('dm');if(D>0)a=Math.PI*(D/2)**2}else{const x=num('ar');if(x>0)a=x}
if(!(a>0&&d>0)){$('out').innerHTML='<div>Enter the size of the bed and a depth above zero.</div>';return}
const cf=a*d/12,cy=cf/27,bs=+$('bs').value,n=Math.ceil(cf/bs-1e-9),bp=num('bp'),yp=num('yp');
$('out').innerHTML=`<div>Mulch needed</div><div class="big">${fmt(cy,2)} cubic yards</div><table>
<tr><td>Bed area</td><td>${fmt(a,1)} sq ft</td></tr>
<tr><td>Depth</td><td>${fmt(d,2)} in</td></tr>
<tr><td>Cubic feet</td><td>${fmt(cf,2)} cu ft</td></tr>
<tr><td>Bags of ${fmt(bs,1)} cu ft</td><td>${n} bags</td></tr>
${[1.5,2,3].filter(x=>x!==bs).map(x=>`<tr><td>Or bags of ${fmt(x,1)} cu ft</td><td>${Math.ceil(cf/x-1e-9)} bags</td></tr>`).join('')}
${bp>0?`<tr><td>Cost in bags</td><td>${money(n*bp)}</td></tr>`:''}
${yp>0?`<tr><td>Cost in bulk</td><td>${money(cy*yp)}</td></tr>`:''}
<tr><td>1 cubic yard covers at this depth</td><td>${fmt(324/d,1)} sq ft</td></tr></table>`})""",
 content="""<h2>How to calculate how much mulch you need</h2>
<p>Mulch is sold by volume, either in bags marked in cubic feet or loose by the cubic yard. To find the amount, work out the area of the bed, multiply it by the depth, and convert the result into the unit you are buying in:</p>
<p><code>Cubic feet = area (sq ft) × depth (in) ÷ 12</code></p>
<p><code>Cubic yards = cubic feet ÷ 27</code></p>
<p><code>Bags = cubic feet ÷ bag size, rounded up</code></p>
<p>The depth is divided by 12 because it is measured in inches while the area is in feet. A cubic yard is 3 ft × 3 ft × 3 ft, so it holds exactly 27 cubic feet (<a href="https://www.nist.gov/system/files/documents/2025/12/23/2026_NIST_HB133_AppendixE-20251222.pdf" rel="noopener">NIST Handbook 133, Appendix E</a>). For a round bed, the area is π × (diameter ÷ 2)².</p>
<h3>Worked examples</h3>
<ul><li><b>A rectangular bed</b> 20 ft by 10 ft is 200 sq ft. At 3 inches deep it needs 200 × 3 ÷ 12 = <b>50 cubic feet</b>, which is 50 ÷ 27 = <b>1.85 cubic yards</b>. That is 25 bags of 2 cu ft, or 17 bags of 3 cu ft (16.67 rounded up). At $4.50 a bag, 25 bags cost $112.50; at $40 per cubic yard in bulk, the same volume costs about $74.07 before any delivery fee.</li>
<li><b>A ring around a tree</b> 8 ft across covers π × 4² = 50.27 sq ft. At 2 inches deep that is 8.38 cubic feet, about 0.31 cubic yards, or 5 bags of 2 cu ft.</li></ul>
<h3>How far a cubic yard goes</h3>
<p>Because a cubic yard is 27 cubic feet, it covers 27 × 12 ÷ depth square feet. The numbers below come straight from that formula:</p>
<table><tr><th>Depth</th><th>1 cubic yard covers</th></tr>
<tr><td>1 inch</td><td>324 sq ft</td></tr>
<tr><td>2 inches</td><td>162 sq ft</td></tr>
<tr><td>3 inches</td><td>108 sq ft</td></tr>
<tr><td>4 inches</td><td>81 sq ft</td></tr></table>
<p>One cubic yard is the same amount as nine 3 cu ft bags or 13.5 bags of 2 cu ft, which helps when comparing a bag price with a bulk price.</p>
<h3>Choosing a depth</h3>
<p>The University of Florida IFAS Extension in Alachua County suggests 3 to 4 inches of mulch around plants, and pulling it back about 3 inches from stems and trunks rather than piling it against them (<a href="https://sfyl.ifas.ufl.edu/media/sfylifasufledu/alachua/images/pdf/Using-Mulch-Effectively.pdf" rel="noopener">Using Mulch Effectively, UF/IFAS</a>). If a bed already has some mulch left from last year, enter only the depth you want to add.</p>
<h3>Tips and assumptions</h3>
<ul><li>Measure the bed, not the whole yard. For an odd shape, split it into rectangles and circles, or add up the areas and use the "I know the area" option.</li>
<li>Bag counts are rounded up to whole bags. Bulk mulch is often sold in half or whole yards, so round the cubic yards up to what your supplier sells.</li>
<li>Fresh mulch settles after watering and rain, so the depth right after spreading will shrink a little.</li>
<li>Costs leave out delivery fees and sales tax.</li></ul>
<p>For gravel, soil or other materials by the box or room, the <a href="../cubic-feet-calculator/">cubic feet calculator</a> converts any volume. To measure the bed's area first, use the <a href="../square-footage-calculator/">square footage calculator</a>.</p>""",
 faq=[("How do I calculate how much mulch I need?", "Multiply the bed's area in square feet by the depth in inches, then divide by 12 to get cubic feet. Divide by 27 for cubic yards. A 200 sq ft bed at 3 inches needs 50 cubic feet, or about 1.85 cubic yards."),
      ("How many bags of mulch are in a cubic yard?", "A cubic yard is 27 cubic feet, so it equals 13.5 bags of 2 cu ft, nine bags of 3 cu ft or 18 bags of 1.5 cu ft."),
      ("How many square feet does a yard of mulch cover?", "It depends on the depth: about 324 sq ft at 1 inch, 162 sq ft at 2 inches, 108 sq ft at 3 inches and 81 sq ft at 4 inches."),
      ("How deep should mulch be?", "Many extension services suggest a few inches. UF/IFAS Extension in Alachua County, Florida, suggests 3 to 4 inches, kept about 3 inches away from stems and trunks.")],
 related=["cubic-feet-calculator", "square-footage-calculator", "concrete-calculator"]),

# ---------------------------------------------------------------- Unit price
dict(slug="unit-price-calculator", name="Unit Price Calculator", cat="money",
 short="Compare price per ounce, pound or liter between sizes.",
 title="Unit Price Calculator – Price per Ounce, Pound & Liter",
 desc="Compare up to three package sizes by price per ounce, pound, gram, fluid ounce, liter or item, even in different units, and see how much you save.",
 h1="Unit Price Calculator",
 lead="Enter the price and size of two or three products. Sizes can be in different units of the same kind, such as ounces and pounds or fluid ounces and liters. The calculator shows each one's price per unit and which has the lowest unit price.",
 form="""<div class="row"><div><label for="p1">Item A price ($)</label><input id="p1" inputmode="decimal" value="3.49"></div>
<div><label for="q1">Item A size</label><input id="q1" inputmode="decimal" value="12"></div>
<div><label for="n1">Item A unit</label><select id="n1"><option value="oz" selected>oz (weight)</option><option value="lb">lb</option><option value="g">g</option><option value="kg">kg</option><option value="floz">fl oz</option><option value="pt">pint</option><option value="qt">quart</option><option value="gal">gallon</option><option value="ml">mL</option><option value="l">liter</option><option value="ct">count (items)</option></select></div></div>
<div class="row"><div><label for="p2">Item B price ($)</label><input id="p2" inputmode="decimal" value="5.99"></div>
<div><label for="q2">Item B size</label><input id="q2" inputmode="decimal" value="24"></div>
<div><label for="n2">Item B unit</label><select id="n2"><option value="oz" selected>oz (weight)</option><option value="lb">lb</option><option value="g">g</option><option value="kg">kg</option><option value="floz">fl oz</option><option value="pt">pint</option><option value="qt">quart</option><option value="gal">gallon</option><option value="ml">mL</option><option value="l">liter</option><option value="ct">count (items)</option></select></div></div>
<div class="row"><div><label for="p3">Item C price ($, optional)</label><input id="p3" inputmode="decimal" value="8.79"></div>
<div><label for="q3">Item C size</label><input id="q3" inputmode="decimal" value="2"></div>
<div><label for="n3">Item C unit</label><select id="n3"><option value="oz">oz (weight)</option><option value="lb" selected>lb</option><option value="g">g</option><option value="kg">kg</option><option value="floz">fl oz</option><option value="pt">pint</option><option value="qt">quart</option><option value="gal">gallon</option><option value="ml">mL</option><option value="l">liter</option><option value="ct">count (items)</option></select></div></div>""",
 js="""bind(()=>{const G=28.349523125,FL=29.5735295625,U={oz:['w',G],lb:['w',453.59237],g:['w',1],kg:['w',1000],floz:['v',FL],pt:['v',FL*16],qt:['v',FL*32],gal:['v',FL*128],ml:['v',1],l:['v',1000],ct:['c',1]},
L='ABC',it=[];for(let i=1;i<=3;i++){const p=num('p'+i),q=num('q'+i),u=U[$('n'+i).value];if(i===3&&!(p>0))continue;if(!(p>0&&q>0)){$('out').innerHTML='<div>Enter a price and a size above zero for item '+L[i-1]+'.</div>';return}it.push({k:L[i-1],p,q,t:u[0],b:q*u[1]})}
if(it.some(x=>x.t!==it[0].t)){$('out').innerHTML='<div>Use the same kind of unit for every item: all weights, all liquid volumes, or all counts.</div>';return}
const t=it[0].t,V={w:[['oz',G],['lb',453.59237],['100 g',100]],v:[['fl oz',FL],['liter',1000]],c:[['item',1]]}[t];it.forEach(x=>x.r=x.p/x.b);
const lo=it.reduce((a,x)=>x.r<a.r?x:a),tie=it.filter(x=>Math.abs(x.r-lo.r)<1e-12).length>1,R=(v,d)=>(Math.round(v*10**d*(1+1e-12))/10**d).toFixed(d),pu=(x,v)=>'$'+R(x.r*v[1],x.r*v[1]<1?4:2)+' per '+v[0];
$('out').innerHTML=`<div>Lowest unit price</div><div class="big">${tie?'A tie':'Item '+lo.k}</div><table>
${it.map(x=>`<tr><td>Item ${x.k} (${money(x.p)})</td><td>${V.map(v=>pu(x,v)).join(' · ')}</td></tr>`).join('')}
${it.filter(x=>x!==lo&&x.r>lo.r+1e-12).map(x=>`<tr><td>Item ${x.k} costs more per unit by</td><td>${fmt((x.r/lo.r-1)*100,1)}%</td></tr>`).join('')}
${it.filter(x=>x!==lo&&x.r>lo.r+1e-12).map(x=>`<tr><td>Item ${x.k}'s size at item ${lo.k}'s unit price</td><td>${money(lo.r*x.b)} (save ${money(x.p-lo.r*x.b)})</td></tr>`).join('')}</table>`})""",
 content="""<h2>How unit price is calculated</h2>
<p>A unit price is what you pay for one unit of a product, such as one ounce, one pound or one liter. Shelf tags in many stores show it, but they do not always use the same unit for every size, and online listings often leave it out. Working it out yourself takes one division:</p>
<p><code>Unit price = price ÷ size</code></p>
<p>Before you compare, every size has to be in the same unit. The calculator turns each size into grams (for weight) or milliliters (for liquid volume) using exact US definitions from the National Institute of Standards and Technology (<a href="https://www.nist.gov/system/files/documents/2025/12/23/2026_NIST_HB133_AppendixE-20251222.pdf" rel="noopener">NIST Handbook 133, Appendix E</a>):</p>
<table><tr><th>Unit</th><th>Equals</th></tr>
<tr><td>1 pound (lb)</td><td>16 ounces = 453.59237 grams</td></tr>
<tr><td>1 ounce (oz, weight)</td><td>28.349523125 grams</td></tr>
<tr><td>1 US gallon</td><td>128 fluid ounces = 231 cubic inches ≈ 3.785 liters</td></tr>
<tr><td>1 US fluid ounce</td><td>about 29.57 milliliters</td></tr>
<tr><td>1 quart / 1 pint</td><td>32 / 16 fluid ounces</td></tr></table>
<h3>Worked example: ounces and pounds</h3>
<p>A store has three sizes of the same coffee: 12 oz for $3.49, 24 oz for $5.99 and 2 lb for $8.79. Two pounds is 32 oz, so the unit prices are:</p>
<ul><li>Item A: $3.49 ÷ 12 = <b>$0.2908 per oz</b> ($4.65 per lb)</li>
<li>Item B: $5.99 ÷ 24 = <b>$0.2496 per oz</b> ($3.99 per lb)</li>
<li>Item C: $8.79 ÷ 32 = <b>$0.2747 per oz</b> ($4.40 per lb)</li></ul>
<p>The 24 oz bag has the lowest unit price, even though it is not the largest. The 12 oz bag costs 16.5% more per ounce and the 2 lb bag 10.1% more. Buying 32 oz at item B's unit price would cost about $7.99, about $0.80 less than item C.</p>
<h3>Worked example: fluid ounces and liters</h3>
<p>Juice is sold as 64 fl oz for $4.29 or 1.5 liters for $2.99. A liter and a half is 1,500 ÷ 29.5735 ≈ 50.72 fl oz. The unit prices are $0.0670 and $0.0589 per fl oz, or $2.27 and $1.99 per liter, so the 1.5 liter bottle is lower per unit and the 64 fl oz jug costs 13.7% more per fluid ounce.</p>
<h3>Things to watch for</h3>
<ul><li><b>Weight ounces and fluid ounces are different units.</b> An ounce on a box of cereal is weight; a fluid ounce on a bottle is volume. They cannot be compared directly, so the calculator asks you to use one kind for all items.</li>
<li><b>Count items the same way.</b> For paper towels or diapers, compare by sheets or pieces, not by the number of rolls or packs, if the roll sizes differ.</li>
<li><b>Lowest per unit is not always the better buy.</b> A bigger pack saves money only if you use it before it spoils, and the total price still has to fit your budget.</li>
<li>Coupons and member prices change the price, so enter the price you would actually pay.</li></ul>
<p>To see how much a sale takes off, use the <a href="../discount-calculator/">discount calculator</a>. For the tax on top of a shelf price, try the <a href="../sales-tax-calculator/">sales tax calculator</a>.</p>""",
 faq=[("How do you calculate unit price?", "Divide the price by the size. A 24 oz bag for $5.99 is $5.99 ÷ 24 = about $0.25 per ounce. Put every size in the same unit before you compare."),
      ("How do I compare ounces and pounds?", "Turn pounds into ounces by multiplying by 16, then divide each price by its size in ounces. A 2 lb bag is 32 oz, so $8.79 for 2 lb is about $0.275 per ounce."),
      ("Is the biggest package always the cheapest per unit?", "No. In the coffee example above, the 24 oz bag costs less per ounce than the 2 lb bag. Sale prices and pack sizes often break the pattern, so it pays to check."),
      ("Can I compare fluid ounces with ounces by weight?", "Not directly. Fluid ounces measure volume and ounces measure weight. Compare liquids by fluid ounces or liters, and dry goods by ounces, pounds or grams.")],
 related=["discount-calculator", "sales-tax-calculator", "percentage-calculator"]),
]
