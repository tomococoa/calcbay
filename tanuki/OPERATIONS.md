# Tanuki Tops(TikTok + YouTube ショート)運用手順書

毎日の定期実行のClaudeが最初に読む手順書。ブランドは「Tanuki Tops」(運用用のGoogleアカウントはオーナーが把握。アドレスは公開リポジトリに書かない)。
YouTube は https://www.youtube.com/@tanukitops 、TikTok は同じ tanukitops のアカウント(ハンドルは TikTok Studio 上で確認)。
CalcBay Data(shorts/)から派生した英語の「#1を当ててみて」型ランキング動画。

## いまの型(2026-12-23 に数字を見て変更。ここが下の古い説明より優先)
- 実測(12/23、公開10本前後と少ないので傾向として見る): YouTube は 視聴を継続 15.3% / スワイプ 84.7%。残った人は 70〜90% まで見る。TikTok は18秒のうち平均 1.3〜3.5秒で離脱。
  → 負けているのは最初の1秒。順位を下から数える前に去られている。題名に "BIG country" が入る条件つきの問いは特に弱い(0〜12%)。
- ランキングの日は、10秒の3択クイズ(`tanuki/guess3.py`、ネタは `guess_topics.py`、完成品は `tanuki/ready/`)を出す。古い Top 10 のカウントダウン(spec.py)は、クイズの在庫が切れたときだけ。
- 何を出すかは `python3 stickman/next.py youtube|tiktok N` が決める。`"kind": "quiz"` の日は棒人間と同じで、`file` をそのまま上げ、題名と説明とキャプションは出力のものを使う。記録の id も出力のまま(`g3-...`)。
- 作り方: `python3 tanuki/guess3.py en|ja tanuki/ready <id> ...`(1本 数十秒。`--at 0,3.1,9` で静止画だけ確認)。日本語版には fonts-noto-cjk が必要。
- 言語は `tanuki/settings.json`。TikTok の視聴者は日本が6〜9割(12/14 と 12/18 の動画)なので、2026-12-24 にオーナーのOKで tiktok_lang を "ja" にした(12/26 の回から日本語。12/31〜1/5 は先に予約した英語版のまま)。YouTube は英語。棒人間の日本語版は `stickman/specs/<id>-ja.json` と `ready/<id>-ja.mp4`。無い id は next.py が error を出すので、先に作る。
- 新しい動画の決まり: (1) 0秒目の1コマだけで問いと選択肢が読める。ロゴ・あいさつ・暗い画面から始めない (2) 問いは思い浮かべられる物で、条件は小さい字に回す (3) 答えは3秒前後で出す。
- 12/26〜30 の予約は 12/25 までに新しい型へ差し替え済み(古い予約は削除)。比べるのは 1/2 ごろ。
- クラウドのブラウザで YouTube に上げるときは、1本ごとにオーナーのアプリへ許可カードが出る。すぐ押してもらえる時間にやる。待ちが長いとブラウザが止まり何も上がらないので、ページを開き直してやり直す。アップロード画面は Studio の `/videos/live?d=ud` で直接開く。
- 週1回、投稿から3日以上たった動画の「視聴を継続」(YouTube)と平均視聴時間(TikTok)を見て、報告に書く。比べる元は 15.3% と 1.3〜3.5秒。

## オーナーとの約束
- 許可は不要で、全部Claudeが進める(2026-12-10 オーナー指示)。質問はしない。報告だけ。
- 数値は `shorts/data/wb/`(世界銀行 WDI、CC BY 4.0)からだけ出す。手で数字を書かない。出典は動画内と説明文に必ず入れる。
- 画面は図形と、下の「写真」の決まりに合う写真で作る。AIの人物・実在の人物・他人の画像・国旗画像は使わない。
- 音: YouTube は render.js が WebAudio でその場で作る音(外部音源なし)。TikTok は無音で作り、TikTok の編集画面「楽曲 → 無制限」タブ(商用可)の曲だけを入れる。それ以外の音源は使わない。
- センシティブな題材(自殺・犯罪・病気・戦争の死者・貧困をからかう内容)は扱わない。データ以上のことは言わない。
- ID・パスワード・確認コードは扱わない。ログイン画面・CAPTCHA・本人確認が出たら突破せず止めて、報告の先頭に【要対応】と書く。
- 規約違反や情報流出の恐れに気づいたら作業を止め、報告の先頭に【要確認】と書く。

