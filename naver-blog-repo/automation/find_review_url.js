// 영수증은 이미 인증됐는데 리뷰를 못 쓴 경우("이미 인증한 영수증입니다") → 내 플레이스 타임라인 맨 위 '리뷰 쓰기' 주소를 찾아 출력. 그 주소를 RR_URL로 receipt_review.js 다시 실행 (영수증 재제출 금지: 반복하면 제한될 수 있음)
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ storageState: require('path').join(__dirname,'..','.state','naver-state.json'), locale: 'ko-KR', viewport: { width: 390, height: 844 }, isMobile: true, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148' });
  const p = await ctx.newPage();
  await p.goto('https://m.place.naver.com/my/timeline', { waitUntil: 'domcontentloaded', timeout: 60000 }); await p.waitForTimeout(8000);
  const href = await p.evaluate(() => { const all=[...document.querySelectorAll('a,button')].filter(e=>e.innerText.trim()==='리뷰 쓰기'); const e=all[0]; return e ? (e.href || 'button') : null; });
  console.log('href', href);
  const el = p.locator('a,button').filter({ hasText: /^리뷰 쓰기$/ }).first();
  const [np] = await Promise.all([ctx.waitForEvent('page', { timeout: 8000 }).catch(() => null), el.click()]);
  await p.waitForTimeout(6000);
  console.log('url', p.url(), np ? 'popup ' + np.url() : '');
  console.log((await p.innerText('body')).slice(0, 200).replace(/\n+/g, ' | '));
  await b.close();
})();
