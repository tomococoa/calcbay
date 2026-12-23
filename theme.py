"""Look and shared behaviour of CalcBay: CSS (assets/style.css) and JS (assets/app.js, assets/charts.js).

Colours: --bay (deep blue-green) for the hero, result panel and footer; --acc for links and buttons; --sun for the
one highlight per screen. Chart colours S1..S5 were checked for colour-blind separation; keep their order.
"""

CSS = """
@font-face{font-family:Bricolage;src:url(fonts/bricolage.woff2) format('woff2');font-weight:200 800;font-display:swap}
@font-face{font-family:Figtree;src:url(fonts/figtree.woff2) format('woff2');font-weight:300 900;font-display:swap}
:root{--bg:#f4f8f9;--card:#fff;--ink:#0d2b3a;--mut:#4d6572;--line:#d7e3e7;--bay:#07364a;--bay2:#0b4d66;--acc:#00707a;--acc2:#e0f1f2;--sun:#ffc145;--sun2:#fff3d6;
--c1:#00918f;--c2:#e8991c;--c3:#d9482b;--c4:#5b63d3;--c5:#b0568f;--head:Bricolage,'Trebuchet MS',system-ui,sans-serif;--r:16px;--t:#cdeceb;color-scheme:light}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:84px;-webkit-text-size-adjust:100%}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
body{margin:0;font:17px/1.6 Figtree,system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:var(--bg);color:var(--ink)}
a{color:var(--acc);text-underline-offset:3px}img,svg{max-width:100%}
:focus-visible{outline:3px solid var(--sun);outline-offset:2px;border-radius:6px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.skip{position:absolute;left:12px;top:-60px;background:var(--sun);color:var(--ink);padding:10px 16px;border-radius:8px;z-index:60}.skip:focus{top:8px}
.wrap{max-width:1160px;margin:0 auto;padding:0 20px}
h1,h2,h3{font-family:var(--head);line-height:1.15;letter-spacing:-.015em;text-wrap:balance}
h1{font-size:clamp(32px,4.6vw,46px);margin:0 0 12px;font-weight:750}h2{font-size:clamp(25px,3vw,32px);margin:0 0 14px;font-weight:700}h3{font-size:20px;margin:0 0 8px;font-weight:700}
.ic{width:1em;height:1em;flex:none;display:block}
[data-c=money]{--t:#c8ebe9;--k:#07565c}[data-c=math]{--t:#dcdff9;--k:#3f47a8}[data-c=time]{--t:#ffe6b3;--k:#7a4c00}[data-c=health]{--t:#ffd6cc;--k:#a5321a}[data-c=school]{--t:#f2d5e6;--k:#84346a}[data-c=home]{--t:#cfe9d9;--k:#1f6447}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:10px 20px;border-radius:11px;border:0;font-family:inherit;font-weight:700;font-size:16px;line-height:1.2;text-decoration:none;cursor:pointer;background:var(--acc);color:#fff}
.btn:hover{background:var(--bay)}.btn.sun{background:var(--sun);color:var(--ink)}.btn.sun:hover{background:#ffd06e}

/* header */
.top{position:sticky;top:0;z-index:40;background:#fff;border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;gap:20px;height:66px}
.logo{display:flex;align-items:center;gap:10px;font:800 23px/1 var(--head);letter-spacing:-.02em;text-decoration:none;color:var(--ink)}.logo svg{width:34px;height:34px}.logo span span{color:var(--c1)}
.nav{display:flex;gap:2px;margin-left:auto}.nav a{padding:9px 11px;border-radius:9px;text-decoration:none;color:var(--ink);font-weight:600;font-size:15.5px;white-space:nowrap}.nav a:hover{background:var(--acc2)}
.find{position:relative}.top .find{width:230px}
.find input{width:100%;height:42px;border:1.5px solid #a9bfc7;border-radius:11px;padding:0 14px 0 40px;font-family:inherit;font-weight:500;font-size:16px;line-height:1;color:var(--ink);background:#fff}
.find input::placeholder{color:#5a717d;opacity:1}.find input:focus{outline:3px solid var(--acc2);border-color:var(--acc)}
.find>svg{position:absolute;left:13px;top:50%;width:18px;height:18px;margin-top:-9px;color:var(--mut);pointer-events:none}
.hits{position:absolute;z-index:50;left:0;right:0;top:calc(100% + 6px);min-width:300px;margin:0;padding:6px;list-style:none;background:#fff;border:1px solid var(--line);border-radius:13px;box-shadow:0 18px 44px rgba(7,54,74,.22);max-height:380px;overflow:auto;text-align:left}
.top .hits{left:auto;width:340px}.hits a{display:flex;align-items:center;gap:12px;padding:9px 10px;border-radius:9px;text-decoration:none;color:var(--ink);font-weight:650;line-height:1.25}.hits a small{display:block;font-weight:450;color:var(--mut);font-size:14px}
.hits [aria-selected=true] a,.hits a:hover{background:var(--acc2)}.hits .none{padding:12px;color:var(--mut)}
.menu{display:none}
.ib{width:44px;height:44px;border-radius:11px;border:1.5px solid var(--line);background:#fff;display:grid;place-items:center;color:var(--ink);cursor:pointer;padding:0;list-style:none}.ib svg{width:21px;height:21px}.ib::-webkit-details-marker{display:none}.ib.fbtn{display:none}
@media(max-width:1020px){.nav{display:none}.top .find{margin-left:auto}.menu{display:block;position:relative}.menu nav{position:absolute;right:0;top:54px;width:270px;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 18px 44px rgba(7,54,74,.22);padding:8px}.menu nav a{display:flex;align-items:center;gap:12px;padding:10px;border-radius:9px;text-decoration:none;color:var(--ink);font-weight:650}.menu nav a:hover{background:var(--acc2)}.menu .ic{font-size:30px;color:var(--k)}}
@media(max-width:620px){.top .wrap{gap:10px;height:60px}.ib.fbtn{display:grid;margin-left:auto}.top .find{display:none}.top.s .find{display:block;position:absolute;left:0;right:0;top:60px;width:auto;margin:0;padding:10px 16px;background:#fff;border-bottom:1px solid var(--line)}.top.s .find>svg{left:29px}.top.s .hits{left:16px;right:16px;width:auto}}

/* home */
.hero{background:var(--bay);color:#fff;position:relative}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);gap:52px;align-items:center;padding-top:58px;padding-bottom:104px;position:relative;z-index:2}
.hero h1{font-size:clamp(35px,5vw,56px);line-height:1.04;margin-bottom:18px}.hero .lead{font-size:19px;color:#cfe3e9;margin:0 0 26px;max-width:33em}
.hero .find{max-width:520px}.hero .find input{height:58px;border:0;font-size:18px;padding-left:52px;border-radius:14px}.hero .find>svg{left:18px;width:22px;height:22px;margin-top:-11px}
.try{margin:14px 0 0;font-size:15.5px;color:#cfe3e9}.try a{color:#fff;margin-left:10px;white-space:nowrap}
.shore{position:absolute;left:0;right:0;bottom:-1px;width:100%;height:74px;display:block}
.demo{background:#fff;color:var(--ink);border-radius:20px;padding:22px 24px 24px;box-shadow:0 26px 60px rgba(0,0,0,.28)}
.tabs{display:flex;gap:4px;background:var(--bg);border-radius:12px;padding:4px;margin-bottom:16px}.tabs button{flex:1;border:0;background:none;border-radius:9px;min-height:40px;font-family:inherit;font-weight:700;font-size:15px;line-height:1;color:var(--mut);cursor:pointer}.tabs [aria-selected=true]{background:#fff;color:var(--ink);box-shadow:0 1px 4px rgba(7,54,74,.18)}
.demo .k{font-weight:600;color:var(--mut)}.demo .v{font:750 46px/1.05 var(--head);letter-spacing:-.02em;margin:2px 0 12px}
.demo label{display:flex;justify-content:space-between;font-size:15.5px;font-weight:600;margin-top:12px}.demo output{font-weight:750}
input[type=range]{width:100%;height:28px;margin:0;accent-color:var(--c1);cursor:pointer}
.demo .btn{width:100%;margin-top:16px}
.cats{display:grid;grid-template-columns:repeat(6,1fr);gap:12px;margin:-46px auto 0;position:relative;z-index:3}
.cats a{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:16px 8px 14px;text-decoration:none;color:var(--ink);font-weight:700;line-height:1.2;transition:transform .15s,border-color .15s}
.cats a:hover{border-color:var(--c1);transform:translateY(-3px)}.cats .ic{font-size:42px;color:var(--k)}.cats small{font-weight:500;color:var(--mut);font-size:14px}
.sec{padding:66px 0 0}.sec>.sub{color:var(--mut);margin:-6px 0 22px;max-width:44em}
.feat{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.feat a{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s}.feat a:hover{transform:translateY(-3px);box-shadow:0 14px 32px rgba(7,54,74,.14)}
.feat img{display:block;width:100%;height:auto;aspect-ratio:16/9}.feat div{padding:18px 20px 20px}.feat h3{font-size:21px;margin-bottom:6px}.feat p{margin:0 0 10px;color:var(--mut);font-size:16px;line-height:1.45}.feat span{font-weight:700;color:var(--acc)}.feat a:hover span{text-decoration:underline}
.cat{padding-top:44px}.cat:first-of-type{padding-top:10px}.cat h4{font:700 17px/1.2 var(--head);margin:22px 0 10px;color:#29414e}.cat h3+h4{margin-top:4px}
.cat h3{display:flex;align-items:center;gap:12px;font-size:23px;margin-bottom:14px}.cat h3 .ic{font-size:36px;color:var(--k)}.cat h3 small{font:500 15px/1 Figtree,system-ui,sans-serif;color:var(--mut);letter-spacing:0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(258px,1fr));gap:12px}
.tile{display:flex;gap:13px;align-items:flex-start;text-decoration:none;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:14px;padding:15px 15px 15px 14px;line-height:1.35;transition:border-color .15s,background .15s}
.tile:hover{border-color:var(--c1);background:#fbfefe}.tile .ic{font-size:38px;color:var(--k)}.tile b{display:block;font-weight:700;font-size:16.5px;margin-bottom:3px}.tile small{display:block;color:var(--mut);font-size:14.5px;line-height:1.4}
.guide{background:#fff;border-block:1px solid var(--line);margin-top:72px;padding-bottom:66px}
.guide .cols{display:grid;grid-template-columns:repeat(3,1fr);gap:26px 34px}.guide .cols>div{border-top:3px solid var(--t);padding-top:14px}.guide p{margin:0;color:#29414e}
.how{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:start}.how p{color:#29414e;margin:0 0 14px}
.proof{list-style:none;margin:0;padding:0;display:grid;gap:12px}.proof li{display:flex;gap:14px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px;line-height:1.45}.proof .ic{font-size:38px;color:var(--k)}.proof b{display:block}

/* tool page */
.band{background:linear-gradient(180deg,#d8edef,#e9f4f5);padding:20px 0 96px;overflow:hidden}
.band .wrap{position:relative}.band .big-ic{position:absolute;right:26px;top:4px;font-size:128px;color:var(--k);opacity:.92}
.crumb{font-size:15px;color:var(--mut);margin-bottom:16px}.crumb a{color:var(--mut)}.band h1{max-width:19em}.band .lead{max-width:40em;margin:0;color:#29414e;font-size:18px}
[hidden]{display:none!important}
.calcbox{margin-top:-70px;position:relative;background:#fff;border:1px solid var(--line);border-radius:20px;box-shadow:0 16px 44px rgba(7,54,74,.12);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.06fr);overflow:hidden;overflow:clip}
.calc{padding:24px 26px 26px}@media(min-width:861px) and (min-height:760px){.calc{position:sticky;top:66px;align-self:start}}.calc h2,.out h2{font-size:19px;margin:0 0 4px}
.calc h3{margin:26px 0 0;font-size:17px}.calc h2+form>h3:first-child,.calc h2+div>h3:first-child{margin-top:12px}
.calc label{display:block;font-weight:650;font-size:15.5px;line-height:1.35;margin:15px 0 5px}
.calc input,.calc select{width:100%;min-height:48px;padding:9px 13px;font-family:inherit;font-weight:600;font-size:18px;line-height:1.2;color:var(--ink);border:1.5px solid #a9bfc7;border-radius:11px;background:#fff}
.calc label input{min-height:42px;margin:4px;vertical-align:middle}.calc input:hover,.calc select:hover{border-color:var(--c1)}
.calc input:focus,.calc select:focus{outline:3px solid #bfe3e4;outline-offset:0;border-color:var(--acc)}
.row{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 16px;align-items:end}.row>div>label+.row{gap:0 8px}
.f{display:block;position:relative}.f>i{position:absolute;top:0;bottom:0;display:flex;align-items:center;font-style:normal;font-weight:600;color:var(--mut);pointer-events:none}.f>i.a{left:14px}.f>i.z{right:14px;font-size:16px}
.calc .f.pre input{padding-left:29px}.calc .f.suf input{padding-right:52px}.calc .f.w input{padding-right:76px}
.acts{display:flex;gap:8px;flex-wrap:wrap;margin-top:20px}.acts button{min-height:42px;padding:8px 15px;border-radius:10px;border:1.5px solid var(--line);background:#fff;font-family:inherit;font-weight:650;font-size:15px;line-height:1;color:var(--ink);cursor:pointer}.acts button:hover{border-color:var(--c1);background:var(--acc2)}
.out{border-left:1px solid var(--line);background:#f8fbfb;display:flex;flex-direction:column}
.result{line-height:1.45;background:#fff}
.result>div:first-child{background:var(--bay);color:#d5e7ec;padding:24px 26px;font-weight:600;font-size:17px}.result>div:first-child:not(:only-child){padding-bottom:2px}
.result>.big{background:var(--bay);color:#fff;font:750 clamp(33px,4.6vw,48px)/1.1 var(--head);letter-spacing:-.02em;padding:2px 26px 26px;overflow-wrap:anywhere}
.result table{width:100%;border-collapse:collapse;font-size:16.5px;font-variant-numeric:tabular-nums}.result td,.result th{padding:10px 8px;border-bottom:1px solid #e6eef1;vertical-align:top}.result td:first-child,.result th:first-child{padding-left:26px}.result td:last-child,.result th:last-child{padding-right:26px}
.result th{text-align:right;font-size:15px;color:var(--mut)}.result th:first-child{text-align:left}.result td:not(:first-child){text-align:right;font-weight:700}.result td:nth-child(2):not(:last-child){font-weight:600}.result tr:last-child td{border-bottom:0}
.result>table+table{border-top:1px solid var(--line);background:#fbfdfd}.result p{margin:0;padding:12px 26px;color:var(--mut);font-size:15.5px}.result table~p{border-top:1px solid #e6eef1}.result .note{font-size:15.5px}
.result>.big+div{padding:14px 26px 4px;color:var(--mut)}.result.txt{padding:24px 26px}
.viz{padding:20px 26px 24px;border-top:1px solid var(--line);background:#f8fbfb}.viz:empty{display:none}.viz figure{margin:0}.viz figure+figure{margin-top:24px}.viz figcaption{font-weight:700;font-size:16px;margin-bottom:10px}
.bar{display:flex;gap:2px;height:22px}.bar i{display:block;min-width:3px;border-radius:0}.bar i:first-child{border-radius:5px 0 0 5px}.bar i:last-child{border-radius:0 5px 5px 0}.bar i:only-child{border-radius:5px}.bar i.dim{opacity:.35}
.key{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:5px;font-size:15.5px}.key li{display:flex;align-items:center;gap:9px}.key i{width:12px;height:12px;border-radius:3px;flex:none}.key b{margin-left:auto;font-variant-numeric:tabular-nums}.key small{width:3.2em;text-align:right;color:var(--mut);font-size:15px;font-variant-numeric:tabular-nums}
.key.in{display:flex;flex-wrap:wrap;gap:4px 18px;margin:0 0 8px}
.plot{position:relative}.plot svg{display:block;width:100%;touch-action:pan-y}.plot text{font:500 13px Figtree,system-ui,sans-serif;fill:#4d6572}.tip{position:absolute;top:0;background:var(--bay);color:#fff;border-radius:9px;padding:7px 10px;font-size:14px;line-height:1.4;pointer-events:none;white-space:nowrap}.tip b{font-variant-numeric:tabular-nums}
.hb{display:grid;grid-template-columns:auto 1fr auto;gap:8px 12px;align-items:center;font-size:15.5px}.hb i{display:block;height:16px;border-radius:0 4px 4px 0;background:#b9d3d8;min-width:2px}.hb .on+span i,.hb i.on{background:var(--c1)}.hb b{font-variant-numeric:tabular-nums;text-align:right}
.day{position:relative;height:26px;border-radius:6px;background:#dfe9ec;overflow:hidden}.day i{position:absolute;top:0;bottom:0;background:var(--c1)}.ticks{display:flex;justify-content:space-between;font-size:13.5px;color:var(--mut);margin-top:5px}
.rng{position:relative;display:flex;gap:2px;height:20px;margin-top:26px}.rng i{display:block;background:#cfdde1}.rng i.on{background:var(--c1)}.rng+.ticks{position:relative;height:20px}.rng+.ticks span{position:absolute;transform:translateX(-50%)}.rng~p{padding:6px 0 0!important}.rng u{position:absolute;top:-24px;transform:translateX(-50%);text-decoration:none;font-weight:750;font-size:15px}.rng u:after{content:'';position:absolute;left:50%;top:22px;width:3px;height:25px;margin-left:-1.5px;background:var(--ink);border-radius:2px;box-shadow:0 0 0 2px #f8fbfb}
.mini{display:none}
.next{padding-top:44px}.next h2{font-size:25px}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.steps a{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:16px;text-decoration:none;color:var(--ink);line-height:1.3;transition:border-color .15s,transform .15s}.steps a:hover{border-color:var(--c1);transform:translateY(-2px)}.steps .ic{font-size:46px;color:var(--k)}.steps b{display:block;font-size:17px}.steps small{color:var(--acc);font-size:15px;font-weight:650}
.offer{display:grid;grid-template-columns:230px 1fr auto;gap:0 26px;align-items:center;background:#fff;border:2px solid var(--sun);border-radius:18px;overflow:hidden;margin-bottom:34px}
.offer img{display:block;width:100%;height:100%;min-height:150px;object-fit:cover}.offer>div{padding:18px 0}.offer h3{font-size:22px;margin:6px 0}.offer p{margin:0;color:#29414e;line-height:1.45}.offer .dis{font-size:14px;color:var(--mut);margin-top:8px}.offer .btn{margin-right:24px;white-space:nowrap}
.tag{display:inline-block;font-size:13.5px;font-weight:700;color:#5c3b00;background:var(--sun2);border-radius:6px;padding:3px 8px}
.ad{margin:44px auto;text-align:center;clear:both}.ad>span{display:block;font-size:13px;color:var(--mut);margin-bottom:6px}.ad ins{min-height:280px}.side .ad{margin:0}.side .ad ins{min-height:250px}
.body{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:56px;align-items:start;padding-top:56px}
.side{position:sticky;top:90px;display:grid;gap:22px}.toc{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:18px 20px}.toc summary{font:700 18px/1.2 var(--head);cursor:default;list-style:none;display:block}.toc summary::-webkit-details-marker{display:none}.toc ul{list-style:none;margin:10px 0 0;padding:0;font-size:15.5px;line-height:1.35}.toc li{padding:6px 0}.toc a{text-decoration:none}.toc a:hover{text-decoration:underline}
.prose{max-width:720px}.prose p,.prose li{color:#1f3a48}.prose h2{margin:40px 0 12px}.prose h2:first-child{margin-top:0}.prose h3{margin:30px 0 8px;font-size:21px}.prose p{margin:0 0 14px}
.prose code{background:#e3eff1;padding:3px 8px;border-radius:7px;font:600 .94em/1.7 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.prose .tw{overflow-x:auto;margin:12px 0 20px;border:1px solid var(--line);border-radius:12px;background:#fff}.prose table{border-collapse:collapse;width:100%;font-size:16px;background:#fff;font-variant-numeric:tabular-nums}
.prose th,.prose td{border-bottom:1px solid var(--line);padding:9px 14px;text-align:right;white-space:nowrap}.prose tr:last-child td{border-bottom:0}.prose th{background:#eaf4f5;font-weight:700}.prose th:first-child,.prose td:first-child{text-align:left}
.faq{max-width:720px;margin-top:44px}.faq details{background:#fff;border:1px solid var(--line);border-radius:13px;margin:10px 0}.faq summary{font-weight:700;cursor:pointer;padding:15px 48px 15px 18px;position:relative;list-style:none;line-height:1.35}.faq summary::-webkit-details-marker{display:none}.faq summary:after{content:'';position:absolute;right:20px;top:20px;width:9px;height:9px;border:solid var(--acc);border-width:0 2.5px 2.5px 0;transform:rotate(45deg)}.faq [open] summary:after{transform:rotate(225deg);top:25px}.faq details p{margin:0;padding:0 18px 17px}
.rel{padding-top:56px}.more{margin:16px 0 0}.note{font-size:15px;color:var(--mut);margin-top:10px}
.plain{padding-top:46px}.plain .prose{max-width:760px}
.foot{margin-top:84px;background:var(--bay);color:#c3d9e0;font-size:15.5px;position:relative;padding:58px 0 34px}.foot a{color:#fff;text-decoration:none}.foot a:hover{text-decoration:underline}
.foot .cols{display:grid;grid-template-columns:repeat(5,1fr);gap:30px 26px}.foot b{display:block;color:#fff;font:700 17px/1.2 var(--head);margin-bottom:10px}.foot ul{list-style:none;margin:0;padding:0}.foot li{padding:4px 0;line-height:1.35}.foot .wide{grid-column:span 2;columns:2;column-gap:26px}.foot .wide b{column-span:all}
.foot .legal{border-top:1px solid rgba(255,255,255,.16);margin-top:36px;padding-top:22px;display:flex;flex-wrap:wrap;gap:8px 22px}.foot .legal p{flex-basis:100%;margin:6px 0 0;max-width:62em}
@media(max-width:980px){.hero .wrap{grid-template-columns:minmax(0,1fr);gap:34px;padding-top:40px}.cats{grid-template-columns:repeat(3,1fr)}.feat,.guide .cols{grid-template-columns:repeat(2,1fr)}.body{grid-template-columns:minmax(0,1fr);gap:44px;padding-top:44px}.side{position:static;order:-1}.side .ad{display:none}.toc summary{cursor:pointer}.foot .cols{grid-template-columns:repeat(3,1fr)}.how{grid-template-columns:minmax(0,1fr);gap:26px}.offer{grid-template-columns:180px 1fr}.offer .btn{grid-column:1/-1;margin:0 18px 18px}}
@media(max-width:860px){.calcbox{grid-template-columns:minmax(0,1fr)}.out{border-left:0;border-top:1px solid var(--line)}.steps{grid-template-columns:1fr;gap:10px}.band .big-ic{font-size:84px;right:20px;top:-4px}
.mini.on{display:flex;position:fixed;z-index:30;left:10px;right:10px;bottom:10px;align-items:center;justify-content:space-between;gap:14px;background:var(--bay);color:#d5e7ec;border:0;border-radius:14px;padding:12px 18px;font-family:inherit;font-weight:600;font-size:15px;line-height:1.25;text-align:left;box-shadow:0 10px 30px rgba(7,54,74,.4);cursor:pointer}.mini b{color:#fff;font:750 23px/1.1 var(--head);text-align:right}}
@media(max-width:620px){body{font-size:16.5px}.wrap{padding:0 16px}.hero .wrap{padding-top:32px;padding-bottom:88px}.demo{padding:18px}.demo .v{font-size:40px}.cats{gap:8px;margin-top:-40px}.cats a{padding:13px 5px 11px;font-size:15px}.cats .ic{font-size:34px}.sec{padding-top:50px}.feat{grid-template-columns:1fr;gap:12px}.feat a{flex-direction:row}.feat img{width:118px;object-fit:cover;aspect-ratio:auto}.feat div{padding:14px 16px;min-width:0}.feat h3{font-size:18px}.feat p{font-size:15px;margin-bottom:6px}.grid,.guide .cols{grid-template-columns:1fr}.grid{gap:9px}
.band{padding:14px 0 84px}.band h1{padding-right:84px}.band .big-ic{font-size:60px;top:26px;right:16px}.crumb{margin-bottom:10px}.band .lead{font-size:16.5px}.calcbox{margin-left:-6px;margin-right:-6px;border-radius:17px}.calc{padding:18px 17px 20px}.row{gap:0 11px}.result>div:first-child,.result>.big,.viz,.result p{padding-left:18px;padding-right:18px}.result td:first-child,.result th:first-child{padding-left:18px}.result td:last-child,.result th:last-child{padding-right:18px}.result{font-size:16px}.result table{font-size:15.5px}
.foot .cols{grid-template-columns:1fr 1fr}.offer{grid-template-columns:1fr}.offer img{height:130px;min-height:0;object-position:50% 60%}.offer>div{padding:14px 18px}}
@media(max-width:339px){.row{grid-template-columns:1fr}.row>div>label+.row{grid-template-columns:1fr 1fr}}
@media print{.top,.foot,.next,.side,.rel,.acts,.mini,.ad,.faq{display:none!important}.calcbox{margin-top:0;box-shadow:none}.result>div:first-child,.result>.big{background:#fff;color:#000}.body{display:block}}
"""

