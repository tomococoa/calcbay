// Tanuki Tops – in-browser Short renderer (1080x1920, ~19 s, "guess the #1" countdown with the tanuki mascot).
// Use: python3 tanuki/spec.py js tiktok|youtube  -> prints this file with __SPEC__ filled in; run it with javascript_tool
// on the TikTok Studio upload page or the YouTube Studio dashboard. It returns at once and renders in the background:
// poll  [window.__TTstatus, window.__TTfile && window.__TTfile.size, window.__TTaudio]  every ~10 s until status is "done".
// Result: window.__TTfile (File, mp4 if the browser can record mp4, else webm).
// spec.audio=true (YouTube) mixes in music generated here with WebAudio (no third-party audio).
// spec.audio=false (TikTok) is silent; music is added from TikTok's own commercial library in the editor.
// Keep the tab in front while it records (background tabs throttle timers and the video stutters).
// Drawing is original shapes, plus real photos from Wikimedia Commons where spec.photos has one (PD/CC0/CC BY only,
// see photos/credits.json and OPERATIONS.md). Each photo shows its credit on screen; the description lists them all.
// No AI people, no flags.
(function (S) {
  const W = 1080, H = 1920;
  const T_Q = 2.0, T_ROW = 1.05, T_TOP = 1.9, T_HOLD = 2.6, T_END = 3.2;
  const reveal = [];             // reveal[k] = time rank (10-k) appears; k=0 -> #10
  let t0 = T_Q;
  for (let k = 0; k < 10; k++) { reveal.push(t0); t0 += (10 - k) <= 3 ? T_TOP : T_ROW; }
  const T_ENDSTART = reveal[9] + T_HOLD, DUR = T_ENDSTART + T_END;
  const C = { BG1: "#163d2e", BG2: "#0a1c15", ACC: "#ffb703", CREAM: "#fff3d6", INK: "#1d140d", MUTED: "#9fb8ab",
    SLOT: "rgba(0,0,0,0.42)", ROW: "rgba(10,26,20,0.80)", GOLD: "#ffb703", SILVER: "#d5dde2", BRONZE: "#e39b5f" };
  const FF = '"Segoe UI","Inter","Helvetica Neue",Arial,sans-serif';
  const ease = (v) => { v = Math.max(0, Math.min(1, v)); return 1 - Math.pow(1 - v, 3); };
  const pop = (v) => { v = Math.max(0, Math.min(1, v)); const c = 1.7; return 1 + (c + 1) * Math.pow(v - 1, 3) + c * Math.pow(v - 1, 2); };

  function font(x, w, s) { x.font = w + " " + s + "px " + FF; }
  function fitSize(x, str, w, size, maxW, min) { for (let s = size; s >= (min || 20); s -= 2) { font(x, w, s); if (x.measureText(str).width <= maxW) return s; } return min || 20; }
  function wrap(x, str, w, size, maxW) {
    font(x, w, size); const out = []; let cur = "";
    for (const word of str.split(" ")) { const t = cur ? cur + " " + word : word; if (x.measureText(t).width <= maxW) cur = t; else { if (cur) out.push(cur); cur = word; } }
    if (cur) out.push(cur); return out;
  }
  function txt(x, s, px, py, w, size, col, align, maxW) {
    font(x, w, size); x.fillStyle = col; x.textAlign = align || "left"; x.textBaseline = "middle";
    if (maxW) x.fillText(s, px, py, maxW); else x.fillText(s, px, py);
  }
  function rr(x, a, b, w, h, r, fill) { x.beginPath(); x.roundRect(a, b, w, h, r); x.fillStyle = fill; x.fill(); }
  function ell(x, cx, cy, rx, ry, fill, rot) { x.beginPath(); x.ellipse(cx, cy, rx, ry, rot || 0, 0, Math.PI * 2); x.fillStyle = fill; x.fill(); }

  // ---------- photos ----------
  const PH = S.photos || {}, CR = S.credits || {}, IMG = {};
  function cover(x, im, a, z) {  // draw im covering the frame, slight zoom z (Ken Burns)
    const sc = Math.max(W / im.width, H / im.height) * (1 + z), w = im.width * sc, h = im.height * sc;
    x.globalAlpha = a; x.drawImage(im, (W - w) / 2, (H - h) / 2, w, h); x.globalAlpha = 1;
  }
  function shade(x, top, mid, bot) {
    const g = x.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, "rgba(4,12,9," + top + ")"); g.addColorStop(0.5, "rgba(4,12,9," + mid + ")"); g.addColorStop(1, "rgba(4,12,9," + bot + ")");
    x.fillStyle = g; x.fillRect(0, 0, W, H);
  }
  function credit(x, name) { if (CR[name]) txt(x, "Photo (" + name + "): " + CR[name], W - 30, H - 40, 500, 24, "rgba(255,255,255,0.75)", "right", W - 60); }
  // photo of the latest revealed country (null when it has none) and of the one before it, for a cross-fade
  function photoAt(t) {
    let k = -1; while (k < 9 && reveal[k + 1] <= t) k++;
    const nm = (j) => (j >= 0 && IMG[S.rows[9 - j][1]] ? S.rows[9 - j][1] : null);
    return [nm(k - 1), nm(k), k >= 0 ? reveal[k] : 0];
  }
  const HOOK = [3, 2, 4, 5, 6, 7, 8, 9, 10].map((r) => S.rows[r - 1][1]).find((n) => PH[n]);  // never #1: no spoiler

  // ---------- mascot: an original cartoon tanuki drawn with shapes ----------
  function tanuki(x, cx, cy, s, mood, t) {
    x.save(); x.translate(cx, cy + Math.sin(t * 5) * 6 * s); x.scale(s, s);
    const BR = "#8a5a32", BR2 = "#a06a3c", DK = "#3a291d", CR = "#f6e2c3";
    // tail
    x.save(); x.translate(70, 70); x.rotate(-0.5 + Math.sin(t * 4) * 0.12);
    ell(x, 40, 0, 52, 26, BR); ell(x, 22, 0, 7, 25, DK); ell(x, 50, 0, 7, 22, DK); ell(x, 82, 0, 12, 16, DK); x.restore();
    // body + belly + feet
    ell(x, 0, 70, 78, 74, BR); ell(x, 0, 84, 46, 50, CR);
    ell(x, -40, 140, 26, 13, DK); ell(x, 40, 140, 26, 13, DK);
    // arms
    const wave = mood === "wow" ? -0.9 : mood === "happy" ? -0.4 + Math.sin(t * 8) * 0.25 : 0.2;
    x.save(); x.translate(-62, 50); x.rotate(0.5); ell(x, 0, 18, 15, 30, BR2); x.restore();
    x.save(); x.translate(62, 50); x.rotate(wave); ell(x, 0, 18, 15, 30, BR2); x.restore();
    // ears
    for (const sg of [-1, 1]) {
      x.beginPath(); x.moveTo(sg * 30, -95); x.lineTo(sg * 80, -120); x.lineTo(sg * 70, -55); x.closePath(); x.fillStyle = DK; x.fill();
      x.beginPath(); x.moveTo(sg * 42, -90); x.lineTo(sg * 72, -106); x.lineTo(sg * 66, -66); x.closePath(); x.fillStyle = "#c98f5c"; x.fill();
    }
    // head
    ell(x, 0, -40, 84, 72, BR2); ell(x, 0, -6, 58, 40, CR);
    // eye mask
    ell(x, -32, -44, 30, 21, DK, 0.35); ell(x, 32, -44, 30, 21, DK, -0.35);
    // eyes
    if (mood === "happy") {
      x.strokeStyle = "#fff"; x.lineWidth = 6; x.lineCap = "round";
      for (const sg of [-1, 1]) { x.beginPath(); x.arc(sg * 32, -40, 11, Math.PI * 1.1, Math.PI * 1.9); x.stroke(); }
    } else {
      const r = mood === "wow" ? 14 : 11, lx = mood === "think" ? 4 : 0, ly = mood === "think" ? -4 : 0;
      for (const sg of [-1, 1]) { ell(x, sg * 32, -44, r, r, "#fff"); ell(x, sg * 32 + lx, -44 + ly, r * 0.55, r * 0.55, "#111"); ell(x, sg * 32 + lx + 3, -48 + ly, 2.5, 2.5, "#fff"); }
    }
    // nose, mouth, cheeks
    ell(x, 0, -18, 12, 8, "#1a1a1a");
    x.strokeStyle = "#1a1a1a"; x.lineWidth = 4; x.lineCap = "round";
    if (mood === "wow") ell(x, 0, 6, 11, 14, "#5a2318");
    else if (mood === "think") { x.beginPath(); x.moveTo(-10, 6); x.lineTo(12, 2); x.stroke(); }
    else { x.beginPath(); x.arc(-9, -4, 9, 0.1 * Math.PI, 0.9 * Math.PI); x.stroke(); x.beginPath(); x.arc(9, -4, 9, 0.1 * Math.PI, 0.9 * Math.PI); x.stroke(); }
    ell(x, -50, -8, 11, 7, "rgba(255,120,120,0.45)"); ell(x, 50, -8, 11, 7, "rgba(255,120,120,0.45)");
    x.restore();
  }
  function bubble(x, bx, by, bw, bh, str, size) {
    rr(x, bx, by, bw, bh, 30, C.CREAM);
    x.beginPath(); x.moveTo(bx + 6, by + bh * 0.55); x.lineTo(bx - 34, by + bh * 0.75); x.lineTo(bx + 30, by + bh * 0.8); x.closePath(); x.fillStyle = C.CREAM; x.fill();
    const s = fitSize(x, str, 800, size, bw - 50, 26); txt(x, str, bx + bw / 2, by + bh / 2 + 2, 800, s, C.INK, "center");
  }

  // ---------- one frame at time t (seconds) ----------
  function draw(x, t) {
    const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, C.BG1); g.addColorStop(1, C.BG2); x.fillStyle = g; x.fillRect(0, 0, W, H);
    let shown = null;
    if (t < T_Q && HOOK && IMG[HOOK]) { cover(x, IMG[HOOK], 1, 0.02 + t * 0.03); shade(x, 0.55, 0.35, 0.75); shown = HOOK; }
    else if (t >= T_Q) {
      const [prev, cur, at] = photoAt(t), a = ease((t - at) / 0.4);
      if (prev && (!cur || a < 1)) cover(x, IMG[prev], cur ? 1 : 1 - a, 0.06);
      if (cur) cover(x, IMG[cur], a, Math.min(0.08, (t - at) * 0.03));
      if (cur || (prev && a < 1)) { shade(x, 0.72, 0.42, 0.78); shown = cur || prev; }
    }
    if (!shown) {  // soft dots pattern
      x.fillStyle = "rgba(255,255,255,0.035)";
      for (let i = 0; i < 9; i++) for (let j = 0; j < 15; j++) { x.beginPath(); x.arc(60 + i * 120 + (j % 2) * 60, 60 + j * 130, 6, 0, 7); x.fill(); }
    }
    if (shown && t < T_ENDSTART) credit(x, shown);
    // brand pill
    rr(x, 60, 150, 290, 64, 32, C.ACC); txt(x, "TANUKI TOPS", 205, 183, 900, 34, C.INK, "center");
    txt(x, "TOP 10", 372, 183, 800, 34, C.CREAM, "left");

    if (t < T_Q) {  // ---- hook ----
      // fully readable from the very first frame (a fade-in loses the swipe decision)
      const sc = 1 + 0.04 * (1 - ease(t / 0.3));
      x.save(); x.translate(W / 2, 600); x.scale(sc, sc); x.translate(-W / 2, -600);
      const lines = wrap(x, S.q, 900, 96, 960); let y = 600 - (lines.length - 1) * 56;
      x.shadowColor = "rgba(0,0,0,0.6)"; x.shadowBlur = 18;
      for (const l of lines) { txt(x, l, W / 2, y, 900, 96, "#ffffff", "center"); y += 114; }
      txt(x, "Guess #1 before it shows up!", W / 2, y + 40, 800, 52, C.ACC, "center");
      x.shadowBlur = 0; x.restore();
      tanuki(x, W / 2, 1180, 1.7, "think", t);
      return;
    }
    // ---- countdown list ----
    const tl = wrap(x, S.title, 900, 66, 960).slice(0, 2); let ty = 275;
    for (const l of tl) { txt(x, l, 60, ty, 900, fitSize(x, l, 900, 66, 960, 40), "#ffffff"); ty += 74; }
    txt(x, S.sub + " · " + S.year, 60, ty + 4, 600, 34, C.MUTED, "left", 960);
    const Y0 = ty + 52, RH = 90, XL = 50, XR = 920;
    for (let rank = 1; rank <= 10; rank++) {
      const y = Y0 + (rank - 1) * RH, k = 10 - rank, rt = reveal[k], on = t >= rt;
      if (!on) {
        rr(x, XL, y + 6, XR - XL, RH - 12, 20, C.SLOT);
        txt(x, String(rank), XL + 44, y + RH / 2, 900, 38, "rgba(255,255,255,0.45)", "center");
        txt(x, "?", XL + 130, y + RH / 2, 900, 40, "rgba(255,255,255,0.35)", "left");
        continue;
      }
      const a = ease((t - rt) / 0.35), sl = (1 - a) * 140, top3 = rank <= 3;
      const sc = top3 ? pop((t - rt) / 0.45) : 1;
      x.save(); x.globalAlpha = Math.max(0.05, a);
      x.translate((XL + XR) / 2 + sl, y + RH / 2); x.scale(sc, sc); x.translate(-(XL + XR) / 2, -(y + RH / 2));
      const fill = rank === 1 ? C.GOLD : top3 ? "rgba(255,243,214,0.92)" : C.ROW;
      const ink = top3 ? C.INK : "#ffffff";
      rr(x, XL, y + 6, XR - XL, RH - 12, 20, fill);
      const medal = rank === 1 ? "#ffffff" : rank === 2 ? C.SILVER : rank === 3 ? C.BRONZE : "rgba(255,255,255,0.18)";
      ell(x, XL + 44, y + RH / 2, 28, 28, medal);
      txt(x, String(rank), XL + 44, y + RH / 2 + 1, 900, 34, rank <= 3 ? C.INK : "#ffffff", "center");
      const val = S.rows[rank - 1][2], name = S.rows[rank - 1][1];
      const vs = fitSize(x, val, 900, 42, 300, 26); font(x, 900, vs); const vw = x.measureText(val).width;
      txt(x, val, XR - 26, y + RH / 2 + 1, 900, vs, top3 ? C.INK : C.ACC, "right");
      const ns = fitSize(x, name, 800, 42, XR - 26 - vw - 30 - (XL + 90), 24);
      txt(x, name, XL + 90, y + RH / 2 + 1, 800, ns, ink, "left");
      x.restore();
      if (rank === 1) {  // glow ring + sparkles on #1
        const gk = Math.max(0, 1 - (t - rt) / 1.4);
        if (gk > 0) { x.strokeStyle = "rgba(255,183,3," + gk + ")"; x.lineWidth = 8; x.beginPath(); x.roundRect(XL - 10, y - 2, XR - XL + 20, RH + 4, 26); x.stroke(); }
        for (let i = 0; i < 14; i++) {
          const p = (t - rt) * 1.3, ang = i * 0.45, d = 40 + p * 420;
          if (p < 1) { x.fillStyle = i % 2 ? "rgba(255,183,3," + (1 - p) + ")" : "rgba(255,255,255," + (1 - p) + ")";
            x.beginPath(); x.arc(W / 2 + Math.cos(ang) * d * 1.4, y + RH / 2 + Math.sin(ang) * d - 0, 9, 0, 7); x.fill(); }
        }
      }
    }
    txt(x, S.src, 60, Y0 + 10 * RH + 22, 500, 27, C.MUTED, "left", 960);
    // mascot + speech bubble
    let mood = "think", say = "Who's #1? Keep guessing...";
    if (t >= reveal[7]) { mood = "think"; say = "Top 3! Getting close..."; }
    if (t >= reveal[8]) { mood = "wow"; say = "Ooh! Who will be #1?"; }
    if (t >= reveal[9]) { mood = "happy"; say = "#1: " + S.rows[0][1] + "! Did you guess it?"; }
    if (t < T_ENDSTART) {
      const ty2 = Y0 + 10 * RH + 128;
      tanuki(x, 150, ty2, 0.78, mood, t);
      bubble(x, 280, ty2 - 92, 640, 104, say, 40);
    }
    // ---- end card ----
    if (t >= T_ENDSTART) {
      const k = ease((t - T_ENDSTART) / 0.4);
      x.fillStyle = "rgba(6,18,13," + 0.88 * k + ")"; x.fillRect(0, 0, W, H);
      if (shown) { cover(x, IMG[shown], k, 0.1); shade(x, 0.6 * k, 0.45 * k, 0.7 * k); credit(x, shown); }
      x.globalAlpha = k;
      txt(x, "Did you guess #1?", W / 2, 520, 900, 80, "#ffffff", "center");
      const s1 = "#1 " + S.rows[0][1] + " · " + S.rows[0][2];
      txt(x, s1, W / 2, 640, 900, fitSize(x, s1, 900, 64, 960, 36), C.ACC, "center");
      tanuki(x, W / 2, 1010, 1.5, "happy", t);
      txt(x, "Follow for a new Top 10", W / 2, 1330, 800, 54, C.CREAM, "center");
      txt(x, "every day!", W / 2, 1400, 800, 54, C.CREAM, "center");
      x.globalAlpha = 1;
    }
  }

  // ---------- node preview hook (tanuki/preview.js) ----------
  if (typeof window !== "undefined" && window.__TT_PREVIEW) return window.__TT_PREVIEW(draw, S, DUR, reveal, IMG);

  // ---------- music (YouTube only): generated here, no third-party audio ----------
  function music(ctx, dest) {
    const out = ctx.createGain(); out.gain.value = 0.9; out.connect(dest);
    const now = ctx.currentTime + 0.05;
    const chords = [[261.63, 329.63, 392.0], [220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 246.94, 293.66]];
    const bar = 2.0;
    for (let b = 0; b * bar < DUR; b++) for (const f of chords[b % 4]) {
      const o = ctx.createOscillator(), gn = ctx.createGain(); o.type = "triangle"; o.frequency.value = f / 2;
      gn.gain.setValueAtTime(0, now + b * bar); gn.gain.linearRampToValueAtTime(0.05, now + b * bar + 0.25);
      gn.gain.linearRampToValueAtTime(0.0, now + (b + 1) * bar); o.connect(gn).connect(out); o.start(now + b * bar); o.stop(now + (b + 1) * bar + 0.05);
    }
    for (let bt = 0; bt < DUR - 0.5; bt += 0.5) {  // soft beat
      const o = ctx.createOscillator(), gn = ctx.createGain(); o.type = "sine"; o.frequency.setValueAtTime(110, now + bt);
      o.frequency.exponentialRampToValueAtTime(45, now + bt + 0.12); gn.gain.setValueAtTime(bt % 1 === 0 ? 0.25 : 0.1, now + bt);
      gn.gain.exponentialRampToValueAtTime(0.001, now + bt + 0.18); o.connect(gn).connect(out); o.start(now + bt); o.stop(now + bt + 0.2);
    }
    reveal.forEach((rt, k) => {  // rising pluck per reveal, chord on #1
      const fs = k === 9 ? [523.25, 659.25, 783.99, 1046.5] : [392 * Math.pow(2, k / 12)];
      for (const f of fs) { const o = ctx.createOscillator(), gn = ctx.createGain(); o.type = "sine"; o.frequency.value = f;
        gn.gain.setValueAtTime(k === 9 ? 0.12 : 0.2, now + rt); gn.gain.exponentialRampToValueAtTime(0.001, now + rt + (k === 9 ? 1.6 : 0.4));
        o.connect(gn).connect(out); o.start(now + rt); o.stop(now + rt + 1.7); }
    });
    out.gain.setValueAtTime(0.9, now + DUR - 0.7); out.gain.linearRampToValueAtTime(0, now + DUR);
  }

  // ---------- record ----------
  window.__TTspec = S; window.__TTstatus = "starting"; window.__TTfile = null; window.__TTaudio = false;
  (async () => {
    try {
      window.__TTstatus = "loading photos";
      await Promise.all(Object.keys(PH).map((n) => new Promise((r) => { const im = new Image(); im.onload = () => { IMG[n] = im; r(); }; im.onerror = r; im.src = PH[n]; })));
      const cv = document.createElement("canvas"); cv.width = W; cv.height = H; const x = cv.getContext("2d");
      draw(x, 0);
      const vs = cv.captureStream(30); const tracks = [...vs.getVideoTracks()];
      let ctx = null;
      if (S.audio) {
        ctx = new (window.AudioContext || window.webkitAudioContext)();
        try { await ctx.resume(); } catch (e) {}
        await new Promise((r) => setTimeout(r, 300));
        if (ctx.state === "running") { const dest = ctx.createMediaStreamDestination(); music(ctx, dest); tracks.push(...dest.stream.getAudioTracks()); window.__TTaudio = true; }
      }
      const withA = tracks.length > 1;
      const cands = withA ? ["video/mp4;codecs=avc1.640028,mp4a.40.2", "video/mp4", "video/webm;codecs=vp9,opus", "video/webm"]
                          : ["video/mp4;codecs=avc1.640028", "video/mp4", "video/webm;codecs=vp9", "video/webm"];
      const mime = cands.find((m) => MediaRecorder.isTypeSupported(m));
      const rec = new MediaRecorder(new MediaStream(tracks), { mimeType: mime, videoBitsPerSecond: 6000000, audioBitsPerSecond: 128000 });
      const chunks = []; rec.ondataavailable = (e) => e.data.size && chunks.push(e.data);
      const done = new Promise((r) => (rec.onstop = r));
      rec.start(500); window.__TTstatus = "recording";
      const start = performance.now();
      await new Promise((res) => { const iv = setInterval(() => { const t = (performance.now() - start) / 1000; draw(x, Math.min(t, DUR));
        if (t >= DUR) { clearInterval(iv); res(); } }, 1000 / 30); });
      rec.stop(); await done; if (ctx) ctx.close();
      const type = mime.split(";")[0];
      window.__TTfile = new File([new Blob(chunks, { type })], S.id + (type === "video/mp4" ? ".mp4" : ".webm"), { type });
      window.__TTstatus = "done";
    } catch (e) { window.__TTstatus = "error: " + e.message; }
  })();
  return S.id + " rendering ~" + Math.round(DUR) + "s (poll window.__TTstatus)";
})(__SPEC__);
