# 棒人間の比較ショート(Tanuki Tops 用)

光る棒人間を2〜4人並べ、DAY 1 → DAY 365 と日が進むたびに回数の差が開き、途中で何人かが脱落(QUIT)し、
最後に「WHICH ONE ARE YOU?」で終わる英語ショート。1080x1920・約24秒・30fps・音つき。

## 作り方(1本 = JSONファイル1つ)
```
python3 stickman/render.py stickman/specs/<id>.json <出力先>/<id>.mp4          # 完成mp4(約50秒で書き出し)
python3 stickman/render.py stickman/specs/<id>.json /tmp/check.png --at 6.5    # 6.5秒時点の1枚を確認
```
必要なのは Python3 + Pillow + numpy + ffmpeg だけ。画面はすべてコードで描き、音楽も numpy でその場で作る
(外部の画像・音源なし = 権利の心配なし)。文字は同梱の Inter Display Black(OFL)。

## JSON の書き方
```json
{
  "id": "talent-hype-habit-hunger",
  "exercise": "pullup",              // pullup(懸垂) / squat(スクワット) / pushup(腕立て)
  "hook": "WHO IS STILL GOING ON DAY 365?",   // 一番上の小さい問いかけ
  "days": [1, 7, 30, 100, 365],      // 場面の数(1場面 4.2秒)。5つで約24秒
  "chars": [                         // 2〜4人
    {"name": "TALENT", "color": "#3FD0FF", "reps": [10, 9, 7, null, null], "notes": [null, null, "GOT BORED", null, null]}
  ],
  "end": "WHICH ONE ARE YOU?",
  "title": "YouTube のタイトル", "description": "説明文", "tags": ["..."]
}
```
- `reps` は days と同じ数。数字 = その日の回数、`0` = ぶら下がるだけ/できない、`null` = 脱落(座り込む。以後ずっと null)。
- 最後の日に一番多い人が勝者(最後に1人だけ光る)。`"winner": 3` で指定も可。
- `notes` は任意。その日の回数の下に小さく出る一言(CAN'T YET / NOT TODAY など)。
- 色はかぶらないように。よく使う色: シアン #3FD0FF、ピンク #FF4FD8、緑 #7CFF6B、金 #FFC23D、赤 #FF5A5A、紫 #B48CFF。

## 伸ばすためのルール
- 1秒目から全員が動いていて、横並びの差が一目で分かること(暗い文字だけの画面から始めない)。
- 勝つのは「地味だけど続けた人」。派手な人(才能・やる気・流行)は途中で脱落、という逆転が見どころ。
- 数字は日ごとに必ず差が開くようにする。全員同じ数字の場面を作らない。
- ラベルは英語1〜2語(長いと自動で文字が小さくなる)。
- 宗教・政治・病気・実在の人物/ブランド名は使わない。参考にした他チャンネルの題材の並び(Motivation / Discipline / Obsession / Self-Belief)とまったく同じ組み合わせは使わない。

## 題材リスト(20本分。specs/ に無いものはこれから JSON にする)
| # | 種目 | 並び(左→右、右端が勝者) | 一言 |
|---|---|---|---|
| 1 | 懸垂 | TALENT / HYPE / HABIT / HUNGER | 試作済み |
| 2 | スクワット | MONDAY / JAN 1ST / MOOD / NOW | 試作済み |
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
