// Tanuki Tops – YouTube Studio scheduler. Based on shorts/upload_helper.js (CalcBay Data), but the file comes from
// window.__TTfile made by render.js in the same page (nothing is downloaded).
// 1. Open https://studio.youtube.com/ in the built-in browser, resize_window 1280x900, check the channel is Tanuki Tops.
// 2. Run this file once with javascript_tool (defines the functions). window.__ytChannel() must contain "Tanuki".
// 3. Per video: run `python3 tanuki/spec.py js youtube <id>` output, poll until window.__TTstatus === "done",
//    then  window.__ytLog=[]; window.__ytDone=false; window.__ytUp('YYYY/MM/DD')  (do not await) and poll
//    [window.__ytDone, window.__ytLog] every ~20 s. Result {ok:id,date} or {err:...}.
// Time is fixed at 10:00 JST (= 20:00 New York). Limit: 10 uploads / 24 h until the channel is phone-verified.
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const vis = (e) => e && e.offsetParent !== null;
async function waitFor(fn, ms = 40000) { const t = Date.now(); while (Date.now() - t < ms) { const v = fn(); if (v) return v; await sleep(300); } throw new Error("timeout"); }
const closeAll = async () => { [...document.querySelectorAll("ytcp-button, button")].filter((e) => vis(e) && e.textContent.trim() === "閉じる").forEach((b) => b.click()); await sleep(800); };
async function typeInto(inp, txt) { inp.focus(); inp.select && inp.select(); document.execCommand("selectAll"); document.execCommand("insertText", false, txt);
  inp.dispatchEvent(new Event("input", { bubbles: true })); inp.dispatchEvent(new Event("change", { bubbles: true }));
  inp.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", code: "Enter", keyCode: 13, bubbles: true })); await sleep(500); }
window.__ytChannel = () => { const e = document.querySelector("#entity-name, ytcp-navigation-drawer #channel-title, .channel-title"); return e ? e.innerText.trim() : document.title; };
window.__ytUp = async function (date, TIME = "10:00") {
  window.__ytDone = false; window.__ytLog = window.__ytLog || [];
  const S = window.__TTspec, file = window.__TTfile, id = S && S.id;
  const fin = (r) => { window.__ytLog.push(r); window.__ytDone = true; return r; };
  try {
    if (!file || !S || S.platform !== "youtube") return fin({ err: "no rendered youtube file", id });
    if (!/tanuki/i.test(window.__ytChannel())) return fin({ err: "wrong channel: " + window.__ytChannel(), id });
    await closeAll();
    const up = [...document.querySelectorAll("ytcp-button,button")].find((e) => vis(e) && e.textContent.trim() === "動画をアップロード") || document.querySelector("#upload-icon");
    up.click();
    await waitFor(() => document.querySelector("ytcp-uploads-dialog"), 20000); await sleep(2000);
    const inp = [...document.querySelectorAll("input[type=file]")].find((i) => i.id !== "file-loader"); if (!inp) return fin({ err: "noinput", id });
    const dt = new DataTransfer(); dt.items.add(file); inp.files = dt.files; inp.dispatchEvent(new Event("change", { bubbles: true }));
    await waitFor(() => [...document.querySelectorAll("#textbox[contenteditable=true]")].filter(vis).length >= 2 && vis(document.querySelector("#next-button")), 90000);
    if ([...document.querySelectorAll("*")].some((e) => vis(e) && /1日のアップロード数の上限/.test(e.textContent || "") && e.children.length === 0)) return fin({ err: "daily limit", id });
    await sleep(1500);
    const boxes = [...document.querySelectorAll("#textbox[contenteditable=true]")].filter(vis);
    const put = (el, txt) => { el.focus(); document.execCommand("selectAll"); document.execCommand("insertText", false, txt); el.dispatchEvent(new Event("input", { bubbles: true })); };
    put(boxes[0], S.yt_title); put(boxes[1], S.yt_desc);
    const nk = document.querySelector('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]'); if (nk) nk.click();
    if (!boxes[0].innerText.startsWith(S.yt_title.slice(0, 20))) return fin({ err: "title", id });
    for (let i = 0; i < 3; i++) { document.querySelector("#next-button").click(); await sleep(1500); }
    await waitFor(() => vis(document.querySelector("#second-container-expand-button"))); document.querySelector("#second-container-expand-button").click(); await sleep(1200);
    for (let k = 0; k < 3 && document.querySelector("#datepicker-trigger").innerText.trim() !== date; k++) {
      document.querySelector("#datepicker-trigger").click(); await sleep(800);
      const di = [...document.querySelectorAll("ytcp-date-picker input, tp-yt-paper-dialog input")].filter(vis).find((e) => /\d{4}\/\d/.test(e.value)); await typeInto(di, date);
      document.querySelector("#datepicker-trigger").click(); await sleep(1200);
    }
    const ti = [...document.querySelectorAll("#time-of-day-container input")].find(vis);
    for (let k = 0; k < 3 && ti.value !== TIME; k++) {
      ti.click(); ti.focus(); await sleep(1200);
      const it = [...document.querySelectorAll("tp-yt-paper-item")].filter(vis).find((e) => e.textContent.trim() === TIME); if (it) { it.scrollIntoView(); it.click(); } await sleep(1000);
    }
    const d = document.querySelector("#datepicker-trigger").innerText.trim(), t = ti.value;
    if (d !== date || t !== TIME) return fin({ err: "mismatch", id, d, t });
    document.querySelector("#done-button").click(); await sleep(4000); await closeAll();
    return fin({ ok: id, date });
  } catch (e) { return fin({ err: e.message, id }); }
};
"yt helper ready, channel: " + window.__ytChannel();
