// 5案を実ブラウザで押して確かめ、PC/スマホ/追加シートを撮る。node tools/check.js（:8817 で配信中に）
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.env.U||'http://localhost:8817/';
(async()=>{const b=await chromium.launch({channel:'chrome'});let bad=0;
const ok=(c,m)=>{if(!c||process.env.V)console.log((c?'✅':'❌')+' '+m);if(!c)bad++};
for(const n of [1,2,3,4,5]){
 for(const [w,h,tag] of [[1440,900,'pc'],[390,844,'sp']]){
  const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto(U+n+'/');await p.waitForTimeout(700);
  const cnt=()=>p.locator('[data-id]').count();
  ok(await cnt()===11,`案${n}${tag} 11件表示`);
  await p.click('#chips [data-site=mer]');ok(await cnt()===3,`案${n}${tag} メルカリで3件`);
  await p.click('#chips [data-st=buy]');ok(await cnt()===2,`案${n}${tag} メルカリ×買い時で2件`);
  await p.click('#chips [data-site=all]');await p.click('#chips [data-st=buy]');ok(await cnt()===11,`案${n}${tag} 解除で11件`);
  const g=await p.evaluate(()=>({ov:document.documentElement.scrollWidth>innerWidth,
    small:[...document.querySelectorAll('body *')].filter(e=>e.offsetParent!==null&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<12).map(e=>e.textContent.trim().slice(0,12))}));
  ok(!g.ov,`案${n}${tag} 横はみ出しなし`);ok(!g.small.length,`案${n}${tag} 12px未満なし ${g.small}`);
  await p.screenshot({path:`shots/${n}-${tag}.png`});
  await p.evaluate(()=>scrollTo(0,1e6));await p.waitForTimeout(150);
  const hid=await p.evaluate(()=>{const t=document.querySelector('.tabs').getBoundingClientRect(),c=[...document.querySelectorAll('[data-id]')].pop().getBoundingClientRect();return c.bottom>t.top-20&&c.top<t.top});
  ok(!hid,`案${n}${tag} 最後の商品がタブバーに隠れない`);
  await p.click('.plus');ok(await p.evaluate(()=>document.querySelector('#add').open),`案${n}${tag} ＋でシートが開く`);
  await p.click('.go');ok((await p.textContent('.err')).includes('商品名'),`案${n}${tag} 空送信で注意が出る`);
  await p.fill('[name=name]','Crucial T500 1TB');await p.fill('[name=target]','１１０００');
  ok(await p.inputValue('[name=target]')==='11,000',`案${n}${tag} 全角数字→11,000`);
  await p.click('.go');await p.waitForTimeout(300);
  ok(await cnt()===12&&!(await p.evaluate(()=>document.querySelector('#add').open)),`案${n}${tag} 追加で12件・シート閉じる`);
  ok(!errs.length,`案${n}${tag} JSエラーなし ${errs}`);
  if(tag==='sp'){await p.goto(U+n+'/?add');await p.waitForTimeout(500);await p.screenshot({path:`shots/${n}-add.png`})}
  await p.close()}}
require('child_process').execSync('cd shots && for f in *.png; do sips -s format jpeg -s formatOptions 82 "$f" --out "${f%.png}.jpg" >/dev/null; done && rm -f *.png');
await b.close();console.log(bad?`❌ ${bad}件`:'✅ 全項目OK');process.exit(bad?1:0)})();
