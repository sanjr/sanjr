// Renders one 1200x630 social-preview image per page: node tools/og/build.js [slug ...]
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const ROOT = path.resolve(__dirname, "../.."), OUT = path.join(ROOT, "assets/img/og");
(async () => {
  const pages = JSON.parse(fs.readFileSync(path.join(__dirname, "pages.json"), "utf8"));
  const only = process.argv.slice(2);
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  await pg.goto("file://" + path.join(__dirname, "template.html"));
  for (const c of pages) {
    if (only.length && !only.includes(c.slug)) continue;
    await pg.evaluate((c) => window.render(c), c);
    await pg.waitForTimeout(80);
    await pg.screenshot({ path: path.join(OUT, c.slug + ".jpg"), type: "jpeg", quality: 86 });
    process.stdout.write(c.slug + " ");
  }
  await b.close();
  console.log("\ndone");
})();
