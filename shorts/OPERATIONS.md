# CalcBay Data (YouTube Shorts) – operations

Goal: faceless, voiceless vertical "Top 10" ranking Shorts from public data. Revenue: description links to CalcBay
(https://calcbaytools.com/) first; YouTube Partner Program only after eligibility
(from 2027-02-01 new channels need 1,000 subs + 8,000 watch hours/yr, or 1,000 subs + 20M Shorts views in 90 days).
Owner only does sign-ups that need personal info. Do not ask the owner questions.

## Current format (changed 2026-12-23 after reading the numbers; wins over anything older below)
- Measured 2026-12-22, last 28 days, small sample: 1,082 views, 7.5% stayed / 92.5% swiped away, 0 subscribers. All of it was the old bar list.
- `python3 shorts/make.py <id>` now makes the **map format** (`shorts/mapclimb.py`): the question in big type from frame 0, one country at a time
  filled with its flag, climbing to the real #1. The old list is only for a spec with `layout="bars"`; do not use it for new videos.
- Per topic, add to the dict in `shorts/specs.py`: `hook` (3–6 words, a question), `label` (short metric name), `yt` (title). Without them generic text is used.
- Topics that kept viewers best so far (small numbers): a surprising low or high in everyday life (lowest birth rates 37.5%, oldest populations 15.6%).
  Worst: things people think they already know or cannot picture (inflation 2.7%, most populated 3.6%, most crowded 5.0%).
  So pick questions a child could picture (men, farmland, own boss, forest), and check that the #1 is not the obvious guess.
- Titles are a question with the surprising number or word in capitals, matching the question on screen. No "Top 10", no year, no "(% of GDP)".
- If a well-known country is missing from the data because it is too old (e.g. North Korea in phones), do not use the topic: the #1 would be wrong.
- Next topics are ready at the end of `specs.py` (added 2026-12-24, stills checked): most-men, lowest-tax, own-boss, most-women, most-broadband, most-farmland, most-protected-land.
- Flags: `shorts/data/flags/<iso2>.svg` (flag-icons, MIT). A missing flag stops the render with its name: add the file, do not skip the country.
- Needs Pillow, numpy, cairosvg (`python3 -m pip install cairosvg`) and ffmpeg. One video is about 500 frames: run up to 4 in the background, not in one foreground call.
- Look at two stills before uploading: `python3 shorts/mapclimb.py <id> --at 0.03,18`. A stranger must get the question from the first one alone.
- Once a week, read "stayed to watch" for videos at least 3 days old and compare with 7.5%. If the map format is not clearly better after 10 videos, change the format again.

## Pipeline (low token cost)
1. Data: `.github/workflows/shorts-fetch.yml` pulls World Bank WDI (CC BY 4.0) monthly into `shorts/data/wb/`.
   New indicator → add code to INDICATORS in `shorts/scripts/fetch_wb.py`, dispatch the workflow
   (`gh api -X POST repos/tomococoa/calcbay/actions/workflows/shorts-fetch.yml/dispatches -f ref=main`), `git pull`.
2. New video = one dict in `shorts/specs.py` (id, indicator, order, min_pop, fmt, title ≤ ~45 chars, link, cta).
3. Render: `python3 shorts/make.py <id>` (map format, a few minutes each; run up to 4 at once) → `shorts/out/<id>.mp4` + `<id>.json` (title, description, tags).
   Audio is generated in code (no third-party music). Check one frame at t=22s before shipping a new format.
4. Copy mp4s to the owner's PC: `~/Videos/CalcBayData/` (device_commit_files), mark `on_pc` in `shorts/queue.json`.
5. Upload (needs the PC on): YouTube Studio in the Claude desktop built-in browser. Upload up to 15 files per batch
   (Windows file dialog via computer use: folder above, select by name). For each: title/description from `<id>.json`,
   "No, it's not made for kids", Visibility → Schedule, one per day at 18:00 America/New_York, in queue order.
   Record date + video id in `shorts/queue.json`. Aim: one PC session schedules 2–4 weeks of videos.

## Rules
- Only public data with a clear licence (World Bank CC BY 4.0, US government public domain). Keep the source line
  in the video and the full attribution in the description.
- Skip indicators whose latest year is older than 3 years or distorted by one-off events (e.g. tourism 2019–2020).
- Avoid "mass-produced / repetitive" look: rotate topics, vary order (highest / lowest), add new formats over time
  (US states from Census, 2-country comparisons, "where does the US rank").
- No sensitive topics (suicide, crime victims, etc.). No claims beyond the data.

## Sister channel
- Tanuki Tops (TikTok + YouTube @tanukitops, "guess the #1" countdown with a tanuki mascot) lives in `tanuki/` and reuses `shorts/data/wb/`. See tanuki/OPERATIONS.md.
