// 全案共通: データ・状態判定・絞り込み・タブバー・追加シート。各案は W.start({render}) で一覧の描き方だけ渡す
const W=(()=>{
const SITE={amz:'Amazon',mer:'メルカリ',yauc:'ヤフオク',yfm:'Yahoo!フリマ',ysh:'Yahoo!ショッピング'};
const FAM={amz:'amz',mer:'mer',yauc:'y',yfm:'y',ysh:'y'};
const ST={buy:'買い時',near:'あと少し',watch:'監視中'};
// サンプル。start=登録した時の価格
const I=[
{id:1,name:'Samsung 990 PRO 2TB NVMe SSD',img:'ssd',site:'amz',cond:'新品',now:22980,target:24000,start:29800,ago:'3分前'},
{id:2,name:'トレカ用キーホルダー ローダー型 35pt 5個セット',img:'loader',site:'mer',cond:'未使用に近い',now:980,target:1200,start:1800,ago:'12分前'},
{id:3,name:'Sony WH-1000XM5 ブラック',img:'phones',site:'yauc',cond:'中古・目立った傷なし',now:27000,target:30000,start:34500,ago:'25分前'},
{id:4,name:'SanDisk Extreme PRO SDXC 128GB',img:'sd',site:'amz',cond:'新品',now:3480,target:3980,start:4580,ago:'1時間前'},
{id:5,name:'Peak Design スライドライト カメラストラップ',img:'strap',site:'mer',cond:'中古・やや傷あり',now:5200,target:6000,start:7400,ago:'2時間前'},
{id:6,name:'Crucial T500 1TB NVMe SSD',img:'ssd',site:'ysh',cond:'新品',now:11880,target:11000,start:14980,ago:'8分前'},
{id:7,name:'FUJIFILM XF35mmF2 R WR',img:'lens',site:'yauc',cond:'中古・美品',now:29800,target:28000,start:36000,ago:'40分前'},
{id:8,name:'Nintendo Switch 有機ELモデル ホワイト',img:'console',site:'yfm',cond:'中古・目立った傷なし',now:26500,target:25000,start:31800,ago:'1時間前'},
{id:9,name:'Anker 737 Power Bank 24000mAh',img:'battery',site:'amz',cond:'新品',now:13990,target:9990,start:15990,ago:'5分前'},
{id:10,name:'Kindle Paperwhite 16GB 広告なし',img:'ereader',site:'mer',cond:'中古・美品',now:14800,target:12000,start:16500,ago:'30分前'},
{id:11,name:'トレカ硬質ケース スリーブ付き 100枚',img:'sleeve',site:'ysh',cond:'新品',now:1280,target:1100,start:1480,ago:'3時間前'},
];
// 商品画像の代わりの線画（本実装では出品ページの画像に差し替え）
const IMG={
ssd:'<rect x="6" y="22" width="52" height="20" rx="2"/><rect x="12" y="27" width="18" height="10" rx="1"/><path d="M36 27h14M36 32h14M36 37h8"/>',
loader:'<circle cx="32" cy="9" r="5"/><rect x="18" y="16" width="28" height="40" rx="3"/><rect x="23" y="21" width="18" height="27" rx="1"/>',
phones:'<path d="M14 38v-6a18 18 0 0 1 36 0v6"/><rect x="8" y="36" width="11" height="19" rx="4"/><rect x="45" y="36" width="11" height="19" rx="4"/>',
sd:'<path d="M18 8h22l8 8v40H18z"/><path d="M24 8v9M30 8v9M36 8v9"/><path d="M24 42h18"/>',
strap:'<path d="M9 42c10-20 36-20 46 0"/><path d="M15 45c8-13 26-13 34 0"/><rect x="4" y="42" width="11" height="10" rx="2"/><rect x="49" y="42" width="11" height="10" rx="2"/>',
lens:'<rect x="14" y="20" width="36" height="34" rx="3"/><path d="M18 12h28v8H18z"/><path d="M21 34v14M27 34v14M33 34v14M39 34v14M45 34v14"/>',
console:'<rect x="5" y="20" width="54" height="26" rx="8"/><rect x="18" y="24" width="28" height="18" rx="1"/><circle cx="11.5" cy="29" r="2"/><circle cx="52.5" cy="37" r="2"/>',
battery:'<rect x="20" y="8" width="24" height="48" rx="5"/><path d="M26 18h12M26 24h12M26 30h12M28 46h8"/>',
ereader:'<rect x="16" y="6" width="32" height="52" rx="4"/><rect x="20" y="11" width="24" height="37"/><path d="M24 18h16M24 24h16M24 30h11"/>',
sleeve:'<path d="M21 10h29v44"/><rect x="14" y="16" width="30" height="42" rx="2"/><rect x="19" y="22" width="20" height="30" rx="1"/>',
box:'<path d="M10 22l22-10 22 10v24L32 56 10 46z"/><path d="M10 22l22 10 22-10M32 32v24"/>',
};
const E=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const yen=n=>'¥'+Math.round(n).toLocaleString('ja-JP');
const st=i=>i.now<=i.target?'buy':i.now<=i.target*1.1?'near':'watch';
const gap=i=>i.now-i.target;
const gapText=i=>gap(i)<0?`目標より${yen(-gap(i))}安い`:gap(i)===0?'目標ちょうど':`目標まであと${yen(gap(i))}`;
const drop=i=>i.start-i.now, rate=i=>Math.round(drop(i)/i.start*100);
const dropText=i=>drop(i)>0?`登録時から −${yen(drop(i))}（−${rate(i)}%）`:'登録したばかり';
const img=k=>`<svg class="pic" viewBox="0 0 64 64" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${IMG[k]||IMG.box}</svg>`;
const mark=`<svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><path d="M4 6v9.5L17.5 29 29 17.5 15.5 4H6a2 2 0 0 0-2 2z" fill="var(--mark,var(--ac))"/><circle cx="10" cy="10" r="2.3" fill="#fff"/><path d="M17 12v9m-3.5-3.5L17 21l3.5-3.5" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const S={site:'all',st:'',tab:'watch'};
const ORD={buy:0,near:1,watch:2};
const list=()=>{const L=I.filter(i=>(S.site==='all'||FAM[i.site]===S.site)&&(!S.st||st(i)===S.st)&&(S.tab!=='down'||drop(i)>0));
  return S.tab==='set'?[]:S.tab==='hist'?L.reverse():S.tab==='down'?L.sort((a,b)=>rate(b)-rate(a)):L.sort((a,b)=>ORD[st(a)]-ORD[st(b)]||a.now/a.target-b.now/b.target)};
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
let V;
function draw(){
  const L=list();$('#list').innerHTML=L.length?V.render(L):`<p class="empty">${S.tab==='set'?'通知の設定はこれから作ります':'この条件の商品はありません'}</p>`;
  for(const k in ST)$$(`[data-n=${k}]`).forEach(e=>e.textContent=I.filter(i=>st(i)===k).length);
  $$('[data-n=all]').forEach(e=>e.textContent=I.length);
  $$('#chips .chip').forEach(b=>b.setAttribute('aria-pressed',b.dataset.site?S.site===b.dataset.site:S.st===b.dataset.st));
}
const ico={
watch:'<path d="M8 6h13M8 12h13M8 18h13"/><circle cx="4" cy="6" r="1"/><circle cx="4" cy="12" r="1"/><circle cx="4" cy="18" r="1"/>',
down:'<path d="M3 6l7 7 4-4 7 7"/><path d="M15 16h6v-6"/>',
hist:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
set:'<path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/>',
};
const svg=(p,c='')=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" ${c}>${p}</svg>`;
function start(v){
  V=v;
  $('#chips').innerHTML=`<div class="row" role="group" aria-label="出品元">${[['all','すべて'],['amz','Amazon'],['mer','メルカリ'],['y','Yahoo']].map(([k,t])=>`<button class="chip" data-site="${k}">${t}</button>`).join('')}</div>
<div class="row" role="group" aria-label="状態">${Object.keys(ST).map(k=>`<button class="chip" data-st="${k}"><i class="dot ${k}"></i>${ST[k]}<span class="cn num" data-n="${k}"></span></button>`).join('')}</div>`;
  $('#chips').onclick=e=>{const b=e.target.closest('.chip');if(!b)return;
    if(b.dataset.site)S.site=b.dataset.site;else S.st=S.st===b.dataset.st?'':b.dataset.st;draw()};
  document.body.insertAdjacentHTML('beforeend',`<nav class="tabs" aria-label="メニュー"><div class="in">
<a data-tab="watch" aria-current="page">${svg(ico.watch)}<span>ウォッチ</span></a><a data-tab="down">${svg(ico.down)}<span>値下がり</span></a>
<button class="plus" type="button" aria-label="欲しいものを追加">${svg('<path d="M12 5v14M5 12h14"/>','stroke-width="2.6"')}</button>
<a data-tab="hist">${svg(ico.hist)}<span>履歴</span></a><a data-tab="set">${svg(ico.set)}<span>設定</span></a></div></nav>
<dialog id="add" aria-labelledby="addh"><form id="addf" novalidate><div class="grab"></div><h2 id="addh">欲しいものを追加</h2>
<label class="f"><span>商品名またはURL</span><input class="fi" name="name" autocomplete="off" placeholder="例: Crucial T500 1TB"></label>
<label class="f"><span>買い時価格（この値段以下になったら知らせる）</span><span class="yen"><i>¥</i><input class="fi num" name="target" inputmode="numeric" autocomplete="off" placeholder="10,000"></span></label>
<fieldset class="f"><legend>探すサイト</legend><div class="opts">${Object.entries(SITE).map(([k,t])=>`<label class="opt"><input type="checkbox" name="site" value="${k}" checked><span>${t}</span></label>`).join('')}</div></fieldset>
<fieldset class="f"><legend>状態</legend><div class="seg"><label><input type="radio" name="cond" value="新品"><span>新品だけ</span></label><label><input type="radio" name="cond" value="中古" checked><span>中古・フリマもOK</span></label></div></fieldset>
<p class="err" aria-live="polite"></p>
<div class="act"><button type="button" class="cancel">やめる</button><button class="go">ウォッチに追加</button></div></form></dialog>`);
  /* タブ切替=案1 バネ 0.38s（ウリドキ tab-anim.js と同じ動き）。タブが変わった時だけ body.sw を付け直す。向き(--d)も渡す */
  const T=['watch','down','hist','set'];let tm;document.body.dataset.tab=S.tab;
  $('.tabs').addEventListener('click',e=>{const a=e.target.closest('[data-tab]');if(!a||a.dataset.tab===S.tab)return;
    const b=document.body;b.style.setProperty('--d',T.indexOf(a.dataset.tab)>T.indexOf(S.tab)?1:-1);
    S.tab=b.dataset.tab=a.dataset.tab;$$('.tabs [data-tab]').forEach(x=>x===a?x.setAttribute('aria-current','page'):x.removeAttribute('aria-current'));
    draw();scrollTo(0,0);b.classList.remove('sw');void b.offsetWidth;b.classList.add('sw');clearTimeout(tm);tm=setTimeout(()=>b.classList.remove('sw'),700)});
  const dlg=$('#add'),f=$('#addf');const F=n=>f.elements[n];
  $('.plus').onclick=()=>{f.reset();$('.err').textContent='';dlg.showModal()};
  $('.cancel').onclick=()=>dlg.close();
  dlg.onclick=e=>{if(e.target===dlg)dlg.close()};
  F("target").oninput=e=>{const d=e.target.value.replace(/[^\d０-９]/g,'').replace(/[０-９]/g,c=>String.fromCharCode(c.charCodeAt(0)-65248));e.target.value=d?(+d).toLocaleString('ja-JP'):''};
  f.onsubmit=e=>{e.preventDefault();
    const name=F("name").value.trim(),t=+F("target").value.replace(/\D/g,''),sites=$$('#addf [name=site]:checked').map(x=>x.value);
    const err=!name?'商品名を入れてください':!t?'買い時価格を入れてください':!sites.length?'探すサイトを1つ以上選んでください':'';
    if(err){$('.err').textContent=err;return}
    const now=Math.round(t*1.18/10)*10,it={id:Date.now(),name,img:'box',site:sites[0],cond:F("cond").value==='新品'?'新品':'中古・フリマ',now,target:t,start:now,ago:'たった今'};
    I.push(it);S.site='all';S.st='';dlg.close();draw();
    const c=$(`[data-id="${it.id}"]`);if(c){c.scrollIntoView({block:'center',inline:'center'});c.classList.add('fresh')}};
  draw();
  if(location.search.includes('add')){$('.plus').click();F("name").value='Crucial T500 1TB';F("target").value='11,000'}
}
return {I,SITE,ST,E,yen,st,gap,gapText,drop,rate,dropText,img,mark,start};
})();