## 仕組み(トークン節約型)
- ネタ = `tanuki/topics.py` の1行(指標・並び順・人口の下限・表示形式・問いかけ文 q)。
- `python3 tanuki/spec.py js tiktok|youtube` が「次にまだその媒体に出していないネタ」の上位10件を計算し、
  `tanuki/render.js` に埋め込んだJSを出力する。これを javascript_tool でページ内に流すと、約19秒で
  `window.__TTfile`(1080x1920 の動画)ができる。TikTok のページは外部URLからの読み込みを禁止しているため、動画はページ内で作る。
  - 実行するとすぐ戻る。`[window.__TTstatus, window.__TTfile && window.__TTfile.size, window.__TTaudio]` を10秒おきに見て "done" を待つ。
  - 録画中はタブを前面のままにする(裏に回るとカクつく)。ページを再読み込みすると動画は消える。
- `python3 tanuki/spec.py check` で全ネタの上位10件を確認できる。1位と2位が同じ表示値のネタはエラーで止まる(当てっこが成立しないため)。
- ブラウザなしの確認: `npm install canvas` したうえで `NODE_PATH=<そのnode_modules> node tanuki/preview.js <id> <出力先>` でPNG、`--mp4` で無音mp4。
- 新しい表示形式や見た目を変えたら、preview.js で1枚確認してから出す。
- 記録は `tanuki/posted.json`(媒体ごとに {id, date, time})。コミットは
  `git -c user.name=tomococoa -c user.email=tomococoa@users.noreply.github.com commit`、push は `git -c push.negotiate=true push origin main`。

## 予約の考え方
- 両媒体とも 1日1本、日本時間 10:00(= ニューヨーク 20:00)に予約。posted.json のその媒体の最後の日付の翌日に入れる(最後の日付が過去なら翌日から)。
- TikTok は10日先までしか予約できない。最後の予約日が今日から5日以上先ならTikTokは作らない。少なければ1回で最大3本。
- YouTube は最後の予約日が今日から7日以上先なら作らない。少なければ1回で最大5本(未認証チャンネルは24時間で10本まで)。
- 両方とも在庫が十分なら、ブラウザは開かずにダッシュボードの記録だけして終わる(安い回)。

## クラウドのブラウザで出す場合(2026-12-12 追加)
- 内蔵ブラウザに届かない日は、クラウドのブラウザで出せる。動画はブラウザ内で作らず、先にファイルで作る:
  `NODE_PATH=<canvasのnode_modules> python3 tanuki/make_mp4.py <出力先> <id> ...` で、音つきの完成mp4(1080x1920、約19秒)ができる。音は numpy で作る自作の音で、外部音源は使わない。
- YouTube: Studio の「作成 → 動画をアップロード」でファイルを入れ、タイトル・説明(spec.py の yt_title / yt_desc)、子ども向けでない、を入れて非公開の下書きにする。
  そのあと各動画の編集画面 →「ドラフトを編集」→「公開設定」→「スケジュールを設定」で日付を選び、時刻に 1:00 を入れる(クラウドのブラウザは UTC なので 1:00 = 日本時間 10:00)。
  最後に「コンテンツ → ショート」で「公開予約」と日付を確かめてから posted.json に追記する。
- TikTok: クラウドのブラウザでは TikTok のログインが通らないことがある(2026-12-12)。その場合は TikTok は止めて報告する。

## 手順
共通: Claudeデスクトップアプリの内蔵ブラウザ(ToolSearch で「mcp__remote-devices__Claude_Browser__」を読み込み、使う前に anthropic-skills:built-in-browser スキルを読む)。自分用の新しいタブで作業し、ほかのタブには触れない。最初に resize_window で 1400x900、最後に preset "desktop" に戻す。

### YouTube(@tanukitops)
1. https://studio.youtube.com/ を開く。`tanuki/yt_helper.js` を javascript_tool で1回実行し、返ってきたチャンネル名が Tanuki Tops か確認する。
   - 別のチャンネル(CalcBay Data など)なら、右上のアイコン →「アカウントを切り替える」→ Tanuki Tops を選ぶ。一覧に無い・ログインを求められたら YouTube は止めて【要対応】「内蔵ブラウザのYouTubeにTanuki Tops用のGoogleアカウントでログインしてください」と報告する。
   - 切り替えたあとは yt_helper.js をもう一度実行する(関数はページ遷移で消える)。
