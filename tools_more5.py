"""Sixth batch of CalcBay tools (imported by tools.py)."""

_GRADES = [("A+", 4.0), ("A", 4.0), ("A-", 3.7), ("B+", 3.3), ("B", 3.0), ("B-", 2.7), ("C+", 2.3),
           ("C", 2.0), ("C-", 1.7), ("D+", 1.3), ("D", 1.0), ("D-", 0.7), ("F", 0.0)]


def _row(i, grade, credits):
    opts = '<option value="">—</option>' + "".join(
        f'<option value="{p}"{" selected" if g == grade else ""}>{g} ({p:.1f})</option>' for g, p in _GRADES)
    return (f'<div class="row"><div><label for="g{i}">Course {i} grade</label><select id="g{i}">{opts}</select></div>'
            f'<div><label for="c{i}">Course {i} credits</label><input id="c{i}" inputmode="decimal" value="{credits}"></div></div>')


_GPA_FORM = "".join(_row(i, g, c) for i, (g, c) in enumerate(
    [("A", "3"), ("B+", "4"), ("A-", "3"), ("B", "3"), ("", ""), ("", "")], start=1)) + """
<div class="row"><div><label for="pg">Current cumulative GPA (optional)</label><input id="pg" inputmode="decimal" value="3.2"></div>
<div><label for="pc">Credits already earned (optional)</label><input id="pc" inputmode="decimal" value="30"></div></div>"""

