"""Which video goes in the next Tanuki Tops slots (rankings and stick-figure Shorts alternate from 2026-12-27).

  python3 stickman/next.py youtube|tiktok [N]     # plan for the next N empty days (default 5), as JSON lines

For a stick-figure slot it prints the file to upload (stickman/ready/<id>.mp4), the YouTube title/description and the
TikTok caption. For a ranking slot it prints the next finished 3-choice quiz (tanuki/guess3.py, "g3-<topic>") the same way.
Only when no quiz is left does it say "ranking" without a file: render more topics first, or fall back to tanuki/spec.py.
posted.json ids: old rankings keep their tt-... ids, quizzes are "g3-<topic>", stick-figure videos "stick-<id>".
The TikTok language is tanuki/settings.json ("ja" since the owner's OK on 2026-12-24); a missing -ja file is reported, not replaced.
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
    ja = sp.get("lang") == "ja"
    if ja: desc = sp["description"] + "\n\nアニメと音楽はTanuki Topsの自作です。回数は作り話で、実際のデータではありません。"
    tags = " ".join("#" + t.replace(" ", "").lower() for t in sp.get("tags", []))
    return {"yt_title": sp["title"][:100], "yt_desc": desc, "tiktok_caption": f"{sp['title']}{' 回数は作り話です' if ja else ''} {'#棒人間' if ja else '#fyp #stickman'} {tags}"[:2000]}

def lang(platform):
    with open(os.path.join(ROOT, "tanuki", "settings.json"), encoding="utf-8") as f: return json.load(f)[platform + "_lang"]

def quizzes():
    sys.path.insert(0, os.path.join(ROOT, "tanuki"))
    from guess_topics import TOPICS
    return [t["id"] for t in TOPICS]

def quiz(qid, lg):
    base = os.path.join(ROOT, "tanuki", "ready", f"{qid}-{lg}")
    if not (os.path.exists(base + ".mp4") and os.path.exists(base + ".json")): return {"file_exists": False}
    with open(base + ".json", encoding="utf-8") as f: m = json.load(f)
    return {"file": os.path.relpath(base + ".mp4", ROOT), "file_exists": True, "yt_title": m["title"], "yt_desc": m["description"], "tiktok_caption": m["caption"]}

def plan(platform, n):
    with open(os.path.join(ROOT, "tanuki", "posted.json"), encoding="utf-8") as f: posted = json.load(f)[platform]
    today = dt.datetime.now(JST).date()
    last = max((p for p in posted), key=lambda p: p["date"], default=None)
    day = max(today + dt.timedelta(days=1), dt.date.fromisoformat(last["date"]) + dt.timedelta(days=1) if last else today)
    prev_stick = bool(last and last["id"].startswith("stick-"))
    used = {p["id"][6:] for p in posted if p["id"].startswith("stick-")}
    todo = [s for s in queue() if s not in used]; out = []; lg = lang(platform); sfx = "-ja" if lg == "ja" else ""
    gone = {p["id"] for p in posted}; quiz_todo = [q for q in quizzes() if q not in gone]
    for _ in range(n):
        stick = day >= START and not prev_stick
        if stick and not todo:
            out.append({"date": day.isoformat(), "kind": "stick", "error": "no stick-figure video left: add specs + render"}); break
        if stick:
            key = todo.pop(0); sid = key + sfx; f = os.path.join(HERE, "ready", sid + ".mp4")
            if sfx and not os.path.exists(os.path.join(HERE, "specs", sid + ".json")):
                out.append({"date": day.isoformat(), "kind": "stick", "error": f"no Japanese version of {key}: add specs/{sid}.json + render"}); break
            out.append({"date": day.isoformat(), "kind": "stick", "id": "stick-" + key, "file": os.path.relpath(f, ROOT),
                        "file_exists": os.path.exists(f), **meta(sid)})
        elif quiz_todo:
            qid = quiz_todo.pop(0); out.append({"date": day.isoformat(), "kind": "quiz", "id": qid, **quiz(qid, lg)})
        else:
            out.append({"date": day.isoformat(), "kind": "ranking", "note": "no quiz left: add topics to tanuki/guess_topics.py and render"})
        prev_stick = stick; day += dt.timedelta(days=1)
    return out

if __name__ == "__main__":
    for row in plan(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 5):
        print(json.dumps(row, ensure_ascii=False))
