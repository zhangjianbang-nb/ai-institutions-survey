# -*- coding: utf-8 -*-
"""Verify curated landmark titles against arXiv title search (HTML first, API fallback)."""
import json, os, re, sys, time, urllib.parse, difflib
import requests
sys.path.insert(0, "data"); sys.path.insert(0, "scripts")
from knowledge_landmarks import LANDMARKS
from landmarks_ext1 import EXT
from fetch_arxiv_html import parse_page, S as HTML_S

API_S = requests.Session(); API_S.trust_env = False
OUT = "data/landmark_verified.json"
DONE = {}
if os.path.exists(OUT):
    DONE = json.load(open(OUT))


def norm(t):
    t = (t or "").lower()
    t = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", t)
    return " ".join(t.split())


HARV = {}
adir = "data/arxiv_authors"
if os.path.isdir(adir):
    for fn in os.listdir(adir):
        if fn.endswith(".json"):
            for r in json.load(open(os.path.join(adir, fn))):
                HARV.setdefault(norm(r["title"]), r)
for k, r in HARV.items():
    if k not in DONE:
        DONE[k] = {"year": int(r["published"][:4]), "arxiv_id": r.get("arxiv_id"),
                   "matched": r["title"], "ratio": 1.0, "inst": "harvest"}

items = []
for inst, rows in list(LANDMARKS.items()) + list(EXT.items()):
    for y, t, f, n in rows:
        if t.endswith("?") or "?" in t[-2:]:
            continue
        k = norm(t)
        if k and k not in DONE:
            items.append((inst, t))
print("to verify", len(items), "already", len(DONE))

log = open("data/verify_progress.log", "a", buffering=1)


def try_html(t):
    r = HTML_S.get("https://arxiv.org/search/",
                   params={"query": '"%s"' % t, "searchtype": "title", "size": 50},
                   timeout=60)
    if r.status_code != 200:
        return None, r.status_code
    got = parse_page(r.text, "x", "x")
    return got, 200


def try_api(t):
    q = urllib.parse.urlencode({"search_query": 'ti:"%s"' % t, "max_results": 5})
    r = API_S.get("http://export.arxiv.org/api/query?" + q, timeout=45)
    if r.status_code != 200:
        return None, r.status_code
    titles = [re.sub(r"\s+", " ", x).strip() for x in re.findall(r"<title>(.*?)</title>", r.text, re.S)[1:]]
    ids = re.findall(r"<id>(http://arxiv.org/abs/[^<]+)</id>", r.text)
    pubs = re.findall(r"<published>([^<]+)</published>", r.text)
    got = []
    m = min(len(titles), len(ids), len(pubs))
    for j in range(m):
        got.append({"title": titles[j], "arxiv_id": ids[j].split("/abs/")[-1], "published": pubs[j][:10]})
    return got, 200


for i, (inst, t) in enumerate(items):
    got, code = None, None
    try:
        got, code = try_html(t)
    except Exception as e:
        log.write("HTMLERR %s %s\n" % (type(e).__name__, t[:50]))
    if got is None:
        try:
            got, code = try_api(t)
        except Exception as e:
            log.write("APIERR %s %s\n" % (type(e).__name__, t[:50]))
    best = None; br = 0.0
    for x in (got or []):
        rr = difflib.SequenceMatcher(None, norm(t), norm(x["title"])).ratio()
        if rr > br:
            br, best = rr, x
    k = norm(t)
    if best and br >= 0.92:
        DONE[k] = {"year": int(best["published"][:4]), "arxiv_id": best["arxiv_id"],
                   "matched": best["title"], "ratio": round(br, 3), "inst": inst}
    else:
        DONE[k] = {"year": None, "ratio": round(br, 3), "inst": inst,
                   "matched": best["title"] if best else "", "http": code}
    if i % 20 == 0:
        json.dump(DONE, open(OUT, "w"), ensure_ascii=False, indent=1)
        log.write("progress %d/%d ok=%d\n" % (i, len(items), sum(1 for v in DONE.values() if v.get("year"))))
    time.sleep(2.0)
json.dump(DONE, open(OUT, "w"), ensure_ascii=False, indent=1)
ok = sum(1 for v in DONE.values() if v.get("year"))
print("verified", ok, "of", len(DONE))