JS = """
window.$=id=>document.getElementById(id);
window.num=id=>{const v=parseFloat(String($(id).value).replace(/,/g,''));return isFinite(v)?v:NaN};
window.money=v=>isFinite(v)?v.toLocaleString('en-US',{style:'currency',currency:'USD'}):'—';
window.fmt=(v,d=2)=>isFinite(v)?v.toLocaleString('en-US',{maximumFractionDigits:d}):'—';
(()=>{const after=[];
// A chart or extra must never stop the calculator itself, so errors in these are swallowed.
const extras=()=>after.forEach(f=>{try{f()}catch(e){}});
window.afterCalc=f=>{after.push(f);try{f()}catch(e){}};
window.bind=fn=>{const run=()=>{fn();extras()};document.querySelectorAll('.calc input,.calc select').forEach(e=>{e.addEventListener('input',run);e.addEventListener('change',run)});window.recalc=run;run()};
const T=__TOOLS__,B='__BASE__',q=(s,r=document)=>r.querySelector(s),qa=(s,r=document)=>[...r.querySelectorAll(s)];
const ic=id=>`<svg class="ic" aria-hidden="true"><use href="${B}/assets/icons.svg?v=__V__#${id}"></use></svg>`;
const track=(n,p)=>{if(window.gtag)gtag('event',n,p)};
function search(box){const inp=q('input',box),ul=document.createElement('ul');ul.className='hits';ul.id=inp.id+'-hits';ul.setAttribute('role','listbox');ul.hidden=true;box.append(ul);
inp.setAttribute('role','combobox');inp.setAttribute('aria-autocomplete','list');inp.setAttribute('aria-controls',ul.id);inp.setAttribute('aria-expanded','false');let at=-1,hits=[];
const mark=()=>{qa('li',ul).forEach((l,i)=>l.setAttribute('aria-selected',i===at));at>=0?inp.setAttribute('aria-activedescendant',ul.id+at):inp.removeAttribute('aria-activedescendant')};
const show=on=>{ul.hidden=!on;inp.setAttribute('aria-expanded',on)};
const run=()=>{const w=inp.value.toLowerCase().trim().split(/\\s+/).filter(Boolean);at=-1;if(!w.length){show(false);return}
hits=T.map(t=>{const n=t[1].toLowerCase(),a=(n+' '+t[2]+' '+t[5]).toLowerCase();if(!w.every(x=>a.includes(x)))return null;return[t,w.reduce((s,x)=>s+(n.startsWith(x)?4:n.includes(' '+x)?3:n.includes(x)?2:1),0)]}).filter(Boolean).sort((a,b)=>b[1]-a[1]).slice(0,7).map(x=>x[0]);
ul.innerHTML=hits.length?hits.map((t,i)=>`<li role="option" id="${ul.id+i}" data-c="${t[3]}"><a tabindex="-1" href="${B}/${t[0]}/"><span style="font-size:34px;color:var(--k)">${ic(t[4])}</span><span>${t[1]}<small>${t[2]}</small></span></a></li>`).join(''):'<li class="none">No calculator matches that yet. Try a shorter word, such as "loan" or "date".</li>';show(true);mark()};
inp.addEventListener('input',run);inp.addEventListener('focus',()=>inp.value&&run());
inp.addEventListener('keydown',e=>{if(e.key==='Escape')show(false);else if((e.key==='ArrowDown'||e.key==='ArrowUp')&&hits.length&&!ul.hidden){e.preventDefault();at=(at+(e.key==='ArrowDown'?1:-1)+hits.length)%hits.length;mark()}});
q('form',box)?.addEventListener('submit',e=>{e.preventDefault();if(inp.value.trim()&&hits.length)location.href=B+'/'+hits[Math.max(0,at)][0]+'/'});
document.addEventListener('click',e=>{if(!box.contains(e.target))show(false)})}
const group=e=>{const v=e.value.replace(/,/g,'').trim();if(/^\\d{4,}(\\.\\d+)?$/.test(v)){const[a,b]=v.split('.');e.value=a.replace(/\\B(?=(\\d{3})+$)/g,',')+(b!==undefined?'.'+b:'')}};
document.addEventListener('DOMContentLoaded',()=>{qa('.find').forEach(search);
q('.fbtn')?.addEventListener('click',()=>{const h=q('.top');h.classList.toggle('s');if(h.classList.contains('s'))q('.top .find input').focus()});
const menu=q('.menu');if(menu)document.addEventListener('click',e=>{if(!menu.contains(e.target)||e.target.closest('nav a'))menu.open=false});
document.addEventListener('click',e=>{const a=e.target.closest('[data-offer]');if(a)track('affiliate_click',{offer:a.dataset.offer,placement:a.dataset.place});const n=e.target.closest('[data-next]');if(n)track('next_step_click',{to:n.dataset.next})});
const toc=q('.toc');if(toc&&window.matchMedia('(max-width:980px)').matches)toc.open=false;
const out=$('out'),box=q('.calcbox');if(!out||!box)return;
qa('.f.pre input').forEach(e=>{group(e);e.addEventListener('blur',()=>group(e))});
qa('.calc input:not([type=date]):not([type=time])').forEach(e=>e.addEventListener('focus',()=>setTimeout(()=>{try{e.select()}catch(x){}},0)));
// Show only the fields of the chosen unit system (labels marked "(US)" / "(metric)").
const u=$('u');if(u&&[...u.options].some(o=>o.value==='us')){const swap=()=>{qa('.calc label').forEach(l=>{const us=/\\(US\\)/.test(l.textContent),me=/\\(metric\\)/i.test(l.textContent);if(!us&&!me)return;const off=us?u.value!=='us':u.value==='us',f=$(l.htmlFor),p=l.parentElement;if(p.parentElement.classList.contains('row'))p.hidden=off;else{l.hidden=off;(f.closest('.f')||f).hidden=off}})};u.addEventListener('change',swap);swap()}
const big=()=>q('.big',out),lab=()=>{const f=out.firstElementChild;return f&&f.tagName==='DIV'&&!f.classList.contains('big')?f.textContent:''};
afterCalc(()=>out.classList.toggle('txt',!out.firstElementChild));
const first=qa('.calc input,.calc select').map(e=>[e,e.value]);
q('.reset')?.addEventListener('click',()=>{first.forEach(([e,v])=>e.value=v);if(u)u.dispatchEvent(new Event('change'));recalc()});
q('.print')?.addEventListener('click',()=>window.print());
q('.copy')?.addEventListener('click',async e=>{const rows=qa('tr',out).map(r=>qa('th,td',r).map(c=>c.textContent.trim()).join('\\t'));const t=[document.querySelector('h1').textContent,[lab(),big()?.textContent].filter(Boolean).join(': '),...rows].filter(Boolean).join('\\n');const b=e.currentTarget,o=b.textContent;try{await navigator.clipboard.writeText(t);b.textContent='Copied'}catch(x){b.textContent='Copy failed'}setTimeout(()=>b.textContent=o,1600)});
const say=$('say');let tm;afterCalc(()=>{clearTimeout(tm);tm=setTimeout(()=>{say.textContent=big()?lab()+' '+big().textContent:''},900)});
// Small screens: keep the answer in sight while the inputs are being edited.
const mini=q('.mini');if(mini&&'IntersectionObserver'in window){let o=true,i=false;const upd=()=>mini.classList.toggle('on',i&&!o&&!!big());afterCalc(()=>{if(big())mini.innerHTML='<span>'+lab()+'</span><b>'+big().textContent+'</b>';upd()});
new IntersectionObserver(x=>{o=x[0].isIntersecting;upd()},{threshold:0,rootMargin:'0px 0px -70px 0px'}).observe(out);new IntersectionObserver(x=>{i=x[0].isIntersecting;upd()}).observe(q('.calc'));mini.addEventListener('click',()=>out.scrollIntoView({block:'center'}))}
})})();
"""