2. 1本ごとに: `python3 tanuki/spec.py js youtube` の出力を javascript_tool で実行 → "done" を待つ(`window.__TTaudio` が false なら、ページ上の何もない所を computer で1回クリックしてからもう一度実行して音を入れる)→
   `window.__ytLog=[]; window.__ytUp('YYYY/MM/DD')` を await せずに実行 → 20秒おきに `[window.__ytDone, window.__ytLog]` を見る。
   - `{ok}` なら posted.json の youtube に `{"id","date","time":"10:00"}` を追記。`daily limit` なら今日は終わり。`wrong channel` や他のエラーならその日のYouTubeは止めて報告に書く。
3. 終わったら「コンテンツ → ショート」で予約日(公開予約)が入ったか確認する。
4. 最後に、元が CalcBay Data だった場合は「アカウントを切り替える」で CalcBay Data に戻す(CalcBay Data の定期作業のため)。

### TikTok(Tanuki Tops)
1. https://www.tiktok.com/tiktokstudio/upload?from=webapp&tab=video を開く。ログイン画面なら【要対応】で終わる。
2. 今のアカウントを確認する(左上/右上のアイコンのメニュー、または `[...document.querySelectorAll('a[href*="/@"]')].map(a=>a.href)`)。
   - Tanuki Tops 以外(例: 手取りラボ @tedorilab_money)なら、プロフィールメニューの「アカウントを切り替える」に Tanuki Tops があればそれに切り替える。無い・ログインを求められたら TikTok は止めて【要対応】「内蔵ブラウザのTikTokで、アカウント追加から tanukitops のアカウントにログインしてください(手取りラボのログインはそのまま)」と報告する。
   - **アカウントが Tanuki Tops だと確認できるまで、絶対にアップロードしない**(手取りラボに誤投稿しないため)。
