// © 2026 Launchr, Inc. Part of mtm-cto-ghl-member-portal-builder. See LICENSE.md at the skill root.
// Render check for a paste pack. Optional: needs Node and the playwright package.
// Usage: node check_pack.js PASTE_PACK.html POST.html [SHOT_DIR]
// Checks: no sideways scroll at 390 and 1280 wide, the copy button puts the exact
// post HTML on the clipboard, zero page errors. Exit code 1 on any failure.
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
(async () => {
  const [packPath, postPath, shotDir] = process.argv.slice(2);
  if (!packPath || !postPath) { console.log('usage: node check_pack.js PACK.html POST.html [SHOT_DIR]'); process.exit(2); }
  const url = 'file://' + path.resolve(packPath);
  const want = fs.readFileSync(postPath, 'utf8');
  const browser = await chromium.launch();
  let failed = false;
  for (const [w, name] of [[1280, 'desktop'], [390, 'phone']]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: 900 }, permissions: ['clipboard-read', 'clipboard-write'] });
    const page = await ctx.newPage(); const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.goto(url); await page.waitForTimeout(400);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
    await page.click('#copy'); await page.waitForTimeout(300);
    let clip = '';
    try { clip = await page.evaluate(() => navigator.clipboard.readText()); } catch (e) { clip = 'unreadable: ' + e.message; }
    const exact = clip === want;
    if (shotDir) await page.screenshot({ path: path.join(shotDir, `pack-${name}.png`), fullPage: true });
    console.log(`${name}: sideways scroll ${overflow ? 'YES' : 'none'} | copy exact ${exact} (${clip.length}/${want.length}) | page errors ${errors.length}`);
    if (overflow || !exact || errors.length) failed = true;
    await ctx.close();
  }
  await browser.close();
  console.log(failed ? 'RENDER CHECK: FAIL' : 'RENDER CHECK: PASS');
  process.exit(failed ? 1 : 0);
})();
