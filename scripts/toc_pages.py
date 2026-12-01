#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Map TOC entries to PDF page numbers (run after a first render)."""
import json, subprocess

HEADS = [
    ("0", "0. 方法与口径"),
    ("1", "1. 前史（1800–1949）"),
    ("2", "2. 1950–1989"),
    ("3", "3. 1990–2011"),
    ("4", "4. 2012–2017"),
    ("5", "5. 2018–2023"),
    ("6", "6. 2024–2027"),
    ("7", "7. 17 家机构分卷"),
    ("8", "8. 19 领域交叉索引"),
    ("9", "9. 统计与方法学"),
    ("附录 A", "附录 A：归属更正"),
    ("附录 B", "附录 B：数据源与检索式"),
    ("附录 C", "附录 C：局限与展望"),
    ("附录 D", "附录 D：种子目录中的跨机构条目"),
]

txt = subprocess.run(["pdftotext", "report/survey.pdf", "-"],
                     capture_output=True, text=True).stdout
pages = txt.split("\f")
toc_pages = {i for i, p in enumerate(pages) if "页码" in p[:1200]}
out = {}
for key, head in HEADS:
    probe = head.replace(" ", "")
    for i, p in enumerate(pages):
        if i in toc_pages:
            continue
        if probe in p.replace(" ", ""):
            out[key] = i + 1
            break
json.dump(out, open("data/toc_pages.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False))
