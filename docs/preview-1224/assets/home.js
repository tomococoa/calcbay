(()=>{const f=v=>'$'+Math.round(v).toLocaleString('en-US'),y=v=>v+(v==1?' year':' years'),p=v=>(+v).toFixed(1)+'%';
const M={loan:{k:'Monthly payment',u:'loan-payment-calculator',b:'Open the full loan calculator',s:[['Loan amount',1000,80000,500,25000,f],['Interest rate (APR)',0,30,.1,7.5,p],['Loan term',1,10,1,5,y]],
c:(a,r,n)=>{r/=1200;n*=12;const m=r?a*r/(1-Math.pow(1+r,-n)):a/n;return[money(m),[['Amount borrowed',a],['Interest',m*n-a]]]}},
save:{k:'Balance at the end',u:'compound-interest-calculator',b:'Open the full savings calculator',s:[['Monthly deposit',25,2000,25,200,f],['Yearly return',0,12,.1,4.5,p],['Time',1,40,1,10,y]],
c:(d,r,n)=>{r/=1200;n*=12;const b=r?d*(Math.pow(1+r,n)-1)/r:d*n;return[f(b),[['You put in',d*n],['Interest',b-d*n]]]}},
pay:{k:'Hourly wage',u:'salary-to-hourly',b:'Open the full salary calculator',s:[['Yearly salary',15000,250000,1000,60000,f],['Hours per week',10,60,1,40,v=>v+' hours']],
c:(s,h)=>[money(s/(h*52)),[]]}};
const d=document.querySelector('.demo');if(!d)return;const ins=$('dm-in'),val=$('dm-v'),bar=$('dm-bar'),btn=d.querySelector('.btn');
const go=k=>{const m=M[k];$('dm-k').textContent=m.k;btn.textContent=m.b;btn.href=btn.href.replace(/[^/]+\/$/,m.u+'/');
ins.innerHTML=m.s.map((s,i)=>`<label for="dm${i}">${s[0]}<output for="dm${i}"></output></label><input type="range" id="dm${i}" min="${s[1]}" max="${s[2]}" step="${s[3]}" value="${s[4]}">`).join('');
const r=[...ins.querySelectorAll('input')],o=[...ins.querySelectorAll('output')],run=()=>{const v=r.map(e=>+e.value);v.forEach((x,i)=>{o[i].textContent=m.s[i][5](x);r[i].setAttribute('aria-valuetext',o[i].textContent)});const[a,parts]=m.c(...v);val.textContent=a;const t=parts.reduce((s,q)=>s+q[1],0);
bar.innerHTML=parts.length?`<div class="bar" aria-hidden="true">${parts.map((q,i)=>`<i style="flex:${q[1]/t} 1 0;background:var(--c${i+1})"></i>`).join('')}</div><ul class="key in" style="margin:8px 0 0">${parts.map((q,i)=>`<li><i style="background:var(--c${i+1})"></i>${q[0]} ${f(q[1])}</li>`).join('')}</ul>`:''};
r.forEach(e=>e.addEventListener('input',run));run()};
const tabs=[...d.querySelectorAll('[role=tab]')];tabs.forEach((t,i)=>{t.onclick=()=>{tabs.forEach(x=>{x.setAttribute('aria-selected',x===t);x.tabIndex=x===t?0:-1});go(t.dataset.k)};t.onkeydown=e=>{const s=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(s){const n=tabs[(i+s+tabs.length)%tabs.length];n.focus();n.click()}}});go('loan')})();