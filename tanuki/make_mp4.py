"""Render finished mp4 files (video + generated music) outside the browser, for uploading a file directly.
  NODE_PATH=<dir with canvas>/node_modules python3 tanuki/make_mp4.py <outdir> <id> [<id> ...]
Video frames come from render.js via preview.js (same drawing as the in-page renderer); the music is generated
here with numpy (no third-party audio). Timings must match render.js (T_Q, T_ROW, T_TOP, T_HOLD, T_END).
"""
import os, subprocess, sys, wave, zlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
T_Q, T_ROW, T_TOP, T_HOLD, T_END = 2.4, 1.05, 1.9, 2.6, 3.2

def timeline():
    reveal, t = [], T_Q
    for k in range(10): reveal.append(t); t += T_TOP if (10 - k) <= 3 else T_ROW
    return reveal, reveal[9] + T_HOLD + T_END

def audio(path, seed):
    reveal, dur = timeline(); sr = 44100; t = np.arange(int(sr * dur)) / sr
    rng = np.random.default_rng(seed); out = np.zeros_like(t)
    chords = [[261.63, 329.63, 392.0], [220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 246.94, 293.66]]
    rot = int(rng.integers(0, 4)); bar = 2.0
    for b in range(int(dur / bar) + 1):
        a, e = int(b * bar * sr), min(len(t), int((b + 1) * bar * sr))
        if a >= len(t): break
        tt = t[a:e] - t[a]; env = np.minimum(1, tt / 0.25) * np.clip((bar - tt) / bar, 0, 1)
        for f in chords[(b + rot) % 4]:
            ph = 2 * np.pi * f / 2 * tt
            out[a:e] += (2 / np.pi) * np.arcsin(np.sin(ph)) * env * 0.05
    for bt in np.arange(0, dur - 0.5, 0.5):  # soft kick
        a = int(bt * sr); n = int(0.2 * sr); tt = np.arange(n) / sr
        if a + n < len(t):
            f = 45 + 65 * np.exp(-tt * 20); out[a:a + n] += np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 18) * (0.25 if bt % 1 == 0 else 0.1)
    for k, rt in enumerate(reveal):  # rising pluck per reveal, chord on #1
        fs = [523.25, 659.25, 783.99, 1046.5] if k == 9 else [392 * 2 ** (k / 12)]
        a = int(rt * sr); n = int((1.6 if k == 9 else 0.4) * sr); tt = np.arange(n) / sr
        if a + n < len(t):
            for f in fs: out[a:a + n] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * (2.5 if k == 9 else 9)) * (0.12 if k == 9 else 0.2)
    out *= np.clip((dur - t) / 0.7, 0, 1)
    x = np.int16(np.clip(out / max(1e-6, np.abs(out).max()) * 0.8, -1, 1) * 32767)
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes())

if __name__ == "__main__":
    outdir, ids = sys.argv[1], sys.argv[2:]
    tmp = os.path.join(outdir, "_tmp"); os.makedirs(tmp, exist_ok=True)
    for i in ids:
        subprocess.run(["node", os.path.join(HERE, "preview.js"), i, tmp, "--mp4"], check=True)
        wav = os.path.join(tmp, i + ".wav"); audio(wav, zlib.crc32(i.encode()))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(tmp, i + ".mp4"), "-i", wav, "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", os.path.join(outdir, i + ".mp4")], check=True)
        os.remove(wav); os.remove(os.path.join(tmp, i + ".mp4")); print("ok", i)
    os.rmdir(tmp)
