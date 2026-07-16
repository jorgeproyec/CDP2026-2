const chromium = require('@sparticuz/chromium').default;
const puppeteer = require('puppeteer-core');

(async () => {
  const executablePath = await chromium.executablePath();
  const browser = await puppeteer.launch({
    args: chromium.args,
    executablePath,
    headless: true,
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 1400, height: 900 });
  await page.goto('file://' + __dirname + '/seguimiento_contratacion.html');
  await new Promise(r => setTimeout(r, 300));

  // scroll the inner table-scroll panel (not the page) down a bit, like a user would
  await page.evaluate(() => {
    const panel = document.querySelector('.table-scroll');
    panel.scrollTop = 150;
  });
  await new Promise(r => setTimeout(r, 200));

  const theadRect = await page.evaluate(() => document.querySelector('table.main thead').getBoundingClientRect());
  const firstRowRect = await page.evaluate(() => document.querySelector('#mainBody tr').getBoundingClientRect());
  const panelRect = await page.evaluate(() => document.querySelector('.table-scroll').getBoundingClientRect());
  console.log('panel rect:', panelRect);
  console.log('thead rect:', theadRect);
  console.log('first row rect:', firstRowRect);
  console.log('first row top >= thead bottom (no overlap)?', firstRowRect.top >= theadRect.bottom - 1);

  await page.screenshot({ path: 'listado_scrolled.png' });

  // also screenshot the whole page area around the table for visual confirmation
  const el = await page.$('.wrap');
  await el.screenshot({ path: 'wrap_area.png' });

  await browser.close();
})();
