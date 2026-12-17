"""Stick-figure comparison Shorts (1080x1920, 9:16) from a small JSON spec.

  python3 stickman/render.py stickman/specs/<id>.json <out.mp4>          # finished mp4 with music
  python3 stickman/render.py stickman/specs/<id>.json <out.png> --at 6.5  # one frame, for checking

Needs only Python 3 + Pillow + numpy + ffmpeg. Everything on screen is drawn here (no outside images),
and the music is generated here with numpy (no outside audio), so every video is free to use.
Spec format: see stickman/README.md.
"""
import json, math, os, subprocess, sys, wave, zlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FLOOR = 1150            # floor line (y)
T_PHASE, T_INTRO_TITLE, T_END = 4.2, 0.35, 3.4
BG = (6, 6, 9)

FONT_CANDIDATES = [os.path.join(HERE, "fonts", "InterDisplay-Black.otf"),
                   "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf",
                   "C:/Windows/Fonts/ariblk.ttf", "C:/Windows/Fonts/arialbd.ttf",
                   "/System/Library/Fonts/Supplemental/Arial Black.ttf", "DejaVuSans-Bold.ttf"]
JP_FONT_CANDIDATES = ["/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf", "C:/Windows/Fonts/meiryob.ttc",
                      "C:/Windows/Fonts/YuGothB.ttc", "/System/Library/Fonts/ヒラギノ角ゴシック W8.ttc"]
_fc = {}

def font(size, jp=False):
    key = (size, jp)
    if key not in _fc:
        for p in (JP_FONT_CANDIDATES if jp else FONT_CANDIDATES):
            try: _fc[key] = ImageFont.truetype(p, size); break
            except OSError: continue
        else: _fc[key] = ImageFont.load_default()
    return _fc[key]

def is_jp(s): return any(ord(c) > 0x2E7F for c in s)

def fit_font(text, size, maxw):
    jp = is_jp(text)
    while size > 14:
        f = font(size, jp)
        if f.getlength(text) <= maxw: return f
        size -= 2
    return font(size, jp)

def hexrgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def mix(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)

# ---------------------------------------------------------------- poses (lane-local px, y down, x=0 lane centre)
HEAD_R, TORSO, UARM, FARM, THIGH, SHIN = 32, 150, 76, 72, 86, 86

def ik(p, t, a, b, side):
    """2-bone joint between p and t (lengths a, b). side=+1/-1 picks which way it bends."""
    dx, dy = t[0] - p[0], t[1] - p[1]; d = math.hypot(dx, dy)
    d = max(abs(a - b) + 1e-3, min(a + b - 1e-3, d))
    ang = math.acos(max(-1, min(1, (a * a + d * d - b * b) / (2 * a * d))))
    base = math.atan2(dy, dx) + side * ang
    return (p[0] + a * math.cos(base), p[1] + a * math.sin(base))

def reach(p, t, n):
    dx, dy = t[0] - p[0], t[1] - p[1]; d = math.hypot(dx, dy)
    return t if d <= n else (p[0] + dx / d * n, p[1] + dy / d * n)

def pose_pullup(h, bar):
    """h: 0 = dead hang, 1 = chin over bar. Front view, hands on the bar."""
    hand = 74; sy = bar + 128 - 112 * h; neck = (0, sy)
    hl, hr = reach(neck, (-hand, bar), UARM + FARM), reach(neck, (hand, bar), UARM + FARM)
    el, er = ik(neck, hl, UARM, FARM, -1), ik(neck, hr, UARM, FARM, 1)
    hip = (0, sy + TORSO); kb = 10 * h  # knees come up a little at the top
    return dict(head=(0, sy - HEAD_R - 10), neck=neck, hip=hip, el=el, er=er, hl=hl, hr=hr,
                kl=(-13, hip[1] + THIGH - kb), kr=(13, hip[1] + THIGH - kb),
                fl=(-9 - kb, hip[1] + THIGH + SHIN - 2 * kb), fr=(9 + kb, hip[1] + THIGH + SHIN - 2 * kb))

