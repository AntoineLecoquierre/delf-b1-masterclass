const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const [,, file, out, w, h] = process.argv;
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
  const p = await b.newPage({ viewport:{width:+w, height:+h}, deviceScaleFactor:2 });
  await p.goto('file://' + file, { waitUntil:'networkidle' });
  await p.evaluate(()=>document.fonts.ready);
  await p.waitForTimeout(600);
  await p.screenshot({ path: out });
  await b.close();
})();