3. `python3 tanuki/spec.py js tiktok` の出力を javascript_tool で実行し "done" を待つ。
4. 以降は手取りラボの手順(tomococoa/tedori-lab の _src/tiktok/OPERATIONS.md の手順4〜8)と同じ:
   ファイル入力に `window.__TTfile` を入れる → 「楽曲」→「無制限」タブの曲を「+」で追加 → 保存 →
   説明文は spec の caption(`window.__TTspec.caption`)を computer の type で入力(ハッシュタグは「#タグ 」と半角スペースまで)→
   「投稿予約する」→ 日付をカレンダーで選び、時刻は時「10」分「00」→ 確認して「投稿予約する」→ 確認ダイアログの「今すぐ投稿」(予約のまま確定)。
5. https://www.tiktok.com/tiktokstudio/content で「◯月◯日 午前10:00」の予約が入ったことを確認してから posted.json の tiktok に追記。
6. 最後に、元が手取りラボだった場合はアカウントを @tedorilab_money に戻す(手取りラボの定期作業 18:29 が別アカウントに投稿しないため)。戻せなかったら報告の先頭に【要確認】と書く。

### 事業ダッシュボードへの記録(毎回)
- 読めた範囲で、YouTube の登録者数(Studio のダッシュボード)と TikTok のフォロワー数を読む(読むだけ)。
- db_get / db_write(ToolSearch「claude-artifacts db」)で、slug a7e33e8e-b683-497d-9023-288c79079a04 の
  `data/biz/snapshots/<今日 YYYY-MM-DD・日本時間>_tanukitops` を書く。あれば version を ifVersion にして update、無ければ set で
  `{date, biz:"tanukitops", metric_value:<両媒体の予約・公開済み本数の合計>, revenue_month:0, revenue_total:0, note:"YT◯日まで予約・登録者◯ / TT◯日まで予約・フォロワー◯"}`。
- `data/biz/businesses/tanukitops` の next(1行)も最新に更新する。ほかのドキュメントやページのファイルは変えない。

## ネタの補充
- 未使用ネタが5本を切ったら、`topics.py` に新しいネタを5本以上足す(既存の指標の別の切り口、人口の下限を変えた「大国だけ」版など)。
  `python3 tanuki/spec.py check <id>` で1位と2位が同点でないこと、変な値(0.00%など)が無いことを確認する。おかしな値は min_value で除外する。
- 指標を増やすときは shorts/scripts/fetch_wb.py の INDICATORS に足してワークフローを実行(shorts/OPERATIONS.md 参照)。データが3年より古い指標は使わない。
- CalcBay Data(shorts/specs.py)と同じ指標・同じ向きのネタは避ける。

## 棒人間ショートと1日おき(2026-12-17 オーナー指示「1日おきで」)
- 2026-12-27 から、両媒体とも「棒人間ショート」と「ランキング」を1日ずつ交互に予約する(時刻は今までどおり 10:00)。
- どちらの日かは `python3 stickman/next.py youtube N` / `python3 stickman/next.py tiktok N` で決める(posted.json の最後の記録から交互に並べる)。
  - `"kind": "quiz"` の日: 出力の `file` をそのまま上げる(上の「いまの型」)。
  - `"kind": "ranking"` の日: クイズの在庫切れ。`guess_topics.py` に足して書き出す。できないときだけ spec.py で作る。
  - `"kind": "stick"` の日: レンダリング不要。出力の `file`(stickman/ready/<id>.mp4、音つき完成品)をそのままアップロードし、
    タイトル・説明は `yt_title` / `yt_desc`、TikTok は `tiktok_caption`。TikTok は「楽曲 → 無制限」の曲に差し替えてもよい(そのときは元の音を0に)。
  - 記録は posted.json に `"id": "stick-<id>"`(next.py の出力の id そのまま)。
  - `file_exists` が false、または `error` が出たら棒人間の日は飛ばさずに止めて、報告に【要確認】と書く(ランキングで埋めない。交互が崩れるため)。
- アカウント確認(Tanuki Tops 以外には絶対にアップロードしない)は棒人間の日も同じ。
- 棒人間ショートの回数は作り話(説明欄に明記済み)。「数値は WDI からだけ」の約束はランキング動画のためのもので、棒人間には当てはまらない。
- 詳しくは stickman/README.md。

## 週1回(月曜)
- YouTube Studio と TikTok Studio の分析で再生数の多いネタの傾向を見て、似たネタを足す。結果を報告に1行書く。

## 写真(2026-12-13 追加)

伸びているランキングShortsは1国ごとに写真や地図が画面いっぱいに出る。Tanuki Topsも国ごとの写真を背景に出す。

- 置き場所: `tanuki/photos/<国名>.jpg` と `tanuki/photos/credits.json`(国名 → file, title, author, license, source, note)。国名は spec の表示名(RENAME 後、例 "Hong Kong", "UAE")。
- 使ってよい写真: Wikimedia Commons の **CC0 / Public domain / CC BY**(バージョン問わず)だけ。CC BY-SA は動画全体に同じライセンスがかかるおそれがあるので入れない(spec.py も TT_ALLOW_SA=1 がない限り飛ばす)。NC・ND・「Fair use」・出典不明は使わない。
- 写ってはいけないもの: 顔が分かる人、国旗、ロゴが主役のもの、AIで作った画像、テーマと逆の絵(例: 森の少なさの回に緑のオアシス → credits.json の `skip_topics` に topic id を入れる)。保存前に必ず目で確認する。
- 探し方(シェルからは Wikimedia に届かないので、クラウドブラウザで):
  1. 検索API: `https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6&gsrlimit=12&gsrsearch=<国名と風景の語>%20filew%3A%3E2000%20haswbstatement%3AP275%3DQ20007257%7CP275%3DQ6938433%7CP275%3DQ14947546%7CP275%3DQ19125117&prop=imageinfo&iiprop=size|extmetadata&iiextmetadatafilter=LicenseShortName|Artist&format=json&formatversion=2`(P275 の4つは CC BY 4.0 / CC0 / CC BY 3.0 / CC BY 2.0)。返ってきた LicenseShortName と Artist をそのまま記録する。連続で叩くと rate limit になるので1件ずつ。
  2. サムネイル URL: `https://upload.wikimedia.org/wikipedia/commons/thumb/<md5[0]>/<md5[:2]>/<ファイル名>/1920px-<ファイル名>`(md5 は空白を _ にしたファイル名の md5)。縦長なら 1280px- で十分。
  3. そのURLを開いてスクリーンショットを撮り、黒い余白を切って `photos/<国名>.jpg` に保存、credits.json に1件足す。
- 動画への出し方(render.js): 冒頭フックは #3→#2→#4… の順で写真がある国を背景に(#1 はネタバレになるので使わない)。カウントダウン中は最後に出た国の写真にクロスフェード、写真がない国のときは元の緑背景。画面右下に「Photo (国名): 作者, ライセンス, Wikimedia Commons」を常に表示。エンドカードは #1 の写真。
- 説明欄: spec.py が `Photos via Wikimedia Commons (cropped, darkened, text added):` の下に1枚ずつ「題名 by 作者, ライセンス(URL) – Commons のページ」を自動で書く。TikTok のキャプションにも短いクレジットが付く。説明欄を手で短くするときもこの行は消さない。
- 確認: `NODE_PATH=<canvas>/node_modules node tanuki/preview.js <id> <out> 0 8 12.5 15 17.5` で写真入りのコマを見る。
