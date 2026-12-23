# Tanuki Tops – "3-choice guess" topics (tanuki/guess3.py). One dict = one ~10 s Short, English (YouTube) and Japanese (TikTok).
# choices: 3 country names that all have a photo in photos/ (one of them must be #1). Written in screen order (A, B, C).
# Keep the question short and concrete (something you can picture). Mark the key word with *stars* (drawn in yellow); "|" = line break in Japanese.
# Numbers come only from shorts/data/wb. No suicide, crime, disease, war deaths, poverty shaming.
# Order = posting order. Add new ones at the end.
TOPICS = [
 dict(id="g3-most-forest", ind="AG.LND.FRST.ZS", order="desc", min_pop=2e7, fmt="dec1", unit="%",
      choices=["Canada", "Japan", "Germany"],
      en=dict(q="Which country is *MOSTLY FOREST?*", sub="forest as % of land · countries with 20M+ people", title="Which country is mostly FOREST? Canada, Japan or Germany 🌲"),
      ja=dict(q="国土の約7割が|*森*の国は?", sub="森林が国土に占める割合(人口2000万人以上の国)", title="国土の約7割が森の国はどこ?", tags="#クイズ #雑学 #地理 #日本 #豆知識")),
 dict(id="g3-phone-plans", ind="IT.CEL.SETS.P2", order="desc", min_pop=1e6, fmt="int", unit="",
      choices=["Japan", "UAE", "Hong Kong"],
      en=dict(q="Who has *3+ PHONE PLANS* per person?", sub="mobile subscriptions per 100 people", title="Who has 3+ phone plans per PERSON? Japan, UAE or Hong Kong 📱"),
      ja=dict(q="携帯の契約が|*1人3回線以上*なのは?", sub="100人あたりの携帯電話契約数", title="携帯の契約が1人3回線以上なのはどこ?", tags="#クイズ #雑学 #スマホ #海外 #豆知識")),
 dict(id="g3-richest", ind="NY.GDP.PCAP.CD", order="desc", min_pop=1e6, fmt="usd", unit="",
      choices=["Switzerland", "Ireland", "Singapore"],
      en=dict(q="Which is the *RICHEST* per person?", sub="GDP per person, US$ · countries with 1M+ people", title="Which is the RICHEST per person? Switzerland, Ireland or Singapore 💰"),
      ja=dict(q="1人あたりが|*世界一リッチ*な国は?", sub="1人あたりGDP・米ドル(人口100万人以上)", title="1人あたりが世界一リッチな国はどこ?", tags="#クイズ #雑学 #お金 #海外 #豆知識")),
 dict(id="g3-no-trees", ind="AG.LND.FRST.ZS", order="asc", min_pop=1e6, fmt="dec3", unit="%",
      choices=["Mongolia", "Australia", "Egypt"],
      en=dict(q="Which country has *ALMOST NO TREES?*", sub="forest as % of land · countries with 1M+ people", title="Which country has almost NO trees? Mongolia, Australia or Egypt 🌵"),
      ja=dict(q="森が*ほぼゼロ*|の国は?", sub="森林が国土に占める割合(人口100万人以上)", title="森がほぼゼロの国はどこ?", tags="#クイズ #雑学 #地理 #砂漠 #豆知識")),
 dict(id="g3-most-crowded", ind="EN.POP.DNST", order="desc", min_pop=1e6, fmt="int", unit="/km²",
      choices=["Bangladesh", "Singapore", "Japan"],
      en=dict(q="Which is the *MOST CROWDED* place?", sub="people per km² · 1M+ people", title="Which is the most CROWDED? Bangladesh, Singapore or Japan 🏙️"),
      ja=dict(q="世界一|*ぎゅうぎゅう*なのは?", sub="1km²あたりの人口(人口100万人以上)", title="世界一ぎゅうぎゅうなのはどこ?", tags="#クイズ #雑学 #地理 #シンガポール #豆知識")),
 dict(id="g3-longest-life", ind="SP.DYN.LE00.IN", order="desc", min_pop=1e6, fmt="dec1", unit=" yrs", unit_ja="歳",
      choices=["Japan", "Switzerland", "Hong Kong"],
      en=dict(q="Where do people live *THE LONGEST?*", sub="life expectancy at birth · 1M+ people", title="Where do people live the LONGEST? Japan, Switzerland or Hong Kong ⏳"),
      ja=dict(q="長生き1位、|*日本じゃない*?", sub="平均寿命(人口100万人以上)", title="長生き1位は日本じゃない? 答えは…", tags="#クイズ #雑学 #長寿 #日本 #豆知識")),
]

# Japanese names for every country that can appear in a top 5 or as a choice. guess3.py stops if one is missing.
JA = {"Japan": "日本", "South Korea": "韓国", "North Korea": "北朝鮮", "DR Congo": "コンゴ民主共和国", "Zambia": "ザンビア", "Brazil": "ブラジル",
 "Canada": "カナダ", "Germany": "ドイツ", "Hong Kong": "香港", "UAE": "UAE", "Libya": "リビア", "Russia": "ロシア", "Côte d'Ivoire": "コートジボワール",
 "Ireland": "アイルランド", "Switzerland": "スイス", "Singapore": "シンガポール", "Norway": "ノルウェー", "United States": "アメリカ", "Egypt": "エジプト",
 "Oman": "オマーン", "Qatar": "カタール", "Djibouti": "ジブチ", "Mongolia": "モンゴル", "Australia": "オーストラリア", "Bahrain": "バーレーン",
 "Bangladesh": "バングラデシュ", "Palestine": "パレスチナ", "Kuwait": "クウェート", "Sweden": "スウェーデン", "Italy": "イタリア", "Spain": "スペイン",
 "France": "フランス", "Thailand": "タイ", "Cambodia": "カンボジア", "India": "インド", "Saudi Arabia": "サウジアラビア", "Kazakhstan": "カザフスタン",
 "Namibia": "ナミビア", "Monaco": "モナコ", "Gibraltar": "ジブラルタル", "Nauru": "ナウル"}
