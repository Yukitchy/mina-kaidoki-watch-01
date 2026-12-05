# 5案を書き出す。python3 tools/mk.py（各案は CSS・ヘッダー・一覧の描き方だけ持つ。データと＋シートは shared/）
import os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
ARCH='<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;800&display=swap" rel="stylesheet">'
CLAMP='display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden'
V={}

# 1 タダヨミ直系: 状態ごとの見出しで区切るリスト。買い時の段だけ黄色い地
V[1]=dict(font='',css=f'''
.hd{{padding-top:18px;padding-bottom:14px;display:flex;gap:12px;align-items:center;border-bottom:1px solid var(--line)}}
.hd h1{{font-size:22px;font-weight:900;color:var(--ac-d);line-height:1.2;letter-spacing:.02em}}
.lead{{font-size:13px;color:var(--sub)}}.lead strong{{font-size:18px;color:var(--ink);margin:0 2px}}
#chips{{border-bottom:1px solid var(--line)}}
section{{padding:18px 0 0}}section.buy{{background:#fdf6dc;margin:14px -16px 0;padding:18px 16px 2px}}
@media(min-width:792px){{section.buy{{border-radius:12px}}}}
section h2{{font-size:18px;font-weight:800;display:flex;align-items:baseline;gap:8px}}section h2 small{{font-size:12px;color:var(--sub)}}
.card{{display:grid;grid-template-columns:84px 1fr;gap:14px;padding:16px 0;border-bottom:1px solid var(--line)}}
section.buy .card{{border-color:#efe3b8}}section.buy .card:last-child{{border:0}}
.th{{width:84px;height:84px;border-radius:8px;background:var(--tile);border:1px solid var(--line);padding:14px}}section.buy .th{{background:#fff}}
.meta{{display:flex;gap:4px;flex-wrap:wrap;margin-bottom:4px}}
.site{{font-size:12px;font-weight:700;background:var(--ac-l);color:var(--ac-d);border-radius:3px;padding:1px 6px}}
.cond{{font-size:12px;font-weight:600;color:var(--sub);border:1px solid var(--line);border-radius:3px;padding:0 6px;background:#fff}}
h3{{font-size:15px;font-weight:800;line-height:1.4;{CLAMP}}}
.pr{{display:flex;align-items:baseline;gap:10px;margin:4px 0 6px;flex-wrap:wrap}}.pr b{{font-size:22px;font-weight:900}}.pr span{{font-size:13px;color:var(--sub);font-weight:600}}
.tags{{display:flex;gap:4px 8px;flex-wrap:wrap;align-items:center}}
.b{{font-size:12px;font-weight:800;border-radius:3px;padding:1px 7px}}
.b.buy{{background:var(--hi)}}.b.near{{border:1px solid var(--ac);color:var(--ac-d);background:#fff}}.b.watch{{border:1px solid var(--line);color:var(--sub);background:#fff}}
.drop{{font-size:12px;color:var(--sub)}}''',
head=f'''<header class="hd">{{mark}}<div><h1>買い時ウォッチ</h1><p class="lead">いま<strong class="num" data-n="buy"></strong>件が買い時</p></div></header>''',
js='''const NOTE={buy:'目標価格を下回りました',near:'目標まで10%以内',watch:'値下がり待ち'};
const card=i=>{const s=W.st(i);return `<article class="card" data-id="${i.id}"><div class="th">${W.img(i.img)}</div><div><div class="meta"><span class="site">${W.SITE[i.site]}</span><span class="cond">${W.E(i.cond)}</span></div>
<h3>${W.E(i.name)}</h3><div class="pr"><b class="num">${W.yen(i.now)}</b><span class="num">目標 ${W.yen(i.target)}</span></div>
<div class="tags"><span class="b ${s}">${s==='buy'?'買い時！':''}${W.gapText(i)}</span><span class="drop num">${W.dropText(i)}</span></div></div></article>`};
W.start({render(L){const g={buy:[],near:[],watch:[]};L.forEach(i=>g[W.st(i)].push(i));
return Object.keys(g).filter(k=>g[k].length).map(k=>`<section class="${k}"><h2>${W.ST[k]}<small>${NOTE[k]}・${g[k].length}件</small></h2>${g[k].map(card).join('')}</section>`).join('')}});''')