MORE5 = [
# ---------------------------------------------------------------- GPA
dict(slug="gpa-calculator", name="GPA Calculator", cat="school",
 short="Semester and cumulative GPA from letter grades and credits.",
 title="GPA Calculator – Semester and Cumulative GPA (4.0 Scale)",
 desc="Calculate your semester GPA from letter grades and credit hours on a 4.0 scale, then combine it with your current GPA to see your new cumulative GPA.",
 h1="GPA Calculator",
 lead="Pick a letter grade and enter the credit hours for each course. Add your current GPA and credits to see the new cumulative GPA.",
 form=_GPA_FORM,
 js="""bind(()=>{let q=0,c=0,n=0;
for(let i=1;i<=6;i++){const g=$('g'+i).value,cr=num('c'+i);if(g===''||!(cr>0))continue;q+=(+g)*cr;c+=cr;n++}
if(!(c>0)){$('out').innerHTML='<div>Choose a grade and enter credits for at least one course.</div>';return}
const gpa=q/c,pg=num('pg'),pc=num('pc');let cum='';
if(pg>=0&&pc>0){cum=`<tr><td>New cumulative GPA (${fmt(pc+c,1)} credits)</td><td><b>${fmt(Math.floor(((pg*pc+q)/(pc+c))*100+1e-9)/100,2)}</b></td></tr>`}
$('out').innerHTML=`<div>Semester GPA</div><div class="big">${(Math.floor(gpa*100+1e-9)/100).toFixed(2)}</div><table>
<tr><td>Courses counted</td><td>${n}</td></tr>
<tr><td>Credit hours</td><td>${fmt(c,1)}</td></tr>
<tr><td>Grade points earned</td><td>${fmt(q,2)}</td></tr>${cum}</table>
<p>GPA shown truncated to two decimals. Check your school's own scale and rounding rules.</p>`})""",
 content="""<h2>How GPA is calculated</h2>
<p>A grade point average is a credit-weighted average. Each letter grade is turned into grade points, the points are multiplied by the course's credit hours, and the total is divided by the total credit hours:</p>
<p><code>GPA = Σ (grade points × credits) ÷ Σ credits</code></p>
<p>This calculator uses the 4.0 scale that many U.S. colleges and high schools follow: A = 4.0, A− = 3.7, B+ = 3.3, B = 3.0, B− = 2.7, C+ = 2.3, C = 2.0, C− = 1.7, D+ = 1.3, D = 1.0, D− = 0.7 and F = 0. An A+ counts as 4.0 here; some schools give it 4.3 instead.</p>
<h3>Worked example</h3><p>Suppose a semester has four courses:</p>
<table><tr><th>Course</th><th>Grade</th><th>Credits</th><th>Grade points × credits</th></tr>
<tr><td>Course 1</td><td>A (4.0)</td><td>3</td><td>12.0</td></tr>
<tr><td>Course 2</td><td>B+ (3.3)</td><td>4</td><td>13.2</td></tr>
<tr><td>Course 3</td><td>A− (3.7)</td><td>3</td><td>11.1</td></tr>
<tr><td>Course 4</td><td>B (3.0)</td><td>3</td><td>9.0</td></tr></table>
<p>The total is 45.3 grade points over 13 credits, so the semester GPA is 45.3 ÷ 13 = <b>3.48</b>. Notice that the four-credit B+ pulls the average more than a three-credit course would.</p>
<h3>Cumulative GPA</h3><p>To combine a new semester with earlier work, multiply your current GPA by the credits it covers to get your earned grade points, add the new semester's points, and divide by all credits. A student with a 3.2 GPA over 30 credits has 96 grade points. Adding the semester above gives (96 + 45.3) ÷ 43 = <b>3.28</b>. A new term moves the cumulative GPA less and less as total credits grow.</p>
<h3>Things that vary by school</h3><ul><li><b>Plus and minus values.</b> Some schools do not use minus grades, or give an A+ 4.3 points.</li><li><b>Pass/fail and withdrawals.</b> Courses graded pass/fail or W usually earn credit but no grade points, so leave them out here.</li><li><b>Repeated courses.</b> Many colleges replace or average the first attempt; follow your school's policy.</li><li><b>Weighted high school GPA.</b> Honors, AP or IB classes may add 0.5 or 1.0 point. This calculator shows the unweighted average.</li><li><b>Rounding.</b> Transcripts often truncate rather than round, so this page truncates to two decimals.</li></ul>
<h3>Tip</h3><p>To see how much a single class matters, change one grade and watch the result. In the example, dropping the A− to a B− lowers the semester GPA from 3.48 to 3.25.</p>""",
 faq=[("How do I calculate my GPA?", "Multiply each course's grade points by its credit hours, add the results, and divide by the total credit hours."),
      ("Do credit hours change my GPA?", "Yes. A grade in a 4-credit course counts more than the same grade in a 1- or 3-credit course because GPA is weighted by credits."),
      ("What GPA is a B+ average?", "On the common 4.0 scale a B+ is worth 3.3 grade points, so a straight B+ record gives a 3.3 GPA."),
      ("Is this a weighted or unweighted GPA?", "Unweighted. It uses the standard 4.0 scale without extra points for honors or AP classes.")],
 related=["grade-calculator", "percentage-calculator", "fraction-calculator"]),

# ---------------------------------------------------------------- final grade needed
dict(slug="grade-calculator", name="Final Grade Calculator", cat="school",
 short="Score you need on the final exam to reach a target grade.",
 title="Final Grade Calculator – What Do I Need on My Final?",
 desc="Find the score you need on your final exam to reach a target course grade, based on your current grade and the final exam's weight.",
 h1="Final Grade Calculator",
 lead="Enter your current grade, how much the final exam is worth and the course grade you want. The calculator shows the score you need on the final.",
 form="""<div class="row"><div><label for="cur">Current grade (%)</label><input id="cur" inputmode="decimal" value="84"></div>
<div><label for="w">Final exam weight (% of course grade)</label><input id="w" inputmode="decimal" value="25"></div></div>
<div class="row"><div><label for="t">Target course grade (%)</label><input id="t" inputmode="decimal" value="85"></div>
<div><label for="f">If I score this on the final (%)</label><input id="f" inputmode="decimal" value="72"></div></div>""",
 js="""bind(()=>{const cur=num('cur'),w=num('w')/100,t=num('t'),f=num('f');
if(!(w>0&&w<=1)||!isFinite(cur)||!isFinite(t)){$('out').innerHTML='<div>Enter a current grade, a target and a final weight between 0 and 100.</div>';return}
const need=x=>(x-cur*(1-w))/w,n=need(t);
const say=v=>v>100?fmt(v,1)+'% (above 100%, not reachable without extra credit)':v<=0?'0% (already secured)':fmt(v,1)+'%';
const rows=[[90,'A (90%)'],[80,'B (80%)'],[70,'C (70%)'],[60,'D (60%)']].map(([x,l])=>`<tr><td>${l}</td><td>${say(need(x))}</td></tr>`).join('');
$('out').innerHTML=`<div>Score needed on the final for ${fmt(t,2)}%</div><div class="big">${n>100||n<=0?say(n):fmt(n,1)+'%'}</div><table>
${rows}
<tr><td>Course grade if you score ${fmt(f,1)}% on the final</td><td>${isFinite(f)?fmt(cur*(1-w)+f*w,2)+'%':'—'}</td></tr></table>
<p>Letter cutoffs above use a common 90/80/70/60 scale. Your syllabus may differ.</p>`})""",
 content="""<h2>The formula for the final exam score you need</h2>
<p>When the final exam is worth a fixed share of the course, your course grade is a weighted average of everything before the final and the final itself:</p>
<p><code>course grade = current grade × (1 − w) + final score × w</code></p>
<p>Here <code>w</code> is the final's weight as a decimal (25% = 0.25). Solving for the final score gives:</p>
<p><code>final needed = (target − current × (1 − w)) ÷ w</code></p>
<h3>Worked example</h3><p>You have an 84% going into the final, the final counts for 25% of the course, and you want at least an 85%. The work before the final contributes 84 × 0.75 = 63 points, so the final has to supply 85 − 63 = 22 points. Dividing by 0.25 gives a required score of <b>88%</b>.</p>
<p>With the same numbers, keeping a B (80%) only needs 68% on the final, and a C (70%) needs 28%. An A (90%) would need 108%, which is not possible without extra credit. If you score 72% on the final, your course grade becomes 84 × 0.75 + 72 × 0.25 = <b>81%</b>.</p>
<h3>Why the weight matters so much</h3><p>A heavy final gives you more room to move your grade in either direction. If the final above were worth 40% instead of 25%, reaching 85% would need (85 − 84 × 0.6) ÷ 0.4 = 86.5%, which is easier, but a bad exam would also pull the grade down further.</p>
<h3>Assumptions</h3><ul><li>"Current grade" means your weighted grade on everything except the final, as shown in most online gradebooks.</li><li>All remaining work is the final. If other assignments are still ungraded, the result is only an estimate.</li><li>Letter cutoffs of 90/80/70/60 are common in the U.S., but many courses use plus/minus grades or curves. Check your syllabus.</li><li>A result of 0% or below means you have already secured the target as long as the final is counted; a result above 100% means the target cannot be reached through the final alone.</li></ul>
<h3>Tips</h3><p>Run the calculator for two or three targets to decide where to spend study time. If the gap between a B and an A needs a score you have rarely reached, studying to protect the B may be the better use of time. Once you know your final, use the <a href="../gpa-calculator/">GPA calculator</a> to see how the course affects your GPA.</p>""",
 faq=[("How do I calculate what I need on my final?", "Subtract current grade × (1 − final weight) from your target grade, then divide by the final weight as a decimal."),
      ("What if the calculator says I need more than 100%?", "The target cannot be reached through the final exam alone. Ask your instructor about extra credit or set a lower target."),
      ("What does a negative or zero result mean?", "You will reach the target even with a zero on the final, assuming the final is the only remaining graded work."),
      ("Where do I find my current grade?", "Use the weighted course average shown in your school's online gradebook before the final, or compute it from your syllabus weights.")],
 related=["gpa-calculator", "percentage-calculator", "fraction-calculator"]),
]
