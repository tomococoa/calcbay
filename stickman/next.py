"""Which video goes in the next Tanuki Tops slots (rankings and stick-figure Shorts alternate from 2026-12-27).

  python3 stickman/next.py youtube|tiktok [N]     # plan for the next N empty days (default 5), as JSON lines

For a stick-figure slot it prints the file to upload (stickman/ready/<id>.mp4), the YouTube title/description and the
TikTok caption. For a ranking slot it only says "ranking": make that one with tanuki/spec.py as before.
posted.json ids: rankings keep their tt-... ids, stick-figure videos are recorded as "stick-<id>".
"""
import datetime as dt, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
START = dt.date(2026, 12, 27)                     # first stick-figure day; before this only rankings
JST = dt.timezone(dt.timedelta(hours=9))

def queue():
    with open(os.path.join(HERE, "queue.txt"), encoding="utf-8") as f:
        return [l.strip() for l in f if l.strip() and not l.startswith("#")]

def meta(sid):
    with open(os.path.join(HERE, "specs", sid + ".json"), encoding="utf-8") as f: sp = json.load(f)
    desc = sp["description"] + "\n\nAnimation and music: made by Tanuki Tops (original). Reps are a story, not real data."
    tags = " ".join("#" + t.replace(" ", "").lower() for t in sp.get("tags", []))
    return {"yt_title": sp["title"][:100], "yt_desc": desc, "tiktok_caption": f"{sp['title']} #fyp #stickman {tags}"[:2000]}

def plan(platform, n):
    with open(os.path.join(ROOT, "tanuki", "posted.json"), encoding="utf-8") as f: posted = json.load(f)[platform]
    today = dt.datetime.now(JST).date()
    last = max((p for p in posted), key=lambda p: p["date"], default=None)
    day = max(today + dt.timedelta(days=1), dt.date.fromisoformat(last["date"]) + dt.timedelta(days=1) if last else today)
    prev_stick = bool(last and last["id"].startswith("stick-"))
    used = {p["id"][6:] for p in posted if p["id"].startswith("stick-")}
    todo = [s for s in queue() if s not in used]; out = []
    for _ in range(n):
        stick = day >= START and not prev_stick
        if stick and not todo:
            out.append({"date": day.isoformat(), "kind": "stick", "error": "no stick-figure video left: add specs + render"}); break
        if stick:
            sid = todo.pop(0); f = os.path.join(HERE, "ready", sid + ".mp4")
            out.append({"date": day.isoformat(), "kind": "stick", "id": "stick-" + sid, "file": os.path.relpath(f, ROOT),
                        "file_exists": os.path.exists(f), **meta(sid)})
        else:
            out.append({"date": day.isoformat(), "kind": "ranking"})
        prev_stick = stick; day += dt.timedelta(days=1)
    return out

if __name__ == "__main__":
    for row in plan(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 5):
        print(json.dumps(row, ensure_ascii=False))
