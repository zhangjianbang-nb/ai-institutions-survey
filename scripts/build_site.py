#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the GitHub Pages landing page from data/papers.json."""
import json, html, re, subprocess
from collections import Counter

D = json.load(open("data/papers.json"))
PAPERS = D["papers"]; INST_CN = D["inst_cn"]; INSTS = D["institutions"]
cnt = Counter(p["inst"] for p in PAPERS)
fc = Counter(f for p in PAPERS for f in p["fields"])
dc = Counter((p["year"] // 10) * 10 for p in PAPERS)
info = subprocess.run(["pdfinfo", "report/survey.pdf"], capture_output=True, text=True).stdout
PAGES = int(re.search(r"Pages:\s+(\d+)", info).group(1))

FIELD_CN = {"physics": "物理", "math": "数学", "cv": "计算机视觉", "nlp": "自然语言处理",
            "audio": "音频与语音", "video": "视频", "image": "图像生成", "llm": "大语言模型",
            "coding": "代码智能", "lm": "语言建模", "agent": "智能体", "omni": "全模态",
            "multimodal": "多模态", "world-model": "世界模型", "vla": "视觉-语言-动作",
            "rl": "强化学习", "training": "训练与后训练", "robot": "机器人", "slam": "SLAM"}
ORDER = ["physics", "math", "cv", "nlp", "audio", "video", "image", "llm", "coding", "lm",
         "agent", "omni", "multimodal", "world-model", "vla", "rl", "training", "robot", "slam"]

inst_rows = "\n".join(
    "<tr><td>%s</td><td class='n'>%d</td></tr>" % (html.escape(INST_CN[i]), cnt[i])
    for i in sorted(INSTS, key=lambda x: -cnt[x]))
field_chips = "\n".join(
    "<span class='chip'>%s <b>%d</b></span>" % (FIELD_CN[f], fc[f]) for f in ORDER)
dec_rows = "\n".join(
    "<tr><td>%ds</td><td class='n'>%d</td></tr>" % (d, dc[d]) for d in sorted(dc))

doc = """<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>全球研究机构人工智能论文调研（1800—2027）</title>
<style>
:root{--ink:#1b1b1b;--muted:#5c5c5c;--line:#d8d8d8;--bg:#fbfaf7;--accent:#8a1c1c}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Noto Serif CJK SC","Songti SC",Georgia,serif;line-height:1.7}
.wrap{max-width:980px;margin:0 auto;padding:56px 28px 80px}
header{border-bottom:2px solid var(--ink);padding-bottom:26px;margin-bottom:34px}
h1{font-size:34px;margin:0 0 10px;letter-spacing:.5px}
.sub{color:var(--muted);font-size:15px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:30px 0 38px}
.stat{background:#fff;border:1px solid var(--line);padding:16px 18px}
.stat b{display:block;font-size:28px;line-height:1.2}
.stat span{color:var(--muted);font-size:13px}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin:0 0 42px}
a.btn{display:inline-block;padding:11px 22px;border:1.5px solid var(--ink);color:var(--ink);text-decoration:none;font-size:15px}
a.btn.primary{background:var(--ink);color:#fff}
a.btn:hover{background:var(--accent);border-color:var(--accent);color:#fff}
h2{font-size:19px;margin:38px 0 14px;border-left:5px solid var(--accent);padding-left:12px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}
table{width:100%;border-collapse:collapse;font-size:14px;background:#fff}
th,td{border:1px solid var(--line);padding:7px 10px;text-align:left}
th{background:#f1efe9;font-weight:600}
td.n{text-align:right;font-variant-numeric:tabular-nums}
.chip{display:inline-block;background:#fff;border:1px solid var(--line);padding:4px 10px;margin:0 6px 8px 0;font-size:13px}
.chip b{color:var(--accent)}
.note{background:#fff;border:1px solid var(--line);padding:18px 20px;font-size:14px;color:#333}
footer{margin-top:52px;padding-top:20px;border-top:1px solid var(--line);color:var(--muted);font-size:13px}
@media(max-width:720px){.stats{grid-template-columns:repeat(2,1fr)}.two{grid-template-columns:1fr}h1{font-size:26px}}
</style></head><body><div class="wrap">
<header>
<h1>全球研究机构人工智能论文调研（1800—2027）</h1>
<div class="sub">17 家机构 · 按机构分类 · 按时间排序 · 19 个领域标签 · 前史 1843–1949 / 论文 1943–2026 / 展望 2027</div>
</header>
<div class="stats">
<div class="stat"><b>__TOTAL__</b><span>收录论文/技术报告</span></div>
<div class="stat"><b>17</b><span>研究机构</span></div>
<div class="stat"><b>19</b><span>领域标签</span></div>
<div class="stat"><b>__PAGES__</b><span>PDF 页数</span></div>
</div>
<div class="btns">
<a class="btn primary" href="survey.html">在线阅读（HTML）</a>
<a class="btn" href="survey.pdf">下载 PDF（__PAGES__ 页）</a>
<a class="btn" href="survey.md">Markdown 源文</a>
</div>
<h2>机构与收录规模</h2>
<div class="two">
<table><thead><tr><th>机构</th><th style="text-align:right">篇数</th></tr></thead><tbody>
__INST_ROWS__
</tbody></table>
<table><thead><tr><th>年代</th><th style="text-align:right">篇数</th></tr></thead><tbody>
__DEC_ROWS__
</tbody></table>
</div>
<h2>19 个领域标签（篇数）</h2>
<div>__FIELD_CHIPS__</div>
<h2>方法与口径</h2>
<div class="note">
<p>本报告是“代表性目录 + 机构年表”，不是“全量穷尽”。数据由三层构成：<b>里程碑层</b>（人工核验的学科里程碑与机构代表工作，含 1950 年前前史）、<b>种子目录层</b>（用户提供的 684 条机构目录，保留并做归属更正）、<b>实采补编层</b>（按机构核心作者在 arXiv 精确检索，只保留 AI 相关分类，并做年代分层抽样）。</p>
<p>arXiv 不提供机构字段，作者检索的归属依据是“该作者的已知主要机构”，可能包含其在其他机构期间的合著，报告中以来源列明示。对人工核验条目另做 arXiv 精确标题检索（标题相似度 ≥0.92），年份以首次提交年为准。</p>
</div>
<footer>调研截止 2026-12-02 · 数据文件 <code>data/papers.json</code> · 生成脚本见仓库 <code>scripts/</code> · 报告正文 __PAGES__ 页</footer>
</div></body></html>"""

doc = (doc.replace("__TOTAL__", str(len(PAPERS)))
          .replace("__PAGES__", str(PAGES))
          .replace("__INST_ROWS__", inst_rows)
          .replace("__DEC_ROWS__", dec_rows)
          .replace("__FIELD_CHIPS__", field_chips))

open("site/index.html", "w").write(doc)
print("index.html", len(doc), "chars; pages", PAGES, "papers", len(PAPERS))