def pose_squat(d, bar=None):
    """d: 0 = standing, 1 = deep squat. Front view, arms rise to the front."""
    fl, fr = (-48, FLOOR), (48, FLOOR)
    hip = (0, FLOOR - (THIGH + SHIN - 4) + 84 * d)
    kx, ky = 30 + 34 * d, FLOOR - SHIN + 8 * d          # front view: knees push out, thighs foreshorten
    kl, kr = (-kx, ky), (kx, ky)
    neck = (0, hip[1] - TORSO + 10 * d); head = (0, neck[1] - HEAD_R - 10)
    th = math.radians(68 - 58 * d)   # arms swing up to the front as he goes down
    hl = (neck[0] - math.cos(th) * 140, neck[1] + math.sin(th) * 140); hr = (neck[0] + math.cos(th) * 140, hl[1])
    el, er = ik(neck, hl, UARM, FARM, 1), ik(neck, hr, UARM, FARM, -1)
    return dict(head=head, neck=neck, hip=hip, el=el, er=er, hl=hl, hr=hr, kl=kl, kr=kr, fl=fl, fr=fr)

def pose_pushup(d, bar=None):
    """d: 0 = arms straight, 1 = chest down. Side view (facing right), drawn at 0.62 scale."""
    s = 0.62; hand = (78, FLOOR); foot = (-150, FLOOR)
    arm = (UARM + FARM) * s; neck = (70, FLOOR - arm * (1 - 0.55 * d) + 2)
    vx, vy = neck[0] - foot[0], neck[1] - foot[1]; L = math.hypot(vx, vy); ux, uy = vx / L, vy / L
    hip = (foot[0] + vx * 0.52, foot[1] + vy * 0.52)
    knee = ((foot[0] + hip[0]) / 2, (foot[1] + hip[1]) / 2)
    el = ik(neck, hand, UARM * s, FARM * s, 1)
    head = (neck[0] + ux * (HEAD_R * s + 10), neck[1] + uy * (HEAD_R * s + 10) - 6)
    return dict(head=head, neck=neck, hip=hip, el=el, er=el, hl=hand, hr=hand, kl=knee, kr=knee, fl=foot, fr=foot,
                _scale=s)

def pose_sit(_=None, bar=None):
    """Gave up: sitting on the floor, head down, arms on the knees."""
    hip = (-10, FLOOR - 14); kl, kr = (28, FLOOR - 78), (40, FLOOR - 72); fl, fr = (66, FLOOR), (78, FLOOR)
    neck = (-2, hip[1] - TORSO + 12); head = (22, neck[1] - HEAD_R + 14)
    hl, hr = (40, FLOOR - 64), (52, FLOOR - 60)
    el, er = (6, neck[1] + 66), (16, neck[1] + 70)
    return dict(head=head, neck=neck, hip=hip, el=el, er=er, hl=hl, hr=hr, kl=kl, kr=kr, fl=fl, fr=fr)

EXERCISES = {"pullup": pose_pullup, "squat": pose_squat, "pushup": pose_pushup}
UNIT_DEFAULT = {"pullup": "REPS", "squat": "REPS", "pushup": "REPS"}

def lerp_pose(a, b, t):
    out = {}
    for k in a:
        if k.startswith("_"): continue
        out[k] = (a[k][0] + (b[k][0] - a[k][0]) * t, a[k][1] + (b[k][1] - a[k][1]) * t)
    out["_scale"] = a.get("_scale", 1) + (b.get("_scale", 1) - a.get("_scale", 1)) * t
    return out

BONES = [("neck", "hip"), ("neck", "el"), ("el", "hl"), ("neck", "er"), ("er", "hr"),
         ("hip", "kl"), ("kl", "fl"), ("hip", "kr"), ("kr", "fr")]

# ---------------------------------------------------------------- spec -> timeline
def load(path):
    with open(path, encoding="utf-8") as f: sp = json.load(f)
    n = len(sp["chars"]); assert 2 <= n <= 4, "2-4 characters"
    days = sp["days"]
    for c in sp["chars"]:
        assert len(c["reps"]) == len(days), c["name"] + ": reps must have one entry per day"
        quit_seen = False
        for r in c["reps"]:
            if r is None: quit_seen = True
            assert not (quit_seen and r is not None), c["name"] + ": once null (quit), stays null"
    assert sp["exercise"] in EXERCISES, "exercise: " + "/".join(EXERCISES)
    last = [c["reps"][-1] or 0 for c in sp["chars"]]
    sp["_winner"] = sp.get("winner", last.index(max(last)))
    sp["_dur"] = len(days) * T_PHASE + T_END
    return sp

