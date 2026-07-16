const chromium = require('@sparticuz/chromium').default;
const puppeteer = require('puppeteer-core');

function rectOf(sel) {
  return `(() => { const el = document.querySelector('${sel}'); if(!el) return null; const r = el.getBoundingClientRect(); return {top:r.top, bottom:r.bottom, left:r.left, right:r.right, width:r.width, height:r.height}; })()`;
}

(async () => {
  const executablePath = await chromium.executablePath();
  const browser = await puppeteer.launch({
    args: [...chromium.args, '--no-sandbox'],
    executablePath,
    headless: true,
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 1400, height: 900 });
  await page.goto('file://' + __dirname + '/seguimiento_contratacion.html', { waitUntil: 'load' });
  await new Promise(r => setTimeout(r, 400));

  await page.evaluate(() => { document.querySelector('.table-scroll').scrollTop = 150; });
  await new Promise(r => setTimeout(r, 200));

  const theadRect = await page.evaluate(rectOf('table.main thead'));
  const firstRowRect = await page.evaluate(rectOf('#mainBody tr'));
  const panelRect = await page.evaluate(rectOf('.table-scroll'));
  console.log('panel rect:', panelRect);
  console.log('thead rect:', theadRect);
  console.log('first row rect:', firstRowRect);
  console.log('no overlap (first row top >= thead bottom)?', firstRowRect.top >= theadRect.bottom - 1);

  await page.screenshot({ path: 'listado_scrolled.png' });
  const el = await page.$('.wrap');
  await el.screenshot({ path: 'wrap_area.png' });

  await browser.close();
})();
