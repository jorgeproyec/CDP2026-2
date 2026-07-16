const chromium = require('@sparticuz/chromium').default;
const puppeteer = require('puppeteer-core');

(async () => {
  const executablePath = await chromium.executablePath();
  const browser = await puppeteer.launch({
    args: [...chromium.args, '--no-sandbox'],
    executablePath,
    headless: true,
  });
  const page = await browser.newPage();
  page.on('console', msg => console.log('PAGE LOG:', msg.text()));
  page.on('pageerror', err => console.log('PAGE ERROR:', err.message));
  await page.setViewport({ width: 1400, height: 900 });
  const resp = await page.goto('file://' + __dirname + '/seguimiento_contratacion.html', { waitUntil: 'load' });
  console.log('response status:', resp && resp.status());
  await new Promise(r => setTimeout(r, 500));
  const bodyLen = await page.evaluate(() => document.body.innerHTML.length);
  console.log('body length:', bodyLen);
  const hasTable = await page.evaluate(() => !!document.querySelector('.table-scroll'));
  console.log('has table-scroll:', hasTable);
  await browser.close();
})();
