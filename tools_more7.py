"""Eighth batch of CalcBay tools (imported by tools.py)."""

MORE7 = [
# ---------------------------------------------------------------- square footage
dict(slug="square-footage-calculator", name="Square Footage Calculator", cat="home",
 short="Area of rooms and shapes in sq ft, sq yd and m², with cost.",
 title="Square Footage Calculator – Area of Rooms & Shapes",
 desc="Calculate square footage for up to four rectangles, circles or triangles in feet, inches, yards or meters. See sq ft, sq yd and m² plus material cost with waste.",
 h1="Square Footage Calculator",
 lead="Measure each part of the space, pick its shape, and get the total area in square feet, square yards and square meters, plus an optional material cost.",
 form="""<label for="u">Measurements are in</label><select id="u"><option value="1">Feet</option><option value="0.0833333333333333">Inches</option><option value="3">Yards</option><option value="3.28083989501312">Meters</option></select>
<div class="row"><div><label for="s1">Area 1 shape</label><select id="s1"><option value="r">Rectangle (length × width)</option><option value="c">Circle (diameter)</option><option value="t">Triangle (base × height)</option></select></div>
<div><label for="a1">Length / diameter / base</label><input id="a1" inputmode="decimal" value="12"></div><div><label for="b1">Width / height</label><input id="b1" inputmode="decimal" value="15"></div></div>
<div class="row"><div><label for="s2">Area 2 shape</label><select id="s2"><option value="r">Rectangle (length × width)</option><option value="c">Circle (diameter)</option><option value="t">Triangle (base × height)</option></select></div>
<div><label for="a2">Length / diameter / base</label><input id="a2" inputmode="decimal" value="3"></div><div><label for="b2">Width / height</label><input id="b2" inputmode="decimal" value="5"></div></div>
<div class="row"><div><label for="s3">Area 3 shape</label><select id="s3"><option value="r">Rectangle (length × width)</option><option value="c">Circle (diameter)</option><option value="t">Triangle (base × height)</option></select></div>
<div><label for="a3">Length / diameter / base</label><input id="a3" inputmode="decimal" value=""></div><div><label for="b3">Width / height</label><input id="b3" inputmode="decimal" value=""></div></div>
<div class="row"><div><label for="s4">Area 4 shape</label><select id="s4"><option value="r">Rectangle (length × width)</option><option value="c">Circle (diameter)</option><option value="t">Triangle (base × height)</option></select></div>
<div><label for="a4">Length / diameter / base</label><input id="a4" inputmode="decimal" value=""></div><div><label for="b4">Width / height</label><input id="b4" inputmode="decimal" value=""></div></div>
<div class="row"><div><label for="w">Extra for waste (%)</label><input id="w" inputmode="decimal" value="10"></div>
<div><label for="p">Price per sq ft ($, optional)</label><input id="p" inputmode="decimal" value="3.50"></div></div>""",
 js="""const NM={r:'Rectangle',c:'Circle',t:'Triangle'};
bind(()=>{const k=+$('u').value;let tot=0,rows='',n=0;
for(let i=1;i<=4;i++){const s=$('s'+i).value,a=num('a'+i)*k,b=num('b'+i)*k;let ar=NaN;
if(s==='c'){if(a>0)ar=Math.PI*(a/2)**2}else if(a>0&&b>0)ar=s==='t'?a*b/2:a*b;
if(isFinite(ar)){tot+=ar;n++;rows+=`<tr><td>Area ${i} (${NM[s]})</td><td>${fmt(ar,2)} sq ft</td></tr>`}}
if(!n){$('out').innerHTML='<div>Enter the measurements of at least one area.</div>';return}
const w=Math.max(0,num('w')||0),wt=tot*(1+w/100),p=num('p');
$('out').innerHTML=`<div>Total area</div><div class="big">${fmt(tot,2)} sq ft</div><table>${rows}
<tr><td>Square yards</td><td>${fmt(tot/9,3)} sq yd</td></tr>
<tr><td>Square meters</td><td>${fmt(tot*0.09290304,3)} m²</td></tr>
<tr><td>Square inches</td><td>${fmt(tot*144,0)} sq in</td></tr>
${w?`<tr><td>With ${fmt(w,2)}% extra for waste</td><td>${fmt(wt,2)} sq ft</td></tr>`:''}
${p>0?`<tr><td>Material cost at ${money(p)}/sq ft</td><td>${money(wt*p)}</td></tr>`:''}</table>`})""",
 content="""<h2>How to calculate square footage</h2>
<p>Square footage is the area of a flat surface measured in square feet. Measure in feet, then use the formula for the shape:</p>
<ul><li><b>Rectangle or square:</b> <code>area = length × width</code></li>
<li><b>Circle:</b> <code>area = π × (diameter ÷ 2)²</code></li>
<li><b>Triangle:</b> <code>area = base × height ÷ 2</code>, where the height is measured at a right angle to the base.</li></ul>
<p>For an odd-shaped room, split the floor into rectangles (and circles or triangles if needed), work out each one, and add them together. That is why the calculator has four areas.</p>
<h3>Worked example: a bedroom with a closet</h3><p>A bedroom is 12 ft by 15 ft, which is 12 × 15 = 180 sq ft. Its closet is 3 ft by 5 ft, or 15 sq ft. The total floor area is <b>195 sq ft</b>, which equals 21.667 square yards or 18.116 square meters.</p>
<p>Flooring is usually bought with extra to cover cuts and mistakes. Adding 10% gives 195 × 1.10 = 214.5 sq ft. At $3.50 per square foot, the material costs about <b>$750.75</b>.</p>
<h3>Other shapes</h3><p>A round patio 10 ft across has an area of π × 5² ≈ 78.54 sq ft. A triangular garden bed with an 8 ft base and a 6 ft height is 8 × 6 ÷ 2 = 24 sq ft.</p>
<h3>Converting units</h3><table><tr><th>From</th><th>To square feet</th></tr>
<tr><td>1 square yard</td><td>9 sq ft</td></tr>
<tr><td>1 square meter</td><td>10.7639 sq ft</td></tr>
<tr><td>144 square inches</td><td>1 sq ft</td></tr></table>
<p>If you measure in inches, yards or meters, choose that unit at the top. The calculator converts each length to feet before multiplying, so a 12 in × 12 in tile correctly shows 1 sq ft. Carpet is often priced per square yard: divide the square footage by 9 to compare prices.</p>
<h3>Measuring tips</h3><ul><li>Measure wall to wall at floor level and round up to the nearest inch.</li><li>Rooms are rarely perfectly square. Measure both long walls and use the larger number.</li><li>A 5% to 10% waste allowance is a common starting point for straight layouts; diagonal or patterned layouts usually need more. Check the installer's or manufacturer's guidance for your product.</li><li>Listing or appraisal square footage of a home follows its own measuring rules, so a room-by-room total may not match a listing.</li></ul>
<p>Painting walls instead of covering floors? The <a href="../paint-calculator/">paint calculator</a> works out wall area and gallons.</p>""",
 faq=[("How do I calculate the square footage of a room?", "Multiply the length by the width, both in feet. A 12 ft by 15 ft room is 180 sq ft. For an L-shaped room, split it into two rectangles and add them."),
      ("How do I convert square feet to square yards?", "Divide by 9, because one square yard is 3 ft × 3 ft. 195 sq ft is 21.667 square yards."),
      ("How do I find square footage from inches?", "Multiply length by width in inches and divide by 144, or choose Inches as the unit and the calculator converts for you."),
      ("How much extra flooring should I buy?", "Many people add 5% to 10% for cuts and waste on a simple layout and more for diagonal or patterned layouts. Follow the product's instructions when they give a figure.")],
 related=["paint-calculator", "sales-tax-calculator", "ratio-calculator"]),

# ---------------------------------------------------------------- paint
dict(slug="paint-calculator", name="Paint Calculator", cat="home",
 short="Gallons of paint for a room's walls and ceiling.",
 title="Paint Calculator – How Many Gallons of Paint Do I Need?",
 desc="Estimate how much paint you need for a room. Enter the room size, wall height, doors, windows, coats and coverage to get wall area and gallons to buy.",
 h1="Paint Calculator",
 lead="Enter the room's size and openings to estimate the paintable area and how many gallons (and quarts) of paint to buy.",
 form="""<div class="row"><div><label for="l">Room length (ft)</label><input id="l" inputmode="decimal" value="12"></div>
<div><label for="wd">Room width (ft)</label><input id="wd" inputmode="decimal" value="14"></div>
<div><label for="h">Wall height (ft)</label><input id="h" inputmode="decimal" value="8"></div></div>
<div class="row"><div><label for="d">Doors</label><input id="d" inputmode="numeric" value="1"></div>
<div><label for="da">Area per door (sq ft)</label><input id="da" inputmode="decimal" value="21"></div></div>
<div class="row"><div><label for="wn">Windows</label><input id="wn" inputmode="numeric" value="2"></div>
<div><label for="wa">Area per window (sq ft)</label><input id="wa" inputmode="decimal" value="15"></div></div>
<div class="row"><div><label for="c">Coats</label><select id="c"><option>1</option><option selected>2</option><option>3</option></select></div>
<div><label for="cv">Coverage (sq ft per gallon, from the label)</label><input id="cv" inputmode="decimal" value="350"></div></div>
<div class="row"><div><label for="ce">Ceiling</label><select id="ce"><option value="0">Walls only</option><option value="1">Walls + ceiling (same paint)</option><option value="2">Ceiling separately</option></select></div>
<div><label for="pr">Price per gallon ($, optional)</label><input id="pr" inputmode="decimal" value=""></div></div>""",
 js="""const buy=g=>{if(g<=0)return '0';let G=Math.floor(g),q=Math.ceil(Math.round((g-G)*4*1e6)/1e6);if(q>=3){G++;q=0}if(q===4){G++;q=0}
return (G?G+' gallon'+(G>1?'s':''):'')+(G&&q?' + ':'')+(q?q+' quart'+(q>1?'s':''):'')};
bind(()=>{const L=num('l'),W=num('wd'),H=num('h'),co=+$('c').value,cv=num('cv');
if(!(L>0&&W>0&&H>0&&cv>0)){$('out').innerHTML='<div>Enter the room length, width, wall height and paint coverage.</div>';return}
const walls=2*(L+W)*H,open=Math.max(0,num('d')||0)*Math.max(0,num('da')||0)+Math.max(0,num('wn')||0)*Math.max(0,num('wa')||0),
net=Math.max(0,walls-open),ceil=L*W,mode=$('ce').value,area=net+(mode==='1'?ceil:0),gal=area*co/cv,cg=ceil*co/cv,pr=num('pr'),
tg=Math.ceil(gal-1e-9)+(mode==='2'?Math.ceil(cg-1e-9):0);
$('out').innerHTML=`<div>Paint needed${mode==='1'?' (walls + ceiling)':' for the walls'}, ${co} coat${co>1?'s':''}</div><div class="big">${fmt(gal,2)} gallons</div><table>
<tr><td>Wall area before openings</td><td>${fmt(walls,2)} sq ft</td></tr>
<tr><td>Doors and windows</td><td>− ${fmt(open,2)} sq ft</td></tr>
<tr><td>Paintable wall area</td><td>${fmt(net,2)} sq ft</td></tr>
${mode!=='0'?`<tr><td>Ceiling area</td><td>${fmt(ceil,2)} sq ft</td></tr>`:''}
<tr><td>Area × coats</td><td>${fmt(area*co,2)} sq ft</td></tr>
<tr><td>Buy (rounded up)</td><td>${Math.ceil(gal-1e-9)} gallon${Math.ceil(gal-1e-9)>1?'s':''}, or ${buy(gal)}</td></tr>
${mode==='2'?`<tr><td>Ceiling paint</td><td>${fmt(cg,2)} gallons → ${buy(cg)}</td></tr>`:''}
${pr>0?`<tr><td>Cost for ${tg} gallon${tg>1?'s':''}</td><td>${money(tg*pr)}</td></tr>`:''}</table>`})""",
 content="""<h2>How to calculate how much paint you need</h2>
<p>Paint is sold by the gallon, and each can lists how many square feet one gallon covers. To estimate what you need:</p>
<ol><li><b>Wall area:</b> <code>2 × (length + width) × wall height</code>. This is the room's perimeter times its height.</li>
<li><b>Subtract openings:</b> take away the area of doors and windows you will not paint.</li>
<li><b>Multiply by coats:</b> two coats need twice the paint of one.</li>
<li><b>Divide by coverage:</b> <code>gallons = paintable area × coats ÷ coverage per gallon</code>, then round up to cans you can buy.</li></ol>
<h3>Worked example</h3><p>A 12 ft by 14 ft bedroom with 8 ft walls has a perimeter of 2 × (12 + 14) = 52 ft, so the walls measure 52 × 8 = 416 sq ft. Taking off one door at 21 sq ft (about 3 ft × 7 ft) and two windows at 15 sq ft each leaves 416 − 21 − 30 = <b>365 sq ft</b> of wall.</p>
<p>Two coats means painting 730 sq ft. With paint that covers 350 sq ft per gallon, that is 730 ÷ 350 = <b>2.09 gallons</b>. You could buy 3 gallons, or 2 gallons plus 1 quart (a quart is a quarter gallon).</p>
<p>The ceiling of the same room is 12 × 14 = 168 sq ft. Two coats is 336 sq ft, or 0.96 gallons, so one gallon of ceiling paint is enough. If the walls and ceiling use the same paint, the total is 1,066 sq ft ÷ 350 = 3.05 gallons.</p>
<h3>Where the coverage number comes from</h3><p>Coverage depends on the product, the color and the surface. Smooth, previously painted walls take less paint than fresh drywall, bare wood or rough textures, which soak up more. Use the square feet per gallon printed on your can or the manufacturer's product sheet; the default of 350 is only a starting point. If the label gives a range, using the lower number gives a safer estimate.</p>
<h3>Typical opening sizes</h3><p>The defaults treat a door as 21 sq ft and a window as 15 sq ft. If your openings are very different, measure them: width × height of each one. Closets, built-in shelves and large patio doors can make a noticeable difference.</p>
<h3>Tips</h3><ul><li>A big color change, such as dark to light, often needs an extra coat or a primer coat.</li><li>Buying all the paint for one room at once helps keep the color consistent between cans.</li><li>Keep a little leftover for touch-ups; it is common to round up rather than run short.</li><li>Trim, doors and cabinets are usually painted with a different finish, so estimate them separately.</li></ul>
<p>For floor area, flooring and other surfaces, try the <a href="../square-footage-calculator/">square footage calculator</a>.</p>""",
 faq=[("How many gallons of paint do I need for a 12x12 room?", "With 8 ft walls the walls measure 2 × (12 + 12) × 8 = 384 sq ft before doors and windows. Two coats at 350 sq ft per gallon is about 2.2 gallons before subtracting openings, so most people buy 2 to 3 gallons. Enter your own doors, windows and coverage for a closer figure."),
      ("How much area does a gallon of paint cover?", "It depends on the paint and the surface. Use the coverage printed on the can or product sheet; rough or porous surfaces need more paint than smooth, previously painted walls."),
      ("Do I need two coats of paint?", "Two coats are common for even color, especially with a color change. A repaint in the same color over a sound surface may need only one. Follow the manufacturer's instructions."),
      ("Should I subtract doors and windows?", "Yes, if you are not painting them. Subtracting one door and two windows can remove 50 sq ft or more from a bedroom's wall area.")],
 related=["square-footage-calculator", "sales-tax-calculator", "discount-calculator"]),
]
