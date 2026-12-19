const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), readline = require('readline');
(async () => {
  const [jsonl, outdir, a, b] = process.argv.slice(2);
  const lo = +a || 0, hi = +b || Infinity;
  const br = await chromium.launch();
  const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('file://' + path.resolve(__dirname, 'page.html'));
  await pg.evaluate(() => document.fonts.ready);
  const rl = readline.createInterface({ input: fs.createReadStream(jsonl), crlfDelay: Infinity });
  let i = -1;
  for await (const line of rl) {
    if (!line) continue;
    i++;
    if (i < lo) continue;
    if (i >= hi) break;
    await pg.evaluate(s => { document.getElementById('root').innerHTML = s; }, JSON.parse(line));
    if (i === lo) await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(outdir, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 90 });
  }
  rl.close();
  await br.close();
})();