def state_at(sp, i, t):
    """(phase index, local time, reps count shown, figure pose, quit flag, quit-fade 0..1)"""
    ex = EXERCISES[sp["exercise"]]; bar = BAR_Y
    c = sp["chars"][i]; nph = len(sp["days"])
    ph = min(nph - 1, int(t // T_PHASE)); lt = t - ph * T_PHASE
    if t >= nph * T_PHASE: ph, lt = nph - 1, T_PHASE
    reps = c["reps"][ph]
    if reps is None:
        prev_quit = ph > 0 and c["reps"][ph - 1] is None
        k = 1.0 if prev_quit else ease((lt - 0.1) / 0.6)
        return ph, lt, None, lerp_pose(ex(0.0, bar), pose_sit(), k), True, k
    t0, t1 = 0.45, T_PHASE - 0.35
    prog = max(0.0, min(1.0, (lt - t0) / (t1 - t0)))
    seed = zlib.crc32((c["name"] + str(ph)).encode()) % 1000 / 1000
    if reps == 0:   # hangs / struggles, never completes one
        h = 0.10 + 0.08 * math.sin(lt * 9 + seed * 6) * (1 if lt > t0 else 0)
        return ph, lt, 0, ex(max(0, h), bar), False, 0
    cap = 5 if reps >= 5 else reps
    cycles = prog * cap
    h = 0.5 - 0.5 * math.cos(2 * math.pi * (cycles % 1)) if prog < 1 else 0.0
    shown = int(math.floor(cycles + 0.5)) if reps <= cap else int(prog * reps)
    shown = min(reps, shown)
    return ph, lt, shown, ex(h, bar), False, 0

BAR_Y = 560

# ---------------------------------------------------------------- drawing
def lane_geom(n):
    lw = W // n if n > 2 else 360
    x0 = (W - lw * n) // 2
    return lw, [x0 + lw * i + lw // 2 for i in range(n)]

def make_bg(sp, dim):
    """Static background: spotlight cones, floor, equipment. dim = set of lanes that are dark."""
    n = len(sp["chars"]); lw, cxs = lane_geom(n)
    img = np.zeros((H, W, 3), np.float32); img[:] = BG
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    for i, cx in enumerate(cxs):
        col = np.array(hexrgb(sp["chars"][i]["color"]), np.float32)
        strength = 0.10 if i in dim else 0.34
        top, bot = 40.0, FLOOR + 30.0
        half = 40 + (yy - top) / (bot - top) * (lw * 0.46)     # cone widens downward
        inside = np.clip(1 - np.abs(xx - cx) / np.maximum(half, 1), 0, 1) ** 1.6
        vfade = np.clip((yy - top) / 200, 0, 1) * np.clip((bot - yy) / 60 + 0.3, 0, 1)
        a = (inside * vfade * strength)[..., None]
        img += a * (col * 0.55 + 70)
        # floor pool of light
        pool = np.exp(-(((xx - cx) / (lw * 0.36)) ** 2 + ((yy - FLOOR - 6) / 22) ** 2)) * (0.12 if i in dim else 0.5)
        img += pool[..., None] * (col * 0.6 + 60)
    img[FLOOR + 2:FLOOR + 5, :] += 28
    refl = np.clip(1 - (yy - FLOOR) / 260, 0, 1) * (yy > FLOOR)
    img *= (1 - 0.35 * refl[..., None])
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    if sp["exercise"] == "pullup":
        for i, cx in enumerate(cxs):
            g = (95, 95, 102) if i not in dim else (55, 55, 60)
            px = int(lw * 0.40)
            d.line([(cx - px, BAR_Y), (cx + px, BAR_Y)], fill=(185, 185, 192) if i not in dim else (90, 90, 96), width=10)
            for s in (-1, 1):
                d.line([(cx + s * px, BAR_Y), (cx + s * px, FLOOR)], fill=g, width=8)
                d.line([(cx + s * px - 18, FLOOR), (cx + s * px + 18, FLOOR)], fill=g, width=8)
    if sp["exercise"] == "pushup":
        for i, cx in enumerate(cxs):
            d.rounded_rectangle([cx - lw * 0.44, FLOOR - 4, cx + lw * 0.44, FLOOR + 6], 4, fill=(36, 36, 44))
    return im

def draw_figure(core, glow, cx, pose, col, alpha):
    s = pose.get("_scale", 1.0)
    P = lambda k: (cx + pose[k][0], pose[k][1])
    core_col = mix(col, (255, 255, 255), 0.55); core_col = mix((20, 20, 24), core_col, alpha)
    gcol = mix((0, 0, 0), col, alpha)
    lw = max(6, int(13 * s))
    for (a, b) in BONES:
        core.line([P(a), P(b)], fill=core_col, width=lw, joint="curve")
        glow.line([(P(a)[0] / 4, P(a)[1] / 4), (P(b)[0] / 4, P(b)[1] / 4)], fill=gcol, width=max(3, int(6 * s)))
    for k in ("el", "er", "hl", "hr", "kl", "kr", "fl", "fr", "hip", "neck"):
        x, y = P(k); r = lw / 2
        core.ellipse([x - r, y - r, x + r, y + r], fill=core_col)
    hx, hy = P("head"); r = HEAD_R * s
    core.ellipse([hx - r, hy - r, hx + r, hy + r], fill=core_col)
    glow.ellipse([hx / 4 - r / 4 - 2, hy / 4 - r / 4 - 2, hx / 4 + r / 4 + 2, hy / 4 + r / 4 + 2], fill=gcol)

def text_c(d, xy, s, f, fill, anchor="mm"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor)

class Renderer:
    def __init__(self, sp):
        self.sp = sp; self.n = len(sp["chars"]); self.lw, self.cxs = lane_geom(self.n); self.bgs = {}

    def bg(self, dim):
        k = tuple(sorted(dim))
        if k not in self.bgs: self.bgs[k] = make_bg(self.sp, set(k))
        return self.bgs[k]

    def frame(self, t):
        sp = self.sp; nph = len(sp["days"]); end = t >= nph * T_PHASE
        states = [state_at(sp, i, t) for i in range(self.n)]
        dim = {i for i, s in enumerate(states) if s[4] and s[5] >= 0.5}
        if end and ease((t - nph * T_PHASE) / 0.5) > 0.5: dim = set(range(self.n)) - {sp["_winner"]}
        im = self.bg(dim).copy()
        core = ImageDraw.Draw(im)
        gl = Image.new("RGB", (W // 4, H // 4)); g = ImageDraw.Draw(gl)
        for i, (ph, lt, shown, pose, quit, k) in enumerate(states):
            col = hexrgb(sp["chars"][i]["color"])
            alpha = 1.0 - 0.6 * k
            if end and i != sp["_winner"]: alpha = min(alpha, 1 - 0.55 * ease((t - nph * T_PHASE) / 0.5))
            draw_figure(core, g, self.cxs[i], pose, col, alpha)
        gl = gl.filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR)
        arr = np.asarray(im, np.int16) + (np.asarray(gl, np.int16) * 1.6).astype(np.int16)
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
        ph, lt = states[0][0], states[0][1]
        # --- header: hook line + DAY N (punches in at each new day)
        if sp.get("hook"):
            text_c(d, (W / 2, 128), sp["hook"], fit_font(sp["hook"], 44, W - 120), (170, 170, 180))
        day_txt = sp.get("day_label", "DAY {}").format(sp["days"][ph])
        k = ease(lt / T_INTRO_TITLE) if not end else 1
        size = int(150 * (1.35 - 0.35 * k)); f = fit_font(day_txt, size, W - 80)
        fill = mix((255, 255, 255), (235, 235, 240), k)
        text_c(d, (W / 2, 270), day_txt, f, fill)
        d.line([(W / 2 - 70, 365), (W / 2 + 70, 365)], fill=(120, 120, 130), width=4)
        # --- lane labels, counters
        for i, (ph_i, lt_i, shown, pose, quit, kq) in enumerate(states):
            c = sp["chars"][i]; col = hexrgb(c["color"]); cx = self.cxs[i]
            on = not (quit and kq >= 0.5)
            if end: on = on and i == sp["_winner"]
            lab_col = mix(col, (255, 255, 255), 0.65) if on else (85, 85, 92)
            text_c(d, (cx, 448), c["name"], fit_font(c["name"], 40, self.lw - 22), lab_col)
            d.line([(cx - 30, 482), (cx + 30, 482)], fill=col if on else (60, 60, 66), width=4)
            if quit:
                q = sp.get("quit_label", "QUIT")
                text_c(d, (cx, 1300), q, fit_font(q, 64, self.lw - 30), mix((90, 90, 96), (230, 70, 70), 0.6 * (1 - kq) + 0.4))
            else:
                text_c(d, (cx, 1295), str(shown), font(118), (240, 240, 245) if on else (110, 110, 118))
                unit = sp.get("unit", UNIT_DEFAULT[sp["exercise"]])
                text_c(d, (cx, 1382), " ".join(unit), fit_font(" ".join(unit), 28, self.lw - 30), (130, 130, 140))
            note = (c.get("notes") or [None] * nph)[ph_i] if not end else None
            if note and lt_i > 0.5:
                text_c(d, (cx, 1440), note, fit_font(note, 30, self.lw - 24), mix((120, 120, 130), col, 0.5))
        # --- end card
        if end:
            e = ease((t - nph * T_PHASE - 0.3) / 0.5)
            if e > 0:
                msg = sp.get("end", "WHICH ONE ARE YOU?")
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
                od.rounded_rectangle([70, 1480, W - 70, 1620], 30, fill=(0, 0, 0, int(200 * e)))
                text_c(od, (W / 2, 1550), msg, fit_font(msg, 70, W - 200), (255, 255, 255, int(255 * e)))
                im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        return im

# ---------------------------------------------------------------- music (generated, free to use)
def music(sp, path, sr=44100):
    dur = sp["_dur"]; n = int(sr * dur); t = np.arange(n) / sr; out = np.zeros(n)
    rng = np.random.default_rng(zlib.crc32(sp["id"].encode()))
    bpm = 76; beat = 60 / bpm
    keys = [55.0, 49.0, 58.27, 51.91]; root = keys[int(rng.integers(0, 4))]     # A, G, A#, G# minor
    scale = [0, 3, 5, 7, 10, 12, 15]
    def add(a, sig):
        a = int(a * sr); e = min(n, a + len(sig))
        if a < n: out[a:e] += sig[:e - a]
    # dark pad (minor triad, slow swell per 2 bars)
    for b in range(int(dur / (beat * 8)) + 1):
        tt = np.arange(int(beat * 8 * sr)) / sr; env = np.sin(np.pi * np.clip(tt / (beat * 8), 0, 1)) ** 0.7
        prog = [0, 0, -4, -2][b % 4]
        for semi in (0, 3, 7):
            f = root * 2 * 2 ** ((semi + prog) / 12)
            add(b * beat * 8, (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * f * 2.003 * tt)) * env * 0.05)
    # 808 kicks + closed hats + bell melody (half-time, "slowed" feel)
    pattern = [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0]
    mel = [scale[int(rng.integers(0, len(scale)))] for _ in range(8)]
    for s in range(int(dur / (beat / 2))):
        st = s * beat / 2
        if pattern[s % 16]:
            tt = np.arange(int(0.9 * sr)) / sr; f = root * (1 + 2.2 * np.exp(-tt * 30))
            add(st, np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 3.2) * 0.55)
        if s % 2 == 1:
            tt = np.arange(int(0.05 * sr)) / sr
            add(st, rng.standard_normal(len(tt)) * np.exp(-tt * 90) * 0.05)
        if s % 4 == 0:
            note = mel[(s // 4) % 8]; f = root * 8 * 2 ** (note / 12); tt = np.arange(int(1.2 * sr)) / sr
            bell = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt * 3.5) * 0.08
            add(st, bell); add(st + beat * 0.75, bell * 0.4)       # simple echo
    # impact on every new DAY
    for p in range(len(sp["days"])):
        tt = np.arange(int(1.4 * sr)) / sr; f = 38 + 90 * np.exp(-tt * 12)
        hit = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 2.5) * 0.6
        hit[:int(0.03 * sr)] += rng.standard_normal(int(0.03 * sr)) * 0.25
        add(p * T_PHASE, hit)
    out *= np.clip(t / 0.05, 0, 1) * np.clip((dur - t) / 1.0, 0, 1)
    out = np.tanh(out * 1.4); out /= max(1e-6, np.abs(out).max()); x = np.int16(out * 0.85 * 32767)
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes())

def render_mp4(sp, out):
    r = Renderer(sp); nfr = int(sp["_dur"] * FPS); wav = out + ".wav"; music(sp, wav)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(nfr): p.stdin.write(r.frame(k / FPS).tobytes())
    p.stdin.close(); p.wait(); os.remove(wav)
    if p.returncode: sys.exit("ffmpeg failed")

if __name__ == "__main__":
    spec, out = sys.argv[1], sys.argv[2]; sp = load(spec)
    if "--at" in sys.argv:
        Renderer(sp).frame(float(sys.argv[sys.argv.index("--at") + 1])).save(out)
    else:
        render_mp4(sp, out)
    print("ok", out, f"{sp['_dur']:.1f}s")
