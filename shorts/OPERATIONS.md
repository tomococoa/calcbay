# CalcBay Data (YouTube Shorts) – operations

Goal: faceless, voiceless vertical "Top 10" ranking Shorts from public data. Revenue: description links to CalcBay
(https://tomococoa.github.io/calcbay/) first; YouTube Partner Program only after eligibility
(from 2027-02-01 new channels need 1,000 subs + 8,000 watch hours/yr, or 1,000 subs + 20M Shorts views in 90 days).
Owner only does sign-ups that need personal info. Do not ask the owner questions.

## Pipeline (low token cost)
1. Data: `.github/workflows/shorts-fetch.yml` pulls World Bank WDI (CC BY 4.0) monthly into `shorts/data/wb/`.
   New indicator → add code to INDICATORS in `shorts/scripts/fetch_wb.py`, dispatch the workflow
   (`gh api -X POST repos/tomococoa/calcbay/actions/workflows/shorts-fetch.yml/dispatches -f ref=main`), `git pull`.
2. New video = one dict in `shorts/specs.py` (id, indicator, order, min_pop, fmt, title ≤ ~45 chars, link, cta).
3. Render: `python3 shorts/make.py <id>` (≈10 s each) → `shorts/out/<id>.mp4` + `<id>.json` (title, description, tags).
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
