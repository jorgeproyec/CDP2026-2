const puppeteer = require('puppeteer');
(async () => {
  const browser = await puppeteer.launch({ args: ['--no-sandbox'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 1400, height: 900 });
  await page.goto('file://' + __dirname + '/seguimiento_contratacion.html');
  await new Promise(r => setTimeout(r, 300));

  const headerH = await page.evaluate(() => document.querySelector('header').getBoundingClientRect().height);
  const thTop = await page.evaluate(() => document.querySelector('table.main th').style.top);
  console.log('header rendered height:', headerH, 'th.style.top:', thTop);

  // scroll to where the main table starts, then check the first row is not covered by header
  await page.evaluate(() => {
    document.getElementById('mainTable').scrollIntoView();
    window.scrollBy(0, 40); // scroll a bit further down into the table
  });
  await new Promise(r => setTimeout(r, 200));

  const firstRowRect = await page.evaluate(() => {
    const tr = document.querySelector('#mainBody tr');
    const r = tr.getBoundingClientRect();
    return { top: r.top, bottom: r.bottom, height: r.height };
  });
  const headerRect = await page.evaluate(() => document.querySelector('header').getBoundingClientRect());
  const theadRect = await page.evaluate(() => document.querySelector('table.main thead').getBoundingClientRect());
  console.log('header rect:', headerRect);
  console.log('thead rect:', theadRect);
  console.log('first data row rect:', firstRowRect);
  console.log('first row visible (top >= thead.bottom)?', firstRowRect.top >= theadRect.bottom - 1);

  await page.screenshot({ path: 'scroll_check.png' });
  await browser.close();
})();
