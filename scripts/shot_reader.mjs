// Screenshot + assertions for the reader SPA, via puppeteer-core (CDP).
// Usage: node scripts/shot.mjs <baseUrl> <outDir>
import fs from "node:fs";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const puppeteer = require("/home/whu/workspace/servers/chatgpt-browser/node_modules/puppeteer-core");

const base = process.argv[2] || "http://127.0.0.1:8901";
const out = process.argv[3] || "/home/whu/workspace/ai_workspace/ai-institutions-survey-20261201/shots";
fs.mkdirSync(out, { recursive: true });

const routes = [
  ["home", "#/home"],
  ["orgs", "#/orgs"],
  ["org", "#/org/googledeepmind"],
  ["topics", "#/topics"],
  ["topic", "#/topic/llm"],
  ["decade", "#/decade/2020"],
  ["timeline", "#/timeline"],
  ["search", "#/search"],
  ["search-q", "#/search?q=transformer"],
  ["method", "#/method"],
  ["report", "#/report"],
  ["paper", "#/paper/googledeepmind-0001"],
];

const browser = await puppeteer.launch({
  executablePath: "/snap/bin/chromium",
  headless: true,
  args: ["--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage",
         "--user-data-dir=/tmp/reader-chrome-" + Date.now()],
});
const page = await browser.newPage();
const problems = [];
page.on("console", (m) => { if (m.type() === "error") problems.push("console: " + m.text()); });
page.on("pageerror", (e) => problems.push("pageerror: " + e.message));
page.on("requestfailed", (r) => problems.push("requestfailed: " + r.url()));
page.on("response", (r) => { if (r.status() >= 400) problems.push("http " + r.status() + ": " + r.url()); });

let pass = 0, fail = 0;
const results = [];
async function shot(name, route, width, height, fullPage) {
  await page.setViewport({ width, height, deviceScaleFactor: 1 });
  await page.goto(base + "/" + route, { waitUntil: "domcontentloaded", timeout: 30000 });
  await new Promise((r) => setTimeout(r, 700));
  const info = await page.evaluate(() => {
    const v = document.getElementById("view");
    const txt = v ? v.innerText : "";
    return {
      sw: document.documentElement.scrollWidth,
      cw: document.documentElement.clientWidth,
      textLen: txt.length,
      bad: /页面渲染出错|没有这个页面|没有这个机构|没有这个领域|没有这个年代|没有这个条目/.test(txt),
      rows: document.querySelectorAll(".row").length,
      cards: document.querySelectorAll(".card").length,
      h1: (document.querySelector("h1") || {}).innerText || "",
      firstHref: (document.querySelector(".row .ttl") || {}).getAttribute
        ? (document.querySelector(".row .ttl") || {}).getAttribute("href") : "",
    };
  });
  const overflow = info.sw > info.cw + 1;
  const ok = !overflow && info.textLen > 80 && !info.bad;
  if (ok) pass++; else fail++;
  results.push({ name, width, ...info, overflow, ok });
  const file = `${out}/${name}-${width}.png`;
  await page.screenshot({ path: file, fullPage: !!fullPage });
  console.log(`${ok ? "PASS" : "FAIL"} ${name} @${width}  sw=${info.sw} cw=${info.cw} rows=${info.rows} cards=${info.cards} h1="${info.h1}"`);
}

for (const [name, route] of routes) {
  await shot(name, route, 1280, 900, false);
}
// mobile spot checks
for (const [name, route] of [["home", "#/home"], ["org", "#/org/googledeepmind"],
                             ["search", "#/search"], ["paper", "#/paper/googledeepmind-0001"]]) {
  await shot("m-" + name, route, 375, 812, false);
}
// one full-page desktop shot of the landing page
await shot("home-full", "#/home", 1280, 900, true);

// deep check: click a paper row from the org page and confirm route + content
await page.setViewport({ width: 1280, height: 900 });
await page.goto(base + "/#/org/googledeepmind", { waitUntil: "domcontentloaded" });
await new Promise((r) => setTimeout(r, 600));
const clicked = await page.evaluate(async () => {
  const a = document.querySelector(".row .ttl");
  if (!a) return { ok: false, why: "no row" };
  a.click();
  await new Promise((r) => setTimeout(r, 300));
  return { ok: location.hash.indexOf("#/paper/") === 0 && document.querySelectorAll(".paper").length === 1,
           hash: location.hash };
});
if (clicked.ok) pass++; else fail++;
console.log(`${clicked.ok ? "PASS" : "FAIL"} row click -> paper route (${clicked.hash})`);

// deep check: search filter narrows result count
const filtered = await page.evaluate(async () => {
  location.hash = "#/search";
  await new Promise((r) => setTimeout(r, 400));
  const before = document.querySelectorAll(".row").length;
  const q = document.getElementById("q");
  q.value = "transformer";
  q.dispatchEvent(new Event("input"));
  await new Promise((r) => setTimeout(r, 500));
  const after = document.querySelectorAll(".row").length;
  const count = document.getElementById("count").innerText;
  return { before, after, count, url: location.hash };
});
const fok = filtered.before > 0 && filtered.after > 0 && filtered.after <= filtered.before
  && /条结果/.test(filtered.count) && /q=transformer/.test(filtered.url);
if (fok) pass++; else fail++;
console.log(`${fok ? "PASS" : "FAIL"} search filter ${filtered.before} -> ${filtered.after} rows, count="${filtered.count}", url=${filtered.url}`);

if (problems.length) {
  console.log("\nRESOURCE/CONSOLE PROBLEMS (" + problems.length + "):");
  [...new Set(problems)].slice(0, 20).forEach((x) => console.log("  " + x));
}
console.log(`\n${pass} PASS, ${fail} FAIL, ${problems.length} console/network problems`);
fs.writeFileSync(out + "/report.json", JSON.stringify({ results, problems, pass, fail }, null, 1));
await browser.close();
process.exit(fail || problems.length ? 1 : 0);