CHARTS = """
// Charts for result panels. They read the numbers the calculator already shows, so chart and table always agree.
(()=>{const C=['var(--c1)','var(--c2)','var(--c3)','var(--c4)','var(--c5)'];
const val=s=>{const m=String(s).replace(/[,$]/g,'').replace(/[−–]/,'-').match(/-?\\d+(\\.\\d+)?/);return m?parseFloat(m[0]):NaN};
const V=window.V={};
V.row=(k,col=1)=>{for(const r of document.querySelectorAll('#out tr'))if(r.cells[0].textContent.trim().startsWith(k))return val(r.cells[col].textContent);return NaN};
V.big=()=>{const b=document.querySelector('#out .big');return b?val(b.textContent):NaN};
const short=v=>{const a=Math.abs(v);return'$'+(a>=1e6?+(v/1e6).toFixed(a>=1e7?0:1)+'M':a>=1e4?Math.round(v/1e3)+'K':fmt(v,0))};
const whole=v=>'$'+fmt(v,0);
// Parts of one total: stacked bar plus a legend that carries every value.
V.split=(title,parts,f=money)=>{parts=parts.map((p,i)=>[...p,C[i]]).filter(p=>p[1]>0);const s=parts.reduce((a,p)=>a+p[1],0);if(!(s>0)||parts.length<2)return'';
return`<figure><figcaption>${title}</figcaption><div class="bar" aria-hidden="true">${parts.map(p=>`<i style="flex:${p[1]/s} 1 0;background:${p[2]}" title="${p[0]}: ${f(p[1])}"></i>`).join('')}</div><ul class="key">${parts.map(p=>`<li><i style="background:${p[2]}"></i>${p[0]}<b>${f(p[1])}</b><small>${fmt(p[1]/s*100,1)}%</small></li>`).join('')}</ul></figure>`};
V.bars=(title,rows,f=money)=>{const m=Math.max(...rows.map(r=>r[1]));if(!(m>0))return'';return`<figure><figcaption>${title}</figcaption><div class="hb">${rows.map(r=>`<span>${r[0]}</span><span><i class="${r[2]?'on':''}" style="width:${Math.max(0,r[1]/m*100)}%"></i></span><b>${f(r[1])}</b>`).join('')}</div></figure>`};
V.day=(title,a,b)=>{const p=v=>v/14.4,seg=b>=1440?[[a,1440],[0,b-1440]]:[[a,b]];return b-a>1440?'':`<figure><figcaption>${title}</figcaption><div class="day" aria-hidden="true">${seg.map(s=>`<i style="left:${p(s[0])}%;width:${p(s[1]-s[0])}%"></i>`).join('')}</div><div class="ticks" aria-hidden="true"><span>12 AM</span><span>6 AM</span><span>12 PM</span><span>6 PM</span><span>12 AM</span></div></figure>`};
V.range=(title,lo,hi,bands,v)=>{const x=Math.min(hi,Math.max(lo,v));let p=lo;const on=bands.findIndex(b=>v<b[0]),k=on<0?bands.length-1:on;return`<figure><figcaption>${title}</figcaption><div class="rng" aria-hidden="true">${bands.map((b,i)=>{const w=(b[0]-p)/(hi-lo);p=b[0];return`<i class="${i===k?'on':''}" style="flex:${w} 1 0"></i>`}).join('')}<u style="left:${(x-lo)/(hi-lo)*100}%">${fmt(v,1)}</u></div><div class="ticks">${bands.slice(0,-1).map(b=>`<span style="left:${(b[0]-lo)/(hi-lo)*100}%">${b[0]}</span>`).join('')}</div><p>${bands[k][1]}: ${k?bands[k-1][0]+(k<bands.length-1?' to under ':' and above'):'under '}${k<bands.length-1?bands[k][0]:''}</p></figure>`};
// Lines over time. series: [name, values]; xs: matching x values; xl: how to write an x value.
let live=[];
V.lines=(title,xs,series,xl,f=whole)=>{if(series.some(s=>s[1].some(v=>!(v>=0))))return'';const id='pl'+live.length;live.push([id,xs,series,xl,f]);return`<figure><figcaption>${title}</figcaption>${series.length>1?`<ul class="key in">${series.map((s,i)=>`<li><i style="background:${C[i]}"></i>${s[0]}</li>`).join('')}</ul>`:''}<div class="plot" id="${id}"></div></figure>`};
const nice=m=>{const e=Math.pow(10,Math.floor(Math.log10(m))),r=m/e;return(r<=1?1:r<=2?2:r<=2.5?2.5:r<=5?5:10)*e};
const draw=([id,xs,series,xl,f])=>{const el=$(id);if(!el)return;const W=Math.max(260,el.clientWidth||500),H=200,l=54,r=14,t=10,b=26,all=series.flatMap(s=>s[1]),max=Math.max(...all),step=nice(max/3.2),top=Math.ceil(max/step-1e-9)*step,x0=xs[0],x1=xs[xs.length-1];
const X=v=>l+(v-x0)/(x1-x0)*(W-l-r),Y=v=>t+(1-v/top)*(H-t-b);let g='';for(let v=0;v<=top+1e-6;v+=step)g+=`<line x1="${l}" x2="${W-r}" y1="${Y(v)}" y2="${Y(v)}" stroke="#dde7ea"/><text x="${l-8}" y="${Y(v)+4}" text-anchor="end">${short(v)}</text>`;
const n=Math.min(5,Math.max(1,Math.floor(W/90))),span=x1-x0,xs2=[];const st=Math.max(1,Math.round(nice(span/n)));for(let v=x0;v<=x1+1e-6;v+=st)xs2.push(v);
g+=xs2.map((v,i)=>`<text x="${X(v)}" y="${H-6}" text-anchor="${i===0?'start':X(v)>W-r-22?'end':'middle'}">${xl(v)}</text>`).join('');
const path=a=>a.map((v,i)=>(i?'L':'M')+X(xs[i]).toFixed(1)+' '+Y(v).toFixed(1)).join('');
series.forEach((s,i)=>{if(series.length===1||i===0)g+=`<path d="${path(s[1])}L${X(x1)} ${Y(0)}L${X(x0)} ${Y(0)}Z" fill="${C[i]}" opacity=".1"/>`});
series.forEach((s,i)=>{g+=`<path d="${path(s[1])}" fill="none" stroke="${C[i]}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="${X(x1)}" cy="${Y(s[1][s[1].length-1])}" r="4.5" fill="${C[i]}" stroke="#f8fbfb" stroke-width="2"/>`});
el.innerHTML=`<svg viewBox="0 0 ${W} ${H}" height="${H}" role="img" aria-label="${series.map(s=>s[0]+' from '+f(s[1][0])+' to '+f(s[1][s[1].length-1])).join('; ')}">${g}<g class="cur"></g></svg><div class="tip" hidden></div>`;
const svg=el.firstChild,tip=el.lastChild,cur=svg.querySelector('.cur');
svg.onpointermove=e=>{const k=svg.getBoundingClientRect(),px=(e.clientX-k.left)/k.width*W;let j=0,d=1e9;xs.forEach((x,i)=>{const q=Math.abs(X(x)-px);if(q<d){d=q;j=i}});
cur.innerHTML=`<line x1="${X(xs[j])}" x2="${X(xs[j])}" y1="${t}" y2="${H-b}" stroke="#4d6572"/>`+series.map((s,i)=>`<circle cx="${X(xs[j])}" cy="${Y(s[1][j])}" r="4.5" fill="${C[i]}" stroke="#fff" stroke-width="2"/>`).join('');
tip.hidden=false;tip.innerHTML=xl(xs[j],1)+'<br>'+series.map(s=>s[0]+' <b>'+f(s[1][j])+'</b>').join('<br>');const w=tip.offsetWidth,c=X(xs[j])/W*k.width;tip.style.left=Math.max(0,Math.min(k.width-w,c>k.width/2?c-w-12:c+12))+'px'};
svg.onpointerleave=()=>{cur.innerHTML='';tip.hidden=true}};
V.yr=(v,long)=>long?(v<1?fmt(v*12,0)+' months':'Year '+fmt(v,1)):v===0?'Now':fmt(v,1)+' yr';
V.mo=(v,long)=>long?'Month '+v:v===0?'Now':v+' mo';
const pick=(n)=>{const k=Math.max(1,Math.ceil(n/72)),a=[];for(let i=0;i<n;i+=k)a.push(i);a.push(n);return a};
// Balance left on a fixed-rate loan. r = monthly rate.
V.owe=(title,L,r,n)=>{if(!(L>0&&n>1&&n<=600))return'';const p=r?L*r/(1-Math.pow(1+r,-n)):L/n,a=[L];for(let i=1;i<=n;i++)a.push(Math.max(0,a[i-1]*(1+r)-p));const m=pick(n);return n>=24?V.lines(title,m.map(i=>i/12),[['Balance',m.map(i=>a[i])]],V.yr):V.lines(title,m,[['Balance',m.map(i=>a[i])]],V.mo)};
// Savings with a deposit at the end of every month. r = monthly rate.
V.grow=(title,P,r,D,n)=>{if(!(n>1&&n<=1200))return'';const a=[P],d=[P];for(let i=1;i<=n;i++){a.push(a[i-1]*(1+r)+D);d.push(P+D*i)}const m=pick(n);return V.lines(title,m.map(i=>i/12),[['Balance',m.map(i=>a[i])],['Money you put in',m.map(i=>d[i])]],V.yr)};
window.viz=fn=>{const el=$('viz');const run=()=>{live=[];let h='';try{h=fn()||''}catch(e){}el.innerHTML=/NaN|Infinity/.test(h)?'':h;if(el.innerHTML)live.forEach(draw)};afterCalc(run);let w=innerWidth;addEventListener('resize',()=>{if(innerWidth!==w){w=innerWidth;live.forEach(draw)}});if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>live.forEach(draw))};
})();
"""

