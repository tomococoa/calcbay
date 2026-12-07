window.$=id=>document.getElementById(id);
window.num=id=>{const v=parseFloat(String($(id).value).replace(/,/g,''));return isFinite(v)?v:NaN};
window.money=v=>isFinite(v)?v.toLocaleString('en-US',{style:'currency',currency:'USD'}):'—';
window.fmt=(v,d=2)=>isFinite(v)?v.toLocaleString('en-US',{maximumFractionDigits:d}):'—';
window.bind=(fn)=>{document.querySelectorAll('.calc input,.calc select').forEach(e=>{e.addEventListener('input',fn);e.addEventListener('change',fn)});fn()};