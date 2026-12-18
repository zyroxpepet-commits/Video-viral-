const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [jsonl, outdir, a, b] = process.argv.slice(2);
  const lines = fs.readFileSync(jsonl, 'utf8').split('\n').filter(Boolean);
  const lo = +a || 0, hi = Math.min(+b || lines.length, lines.length);
  const br = await chromium.launch();
  const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('file://' + path.resolve(__dirname, 'page.html'));
  await pg.evaluate(() => document.fonts.ready);
  for (let i = lo; i < hi; i++) {
    await pg.evaluate(s => { document.getElementById('root').innerHTML = s; }, JSON.parse(lines[i]));
    if (i === lo) await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(outdir, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 90 });
  }
  await br.close();
})();
