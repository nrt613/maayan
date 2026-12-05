// בדיקת פריסה בטלפון צר: שדה התאריך בטופס הרישום לא נחתך.
// הרצה מתיקיית המאגר: node tests/layout.test.js   (דורש playwright עם chromium)
const { chromium } = require("playwright");
const path = require("path");

const URL = "file://" + path.resolve(__dirname, "../index.html");
const MIN_DATE_WIDTH = 140; // מתחת לזה השנה נחתכת (״12/05/202״)

(async () => {
  const browser = await chromium.launch();
  let failed = 0;
  const check = (ok, msg) => { console.log((ok ? "ok   " : "FAIL ") + msg); if (!ok) failed++; };
  for (const width of [320, 360, 412]) {
    const page = await browser.newPage({ viewport: { width, height: 760 } });
    await page.goto(URL);
    await page.locator('[data-act="start-demo"]').click();
    await page.locator('[data-act="quick"]:visible').first().click();
    await page.locator("#modal button").nth(1).click();
    const r = await page.evaluate(() => {
      const d = document.querySelector("#e-date").getBoundingClientRect(), t = document.querySelector("#e-time").getBoundingClientRect();
      return { date: d.width, sameRow: Math.abs(d.top - t.top) < 2, page: document.documentElement.scrollWidth, view: document.documentElement.clientWidth };
    });
    check(r.date >= MIN_DATE_WIDTH, `${width}px: date field ${Math.round(r.date)}px wide`);
    check(r.page <= r.view, `${width}px: no sideways scroll`);
    if (width >= 360) check(r.sameRow, `${width}px: date and time side by side`);
    await page.close();
  }
  await browser.close();
  console.log(failed ? `${failed} layout checks failed` : "layout checks passed");
  process.exit(failed ? 1 : 0);
})();
