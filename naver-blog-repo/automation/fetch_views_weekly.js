// 11월처럼 달이 안 끝나 월 통계가 비면 주 단위로 받기. 사용법: node automation/fetch_views_weekly.js <출력.json>
const { chromium } = require('playwright'); const fs=require('fs');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ storageState: require('path').join(__dirname,'..','.state','naver-state.json'), locale: 'ko-KR' });
  const page = await ctx.newPage();
  await page.goto('https://admin.blog.naver.com/seoeunjin13/stat/rank_pv', { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(8000);
  const fr = page.frames().find(f => f.url().includes('blog.stat.naver.com'));
  const out={};
  for (const w of ['2026-11-02','2026-11-09','2026-11-16','2026-11-23']) {
    const u=`https://blog.stat.naver.com/api/blog/rank/cvContentPc?timeDimension=WEEK&startDate=${w}&exclude=&_=${Date.now()}`;
    const j = await fr.evaluate(async u => { const r = await fetch(u, { credentials: 'include' }); return r.json().catch(()=>null); }, u);
    const rows=j?.result?.statDataList?.[0]?.data?.rows; if(!rows){console.log(w,'없음');continue;}
    for (let i=0;i<rows.uri.length;i++){const t=rows.createDate[i].slice(0,10)+" "+rows.title[i]; out[t]=(out[t]||0)+rows.cv[i];}
    console.log(w, rows.uri.length);
  }
  const top=Object.entries(out).sort((a,b)=>b[1]-a[1]).slice(0,400); fs.writeFileSync(process.argv[2],JSON.stringify(top,null,0)); top.slice(0,3).forEach(([t,v])=>console.log(v,t.slice(0,45)));
  await b.close();
})();
