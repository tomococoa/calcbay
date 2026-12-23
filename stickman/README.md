# 棒人間の比較ショート(Tanuki Tops 用)

光る棒人間を2〜4人並べ、DAY 1 → 30 → 100 → 365 と進むたびに「始めてからの合計回数」の差が開き、途中で何人かが脱落して
座り込み、最後に「WHICH ONE ARE YOU?」で終わる英語ショート。1080x1920・約29秒・30fps・音つき。
数字の出し方は参考にした伸びている動画(2026-12-17 に確認)に合わせてある:
- DAY 1 は 1回ずつ数が増えていく(ライブで数える)。ここで脱落する人はその場で座り込み、数字はそのまま止まる。
- 日と日の間に黒い画面で「30 / DAYS LATER」。
- DAY 30 以降は「合計」が一気に回って、1,180 / 4,600 / 17,250 のようなキリのいい数字で止まる(カンマ付き)。
- DAY 1 だけ、各自の数字の下に心の声がタイプ打ちで出る。
- 最初に左から順にライトがつく。最後は全体が暗くなり、勝者の色だけ残って大きく「WHICH ONE ARE YOU?」。

## 作り方(1本 = JSONファイル1つ)
```
python3 stickman/render.py stickman/specs/<id>.json stickman/ready/<id>.mp4    # 完成mp4(1本 約1分で書き出し)
python3 stickman/render.py stickman/specs/<id>.json /tmp/check.png --at 12     # 12秒時点の1枚を確認
```
必要なのは Python3 + Pillow + numpy + ffmpeg だけ。画面はすべてコードで描き、音楽も numpy でその場で作る
(外部の画像・音源なし = 権利の心配なし)。文字は同梱の Inter Display Black(OFL)。
完成した mp4 は `stickman/ready/` に置いてコミットする(予約する側はレンダリングせずにそのファイルを上げるだけ)。

## JSON の書き方
```json
{
  "id": "talent-hype-habit-hunger",
  "exercise": "pullup",              // pullup(懸垂) / squat(スクワット) / pushup(腕立て)
  "hook": "WHO IS STILL GOING ON DAY 365?",   // 一番上の小さい問いかけ(最後の画面では消える)
  "days": [1, 30, 100, 365],         // 2〜4個。先頭は必ず 1
  "chars": [                         // 2〜4人
    {"name": "TALENT", "color": "#3FD0FF", "totals": [12, 310, null, null], "notes": ["THIS IS EASY", null, null, null]}
  ],
  "end": "WHICH ONE ARE YOU?",
  "title": "YouTube のタイトル", "description": "説明文", "tags": ["..."]
}
```
- `totals` は days と同じ数で、**その日までの合計回数**(減ってはいけない)。DAY 1 の値は 40 以下(1回ずつ数えるため)。
- `null` = 脱落。前の日の最後に座り込み、数字はそこで止まったまま。一度 null になったら以後ずっと null。DAY 1 は null にしない。
- 最後の日に合計が一番多い人が勝者(ラベルと数字がその人の色になる)。`"winner": 3` で指定も可。
- `notes` は DAY 1 の数字の下に出る心の声(1つ目だけ使う)。短く、英大文字で。
- 合計はキリのいい数字にする(1,180 / 4,600 / 17,250 など)。勝者は最後に 2〜4倍の差。
- 色はかぶらないように。よく使う色: シアン #3FD0FF、ピンク #FF4FD8、緑 #7CFF6B、金 #FFC23D、赤 #FF5A5A、紫 #B48CFF。
- 回数は作り話(実データではない)。説明欄にも next.py が「Reps are a story, not real data.」を自動で入れる。

## 日本語版
- `specs/<id>-ja.json`(`"lang": "ja"`、`day_label` "{}日目"、`later_label` "日後"、`unit` "回")を作り、`ready/<id>-ja.mp4` に書き出す。必要なフォントは fonts-noto-cjk。
- `queue.txt` には英語の id だけを書く。日本語版を出すかどうかは `tanuki/settings.json` を見て next.py が決める。