# 2 価格メーター: 登録時→目標までの道のりを1本の線で見せる
V[2]=dict(font='',css=f'''
:root{{--bg:#F4F3EF;--ac:#2E7D4F;--ac-d:#246140;--ac-l:#E4F0E8;--hi:#2E7D4F;--near:#D9961A;--off:#A9A498;--line:#E2DFD8;--tile:#F4F3EF;--chipon:#16181d;--max:1040px;--tabon:#16181d;--plus:#2E7D4F}}
.hd{{padding-top:20px;padding-bottom:2px;display:flex;align-items:center;gap:10px}}
.hd h1{{font-size:20px;font-weight:900}}.hd p{{margin-left:auto;font-size:12px;color:var(--sub);font-weight:600;text-align:right}}.hd p b{{font-size:18px;color:var(--ac-d);margin:0 2px}}
#list{{display:grid;gap:10px}}@media(min-width:760px){{#list{{grid-template-columns:1fr 1fr}}}}
.card{{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 16px 14px}}
.card.buy{{--c:#2E7D4F}}.card.near{{--c:#D9961A}}.card.watch{{--c:#A9A498}}
.top{{display:grid;grid-template-columns:52px 1fr;gap:12px;align-items:center}}
.th{{width:52px;height:52px;border-radius:10px;background:var(--tile);padding:9px}}
h3{{font-size:14px;font-weight:700;line-height:1.4;{CLAMP}}}.meta{{font-size:12px;color:var(--sub);margin-top:1px}}
.pr{{display:flex;align-items:flex-end;justify-content:space-between;gap:8px;margin:12px 0 12px}}
.now small{{display:block;font-size:12px;color:var(--sub);font-weight:600}}.now b{{font-size:26px;font-weight:900;line-height:1.1}}
.gp{{text-align:right;font-size:13px;font-weight:800;color:var(--c)}}.watch .gp{{color:var(--sub)}}.near .gp{{color:#9A6500}}
.gp i{{display:inline-block;font-style:normal;font-size:12px;padding:1px 9px;border-radius:999px;margin-bottom:3px;background:var(--c);color:#fff}}
.near .gp i{{background:#FBEDD0;color:#8A5A00}}.watch .gp i{{background:#EFEDE8;color:var(--sub)}}
.m .tr{{position:relative;height:8px;border-radius:4px;background:linear-gradient(90deg,#ECE9E2 80%,#DCEDE2 80%)}}
.m .fl{{position:absolute;left:0;top:0;bottom:0;border-radius:4px;background:var(--c)}}
.m .tg{{position:absolute;top:-5px;bottom:-5px;width:2px;background:var(--ink);left:80%}}
.m .nw{{position:absolute;top:50%;width:18px;height:18px;border-radius:50%;background:#fff;border:4px solid var(--c);transform:translate(-50%,-50%)}}
.m .lb{{position:relative;height:18px;margin-top:9px;font-size:12px;color:var(--sub)}}.lb span{{position:absolute;white-space:nowrap}}.lb .b{{left:80%;transform:translateX(-50%);font-weight:700;color:var(--ink)}}''',
head='''<header class="hd">{mark}<h1>買い時ウォッチ</h1><p>買い時<b class="num" data-n="buy"></b>件<br>ウォッチ中 <span class="num" data-n="all"></span>件</p></header>''',
js='''const pos=i=>{const d=i.start-i.target;if(d<=0)return i.now<=i.target?90:0;return Math.max(0,Math.min(100,(i.start-i.now)/d*80))};
W.start({render:L=>L.map(i=>{const s=W.st(i),p=pos(i).toFixed(1);return `<article class="card ${s}" data-id="${i.id}"><div class="top"><div class="th">${W.img(i.img)}</div><div><h3>${W.E(i.name)}</h3><p class="meta">${W.SITE[i.site]}・${W.E(i.cond)}・${i.ago}</p></div></div>
<div class="pr"><p class="now"><small>いま</small><b class="num">${W.yen(i.now)}</b></p><p class="gp"><i>${W.ST[s]}</i><br><span class="num">${W.gapText(i)}</span></p></div>
<div class="m" role="img" aria-label="登録時${W.yen(i.start)}から目標${W.yen(i.target)}に対して現在${W.yen(i.now)}"><div class="tr"><i class="fl" style="width:${p}%"></i><i class="tg"></i><i class="nw" style="left:${p}%"></i></div>
<div class="lb num"><span>登録時 ${W.yen(i.start)}</span><span class="b">目標 ${W.yen(i.target)}</span></div></div></article>`}).join('')});''')

