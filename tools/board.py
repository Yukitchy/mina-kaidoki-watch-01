# 見比べボードを作る。python3 tools/board.py
import html
U='https://yukitchy.github.io/mina-kaidoki-watch-01/'
A=[
(1,'タダヨミ直系の見出しリスト','タダヨミと同じティールと黄色。「買い時／あと少し／監視中」の見出しで段を分け、買い時の段だけ黄色い地に置く。カードは左に画像、右に「いまの価格・目標価格・差額」の3点。',['強さ','買い時は黄色い地の段と黄色いバッジ。中くらい'],'タダヨミから来た人が迷わない。状態ごとに上から読める'),
(2,'目標までの道のりメーター','各カードに1本の線。左端が登録した時の価格、黒い縦線が目標価格。丸い印が今の価格で、目標の線を越えると緑の区間に入る。',['強さ','緑の丸と「買い時」の札。値下がりの進み具合が一目で分かる'],'「あとどれくらい下がるか」を毎日眺めたい人向け'),
(3,'画像を大きく見せる値札グリッド','2列のグリッドで画像を主役にする。買い時の商品は画像の下端に赤い帯「買い時！ −¥220」を敷き、価格も赤。あと少しは黒い帯、監視中は帯なし。',['強さ','いちばん強い。赤い帯で遠くからでも分かる'],'フリマの一覧に近い見た目。トレカや雑貨を眺めて選ぶ時に強い'),
(4,'1行1商品の台帳','表のように1行に1商品。数字は右揃えで縦に揃い、状態は左端の色線だけで見せる。PCでは出品元・下落率・更新時刻の列が増える。',['強さ','いちばん弱い。色線と「目標比」の数字の色だけ'],'ウォッチ数が多くなっても1画面で見渡せる。PCで管理したい人向け'),
(5,'買い時だけを主役にする2段構え','上に紺の帯で「5件が買い時」を大きく出し、買い時の商品だけ大きなカードで横に送る。残りは下の一覧で、目標価格までの近さをリングの％で見せる。',['強さ','買い時は大カード＋黄色い札。それ以外は控えめ'],'開いた瞬間に「今日買うもの」だけ分かる。通知から開く使い方に合う'),
]
E=html.escape
cards=''.join(f'''<article><div class="tx"><div class="h"><b>{n}</b><h2>{E(t)}</h2></div><p>{E(d)}</p>
<dl><dt>{k}</dt><dd>{E(v)}</dd></dl><p class="u">向き: {E(u)}</p>
<a class="op" href="{n}/" target="_blank" rel="noopener">案{n}を触って試す →</a></div>
<div class="im"><a class="sp" href="{n}/" target="_blank" rel="noopener"><img src="shots/{n}-sp.jpg" alt="案{n} スマホ表示" loading="lazy"></a><a class="sp" href="{n}/?add" target="_blank" rel="noopener"><img src="shots/{n}-add.jpg" alt="案{n} ＋で開く追加シート" loading="lazy"></a><a class="pc" href="{n}/" target="_blank" rel="noopener"><img src="shots/{n}-pc.jpg" alt="案{n} PC表示" loading="lazy"></a></div></article>''' for n,t,d,(k,v),u in A)
open('index.html','w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>買い時ウォッチ（仮）見た目5案 | 見比べボード</title>
<meta property="og:title" content="買い時ウォッチ（仮）見た目5案"><meta property="og:description" content="自分で決めた買い時価格まで下がった商品を、Amazon・メルカリ・Yahooから一覧にするサービスの見た目を5通り比べる。">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}shots/1-pc.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%23111'/%3E%3Cpath d='M5 3.5v9l7.5-4.5z' fill='%230097a0'/%3E%3C/svg%3E">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#F3F1EC;color:#151413;font:15px/1.7 "Noto Sans JP",sans-serif}}
.w{{max-width:1360px;margin:0 auto;padding:0 20px}}
header{{display:grid;grid-template-columns:150px 1fr;gap:26px;align-items:end;padding:30px 0 22px;border-bottom:4px solid #151413}}
header img{{width:150px;display:block}}.tag{{display:inline-block;background:#151413;color:#fff;font:700 12px/1 "Noto Sans JP";padding:6px 9px;letter-spacing:.06em}}
h1{{font:900 clamp(26px,4.4vw,40px)/1.2 "Noto Sans JP";margin:10px 0 12px}}
.say{{background:#fff;border:2px solid #151413;padding:14px 18px;max-width:860px;position:relative;margin:0}}
.say::before{{content:"";position:absolute;left:-12px;bottom:22px;border:10px solid transparent;border-right-color:#151413;border-left:0}}
.brief{{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid #151413}}.brief div{{padding:14px 16px 14px 0}}.brief b{{display:block;font:700 12px "Noto Sans JP";color:#77716A;letter-spacing:.08em}}
article{{display:grid;grid-template-columns:380px 1fr;gap:36px;padding:40px 0;border-bottom:1px solid #151413}}
.h{{display:flex;gap:14px;align-items:flex-end;margin-bottom:12px}}.h b{{font:900 72px/.8 Archivo;font-stretch:62%;color:#00737a}}
h2{{font:900 22px/1.3 "Noto Sans JP";margin:0}}.tx>p{{margin:0 0 14px;font-size:14px}}
dl{{display:grid;grid-template-columns:56px 1fr;gap:6px 12px;margin:0 0 14px;font-size:14px;border-top:2px solid #151413;padding-top:12px}}dt{{font-weight:700;color:#00737a}}dd{{margin:0}}
.u{{color:#6E695F}}.op{{display:block;text-align:center;background:#151413;color:#fff;text-decoration:none;font-weight:700;padding:14px}}.op:hover{{background:#00737a}}
.im{{display:grid;grid-template-columns:200px 200px 1fr;gap:16px;align-items:end}}
.pc,.sp{{display:block;border:2px solid #151413;overflow:hidden}}.pc img,.sp img{{width:100%;display:block}}.sp{{border-radius:18px}}
.notes{{padding:24px 0 60px;font-size:14px}}.notes h3{{font:900 16px "Noto Sans JP";margin:0 0 8px}}.notes ul{{margin:0;padding-left:1.2em}}
@media(max-width:960px){{article{{grid-template-columns:1fr}}header{{display:block}}header img{{width:84px;float:left;margin:0 14px 6px 0}}.say{{clear:both;margin-top:14px}}.say::before{{display:none}}.brief{{grid-template-columns:1fr 1fr}}.im{{grid-template-columns:1fr 1fr}}.im .pc{{grid-column:1/-1}}}}
</style></head><body><div class="w">
<header><img src="mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><h1>買い時ウォッチ（仮）見た目 5案</h1>
<p class="say">自分で決めた「買い時価格」まで下がった商品を一覧にするサービスの見た目を、5通り作りました。骨格はタダヨミと同じで、ヘッダー、絞り込みチップ、カードの一覧、下のタブバーの順です。違いは色、カードの密度、価格の見せ方、「買い時」の目立たせ方。どの案も、出品元と状態のチップで実際に絞り込めます。下中央の＋を押すと「欲しいもの追加」が開き、入れた商品は一覧に足されます。触ってから番号を教えてください。</p></div></header>
<div class="brief"><div><b>対象</b>Amazon（新品）とメルカリ・ヤフオク・Yahoo!フリマ・Yahoo!ショッピング</div><div><b>判定</b>目標以下＝買い時／目標の10%以内＝あと少し／それ以外＝監視中</div><div><b>主な画面</b>スマホ。PC幅でも崩れない</div><div><b>本実装</b>番号が決まってから</div></div>
<main>{cards}</main>
<div class="notes"><h3>5案に共通の決まりごと</h3><ul><li>商品と価格は実在の型番を使ったサンプルです。画像は線画の仮置きで、本実装では出品ページの写真に差し替えます。</li><li>並び順は「買い時→あと少し→監視中」。同じ状態の中では目標に近い順です。</li><li>＋で追加した商品は、仮に目標より18%高い価格の「監視中」で一覧に入ります。保存はされず、再読み込みで元に戻ります。</li><li>下のタブはウォッチ以外まだ飾りです。</li></ul></div>
</div></body></html>''')
print('ok')