## 予約(ランキングと1日おき、2026-12-27 から)
- 予約順は `stickman/queue.txt`(上から)。新しい spec を作ったら下に足し、mp4 を `ready/` に書き出してコミットする。
- `python3 stickman/next.py youtube 5`(または `tiktok`)で、次の空き日ごとに「棒人間かランキングか」と、棒人間の日は
  アップするファイル・YouTube のタイトルと説明・TikTok のキャプションが出る。ランキングの日は3択クイズの完成品が出る(tanuki/OPERATIONS.md の「いまの型」)。

## 伸ばすためのルール
- 1秒目から全員が動いていて、横並びの差が一目で分かること(暗い文字だけの画面から始めない)。
- 勝つのは「地味だけど続けた人」。派手な人(才能・やる気・流行)は途中で脱落、という逆転が見どころ。
- 合計は日ごとに必ず差が開くようにする。DAY 1 は勝者が一番少ないくらいでいい(逆転が見どころ)。
- ラベルは英語1〜2語(長いと自動で文字が小さくなる)。
- 宗教・政治・病気・実在の人物/ブランド名は使わない。参考にした他チャンネルの題材の並び(Motivation / Discipline / Obsession / Self-Belief)とまったく同じ組み合わせは使わない。

## 題材リスト(20本分。specs/ に無いものはこれから JSON にする)
| # | 種目 | 並び(左→右、右端が勝者) | 一言 |
|---|---|---|---|
| 1 | 懸垂 | TALENT / HYPE / HABIT / HUNGER | 作成済み |
| 2 | スクワット | MONDAY / JAN 1ST / MOOD / NOW | 作成済み |
| 3 | 腕立て | EXCUSES / WISHES / PLANS / ACTION | 言い訳は0回 |
| 4 | 懸垂 | GYM SELFIE / PRE-WORKOUT / COACH / ROUTINE | |
| 5 | スクワット | 5AM CLUB / NIGHT OWL / SNOOZE / ANY TIME | 時間より続けること |
| 6 | 腕立て | COMFORT / STRESS / BOREDOM / PURPOSE | |
| 7 | 懸垂 | ALPHA / SIGMA / BETA / CALM | 見栄より淡々 |
| 8 | スクワット | SCROLLING / WATCHING / READING / DOING | |
| 9 | 腕立て | 100 PER DAY / 50 PER DAY / 10 PER DAY / 1 MORE | 小さく始めた人が勝つ |
| 10 | 懸垂 | ANGER / HEARTBREAK / REVENGE / LOVE | 何を燃料にするか |
| 11 | スクワット | FAST / LOUD / PERFECT / PATIENT | |
| 12 | 腕立て | APP STREAK / FRIEND / BET / IDENTITY | 続く仕組みの比較 |
| 13 | 懸垂 | DAY ONE PRO / INFLUENCER / NEWBIE / OLD MAN | 年齢は関係ない |
| 14 | スクワット | SUGAR / COFFEE / WATER / SLEEP | 体の燃料 |
| 15 | 腕立て | GOALS / DREAMS / SYSTEMS / HABITS | |
| 16 | 懸垂 | CONFIDENCE / EGO / FEAR / COURAGE | |
| 17 | スクワット | SUMMER BODY / WEDDING / DOCTOR SAID / FOR ME | 目的の比較 |
| 18 | 腕立て | MOTIVATED / TIRED / SAD / STILL HERE | |
| 19 | 懸垂 | OVERTHINKER / PLANNER / TALKER / DOER | |
| 20 | スクワット | WEEKEND WARRIOR / WEEKDAY / EVERY OTHER / DAILY | |

## 投稿(Tanuki Tops)
- 予約・投稿の手順は tanuki/OPERATIONS.md と同じ(YouTube は日本時間 10:00、1日1本まで。TikTok はアカウントが tanukitops か確認してから)。
- TikTok は音を消して書き出し(`ffmpeg -an`)、TikTok の「楽曲 → 無制限」タブの曲を入れてもよい。YouTube は書き出した自作の音のまま。
- 記録は tanuki/posted.json に、id の頭に `stick-` を付けて入れる(ランキング動画と区別するため)。