# 3 値札グリッド: 画像を大きく2列。買い時は画像の下端に赤い帯
V[3]=dict(font=ARCH,css=f'''
:root{{--ac:#E0483A;--ac-d:#B8362A;--ac-l:#FCE9E6;--hi:#E0483A;--near:#16181d;--off:#C6C2BC;--tile:#F3F1ED;--line:#E6E3DE;--chipon:#16181d;--max:1120px;--tabon:#16181d}}
.hd{{padding-top:18px;padding-bottom:4px}}.hd .t{{display:flex;align-items:center;gap:10px}}.hd h1{{font-size:22px;font-weight:900;letter-spacing:.04em}}
.sum{{display:flex;gap:18px;margin-top:12px;font-size:12px;color:var(--sub);font-weight:700}}.sum b{{font:800 24px/1 Archivo,sans-serif;color:var(--ink);margin-right:4px}}.sum .k b{{color:var(--ac)}}
#list{{display:grid;grid-template-columns:1fr 1fr;gap:22px 12px;padding-top:4px}}
@media(min-width:700px){{#list{{grid-template-columns:repeat(3,1fr);gap:28px 18px}}}}@media(min-width:1000px){{#list{{grid-template-columns:repeat(4,1fr)}}}}
.card{{min-width:0;border-radius:10px}}
.th{{position:relative;aspect-ratio:1;border-radius:10px;background:var(--tile);padding:24%;overflow:hidden}}
.flag{{position:absolute;left:0;right:0;bottom:0;background:var(--ac);color:#fff;font-size:14px;font-weight:900;padding:7px 10px;display:flex;justify-content:space-between;align-items:baseline;gap:6px}}
.flag em{{font:800 15px Archivo,sans-serif;font-style:normal}}.flag.near{{background:#16181d}}
.meta{{font-size:12px;color:var(--sub);font-weight:600;margin-top:9px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
h3{{font-size:13px;font-weight:700;line-height:1.45;min-height:2.9em;{CLAMP}}}
.pr{{margin-top:6px;display:flex;justify-content:space-between;align-items:baseline;gap:6px;font:800 24px/1.1 Archivo,sans-serif;letter-spacing:-.01em}}.pr em{{font:700 13px Archivo,sans-serif;font-style:normal;color:var(--ac-d)}}.buy .pr{{color:var(--ac)}}
.tg{{font-size:12px;color:var(--sub);font-weight:600;margin-top:3px}}.tg em{{font:700 12px Archivo,sans-serif;font-style:normal;color:var(--ac-d)}}''',
head='''<header class="hd"><div class="t">{mark}<h1>買い時ウォッチ</h1></div><p class="sum"><span class="k"><b data-n="buy"></b>買い時</span><span><b data-n="near"></b>あと少し</span><span><b data-n="watch"></b>監視中</span></p></header>''',
js='''W.start({render:L=>L.map(i=>{const s=W.st(i),g=W.gap(i);
const flag=s==='buy'?`<span class="flag">買い時！<em>−${W.yen(-g)}</em></span>`:s==='near'?`<span class="flag near">あと少し<em>+${W.yen(g)}</em></span>`:'';
return `<article class="card ${s}" data-id="${i.id}"><div class="th">${W.img(i.img)}${flag}</div><p class="meta">${W.SITE[i.site]}・${W.E(i.cond)}</p><h3>${W.E(i.name)}</h3>
<p class="pr"><span>${W.yen(i.now)}</span>${W.drop(i)>0?`<em title="登録時から">↓${W.rate(i)}%</em>`:''}</p><p class="tg">目標 ${W.yen(i.target)}</p></article>`}).join('')});''')

