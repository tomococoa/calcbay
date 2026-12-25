// Paste into javascript_tool on https://studio.youtube.com/channel/UCYdV0F3TGDf-MhvZkTLsCKA (dashboard, NOT another page).
// Then: window.__run(FROM, TO) starts in the background (indexes into window.__queue); poll [window.__done, window.__log].
// Files come from https://calcbaytools.com/v/<id>.mp4 and meta.json (shorts/upload -> docs/v via build.py).
// The file is fed by setting .files on the upload dialog's <input type=file> (not #file-loader) and dispatching change.
// (2026-12-09: the old HTMLInputElement.click override stopped working.) Use a wide viewport (resize_window 1280x900):
// in a narrow pane the upload button is an icon (#upload-icon) without the text 動画をアップロード.
// Date is applied when the date dialog closes (type, then click #datepicker-trigger again). Time is picked from the 15-min list.
// Daily limit: 10 uploads/24h until the channel is phone-verified ("1日のアップロード数の上限" error -> stop, retry next day).

window.__meta = await (await fetch('https://calcbaytools.com/v/meta.json')).json();
window.__fill = function(id){ const m=window.__meta.find(x=>x.id===id); const boxes=[...document.querySelectorAll('#textbox[contenteditable=true]')].filter(e=>e.offsetParent);
 const put=(el,txt)=>{el.focus(); document.execCommand('selectAll'); document.execCommand('insertText',false,txt); el.dispatchEvent(new Event('input',{bubbles:true}));};
 put(boxes[0], m.title); put(boxes[1], m.description);
 const nk=document.querySelector('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]'); if(nk) nk.click();
 return [boxes.length, boxes[0].innerText, boxes[1].innerText.length, !!nk]; };
if(!window.__origClick){window.__origClick=HTMLInputElement.prototype.click; HTMLInputElement.prototype.click=function(){ if(this.type==='file' && window.__nextFiles){ const dt=new DataTransfer(); window.__nextFiles.forEach(f=>dt.items.add(f)); this.files=dt.files; window.__nextFiles=null; this.dispatchEvent(new Event('change',{bubbles:true})); return;} return window.__origClick.call(this);} }
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function waitFor(fn,ms=40000){const t=Date.now(); while(Date.now()-t<ms){const v=fn(); if(v) return v; await sleep(300);} throw new Error('timeout');}
const vis=e=>e&&e.offsetParent!==null;
const closeAll=async()=>{[...document.querySelectorAll('ytcp-button, button')].filter(e=>vis(e)&&e.textContent.trim()==='閉じる').forEach(b=>b.click()); await sleep(800);};
async function typeInto(inp,txt){inp.focus(); inp.select&&inp.select(); document.execCommand('selectAll'); document.execCommand('insertText',false,txt); inp.dispatchEvent(new Event('input',{bubbles:true})); inp.dispatchEvent(new Event('change',{bubbles:true})); inp.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:13,bubbles:true})); await sleep(500);}
window.__up2 = async function(id,date){
 await closeAll();
 const b=await (await fetch(`https://calcbaytools.com/v/${id}.mp4`)).blob(); const file=new File([b],id+'.mp4',{type:'video/mp4'});
 const up=[...document.querySelectorAll('ytcp-button,button')].find(e=>vis(e)&&e.textContent.trim()==='動画をアップロード') || document.querySelector('#upload-icon'); up.click();
 await waitFor(()=>document.querySelector('ytcp-uploads-dialog'),20000); await sleep(2000);
 const inp=[...document.querySelectorAll('input[type=file]')].find(i=>i.id!=='file-loader'); if(!inp) return {err:'noinput',id};
 const dt=new DataTransfer(); dt.items.add(file); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true}));
 await waitFor(()=>[...document.querySelectorAll('#textbox[contenteditable=true]')].filter(vis).length>=2 && vis(document.querySelector('#next-button')),300000); // 2026-12-25: hidden pane is slow, 90s timed out
 await sleep(1500); const f=window.__fill(id);
 if(!f[1].startsWith(window.__meta.find(x=>x.id===id).title.slice(0,20))) return {err:'title',id};
 for(let i=0;i<3;i++){document.querySelector('#next-button').click(); await sleep(1500);}
 await waitFor(()=>vis(document.querySelector('#second-container-expand-button'))); document.querySelector('#second-container-expand-button').click(); await sleep(1200);
 for(let k=0;k<3 && document.querySelector('#datepicker-trigger').innerText.trim()!==date;k++){
   document.querySelector('#datepicker-trigger').click(); let di; // 2026-12-25: wait for the picker input (was undefined after 800ms)
   for(let j=0;j<20 && !(di=[...document.querySelectorAll('input')].filter(vis).find(e=>/^\d{4}\/\d/.test(e.value)));j++) await sleep(300);
   if(!di) continue; await typeInto(di,date);
   document.querySelector('#datepicker-trigger').click(); await sleep(1200);
 }
 const ti=[...document.querySelectorAll('#time-of-day-container input')].find(vis);
 for(let k=0;k<3 && ti.value!=='8:00';k++){ // 2026-12-10: first pick sometimes left 0:00 (hashtag popup open) -> retry
   ti.click(); ti.focus(); await sleep(1200);
   const it=[...document.querySelectorAll('tp-yt-paper-item')].filter(vis).find(e=>e.textContent.trim()==='8:00'); if(it){it.scrollIntoView(); it.click();} await sleep(1000);
 }
 const d=document.querySelector('#datepicker-trigger').innerText.trim(), t=ti.value;
 if(d!==date||t!=='8:00') return {err:'mismatch',id,d,t};
 document.querySelector('#done-button').click(); await sleep(5000);
 if(/1日のアップロード数の上限/.test(document.body.innerText)) return {err:'daily-limit',id};
 await closeAll();
 return {ok:id,date};
};
// window.__jobs = [[id,'YYYY/MM/DD'], ...]  (fill from shorts/queue.json: status != scheduled)
window.__log=[]; window.__done=false;
window.__run=async function(){for(const [id,date] of window.__jobs){ try{ const r=await window.__up2(id,date); window.__log.push(r); if(r.err) break; }catch(e){ window.__log.push({id,err:e.message}); break; } } window.__done=true;};
