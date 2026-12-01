// 크레딧 없이 만드는 썸네일 (실제 사진 + 글씨, 브라우저로 그림). 1080 정사각형.
// 사용법: node automation/thumb_free.js <설정.json> <출력.jpg>
// 설정: {layout: "bubble"|"magazine"|"collage", photos:[경로...], focus:[[x%,y%]...], logo, logoFont, title, sub, notes:[...], accent}
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright');
const [specFile, out] = process.argv.slice(2); const sp = JSON.parse(fs.readFileSync(specFile, 'utf8'));
const root = path.dirname(path.resolve(specFile));
const img = (p) => 'data:image/jpeg;base64,' + fs.readFileSync(path.resolve(root, p)).toString('base64');
const P = sp.photos.map(img), F = sp.focus || [], A = sp.accent || '#f2c14e';
const bg = (i) => `background:url(${P[i]}) ${(F[i] || [50, 50]).map(v => v + '%').join(' ')}/cover no-repeat`;
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/\n/g, '<br>');
const wm = `<div class="wm">@은똥이의먹보여행</div>`;
let body = '';
if (sp.layout === 'magazine') {
  body = `<div class="full" style="${bg(0)}"></div><div class="grad"></div>
  <div class="mag"><div class="logo" style="font-family:'${sp.logoFont || 'Great Vibes'}'">${esc(sp.logo)}</div>
  <div class="kt">${esc(sp.title)}</div><div class="hl" style="color:${A}">${esc(sp.sub)}</div>
  <div class="chips">${(sp.notes || []).map(n => `<span>${esc(n)}</span>`).join('')}</div></div>${wm}`;
} else if (sp.layout === 'mag2') {   // 매거진 표지형: 위 로고(마스트헤드) · 가운데 음식 · 아래 헤드라인
  body = `<div class="full" style="${bg(0)};${sp.zoom ? `background-size:${sp.zoom}%` : ''}"></div><div class="gt"></div><div class="gb"></div><div class="frame"></div>
  <div class="mh" style="${sp.brand ? `--brand:${sp.brand}` : ''}"><div class="kick">${esc(sp.kicker || '')}</div><div class="logo3" style="font-family:'${sp.logoFont || 'Great Vibes'}';${sp.logoSize ? `font-size:${sp.logoSize}px` : ''}">${esc(sp.logo)}</div><div class="kt3">${esc(sp.title)}</div></div>
  <div class="foot"><div class="hl3" style="color:${A}">${esc(sp.sub)}</div><div class="line" style="background:${A}"></div>
  <div class="chips3">${(sp.notes || []).map(n => `<span>${esc(n)}</span>`).join('<i>·</i>')}</div></div>${wm}`;
} else if (sp.layout === 'mag3') {   // 왼쪽 글 기둥형: 음식은 오른쪽, 글은 왼쪽 어두운 면
  body = `<div class="full" style="${bg(0)};${sp.zoom ? `background-size:${sp.zoom}%` : ''}"></div><div class="gl"></div><div class="frame"></div>
  <div class="col"><div class="kick">${esc(sp.kicker || '')}</div><div class="logo4" style="font-family:'${sp.logoFont || 'Great Vibes'}'">${esc(sp.logo)}</div><div class="kt3">${esc(sp.title)}</div>
  <div class="line" style="background:${A};margin:26px 0"></div><div class="hl4" style="color:${A}">${esc(sp.sub)}</div>
  <div class="list">${(sp.notes || []).map(n => `<div>— ${esc(n)}</div>`).join('')}</div></div>${wm}`;
} else if (sp.layout === 'collage') {
  body = `<div class="c0" style="${bg(0)}"></div><div class="c1" style="${bg(1)}"></div><div class="c2" style="${bg(2)}"></div>
  <div class="paper"><div class="pl" style="font-family:'${sp.logoFont || 'Great Vibes'}'">${esc(sp.logo)}</div><div class="pt">${esc(sp.title)}</div></div>
  <div class="rib" style="background:${A}">${esc(sp.sub)}</div>
  ${(sp.notes || []).map((n, i) => `<div class="tag t${i}">${esc(n)}</div>`).join('')}${wm}`;
} else {
  body = `<div class="full" style="${bg(0)}"></div>
  <div class="bt"><div class="logo2" style="font-family:'${sp.logoFont || 'Great Vibes'}'">${esc(sp.logo)}</div><div class="kt2">${esc(sp.title)} <span>♥</span></div></div>
  <div class="rib2" style="background:${A}">${esc(sp.sub)}</div>
  ${(sp.notes || []).map((n, i) => `<div class="nb n${i}">${esc(n)}</div>`).join('')}
  <div class="sp" style="left:880px;top:60px">✦</div><div class="sp" style="left:60px;top:560px;font-size:30px">✦</div><div class="sp" style="left:980px;top:620px;font-size:26px">✦</div>${wm}`;
}
const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Jua&family=Gaegu:wght@700&family=Gowun+Dodum&family=Great+Vibes&family=Playfair+Display:ital,wght@1,700&family=Black+Han+Sans&family=Nanum+Brush+Script&family=Yeon+Sung&display=block" rel="stylesheet">
<style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1080px;position:relative;overflow:hidden;background:#222}
.full{position:absolute;inset:0}.grad{position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(transparent,rgba(15,10,5,.88))}
.mag{position:absolute;left:60px;right:60px;bottom:70px;color:#fff}.logo{font-size:150px;line-height:1;color:#fff;text-shadow:0 3px 12px rgba(0,0,0,.5)}
.kt{font-family:'Gowun Dodum';font-weight:700;font-size:44px;margin-top:6px;letter-spacing:1px}.hl{font-family:'Black Han Sans';font-size:76px;margin-top:10px;text-shadow:0 3px 10px rgba(0,0,0,.5)}
.chips{margin-top:18px;display:flex;gap:12px;flex-wrap:wrap}.chips span{font-family:'Gowun Dodum';font-weight:700;font-size:30px;padding:6px 18px;border:2px solid rgba(255,255,255,.85);border-radius:40px}
.c0{position:absolute;left:0;top:0;width:700px;height:1080px}.c1{position:absolute;left:708px;top:0;width:372px;height:536px}.c2{position:absolute;left:708px;top:544px;width:372px;height:536px}
.paper{position:absolute;left:36px;top:36px;background:#fbf4e6;padding:18px 34px 22px;transform:rotate(-2deg);box-shadow:0 6px 18px rgba(0,0,0,.3);text-align:center}
.pl{font-size:96px;line-height:1;color:#7a3b2e}.pt{font-family:'Jua';font-size:40px;color:#3f2b20;margin-top:4px}
.rib{position:absolute;left:36px;top:250px;font-family:'Black Han Sans';font-size:56px;color:#2b1a10;padding:8px 26px;transform:rotate(-2deg);box-shadow:0 4px 12px rgba(0,0,0,.25)}
.tag{position:absolute;font-family:'Gaegu';font-size:42px;color:#3f2b20;background:#fff;padding:10px 22px;border-radius:28px;box-shadow:0 4px 12px rgba(0,0,0,.25)}
.t0{left:40px;bottom:200px;transform:rotate(-3deg)}.t1{left:740px;top:440px;transform:rotate(3deg)}.t2{left:740px;bottom:60px;transform:rotate(-2deg)}
.bt{position:absolute;left:40px;top:40px;background:#fbf4e6;padding:14px 32px 18px;transform:rotate(-2deg);box-shadow:0 6px 16px rgba(0,0,0,.25)}
.logo2{font-size:92px;line-height:1;color:#7a3b2e}.kt2{font-family:'Jua';font-size:44px;color:#3f2b20}.kt2 span{color:#e8607e}
.rib2{position:absolute;left:90px;top:236px;font-family:'Gowun Dodum';font-weight:700;font-size:40px;color:#3a2412;padding:8px 24px;transform:rotate(1deg);box-shadow:0 3px 10px rgba(0,0,0,.2)}
.nb{position:absolute;font-family:'Gaegu';font-size:44px;line-height:1.15;color:#3f2b20;background:#fff;padding:14px 22px;border-radius:24px;text-align:center;box-shadow:0 4px 14px rgba(0,0,0,.22)}
.n0{right:36px;top:330px;transform:rotate(3deg)}.n1{left:36px;bottom:110px;transform:rotate(-3deg)}.n2{right:40px;bottom:90px;transform:rotate(2deg)}
.sp{position:absolute;color:#fff;font-size:40px;text-shadow:0 0 8px rgba(255,255,255,.9)}
.gt{position:absolute;left:0;right:0;top:0;height:330px;background:linear-gradient(rgba(10,6,3,.72),transparent)}.gb{position:absolute;left:0;right:0;bottom:0;height:430px;background:linear-gradient(transparent,rgba(10,6,3,.85))}
.gl{position:absolute;left:0;top:0;bottom:0;width:640px;background:linear-gradient(90deg,rgba(10,6,3,.86) 45%,transparent)}
.frame{position:absolute;inset:22px;border:2px solid rgba(255,255,255,.55)}
.mh{position:absolute;left:0;right:0;top:46px;text-align:center;color:#fff}.kick{font-family:'Playfair Display';font-style:italic;font-size:24px;letter-spacing:6px;color:var(--brand,rgba(255,255,255,.85))}
.logo3{color:var(--brand,#fff);font-size:118px;line-height:1.05;text-shadow:0 3px 14px rgba(0,0,0,.45)}.kt3{font-family:'Gowun Dodum';font-weight:700;font-size:36px;margin-top:10px;letter-spacing:3px;color:#fff}
.foot{position:absolute;left:70px;right:70px;bottom:78px;color:#fff}.hl3{font-family:'Black Han Sans';font-size:92px;line-height:1.05;text-shadow:0 4px 14px rgba(0,0,0,.55)}
.line{width:90px;height:5px;margin:18px 0 16px}.chips3{font-family:'Gowun Dodum';font-weight:700;font-size:32px;color:#fff}.chips3 i{font-style:normal;margin:0 14px;opacity:.7}
.col{position:absolute;left:70px;top:90px;width:500px;color:#fff}.logo4{font-size:120px;line-height:1.05;margin:6px 0}.hl4{font-family:'Black Han Sans';font-size:78px;line-height:1.08}
.list{margin-top:34px;font-family:'Gowun Dodum';font-weight:700;font-size:34px;line-height:1.6}
.wm{position:absolute;right:26px;bottom:18px;font-family:'Gowun Dodum';font-size:24px;color:rgba(255,255,255,.95);text-shadow:0 1px 4px rgba(0,0,0,.7)}
</style></head><body>${body}</body></html>`;
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1080 } });
  await pg.setContent(html, { waitUntil: 'networkidle' }); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(800);
  await pg.screenshot({ path: out, type: 'jpeg', quality: 92 }); await b.close(); console.log('ok', out);
})();
