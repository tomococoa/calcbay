"""Charts under each result panel. VIZ[slug] = JS expression that returns HTML (see CHARTS in theme.py for V.*).

V.row('Label') reads a value from the result table, so the chart always matches the numbers shown.
A tool that is missing here simply has no chart. If anything is off (NaN, empty input), the chart hides itself.
"""

_PCT = "v=>fmt(v,2)+'%'"

VIZ = {
    "pace-calculator": "(()=>{const T=k=>{for(const r of document.querySelectorAll('#out tr'))if(r.cells[0].textContent.startsWith(k))return r.cells[1].textContent.split(':').reduce((a,x)=>a*60+(+x),0);return NaN},H=s=>{s=Math.round(s);const h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60,z=n=>String(n).padStart(2,'0');return h?h+':'+z(m)+':'+z(x):m+':'+z(x)};return V.bars('Finish time at this even pace',[['5K',T('5K')],['10K',T('10K')],['Half marathon',T('Half marathon')],['Marathon',T('Marathon')]],H)})()",
    "mortgage-calculator": "V.split('What you pay each month',[['Principal and interest',V.row('Principal')],['Property tax',V.row('Property tax')],['Home insurance',V.row('Home insurance')],['PMI',V.row('PMI')],['HOA',V.row('HOA')]])+V.owe('Loan balance over time',V.row('Loan amount'),num('rate')/1200,num('term')*12)",
    "loan-payment-calculator": "V.split('Where your payments go',[['Amount borrowed',num('p')],['Interest',V.row('Total interest')]])+V.owe('Loan balance over time',num('p'),num('r')/1200,V.row('Number of payments'))",
    "auto-loan-calculator": "V.split('Where your payments go',[['Amount financed',V.row('Amount financed')],['Interest',V.row('Total interest')]])+V.owe('Loan balance over time',V.row('Amount financed'),num('rate')/1200,num('n'))",
    "compound-interest-calculator": "(()=>{const P=num('p'),T=V.row('Total deposits'),n=num('n'),r=Math.pow(1+num('r')/100/n,n/12)-1;return V.split('What the final balance is made of',[['Initial deposit',P],['Monthly contributions',T-P],['Interest',V.row('Interest earned')]])+V.grow('Balance over time',P,r,num('c')||0,Math.round(num('t')*12))})()",
    "simple-interest-calculator": "V.split('What the total is made of',[['Principal',V.row('Principal')],['Interest',V.row('Interest (I)')]])",
    "tip-calculator": "V.split('The bill and the tip',[['Bill',num('b')],['Tip',V.row('Tip')]])",
    "credit-card-payoff-calculator": "(()=>{const B=num('b'),r=num('apr')/1200,P=num('p'),g=Math.round(num('goal')),n=V.big(),run=p=>{const a=[B];while(a[a.length-1]>.005&&a.length<601)a.push(Math.max(0,a[a.length-1]*(1+r)-p));return a};if(!(n>1&&n<=600))return'';const a=run(P),q=g>1&&g<=600?run(r?B*r/(1-Math.pow(1+r,-g))+1e-6:B/g):null,m=Math.max(a.length,q?q.length:0)-1,k=Math.max(1,Math.ceil(m/72)),x=[];for(let i=0;i<m;i+=k)x.push(i);x.push(m);const s=[[money(P)+' a month',x.map(i=>a[i]||0)]];if(q)s.push(['Paid off in '+g+' months',x.map(i=>q[i]||0)]);return V.split('What you pay in total',[['Card balance',B],['Interest',V.row('Total interest')]])+V.lines('Balance month by month',x,s,V.mo)})()",
    "savings-goal-calculator": "(()=>{const h=num('have')||0,d=V.big(),n=V.row('Months');return V.split('How the goal gets paid for',[['Already saved',h],['Monthly savings',d*n],['Interest',V.row('Interest earned')]])+V.grow('Balance over time',h,num('rate')/1200,d,n)})()",
    "sales-tax-calculator": "V.split('What the total is made of',[['Price',V.row('Price before tax')],['Sales tax',V.row('Sales tax')]])",
    "overtime-pay-calculator": "V.split('Where this week\\u2019s pay comes from',[['Regular pay',V.row('Regular pay')],['Overtime pay',V.row('Overtime pay')],['Double-time pay',V.row('Double-time pay')]])",
    "raise-calculator": "V.bars('Yearly salary, before and after',[['Now',num('s')],['After the raise',V.big(),1]])",
    "salary-to-hourly": "V.bars('Gross pay per paycheck',[['Weekly',V.row('Weekly')],['Biweekly',V.row('Biweekly')],['Semi-monthly',V.row('Semi-monthly')],['Monthly',V.row('Monthly')]])",
    "hourly-to-salary": "(()=>{const o=V.row('Overtime pay per week'),w=V.row('Weekly');return o>0?V.split('Where the weekly pay comes from',[['Regular pay',w-o],['Overtime pay',o]]):V.bars('Gross pay per paycheck',[['Weekly',w],['Biweekly',V.row('Biweekly')],['Monthly',V.row('Monthly')]])})()",
    "fuel-cost-calculator": "(()=>{const m=V.row('Total miles'),g=num('mpg'),p=num('ppg');return V.bars('The same trip at other fuel economies',[15,25,35,50].filter(x=>Math.abs(x-g)>2).map(x=>[x+' mpg',m/x*p]).concat([[fmt(g,1)+' mpg (yours)',m/g*p,1]]).sort((a,b)=>b[1]-a[1]))})()",
    "retirement-savings-calculator": "V.split('What the balance is made of',[['Starting balance',V.row('Starting balance')],['Your contributions',V.row('Your contributions')],['Employer match',V.row('Employer match')],['Investment growth',V.row('Investment growth')]],v=>'$'+fmt(v,0))",
    "inflation-calculator": "(()=>{const a=num('amt'),f=+$('from').value,t=+$('to').value,lo=Math.min(f,t),hi=Math.max(f,t),x=[],y=[];if(hi-lo<2)return'';for(let i=lo;i<=hi;i++){x.push(i);y.push(a*CPI[i-Y0]/CPI[f-Y0])}return V.lines('Same buying power, year by year',x,[[money(a)+' in '+f+' dollars',y]],v=>String(v),money)})()",
    "cd-calculator": "(()=>{const P=num('p'),i=V.row('Interest earned'),n=Math.round(num('m'));return V.split('What the final balance is made of',[['Deposit',P],['Interest',i]])+(n>=24?V.grow('Balance over the term',P,Math.pow(1+V.row('APY')/100,1/12)-1,0,n):'')})()",
    "apy-calculator": f"V.bars('Stated rate and what it really pays',[['Interest rate',V.row('Interest rate')],['APY',V.row('APY'),1]],{_PCT})",
    "rent-vs-buy-calculator": "(()=>{const x=[1,3,5,7,10,15,20,30];return V.lines('Net worth from each choice',x,[['Buy',x.map(y=>V.row('Year '+y))],['Rent',x.map(y=>V.row('Year '+y,2))]],v=>'Year '+v)})()",
    "percentage-calculator": "(()=>{const a=num('a1'),b=num('b1');return a>0&&a<100&&b>0?V.split(fmt(a,2)+'% of '+fmt(b,2),[['That share',a*b/100],['The rest',b-a*b/100]],v=>fmt(v,2)):''})()",
    "debt-to-income-calculator": "V.split('Where gross monthly income goes',[['Housing',V.row('Housing payment')],['Other debts',V.row('Other monthly debts')],['Left after debts',V.row('Left after debt payments')]])",
    "break-even-calculator": "(()=>{const F=V.row('Fixed costs'),p=V.row('Price per unit'),v=V.row('Variable cost per unit'),b=V.row('Exact break-even units');if(!(b>0))return'';const m=Math.max(4,Math.ceil(b*2)),k=Math.max(1,Math.ceil(m/60)),x=[];for(let i=0;i<m;i+=k)x.push(i);x.push(m);return V.lines('Sales and total costs by units sold',x,[['Sales',x.map(u=>u*p)],['Total costs',x.map(u=>F+u*v)]],(u,l)=>fmt(u,0)+(l?' units':''))})()",
    "mulch-calculator": "V.bars('Bags to buy for this bed',[['1.5 cu ft bags',Math.ceil(V.row('Cubic feet')/1.5-1e-9)],['2 cu ft bags',Math.ceil(V.row('Cubic feet')/2-1e-9)],['3 cu ft bags',Math.ceil(V.row('Cubic feet')/3-1e-9)]],v=>fmt(v,0))",
    "unit-price-calculator": "(()=>{const r=[...document.querySelectorAll('#out tr')].filter(x=>['Item A (','Item B (','Item C ('].some(k=>x.cells[0].textContent.startsWith(k))).map(x=>[x.cells[0].textContent.slice(0,6),parseFloat(x.cells[1].textContent.split('per')[0].replace(/[^0-9.]/g,''))]),m=Math.min(...r.map(y=>y[1]));return r.length>1?V.bars('Price per unit, side by side',r.map(x=>[x[0],x[1],x[1]===m?1:0]),v=>'$'+v.toFixed(4)):''})()",
    "markup-calculator": "V.split('Where the selling price goes',[['Cost',V.row('Cost')],['Profit',V.row('Profit per item')]])",
    "mileage-reimbursement-calculator": "V.split('What the reimbursement is made of',[['Mileage',V.row('Mileage amount')],['Tolls and parking',V.row('Tolls and parking')]])",
    "discount-calculator": "V.split('What happens to the original price',[['You pay',V.big()],['You save',V.row('You save')]])",
    "ratio-calculator": "(()=>{const a=num('a'),b=num('b');return a>0&&b>0?V.split('Shares of the total',[['A',a],['B',b]],v=>fmt(v,4)):''})()",
    "days-between-dates": "V.split('Weekdays and weekends',[['Weekdays',V.row('Weekdays')],['Weekend days',V.row('Weekend days')]],v=>fmt(v,0)+' days')",
    "time-card-calculator": "(()=>{const a=mins($('a').value);let b=mins($('b').value);if(b<a)b+=1440;return V.day('Your shift on a 24-hour day',a,b)})()",
    "time-clock-software-cost": "V.bars('Monthly list price',[...document.querySelectorAll('#out tr')].slice(0,3).map((r,i)=>[r.cells[0].textContent,parseFloat(r.cells[1].textContent.replace(/[$,]/g,'')),i===0?1:0]))",
    "time-duration-calculator": "(()=>{const a=sec($('a').value)/60;let b=sec($('b').value)/60;const d=$('day').value;if(d==='auto'){if(b<a)b+=1440}else b+=1440*(+d);return b>a?V.day('Where it falls in the day',a,b):''})()",
    "bmi-calculator": "V.range('Where this falls on the adult scale',12,42,[[18.5,'Underweight'],[25,'Healthy weight'],[30,'Overweight'],[42,'Obesity']],V.big())",
    "gpa-calculator": "(()=>{const c=V.row('New cumulative');return c>=0?V.bars('This semester and overall, out of 4.0',[['This semester',V.big()],['Cumulative',c,1]],v=>v.toFixed(2)):''})()",
    "grade-calculator": f"V.bars('Final exam score needed for each grade',['A','B','C','D'].map(g=>[g,Math.max(0,V.row(g+' ('))]),v=>fmt(v,1)+'%')",
    "square-footage-calculator": "V.split('How the area adds up',[1,2,3,4].map(i=>['Area '+i,V.row('Area '+i)]),v=>fmt(v,1))",
    "paint-calculator": "V.split('Wall area',[['To paint',V.row('Paintable')],['Doors and windows',Math.abs(V.row('Doors'))]],v=>fmt(v,0)+' sq ft')",
    "concrete-calculator": "V.bars('Bags needed by bag size',[80,60,40].map(w=>[w+' lb',V.row(w+' lb')]),v=>fmt(v,0))",
    "electricity-cost-calculator": "(()=>{const h=num('hr'),c=V.big()/h;return h>0?V.bars('Monthly cost if it runs',[1,4,8,12,24].filter(x=>x!==h).concat([h]).sort((a,b)=>a-b).map(x=>[fmt(x,1)+' h a day'+(x===h?' (yours)':''),c*x,x===h])):''})()",
}
