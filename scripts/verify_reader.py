#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Programmatic assertions for the generated reader site."""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok = fail = 0

def check(cond, msg):
    global ok, fail
    if cond:
        ok += 1
        print("PASS  " + msg)
    else:
        fail += 1
        print("FAIL  " + msg)

# ---- parse data.js (pure JS assignment, no fetch) ----
p = os.path.join(ROOT, "site", "data", "data.js")
txt = open(p, encoding="utf-8").read()
check(txt.startswith("window.META="), "data.js starts with window.META")
try:
    meta_s, papers_s = txt[len("window.META="):].split(";\nwindow.PAPERS=")
    papers_s = papers_s.strip()
    if papers_s.endswith(";"):
        papers_s = papers_s[:-1]
    META = json.loads(meta_s)
    PAPERS = json.loads(papers_s)
    check(True, "data.js parses as JSON (META + PAPERS)")
except Exception as e:
    check(False, "data.js parses: %r" % e)
    sys.exit(1)

check(META["total"] == 3198 == len(PAPERS), "total 3198 == len(PAPERS)")
check(len(META["insts"]) == 17, "17 institutions")
check(len(META["fields"]) == 19, "19 fields")
check(len(META["decades"]) == 9, "9 decades")
check(sum(x["n"] for x in META["insts"]) == 3198, "institution counts sum to 3198")
check(sum(x["n"] for x in META["decades"]) == 3198, "decade counts sum to 3198")
check(sum(x["n"] for x in META["sources"]) == 3198, "source counts sum to 3198")
check(sum(x["n"] for x in META["fields"]) >= 3198, "field counts >= 3198 (multi-label)")

# institution pages have narrative
check(all(len(x["intro"]) >= 1 and all(len(t) > 40 for t in x["intro"])
          for x in META["insts"]), "every institution has >=1 long intro paragraph")
check(all(len(x["intro"]) >= 10 for x in META["fields"]), "every field has intro text")

# per-institution counts match actual papers
from collections import Counter
ic = Counter(x["inst"] for x in PAPERS)
check(all(x["n"] == ic[x["s"]] for x in META["insts"]), "META inst.n == actual count")

# paper records
insts = {x["s"] for x in META["insts"]}
fields = {x["s"] for x in META["fields"]}
ids = set()
bad = []
for x in PAPERS:
    if not re.match(r"^[a-z0-9]+-\d{4}$", x["d"]):
        bad.append(("id", x["d"]))
    if x["d"] in ids:
        bad.append(("dup", x["d"]))
    ids.add(x["d"])
    if x["inst"] not in insts:
        bad.append(("inst", x["d"]))
    if not (1940 <= x["y"] <= 2027):
        bad.append(("year", x["d"]))
    if not x["t"].strip():
        bad.append(("title", x["d"]))
    if not x["f"] or any(f not in fields for f in x["f"]):
        bad.append(("fields", x["d"]))
    if x["src"] not in ("landmark", "seed", "arxiv_author"):
        bad.append(("src", x["d"]))
    ax = x.get("ax") or ""
    if ax and not re.match(r"^(\d{4}\.\d{4,5}|[a-z][a-z\-]*(?:\.[A-Z]{2})?/\d{7})(v\d+)?$", ax):
        bad.append(("arxiv", x["d"] + " " + ax))
check(not bad, "3198 records: unique ids, valid inst/field/year/src/arxiv (bad=%d)" % len(bad))
check(len(ids) == 3198, "3198 unique ids")

check("</script" not in txt.lower(), "data.js contains no </script>")

# html structure
h = open(os.path.join(ROOT, "site", "index.html"), encoding="utf-8").read()
check('src="data/data.js"' in h, "index.html loads data/data.js")
check("__CSS__" not in h and "__JS__" not in h, "no unreplaced template placeholders")
for route in ("orgs", "topics", "timeline", "search", "paper", "method", "report", "decade"):
    check('"%s"' % route in h or "'%s'" % route in h, "renderer handles route %s" % route)
check(h.count('<nav class="nav">') == 1, "single nav block")
check(h.count('href="#/') >= 7, "nav has >=7 hash links")
check('href="survey.html"' in h and 'href="survey.pdf"' in h and 'href="survey.md"' in h,
      "report page links survey.html/pdf/md")

# data files present for publishing
check(os.path.exists(os.path.join(ROOT, "site", "data", "data.js")), "site/data/data.js exists")
check(os.path.getsize(os.path.join(ROOT, "site", "data", "data.js")) > 500_000, "data.js > 500KB")

print("\n%d PASS, %d FAIL" % (ok, fail))
sys.exit(1 if fail else 0)
