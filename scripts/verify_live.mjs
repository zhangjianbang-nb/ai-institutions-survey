// Verify the live GitHub Pages reader renders key hash routes.
// Usage: node scripts/verify_live.mjs https://zhangjianbang-nb.github.io/ai-institutions-survey
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const puppeteer = require("/home/whu/workspace/servers/chatgpt-browser/node_modules/puppeteer-core");

const base = process.argv[2];
const routes = [
  ["home", "#/home", "全球研究机构人工智能论文调研", 0],
  ["org", "#/org/googledeepmind", "Google DeepMind", 60],
  ["paper", "#/paper/googledeepmind-0001", "Bayesian Optimization", 0],
  ["search", "#/search?q=transformer", "检索", 60],
  ["report", "#/report", "全文报告", 0],
];
const browser = await puppeteer.launch({
  executablePath: "/snap/bin/chromium", headless: true,
  args: ["--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage",
         "--user-data-dir=/tmp/live-chrome-" + Date.now()],
});
const page = await browser.newPage();
const problems = [];
page.on("console", (m) => { if (m.type() === "error") problems.push(m.text()); });
page.on("pageerror", (e) => problems.push(e.message));
page.on("response", (r) => { if (r.status() >= 400) problems.push(r.status() + " " + r.url()); });
let pass = 0, fail = 0;
for (const [name, route, want, minRows] of routes) {
  await page.setViewport({ width: 1280, height: 900 });
  await page.goto(base + "/" + route, { waitUntil: "domcontentloaded", timeout: 60000 });
  await new Promise((r) => setTimeout(r, 1200));
  const info = await page.evaluate(() => ({
    h1: (document.querySelector("h1") || {}).innerText || "",
    rows: document.querySelectorAll(".row").length,
    sw: document.documentElement.scrollWidth,
    cw: document.documentElement.clientWidth,
  }));
  const ok = info.h1.indexOf(want) >= 0 && info.rows >= minRows && info.sw <= info.cw + 1;
  if (ok) pass++; else fail++;
  console.log(`${ok ? "PASS" : "FAIL"} ${name}  h1="${info.h1.slice(0, 50)}" rows=${info.rows} sw/cw=${info.sw}/${info.cw}`);
}
// TOC anchors on the report page (last route visited)
const toc = await page.evaluate(() => {
  const links = [...document.querySelectorAll(".toc a")];
  return { n: links.length,
           anchored: links.filter((a) => /^survey\.html#ch-\d+$/.test(a.getAttribute("href"))).length };
});
const tok = toc.n >= 14 && toc.anchored === toc.n;
if (tok) pass++; else fail++;
console.log(`${tok ? "PASS" : "FAIL"} report TOC ${toc.anchored}/${toc.n} anchored chapter links`);

console.log(`\n${pass} PASS, ${fail} FAIL, ${problems.length} problems`);
if (problems.length) [...new Set(problems)].slice(0, 10).forEach((x) => console.log("  " + x));
await browser.close();
process.exit(fail || problems.length ? 1 : 0);
