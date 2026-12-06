// 크레딧 없이 만드는 썸네일 (실제 사진 + 글씨, 브라우저로 그림). 1080 정사각형.
// 사용법: node automation/thumb_free.js <설정.json> <출력.jpg>
// 설정: {layout: "bubble"|"magazine"|"collage", photos:[경로...], focus:[[x%,y%]...], logo, logoFont, title, sub, notes:[...], accent}
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright');
const [specFile, out] = process.argv.slice(2); const sp = JSON.parse(fs.readFileSync(specFile, 'utf8'));
const root = path.dirname(path.resolve(specFile));
const img = (p) => 'data:image/' + (p.endsWith('.png') ? 'png' : 'jpeg') + ';base64,' + fs.readFileSync(path.resolve(root, p)).toString('base64');
const P = sp.photos.map(img), F = sp.focus || [], A = sp.accent || '#f2c14e';
const bg = (i) => `background:url(${P[i]}) ${(F[i] || [50, 50]).map(v => v + '%').join(' ')}/cover no-repeat`;
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/\n/g, '<br>');
const wm = sp.corner ? '' : `<div class="wm">@은똥이의먹보여행</div>`;   // corner를 쓰면 워터마크는 오른쪽 위로 옮김
let body = '';
if (sp.layout === 'magazine') {
  body = `<div class="full" style="${bg(0)}"></div><div class="grad"></div>
  <div class="mag"><div class="logo" style="font-family:'${sp.logoFont || 'Great Vibes'}'">${esc(sp.logo)}</div>
  <div class="kt">${esc(sp.title)}</div><div class="hl" style="color:${A}">${esc(sp.sub)}</div>
  <div class="chips">${(sp.notes || []).map(n => `<span>${esc(n)}</span>`).join('')}</div></div>${wm}`;
} else if (sp.layout === 'mag2') {   // 매거진 표지형: 위 로고(마스트헤드) · 가운데 음식 · 아래 헤드라인
  body = `${sp.fit === 'contain' ? `<div class="full" style="${bg(0)};filter:blur(28px) brightness(.7);transform:scale(1.15)"></div><div class="full" style="background:url(${P[0]}) center/contain no-repeat"></div>` : `<div class="full" style="${bg(0)};${sp.zoom ? `background-size:${sp.zoom}%` : ''}"></div>`}<div class="gt"></div><div class="gb"></div><div class="frame"></div>
  <div class="mh" style="${sp.brand ? `--brand:${sp.brand}` : ''}"><div class="kick">${esc(sp.kicker || '')}</div>${sp.titleTop ? `<div class="kt3" style="margin:0 0 -6px">${esc(sp.title)}</div>` : ''}<div class="logo3" style="font-family:'${sp.logoFont || 'Great Vibes'}';${sp.logoSize ? `font-size:${sp.logoSize}px` : ''}">${esc(sp.logo)}</div>${sp.titleTop ? '' : `<div class="kt3">${esc(sp.title)}</div>`}</div>
  ${sp.cutout ? `<img class="cut" src="${img(sp.cutout)}">` : ''}
  ${sp.season ? `<div class="season" style="background:${A}">${esc(sp.season)}</div>` : ''}
  ${sp.sticker ? `<div class="stk" style="background:${A}">${esc(sp.sticker)}</div>` : ''}
  ${sp.quote && !sp.quoteTop ? `<div class="qt"><span style="color:${A}">“</span>${esc(sp.quote)}<span style="color:${A}">”</span></div>` : ''}
  ${sp.corner ? `<div class="corner">${esc(sp.corner)}</div>` : ''}
  ${sp.dateline ? `<div class="dl"><span>${esc(sp.dateline[0])}</span><span>${esc(sp.dateline[1])}</span></div>` : ''}
  ${sp.barcode ? `<div class="bc"><div class="bars"></div><div class="bn">${esc(sp.barcode)}</div></div>` : ''}
  ${sp.footMag ? `<div class="foot" style="--acc:${A}">${sp.quoteTop ? `<div class="fq" style="${sp.quoteFont ? `font-family:'${sp.quoteFont}';font-size:${sp.quoteSize || 34}px` : `font-family:'Song Myung';font-size:36px`}"><span style="color:${A}">“</span>${esc(sp.quote)}<span style="color:${A}">”</span></div>` : `<div class="fk" style="color:${A}">${esc(sp.footKick || 'THE REVIEW')}</div>`}<div class="hl6">${sp.hlHtml || esc(sp.sub)}</div>
  <div class="rl"></div><div class="chips6">${(sp.notes || []).map(n => `<span>${esc(n)}</span>`).join('<i style="color:' + A + '">/</i>')}</div></div>`
  : `<div class="foot"><div class="hl3" style="color:${A}">${esc(sp.sub)}</div><div class="line" style="background:${A}"></div>
  <div class="chips3">${(sp.notes || []).map(n => `<span>${esc(n)}</span>`).join('<i>·</i>')}</div></div>`}${wm}`;
} else if (sp.layout === 'mag4') {   // 잡지 표지 강화형: 호수 줄·명조 헤드라인·커버라인·가격 배지·필름 톤
  body = `<div class="full" style="${bg(0)};filter:contrast(1.06) saturate(1.08) sepia(.08)"></div><div class="grain"></div><div class="gt"></div><div class="gb"></div><div class="frame"></div>
  <div class="issue"><span>${esc(sp.issueL || '')}</span><span>${esc(sp.issueR || '')}</span></div>
  <div class="mh" style="${sp.brand ? `--brand:${sp.brand}` : ''};top:70px"><div class="logo3" style="font-family:'${sp.logoFont || 'Great Vibes'}';${sp.logoSize ? `font-size:${sp.logoSize}px` : ''}">${esc(sp.logo)}</div>
  <div class="rule"><i></i><span>${esc(sp.title)}</span><i></i></div></div>
  ${(sp.cover || []).map((c, i) => `<div class="cov c${i}"><b style="color:${sp.brand || '#fff'}">${esc(c[0])}</b>${esc(c[1])}</div>`).join('')}
  ${sp.badge ? `<div class="badge" style="background:${A}">${esc(sp.badge)}</div>` : ''}
  <div class="foot4"><div class="hl5">${esc(sp.sub)}</div><div class="by">${esc(sp.byline || '')}</div></div>${wm}`;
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
<link href="https://fonts.googleapis.com/css2?family=Jua&family=Gaegu:wght@700&family=Gowun+Dodum&family=Great+Vibes&family=Playfair+Display:ital,wght@1,700&family=Black+Han+Sans&family=Nanum+Brush+Script&family=Yeon+Sung&family=Nanum+Pen+Script&family=Gowun+Batang:wght@700&family=Hi+Melody&family=Song+Myung&family=Poor+Story&family=Nanum+Myeongjo:wght@800&display=block" rel="stylesheet">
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
.grain{position:absolute;inset:0;opacity:.07;background:repeating-radial-gradient(circle at 30% 40%,#000 0 1px,transparent 1px 3px)}
.issue{position:absolute;left:44px;right:44px;top:38px;display:flex;justify-content:space-between;font-family:'Playfair Display';font-style:italic;font-size:22px;letter-spacing:4px;color:rgba(255,255,255,.9)}
.rule{display:flex;align-items:center;gap:16px;justify-content:center;margin-top:6px}.rule i{display:block;width:70px;height:1.5px;background:rgba(255,255,255,.8)}.rule span{font-family:'Gowun Dodum';font-weight:700;font-size:32px;letter-spacing:4px;color:#fff}
.cov{position:absolute;width:250px;font-family:'Gowun Dodum';font-weight:700;font-size:26px;line-height:1.35;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.7)}.cov b{display:block;font-family:'Playfair Display';font-style:italic;font-size:30px;letter-spacing:2px}
.c0{left:48px;top:380px}.c1{right:48px;top:440px;text-align:right}
.badge{position:absolute;right:56px;top:270px;width:150px;height:150px;border-radius:50%;display:flex;align-items:center;justify-content:center;text-align:center;font-family:'Black Han Sans';font-size:34px;line-height:1.1;color:#2b1a10;transform:rotate(10deg);box-shadow:0 6px 18px rgba(0,0,0,.35)}
.foot4{position:absolute;left:60px;right:60px;bottom:70px;color:#fff}.hl5{font-family:'Nanum Myeongjo';font-weight:800;font-size:86px;line-height:1.08;letter-spacing:-2px;text-shadow:0 4px 16px rgba(0,0,0,.6)}
.by{margin-top:14px;font-family:'Gowun Dodum';font-weight:700;font-size:28px;letter-spacing:2px;color:rgba(255,255,255,.88)}
.fk{font-family:'Playfair Display';font-style:italic;font-weight:700;font-size:30px;letter-spacing:5px;margin-bottom:8px;text-shadow:0 2px 8px rgba(0,0,0,.8)}
.hl6{font-family:'Nanum Myeongjo';font-weight:800;font-size:80px;line-height:1.1;letter-spacing:-2px;color:#fff;text-shadow:0 4px 16px rgba(0,0,0,.6)}.hl6 em{font-style:normal;color:var(--acc)}
.rl{height:1.5px;background:rgba(255,255,255,.7);margin:22px 0 14px}.chips6{font-family:'Gowun Dodum';font-weight:700;font-size:28px;letter-spacing:1px;color:rgba(255,255,255,.95)}.chips6 i{font-style:normal;margin:0 14px}
.cut{position:absolute;z-index:3;left:0;top:0;width:1080px;height:1080px;filter:contrast(1.04) saturate(1.06)}
.dl{position:absolute;left:44px;right:44px;top:36px;display:flex;justify-content:space-between;font-family:'Playfair Display';font-style:italic;font-weight:700;font-size:20px;letter-spacing:4px;color:rgba(255,255,255,.9);z-index:3}
.bc{position:absolute;right:48px;bottom:200px;background:#fff;padding:6px 8px 3px;opacity:.92}.bars{width:120px;height:34px;background:repeating-linear-gradient(90deg,#111 0 2px,#fff 2px 4px,#111 4px 5px,#fff 5px 8px,#111 8px 11px,#fff 11px 12px)}.bn{font-family:monospace;font-size:13px;letter-spacing:2px;color:#111;text-align:center}
.mh,.foot,.wm{z-index:2}.foot,.wm,.bc{z-index:4}
.corner{position:absolute;right:46px;top:38px;z-index:4;color:#fff;font-family:'Gowun Dodum';font-weight:800;-webkit-text-stroke:0.6px #fff;font-size:26px;letter-spacing:-0.5px;text-shadow:0 2px 8px rgba(0,0,0,.7)}
.season{position:absolute;left:46px;top:34px;z-index:4;font-family:'Gowun Dodum';font-weight:800;font-size:22px;letter-spacing:-0.3px;color:#2b1a10;padding:6px 14px;border-radius:4px}
.stk{position:absolute;z-index:4;right:58px;top:300px;width:150px;height:150px;border-radius:50%;display:flex;align-items:center;justify-content:center;text-align:center;font-family:'Black Han Sans';font-size:36px;line-height:1.1;color:#2b1a10;transform:rotate(10deg);box-shadow:0 6px 18px rgba(0,0,0,.35)}
.qt{position:absolute;z-index:4;right:58px;bottom:250px;width:380px;text-align:right;font-family:'Nanum Myeongjo';font-weight:800;font-size:34px;line-height:1.3;letter-spacing:-1px;color:#fff;text-shadow:0 3px 10px rgba(0,0,0,.75)}.qt span{font-size:56px;line-height:0;vertical-align:-14px;margin:0 2px}
.fq{font-family:'Nanum Myeongjo';font-weight:800;font-size:34px;letter-spacing:-1px;color:#fff;margin-bottom:10px;text-shadow:0 3px 10px rgba(0,0,0,.75)}.fq span{font-size:52px;line-height:0;vertical-align:-12px;margin:0 3px}
.wm{position:absolute;right:26px;bottom:18px;font-family:'Gowun Dodum';font-size:24px;color:rgba(255,255,255,.95);text-shadow:0 1px 4px rgba(0,0,0,.7)}
</style></head><body>${body}</body></html>`;
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1080 } });
  await pg.setContent(html, { waitUntil: 'networkidle' }); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(800);
  await pg.screenshot({ path: out, type: 'jpeg', quality: 92 }); await b.close(); console.log('ok', out);
})();
