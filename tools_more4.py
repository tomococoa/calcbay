"""Fifth batch of CalcBay tools (imported by tools.py)."""

_UNITS = """<label for="u">Units</label><select id="u"><option value="us">US (feet, inches, pounds)</option><option value="m">Metric (cm, kg)</option></select>"""

MORE4 = [
# ---------------------------------------------------------------- BMI
dict(slug="bmi-calculator", name="BMI Calculator", cat="health",
 short="Body mass index for adults, with the CDC weight category.",
 title="BMI Calculator – Adult Body Mass Index (US or Metric)",
 desc="Calculate adult body mass index (BMI) from height and weight in US or metric units, see the CDC category and the weight range for a BMI of 18.5 to 24.9.",
 h1="BMI Calculator",
 lead="Enter your height and weight to find your body mass index and the adult BMI category it falls in.",
 form=_UNITS + """
<div class="row"><div><label for="ft">Height: feet (US)</label><input id="ft" inputmode="numeric" value="5"></div>
<div><label for="in">Height: inches (US)</label><input id="in" inputmode="decimal" value="9"></div></div>
<div class="row"><div><label for="lb">Weight: pounds (US)</label><input id="lb" inputmode="decimal" value="165"></div>
<div><label for="cm">Height: cm (metric)</label><input id="cm" inputmode="decimal" value="175"></div></div>
<label for="kg">Weight: kg (metric)</label><input id="kg" inputmode="decimal" value="70">""",
 js="""bind(()=>{const us=$('u').value==='us';let m,kg;
if(us){m=((num('ft')||0)*12+(num('in')||0))*0.0254;kg=num('lb')*0.45359237}else{m=num('cm')/100;kg=num('kg')}
if(!(m>0)||!(kg>0)){$('out').innerHTML='<div>Enter a height and weight above zero.</div>';return}
const b=kg/(m*m),cat=b<18.5?'Underweight':b<25?'Healthy weight':b<30?'Overweight':b<35?'Obesity (class 1)':b<40?'Obesity (class 2)':'Obesity (class 3)';
const lo=18.5*m*m,hi=25*m*m,w=v=>us?fmt(v/0.45359237,1)+' lb':fmt(v,1)+' kg';
$('out').innerHTML=`<div>Your BMI</div><div class="big">${fmt(b,1)}</div><table>
<tr><td>Adult category (CDC)</td><td>${cat}</td></tr>
<tr><td>Weight range for BMI 18.5 to under 25 at this height</td><td>${w(lo)} – ${w(hi)}</td></tr>
<tr><td>Height used</td><td>${fmt(m*100,1)} cm (${fmt(m/0.0254,1)} in)</td></tr></table>
<p>For adults 20 and older. BMI is a screening number, not a diagnosis.</p>`})""",
 content="""<h2>How BMI is calculated</h2>
<p>Body mass index compares weight with height: <code>BMI = weight (kg) ÷ height (m)²</code>. In US units the same thing is <code>BMI = 703 × weight (lb) ÷ height (in)²</code>. The calculator converts feet and inches to meters and pounds to kilograms, so both unit systems give the same answer.</p>
<h3>Worked example</h3><p>Someone who is 5 feet 9 inches tall (69 inches) and weighs 165 pounds has a BMI of 703 × 165 ÷ 69² = <b>24.4</b>. In metric, 175 cm and 70 kg gives 70 ÷ 1.75² = <b>22.9</b>. At 5 feet 9 inches, a BMI from 18.5 up to 25 corresponds to a weight of about 125.3 to 169.3 pounds; at 175 cm it is about 56.7 to 76.6 kg.</p>
<h3>Adult BMI categories</h3><p>The U.S. Centers for Disease Control and Prevention (CDC) uses these categories for adults age 20 and older:</p>
<table><tr><th>BMI</th><th>Category</th></tr><tr><td>Below 18.5</td><td>Underweight</td></tr><tr><td>18.5 to under 25</td><td>Healthy weight</td></tr><tr><td>25 to under 30</td><td>Overweight</td></tr><tr><td>30 to under 35</td><td>Obesity class 1</td></tr><tr><td>35 to under 40</td><td>Obesity class 2</td></tr><tr><td>40 or higher</td><td>Obesity class 3 (severe obesity)</td></tr></table>
<p>Source: <a href="https://www.cdc.gov/bmi/adult-calculator/bmi-categories.html" rel="noopener">CDC, Adult BMI Categories</a>.</p>
<h3>What BMI does not tell you</h3><ul><li>It does not separate muscle from fat, so very muscular people can have a high BMI.</li><li>It does not show where fat is carried on the body.</li><li>The adult categories are not used for children and teens age 2 to 19. CDC uses BMI-for-age percentiles for them instead, which this calculator does not compute.</li><li>The CDC describes BMI as a screening measure, not a diagnosis. Only a health care provider can assess what it means for an individual.</li></ul>
<h3>Tips for an accurate result</h3><p>Measure height without shoes and weight with light clothing, ideally at the same time of day. Small changes in height make a noticeable difference: one inch of height changes the BMI of a 165-pound person by about 0.7. This page is general information, not medical advice.</p>""",
 faq=[("What is a healthy BMI for adults?", "The CDC places a BMI of 18.5 to under 25 in the healthy weight category for adults age 20 and older."),
      ("Is BMI calculated differently for men and women?", "No. Adults use the same formula and the same categories regardless of sex or age."),
      ("Can I use this BMI calculator for a child?", "No. Children and teens are assessed with BMI-for-age percentiles, which depend on age and sex. CDC has a separate child and teen calculator."),
      ("Why is my BMI high when I am muscular?", "BMI only uses height and weight. Muscle is dense, so athletes can have a BMI above 25 without excess body fat.")],
 related=["calorie-calculator", "age-calculator", "percentage-calculator"]),

# ---------------------------------------------------------------- calories
dict(slug="calorie-calculator", name="Calorie Calculator", cat="health",
 short="Estimate daily calories to maintain your weight (Mifflin-St Jeor).",
 title="Calorie Calculator – Daily Calories to Maintain Weight",
 desc="Estimate your resting calorie burn (BMR) with the Mifflin-St Jeor equation and the daily calories to maintain your weight at five activity levels.",
 h1="Calorie Calculator",
 lead="Enter your age, sex, height and weight to estimate how many calories your body uses at rest and on a typical day.",
 form=_UNITS + """
<div class="row"><div><label for="age">Age (years)</label><input id="age" inputmode="numeric" value="35"></div>
<div><label for="sex">Sex</label><select id="sex"><option value="f">Female</option><option value="m">Male</option></select></div></div>
<div class="row"><div><label for="ft">Height: feet (US)</label><input id="ft" inputmode="numeric" value="5"></div>
<div><label for="in">Height: inches (US)</label><input id="in" inputmode="decimal" value="5"></div></div>
<div class="row"><div><label for="lb">Weight: pounds (US)</label><input id="lb" inputmode="decimal" value="143"></div>
<div><label for="cm">Height: cm (metric)</label><input id="cm" inputmode="decimal" value="165"></div></div>
<div class="row"><div><label for="kg">Weight: kg (metric)</label><input id="kg" inputmode="decimal" value="65"></div>
<div><label for="act">Activity level</label><select id="act"><option value="1.2">Sedentary (little exercise)</option><option value="1.375" selected>Light (1–3 days a week)</option><option value="1.55">Moderate (3–5 days a week)</option><option value="1.725">Very active (6–7 days a week)</option><option value="1.9">Extra active (hard daily training or physical job)</option></select></div></div>""",
 js="""bind(()=>{const us=$('u').value==='us';let cm,kg;
if(us){cm=((num('ft')||0)*12+(num('in')||0))*2.54;kg=num('lb')*0.45359237}else{cm=num('cm');kg=num('kg')}
const a=num('age'),f=+$('act').value;
if(!(cm>0)||!(kg>0)||!(a>0)){$('out').innerHTML='<div>Enter your age, height and weight.</div>';return}
const bmr=10*kg+6.25*cm-5*a+($('sex').value==='m'?5:-161);
const L=[[1.2,'Sedentary'],[1.375,'Light'],[1.55,'Moderate'],[1.725,'Very active'],[1.9,'Extra active']];
$('out').innerHTML=`<div>Estimated calories to maintain weight</div><div class="big">${fmt(bmr*f,0)} kcal/day</div><table>
<tr><td>Resting metabolic rate (BMR)</td><td>${fmt(bmr,0)} kcal/day</td></tr>
${L.map(([x,n])=>`<tr><td>${n} (× ${x})</td><td>${fmt(bmr*x,0)} kcal/day</td></tr>`).join('')}</table>
<p>An estimate for healthy adults. Individual needs can differ by several hundred calories.</p>`})""",
 content="""<h2>How the calorie estimate works</h2>
<p>The calculator first estimates your resting energy expenditure, often called basal metabolic rate (BMR): the calories your body uses at rest in a day. It uses the Mifflin-St Jeor equation, published in 1990 from measurements of healthy adults:</p>
<ul><li>Men: <code>BMR = 10 × weight (kg) + 6.25 × height (cm) − 5 × age + 5</code></li><li>Women: <code>BMR = 10 × weight (kg) + 6.25 × height (cm) − 5 × age − 161</code></li></ul>
<p>Source: Mifflin MD, St Jeor ST, et al. "A new predictive equation for resting energy expenditure in healthy individuals." <i>American Journal of Clinical Nutrition</i> 51(2):241–247, 1990 (<a href="https://agris.fao.org/search/ar/records/65de26fe7c7033e84be9ee76" rel="noopener">record</a>).</p>
<p>The BMR is then multiplied by an activity factor to estimate the calories you use on a typical day, including movement and exercise. The factors used here (1.2, 1.375, 1.55, 1.725 and 1.9) are rough conventions widely used with this kind of equation, not official standards.</p>
<h3>Worked example</h3><p>A 35-year-old woman who is 165 cm tall and weighs 65 kg has a BMR of 10 × 65 + 6.25 × 165 − 5 × 35 − 161 = <b>1,345 calories a day</b>. With light activity (× 1.375) that is about <b>1,850 calories a day</b>; sedentary would be about 1,614 and moderate about 2,085.</p>
<p>A 30-year-old man who is 5 feet 10 inches (177.8 cm) and weighs 180 pounds (81.6 kg) has a BMR of about 1,783 calories. With moderate activity (× 1.55) his estimate is about 2,763 calories a day.</p>
<h3>How accurate is it?</h3><ul><li>Equations like this predict averages. Two people with the same age, height and weight can burn noticeably different amounts.</li><li>Body composition matters: more muscle usually means a higher resting burn than the equation shows.</li><li>Choosing an activity level is the biggest source of error. Many people pick a level that is higher than their real routine.</li><li>The equation was developed for healthy adults. It is not meant for children, teens, pregnancy or breastfeeding, or medical conditions that change metabolism.</li></ul>
<h3>Using the number</h3><p>Treat the result as a starting point. If your weight stays about the same over several weeks at a certain intake, that intake is closer to your real maintenance level than any formula. This page gives general information only and is not medical or nutrition advice; a doctor or registered dietitian can give guidance for your situation.</p>""",
 faq=[("What is BMR?", "Basal metabolic rate is an estimate of the calories your body uses in a day at complete rest, for breathing, circulation and other basic functions."),
      ("Which formula does this calculator use?", "It uses the Mifflin-St Jeor equation from 1990, which estimates resting calories from weight, height, age and sex."),
      ("Which activity level should I choose?", "Pick the level that matches a normal week, not your most active week. If unsure, choose the lower of two options."),
      ("Why does the calculator ask for sex?", "The Mifflin-St Jeor equation has different constants for men and women because average resting energy use differs between them.")],
 related=["bmi-calculator", "age-calculator", "percentage-calculator"]),
]