# 4 台帳: 1行1商品の表。数字は右揃え、状態は左の色線だけ
V[4]=dict(font='',css='''
:root{--ink:#111;--ac:#111;--ac-d:#111;--ac-l:#EEF3EF;--hi:#1E8C45;--near:#D08A00;--off:#BDBDBD;--line:#E7E7E7;--tile:#F4F4F4;--max:1080px;--plus:#111;--tabon:#111;--chipon:#111}
.hd{display:flex;align-items:center;gap:10px;padding-top:14px;padding-bottom:12px}.hd .mark{width:28px;height:28px}.hd h1{font-size:17px;font-weight:800}.hd .up{margin-left:auto;font-size:12px;color:var(--sub)}
.stat{display:grid;grid-template-columns:repeat(3,1fr);border-top:2px solid #111;border-bottom:1px solid #111;max-width:calc(var(--max) - 32px);margin:0 auto}
@media(max-width:1080px){.stat{margin:0 16px}}
.stat div{padding:10px 0 10px 12px;border-left:1px solid var(--line)}.stat div:first-child{border:0;padding-left:0}
.stat span{font-size:12px;font-weight:700;display:flex;gap:6px;align-items:center}.stat b{display:block;font-size:30px;font-weight:800;line-height:1.15}
#list{--cols:4px 40px minmax(0,1fr) 82px 62px}
@media(min-width:820px){#list{--cols:4px 44px minmax(0,1fr) 128px 96px 96px 84px 64px 72px}}
.thd,.r{display:grid;grid-template-columns:var(--cols);gap:10px;align-items:center}
.thd{font-size:12px;color:var(--sub);font-weight:700;padding:8px 0;border-bottom:1px solid #111}
.r{padding:10px 0;border-bottom:1px solid var(--line)}
.r.buy{--c:#1E8C45}.r.near{--c:#D08A00}.r.watch{--c:#BDBDBD}
.rule{align-self:stretch;border-radius:2px;background:var(--c)}
.th{width:40px;height:40px;background:var(--tile);border-radius:6px;padding:6px}@media(min-width:820px){.th{width:44px;height:44px}}
.nm h3{font-size:13px;font-weight:700;line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}.nm p{font-size:12px;color:var(--sub);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.n{text-align:right;font-variant-numeric:tabular-nums;font-size:13px;white-space:nowrap}.now b{font-size:15px;font-weight:800;display:block}.n small{font-size:12px;color:var(--sub);display:block}
.df b{font-size:15px;font-weight:800;color:var(--c)}.watch .df b{color:var(--sub)}.near .df b{color:#B87800}
.c{font-size:12px;color:var(--sub);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pc{display:none}@media(min-width:820px){.pc{display:block}.sp{display:none}}''',
head='''<header class="hd">{mark}<h1>買い時ウォッチ</h1><span class="up num">12/5 14:32 更新</span></header>
<div class="stat"><div><span><i class="dot buy"></i>買い時</span><b class="num" data-n="buy"></b></div><div><span><i class="dot near"></i>あと少し</span><b class="num" data-n="near"></b></div><div><span><i class="dot watch"></i>監視中</span><b class="num" data-n="watch"></b></div></div>''',
js='''const sg=g=>(g<0?'−':g>0?'+':'±')+Math.abs(g).toLocaleString('ja-JP');
W.start({render:L=>`<div class="thd"><span></span><span></span><span>商品</span><span class="pc">出品元</span><span class="n">いま</span><span class="n pc">目標</span><span class="n">目標比</span><span class="n pc">下落率</span><span class="n pc">更新</span></div>`+L.map(i=>{const s=W.st(i);
return `<div class="r ${s}" data-id="${i.id}"><i class="rule"></i><div class="th">${W.img(i.img)}</div><div class="nm"><h3>${W.E(i.name)}</h3><p>${W.E(i.cond)}<span class="sp">・${W.SITE[i.site]}</span></p></div>
<span class="c pc">${W.SITE[i.site]}</span><span class="n now"><b>${W.yen(i.now)}</b><small class="sp">目標 ${W.yen(i.target)}</small></span><span class="n pc">${W.yen(i.target)}</span>
<span class="n df"><b>${sg(W.gap(i))}</b><small class="sp">${W.ST[s]}</small></span><span class="n pc">${W.drop(i)>0?'−'+W.rate(i)+'%':'—'}</span><span class="n pc c">${i.ago}</span></div>`}).join('')});''')

