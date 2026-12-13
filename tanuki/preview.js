// Preview Tanuki Tops frames without a browser (needs `npm install canvas` somewhere on NODE_PATH).
//   NODE_PATH=<dir>/node_modules node tanuki/preview.js <topic-id> <outdir> [t1 t2 ...]   -> PNG per time
//   NODE_PATH=<dir>/node_modules node tanuki/preview.js <topic-id> <outdir> --mp4          -> silent mp4 (ffmpeg)
// Fonts: registers Inter as a stand-in for Segoe UI (the real render runs in the owner's browser on Windows).
const { createCanvas, registerFont, loadImage } = require("canvas");
const { execFileSync, spawn } = require("child_process");
const fs = require("fs"), path = require("path");
const [id, outdir, ...rest] = process.argv.slice(2);
for (const [f, w] of [["Inter-Medium.otf", "500"], ["Inter-SemiBold.otf", "600"], ["Inter-Bold.otf", "700"], ["Inter-ExtraBold.otf", "800"], ["Inter-Black.otf", "900"]]) {
  const p = "/usr/share/fonts/opentype/inter/" + f; if (fs.existsSync(p)) registerFont(p, { family: "Inter", weight: w });
}
const js = execFileSync("python3", [path.join(__dirname, "spec.py"), "js", "youtube", id], { maxBuffer: 64 << 20 }).toString();
fs.mkdirSync(outdir, { recursive: true });
global.window = { __TT_PREVIEW: (draw, S, DUR, reveal, IMG) => ({ draw, S, DUR, reveal, IMG }) };
const R = eval(js);
const cv = createCanvas(1080, 1920), x = cv.getContext("2d");
(async () => {
for (const [n, uri] of Object.entries(R.S.photos || {})) R.IMG[n] = await loadImage(uri);
if (rest[0] === "--mp4") {
  const out = path.join(outdir, id + ".mp4");
  const ff = spawn("ffmpeg", ["-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "1080x1920", "-r", "30", "-i", "-",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", out], { stdio: ["pipe", "inherit", "inherit"] });
  (async () => { for (let f = 0; f < Math.ceil(R.DUR * 30); f++) { R.draw(x, f / 30); if (!ff.stdin.write(cv.toBuffer("raw"))) await new Promise((r) => ff.stdin.once("drain", r)); }
    ff.stdin.end(); ff.on("close", () => console.log("mp4", out, R.DUR.toFixed(1) + "s")); })();
} else {
  const ts = rest.length ? rest.map(Number) : [1.2, R.reveal[3] + 0.5, R.reveal[8] + 0.6, R.reveal[9] + 0.4, R.DUR - 1];
  for (const t of ts) { R.draw(x, t); const f = path.join(outdir, `${id}_${t.toFixed(1)}.png`); fs.writeFileSync(f, cv.toBuffer("image/png")); console.log(f); }
  console.log("duration", R.DUR.toFixed(1));
}
})();
