// 받은 서로이웃 신청을 수락하고 지정한 이웃 그룹에 넣는다 (2026-12-18 사용자 요청: 새그룹2).
// 사용법: node automation/accept_buddies.js "<그룹 이름>" [최대 인원]
const { chromium } = require('playwright');
const S = process.env.NAVER_STATE_DIR || require('path').join(__dirname, '..', '.state');
const GROUP = process.argv[2] || '새그룹2', MAX = +(process.argv[3] || 999);
const LIST = 'https://admin.blog.naver.com/BuddyInviteReceivedManage.naver?blogId=seoeunjin13';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ storageState: S + '/naver-state.json', locale: 'ko-KR', viewport: { width: 1300, height: 1200 } });
  const page = await ctx.newPage();
  const log = [];
  for (let n = 0; n < MAX; n++) {
    await page.goto(LIST, { waitUntil: 'networkidle' });
    await page.waitForTimeout(1500);
    const btn = page.locator('button._acceptBuddy').first();
    if (!(await btn.count())) break;
    const id = (await btn.getAttribute('class')).match(/_param\(([^)]+)\)/)[1];
    const [pop] = await Promise.all([ctx.waitForEvent('page', { timeout: 10000 }), btn.click()]);
    pop.on('dialog', d => { log.push(`${id} 알림: ${d.message()}`); d.accept(); });
    await pop.waitForLoadState('networkidle').catch(() => {});
    await pop.waitForSelector('#groupIdSelector', { timeout: 10000 });
    await pop.selectOption('#groupIdSelector', { label: GROUP });
    const ok = pop.locator('input[type=image], input[type=submit], button:has-text("확인"), a:has-text("확인")').first();
    await Promise.all([pop.waitForEvent('close', { timeout: 10000 }).catch(() => {}), ok.click()]);
    await page.waitForTimeout(1500);
    if (!pop.isClosed()) { const t = await pop.evaluate(() => document.body.innerText.replace(/\s+/g, ' ').slice(0, 200)).catch(() => ''); log.push(`${id} 창 내용: ${t}`); await pop.close().catch(() => {}); }
    console.log('수락 시도:', id);
  }
  await page.goto(LIST, { waitUntil: 'networkidle' });
  console.log('남은 신청:', await page.locator('button._acceptBuddy').count());
  log.forEach(l => console.log(l));
  await ctx.storageState({ path: S + '/naver-state.json' }); await b.close();
})();