# 5 買い時だけ主役: 上に買い時の大カードを横送り、残りは目標までの達成率リング
V[5]=dict(font=ARCH,css=f'''
:root{{--ac:#1C2541;--ac-d:#1C2541;--ac-l:#E7E9F0;--hi:#F2C94C;--near:#5B7BD5;--off:#BFC3CC;--bg:#F6F6F3;--line:#E3E3DE;--tile:#EEF0F4;--plus:#F2C94C;--plus-ink:#1C2541;--max:1080px;--mark:#F2C94C}}
.top{{background:var(--ac);color:#fff}}.top .hd{{padding-top:16px;padding-bottom:22px}}
.hd .t{{display:flex;gap:10px;align-items:center;font-size:15px;font-weight:800}}.hd .mark{{width:28px;height:28px}}
.big{{margin-top:16px;font-size:13px;font-weight:700;color:#C9CEDC}}.big b{{display:inline-block;font:800 56px/1 Archivo,sans-serif;color:var(--hi);margin-right:8px;vertical-align:-6px}}.big strong{{font-size:20px;color:#fff}}
#chips{{padding-top:14px}}
section{{margin-top:8px}}section+section{{margin-top:22px}}
section h2{{font-size:16px;font-weight:800;margin-bottom:10px;display:flex;gap:8px;align-items:baseline}}section h2 small{{font-size:12px;color:var(--sub)}}
.hero{{display:grid;grid-auto-flow:column;grid-auto-columns:min(78%,300px);gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -16px;padding:2px 16px 6px;scrollbar-width:none}}.hero::-webkit-scrollbar{{display:none}}
@media(min-width:900px){{.hero{{grid-auto-flow:row;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));margin:0;padding:2px 0 6px;overflow:visible}}}}
.hc{{scroll-snap-align:start;background:#fff;border-radius:16px;overflow:hidden;border:1px solid var(--line);min-width:0}}
.hc .th{{height:148px;background:var(--tile);padding:28px 0;position:relative}}.hc .pic{{width:auto;margin:0 auto}}
.rib{{position:absolute;left:12px;top:12px;background:var(--hi);color:var(--ac);font-size:13px;font-weight:900;padding:3px 11px;border-radius:999px}}
.hc .bd{{padding:12px 14px 16px}}.meta{{font-size:12px;color:var(--sub);font-weight:600}}
.hc h3{{font-size:14px;font-weight:700;line-height:1.4;margin-top:2px;min-height:2.8em;{CLAMP}}}
.hc .pr{{font:800 30px/1.1 Archivo,sans-serif;margin-top:8px}}
.gp{{display:inline-block;margin-top:6px;font-size:13px;font-weight:800;background:#FBF1CF;padding:2px 8px;border-radius:4px}}
.rows{{background:#fff;border:1px solid var(--line);border-radius:16px;padding:0 14px}}
@media(min-width:900px){{.rows{{display:grid;grid-template-columns:1fr 1fr;column-gap:32px;padding:0 20px}}}}
.r{{display:grid;grid-template-columns:52px minmax(0,1fr) auto;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line)}}.r:last-child{{border:0}}
@media(min-width:900px){{.r:nth-last-child(2):nth-child(odd){{border:0}}}}
.ring{{position:relative;width:52px;height:52px}}.ring svg{{width:52px;height:52px;transform:rotate(-90deg)}}.ring b{{position:absolute;inset:0;display:grid;place-items:center;font:800 13px Archivo,sans-serif}}
.r h3{{font-size:13px;font-weight:700;line-height:1.4;{CLAMP}}}
.r .n{{text-align:right;white-space:nowrap}}.r .n b{{display:block;font:800 17px/1.2 Archivo,sans-serif}}.r .n small{{font-size:12px;color:var(--sub);font-weight:600}}''',
head='''<header class="top"><div class="hd"><div class="t">{mark}買い時ウォッチ</div><p class="big"><b data-n="buy"></b><strong>件が買い時</strong>　ウォッチ中 <span data-n="all"></span>件</p></div></header>''',
js='''const ring=i=>{const p=Math.min(100,Math.round(i.target/i.now*100)),C=2*Math.PI*21,col=W.st(i)==='near'?'var(--near)':'var(--off)';
return `<div class="ring" aria-label="目標の${p}%"><svg viewBox="0 0 52 52"><circle cx="26" cy="26" r="21" fill="none" stroke="#ECEDF1" stroke-width="5"/><circle cx="26" cy="26" r="21" fill="none" stroke="${col}" stroke-width="5" stroke-linecap="round" stroke-dasharray="${(C*p/100).toFixed(1)} ${C.toFixed(1)}"/></svg><b>${p}%</b></div>`};
W.start({render(L){const b=L.filter(i=>W.st(i)==='buy'),r=L.filter(i=>W.st(i)!=='buy');
return (b.length?`<section><h2>いま買い時<small>目標価格を下回った ${b.length}件</small></h2><div class="hero">${b.map(i=>`<article class="hc" data-id="${i.id}"><div class="th">${W.img(i.img)}<span class="rib">買い時！</span></div><div class="bd"><p class="meta">${W.SITE[i.site]}・${W.E(i.cond)}</p><h3>${W.E(i.name)}</h3><p class="pr">${W.yen(i.now)}</p><span class="gp">${W.gapText(i)}</span></div></article>`).join('')}</div></section>`:'')
+(r.length?`<section><h2>値下がり待ち<small>リングは目標価格までの近さ</small></h2><div class="rows">${r.map(i=>`<div class="r" data-id="${i.id}">${ring(i)}<div><h3>${W.E(i.name)}</h3><p class="meta">${W.SITE[i.site]}・${i.ago}</p></div><p class="n"><b>${W.yen(i.now)}</b><small>あと${W.yen(W.gap(i))}</small></p></div>`).join('')}</div></section>`:'')}});''')

T='''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">
<title>買い時ウォッチ 案{n}</title><link rel="icon" href="../favicon.svg">{font}<link rel="stylesheet" href="../shared/base.css"><style>{css}</style></head>
<body>{head}<nav id="chips" aria-label="絞り込み"></nav><main id="list"></main><script src="../shared/core.js"></script><script>
{js}
document.querySelectorAll('[data-mark]').forEach(e=>e.outerHTML=W.mark);</script></body></html>'''
for n,v in V.items():
    os.makedirs(str(n),exist_ok=True)
    open(f'{n}/index.html','w').write(T.format(n=n,font=v['font'],css=v['css'],head=v['head'].replace('{mark}','<i data-mark></i>'),js=v['js']))
open('favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="M4 6v9.5L17.5 29 29 17.5 15.5 4H6a2 2 0 0 0-2 2z" fill="#0097a0"/><circle cx="10" cy="10" r="2.3" fill="#fff"/><path d="M17 12v9m-3.5-3.5L17 21l3.5-3.5" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
print('ok')
