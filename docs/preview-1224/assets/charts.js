// Charts for result panels. They read the numbers the calculator already shows, so chart and table always agree.
(()=>{const C=['var(--c1)','var(--c2)','var(--c3)','var(--c4)','var(--c5)'];
const val=s=>{const m=String(s).replace(/[,$]/g,'').replace(/[−–]/,'-').match(/-?\d+(\.\d+)?/);return m?parseFloat(m[0]):NaN};
const V=window.V={};
V.row=(k,col=1)=>{for(const r of document.querySelectorAll('#out tr'))if(r.cells[0].textContent.trim().startsWith(k))return val(r.cells[col].textContent);return NaN};
V.big=()=>{const b=document.querySelector('#out .big');return b?val(b.textContent):NaN};
const short=v=>{const a=Math.abs(v);return'$'+(a>=1e6?+(v/1e6).toFixed(a>=1e7?0:1)+'M':a>=1e4?Math.round(v/1e3)+'K':fmt(v,0))};
const whole=v=>'$'+fmt(v,0);
// Parts of one total: stacked bar plus a legend that carries every value.
V.split=(title,parts,f=money)=>{parts=parts.map((p,i)=>[...p,C[i]]).filter(p=>p[1]>0);const s=parts.reduce((a,p)=>a+p[1],0);if(!(s>0)||parts.length<2)return'';
return`<figure><figcaption>${title}</figcaption><div class="bar" aria-hidden="true">${parts.map(p=>`<i style="flex:${p[1]/s} 1 0;background:${p[2]}" title="${p[0]}: ${f(p[1])}"></i>`).join('')}</div><ul class="key">${parts.map(p=>`<li><i style="background:${p[2]}"></i>${p[0]}<b>${f(p[1])}</b><small>${fmt(p[1]/s*100,1)}%</small></li>`).join('')}</ul></figure>`};
V.bars=(title,rows,f=money)=>{const m=Math.max(...rows.map(r=>r[1]));if(!(m>0))return'';return`<figure><figcaption>${title}</figcaption><div class="hb">${rows.map(r=>`<span>${r[0]}</span><span><i class="${r[2]?'on':''}" style="width:${Math.max(0,r[1]/m*100)}%"></i></span><b>${f(r[1])}</b>`).join('')}</div></figure>`};
V.day=(title,a,b)=>{const p=v=>v/14.4,seg=b>=1440?[[a,1440],[0,b-1440]]:[[a,b]];return b-a>1440?'':`<figure><figcaption>${title}</figcaption><div class="day" aria-hidden="true">${seg.map(s=>`<i style="left:${p(s[0])}%;width:${p(s[1]-s[0])}%"></i>`).join('')}</div><div class="ticks" aria-hidden="true"><span>12 AM</span><span>6 AM</span><span>12 PM</span><span>6 PM</span><span>12 AM</span></div></figure>`};
V.range=(title,lo,hi,bands,v)=>{const x=Math.min(hi,Math.max(lo,v));let p=lo;const on=bands.findIndex(b=>v<b[0]),k=on<0?bands.length-1:on;return`<figure><figcaption>${title}</figcaption><div class="rng" aria-hidden="true">${bands.map((b,i)=>{const w=(b[0]-p)/(hi-lo);p=b[0];return`<i class="${i===k?'on':''}" style="flex:${w} 1 0"></i>`}).join('')}<u style="left:${(x-lo)/(hi-lo)*100}%">${fmt(v,1)}</u></div><div class="ticks">${bands.slice(0,-1).map(b=>`<span style="left:${(b[0]-lo)/(hi-lo)*100}%">${b[0]}</span>`).join('')}</div><p>${bands[k][1]}: ${k?bands[k-1][0]+(k<bands.length-1?' to under ':' and above'):'under '}${k<bands.length-1?bands[k][0]:''}</p></figure>`};
// Lines over time. series: [name, values]; xs: matching x values; xl: how to write an x value.
let live=[];
V.lines=(title,xs,series,xl,f=whole)=>{if(series.some(s=>s[1].some(v=>!(v>=0))))return'';const id='pl'+live.length;live.push([id,xs,series,xl,f]);return`<figure><figcaption>${title}</figcaption>${series.length>1?`<ul class="key in">${series.map((s,i)=>`<li><i style="background:${C[i]}"></i>${s[0]}</li>`).join('')}</ul>`:''}<div class="plot" id="${id}"></div></figure>`};
const nice=m=>{const e=Math.pow(10,Math.floor(Math.log10(m))),r=m/e;return(r<=1?1:r<=2?2:r<=2.5?2.5:r<=5?5:10)*e};
const draw=([id,xs,series,xl,f])=>{const el=$(id);if(!el)return;const W=Math.max(260,el.clientWidth||500),H=200,l=54,r=14,t=10,b=26,all=series.flatMap(s=>s[1]),max=Math.max(...all),step=nice(max/3.2),top=Math.ceil(max/step-1e-9)*step,x0=xs[0],x1=xs[xs.length-1];
const X=v=>l+(v-x0)/(x1-x0)*(W-l-r),Y=v=>t+(1-v/top)*(H-t-b);let g='';for(let v=0;v<=top+1e-6;v+=step)g+=`<line x1="${l}" x2="${W-r}" y1="${Y(v)}" y2="${Y(v)}" stroke="#dde7ea"/><text x="${l-8}" y="${Y(v)+4}" text-anchor="end">${short(v)}</text>`;
const n=Math.min(5,Math.max(1,Math.floor(W/90))),span=x1-x0,xs2=[];const st=Math.max(1,Math.round(nice(span/n)));for(let v=x0;v<=x1+1e-6;v+=st)xs2.push(v);
g+=xs2.map((v,i)=>`<text x="${X(v)}" y="${H-6}" text-anchor="${i===0?'start':X(v)>W-r-22?'end':'middle'}">${xl(v)}</text>`).join('');
const path=a=>a.map((v,i)=>(i?'L':'M')+X(xs[i]).toFixed(1)+' '+Y(v).toFixed(1)).join('');
series.forEach((s,i)=>{if(series.length===1||i===0)g+=`<path d="${path(s[1])}L${X(x1)} ${Y(0)}L${X(x0)} ${Y(0)}Z" fill="${C[i]}" opacity=".1"/>`});
series.forEach((s,i)=>{g+=`<path d="${path(s[1])}" fill="none" stroke="${C[i]}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="${X(x1)}" cy="${Y(s[1][s[1].length-1])}" r="4.5" fill="${C[i]}" stroke="#f8fbfb" stroke-width="2"/>`});
el.innerHTML=`<svg viewBox="0 0 ${W} ${H}" height="${H}" role="img" aria-label="${series.map(s=>s[0]+' from '+f(s[1][0])+' to '+f(s[1][s[1].length-1])).join('; ')}">${g}<g class="cur"></g></svg><div class="tip" hidden></div>`;
const svg=el.firstChild,tip=el.lastChild,cur=svg.querySelector('.cur');
svg.onpointermove=e=>{const k=svg.getBoundingClientRect(),px=(e.clientX-k.left)/k.width*W;let j=0,d=1e9;xs.forEach((x,i)=>{const q=Math.abs(X(x)-px);if(q<d){d=q;j=i}});
cur.innerHTML=`<line x1="${X(xs[j])}" x2="${X(xs[j])}" y1="${t}" y2="${H-b}" stroke="#4d6572"/>`+series.map((s,i)=>`<circle cx="${X(xs[j])}" cy="${Y(s[1][j])}" r="4.5" fill="${C[i]}" stroke="#fff" stroke-width="2"/>`).join('');
tip.hidden=false;tip.innerHTML=xl(xs[j],1)+'<br>'+series.map(s=>s[0]+' <b>'+f(s[1][j])+'</b>').join('<br>');const w=tip.offsetWidth,c=X(xs[j])/W*k.width;tip.style.left=Math.max(0,Math.min(k.width-w,c>k.width/2?c-w-12:c+12))+'px'};
svg.onpointerleave=()=>{cur.innerHTML='';tip.hidden=true}};
V.yr=(v,long)=>long?(v<1?fmt(v*12,0)+' months':'Year '+fmt(v,1)):v===0?'Now':fmt(v,1)+' yr';
V.mo=(v,long)=>long?'Month '+v:v===0?'Now':v+' mo';
const pick=(n)=>{const k=Math.max(1,Math.ceil(n/72)),a=[];for(let i=0;i<n;i+=k)a.push(i);a.push(n);return a};
// Balance left on a fixed-rate loan. r = monthly rate.
V.owe=(title,L,r,n)=>{if(!(L>0&&n>1&&n<=600))return'';const p=r?L*r/(1-Math.pow(1+r,-n)):L/n,a=[L];for(let i=1;i<=n;i++)a.push(Math.max(0,a[i-1]*(1+r)-p));const m=pick(n);return n>=24?V.lines(title,m.map(i=>i/12),[['Balance',m.map(i=>a[i])]],V.yr):V.lines(title,m,[['Balance',m.map(i=>a[i])]],V.mo)};
// Savings with a deposit at the end of every month. r = monthly rate.
V.grow=(title,P,r,D,n)=>{if(!(n>1&&n<=1200))return'';const a=[P],d=[P];for(let i=1;i<=n;i++){a.push(a[i-1]*(1+r)+D);d.push(P+D*i)}const m=pick(n);return V.lines(title,m.map(i=>i/12),[['Balance',m.map(i=>a[i])],['Money you put in',m.map(i=>d[i])]],V.yr)};
window.viz=fn=>{const el=$('viz');const run=()=>{live=[];let h='';try{h=fn()||''}catch(e){}el.innerHTML=/NaN|Infinity/.test(h)?'':h;if(el.innerHTML)live.forEach(draw)};afterCalc(run);let w=innerWidth;addEventListener('resize',()=>{if(innerWidth!==w){w=innerWidth;live.forEach(draw)}});if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>live.forEach(draw))};
})();