HOME_JS = """
(()=>{const f=v=>'$'+Math.round(v).toLocaleString('en-US'),y=v=>v+(v==1?' year':' years'),p=v=>(+v).toFixed(1)+'%';
const M={loan:{k:'Monthly payment',u:'loan-payment-calculator',b:'Open the full loan calculator',s:[['Loan amount',1000,80000,500,25000,f],['Interest rate (APR)',0,30,.1,7.5,p],['Loan term',1,10,1,5,y]],
c:(a,r,n)=>{r/=1200;n*=12;const m=r?a*r/(1-Math.pow(1+r,-n)):a/n;return[money(m),[['Amount borrowed',a],['Interest',m*n-a]]]}},
save:{k:'Balance at the end',u:'compound-interest-calculator',b:'Open the full savings calculator',s:[['Monthly deposit',25,2000,25,200,f],['Yearly return',0,12,.1,4.5,p],['Time',1,40,1,10,y]],
c:(d,r,n)=>{r/=1200;n*=12;const b=r?d*(Math.pow(1+r,n)-1)/r:d*n;return[f(b),[['You put in',d*n],['Interest',b-d*n]]]}},
pay:{k:'Hourly wage',u:'salary-to-hourly',b:'Open the full salary calculator',s:[['Yearly salary',15000,250000,1000,60000,f],['Hours per week',10,60,1,40,v=>v+' hours']],
c:(s,h)=>[money(s/(h*52)),[]]}};
const d=document.querySelector('.demo');if(!d)return;const ins=$('dm-in'),val=$('dm-v'),bar=$('dm-bar'),btn=d.querySelector('.btn');
const go=k=>{const m=M[k];$('dm-k').textContent=m.k;btn.textContent=m.b;btn.href=btn.href.replace(/[^/]+\\/$/,m.u+'/');
ins.innerHTML=m.s.map((s,i)=>`<label for="dm${i}">${s[0]}<output for="dm${i}"></output></label><input type="range" id="dm${i}" min="${s[1]}" max="${s[2]}" step="${s[3]}" value="${s[4]}">`).join('');
const r=[...ins.querySelectorAll('input')],o=[...ins.querySelectorAll('output')],run=()=>{const v=r.map(e=>+e.value);v.forEach((x,i)=>{o[i].textContent=m.s[i][5](x);r[i].setAttribute('aria-valuetext',o[i].textContent)});const[a,parts]=m.c(...v);val.textContent=a;const t=parts.reduce((s,q)=>s+q[1],0);
bar.innerHTML=parts.length?`<div class="bar" aria-hidden="true">${parts.map((q,i)=>`<i style="flex:${q[1]/t} 1 0;background:var(--c${i+1})"></i>`).join('')}</div><ul class="key in" style="margin:8px 0 0">${parts.map((q,i)=>`<li><i style="background:var(--c${i+1})"></i>${q[0]} ${f(q[1])}</li>`).join('')}</ul>`:''};
r.forEach(e=>e.addEventListener('input',run));run()};
const tabs=[...d.querySelectorAll('[role=tab]')];tabs.forEach((t,i)=>{t.onclick=()=>{tabs.forEach(x=>{x.setAttribute('aria-selected',x===t);x.tabIndex=x===t?0:-1});go(t.dataset.k)};t.onkeydown=e=>{const s=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(s){const n=tabs[(i+s+tabs.length)%tabs.length];n.focus();n.click()}}});go('loan')})();
"""
