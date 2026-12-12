const { chromium } = require('/opt/node-tools/node_modules/playwright');
(async () => {
  const [page, out, w, h] = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: +w, height: +h } });
  p.on('console', (m) => console.log('console:', m.text()));
  p.on('pageerror', (e) => console.log('error:', e.message));
  await p.goto('http://localhost:8766/' + page);
  await p.waitForFunction(() => window.done, null, { timeout: 120000 });
  await p.waitForTimeout(500);
  await p.screenshot({ path: out });
  await b.close();
})();
