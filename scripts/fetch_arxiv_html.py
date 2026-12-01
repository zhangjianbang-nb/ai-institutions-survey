#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""arXiv HTML author-search fallback (used when the API returns 429/503).

Scrapes https://arxiv.org/search/?searchtype=author pages (size=200) and stores
the same record schema as fetch_arxiv_authors.py, so downstream scripts are
unchanged.
"""
import html, json, os, re, sys, time
import requests
from fetch_arxiv_authors import AUTHORS, AI_CATS, OUT

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux aarch64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/120 Safari/537.36"}
S = requests.Session(); S.trust_env = False
S.headers.update(UA)

MONTHS = {m: i + 1 for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June", "July",
     "August", "September", "October", "November", "December"])}


def strip_tags(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return html.unescape(re.sub(r"\s+", " ", s)).strip()


def parse_date(txt):
    m = re.search(r"(\d{1,2})\s+([A-Z][a-z]+),\s+(\d{4})", txt or "")
    if not m:
        return ""
    mo = MONTHS.get(m.group(2))
    return "%s-%02d-%02d" % (m.group(3), mo, int(m.group(1))) if mo else ""


def parse_page(text, inst, author):
    out = []
    for b in text.split('<li class="arxiv-result">')[1:]:
        mid = re.search(r'href="https://arxiv\.org/abs/([^"]+)"', b)
        if not mid:
            continue
        cats = re.findall(r'data-tooltip="[^"]*">([a-zA-Z\-]+\.[A-Za-z]+)</span>', b)
        mt = re.search(r'<p class="title is-5 mathjax">\s*(.*?)\s*</p>', b, re.S)
        title = strip_tags(mt.group(1)) if mt else ""
        ma = re.search(r'<p class="authors">\s*(.*?)</p>', b, re.S)
        authors = [strip_tags(x) for x in re.findall(r'<a href="/search/\?searchtype=author[^"]*">(.*?)</a>', ma.group(1) if ma else "", re.S)]
        mabs = re.search(r'<span class="abstract-full[^"]*"[^>]*>\s*(.*?)\s*<a[^>]*>\s*△ Less', b, re.S)
        if not mabs:
            mabs = re.search(r'<span class="abstract-short[^"]*"[^>]*>\s*(.*?)\s*</span>', b, re.S)
        abstract = strip_tags(mabs.group(1)) if mabs else ""
        msub = re.search(r'<p class="is-size-7">\s*<span[^>]*>Submitted</span>\s*(.*?)</p>', b, re.S)
        published = parse_date(strip_tags(msub.group(1)) if msub else "")
        if not title or not published:
            continue
        if cats and not (set(cats) & AI_CATS):
            continue
        out.append({"inst": inst, "arxiv_id": mid.group(1), "title": title,
                    "published": published, "abstract": abstract, "cats": cats,
                    "authors": authors, "via_author": author})
    return out


def main():
    insts = sys.argv[1:] or list(AUTHORS)
    maxa = int(os.environ.get("MAX_AUTHORS", "99"))
    maxr = int(os.environ.get("MAX_RESULTS", "400"))
    per_page = int(os.environ.get("PAGE_SIZE", "200"))
    sleep = float(os.environ.get("SLEEP", "3"))
    log = open("data/arxiv_authors_progress.log", "a", buffering=1)
    for inst in insts:
        path = os.path.join(OUT, inst + ".json")
        seen, recs = set(), []
        if os.path.exists(path):
            for x in json.load(open(path)):
                if x["arxiv_id"] not in seen:
                    seen.add(x["arxiv_id"]); recs.append(x)
        for au in AUTHORS[inst][:maxa]:
            got_n = 0
            for start in range(0, maxr, per_page):
                q = {"query": au, "searchtype": "author", "size": per_page, "start": start}
                try:
                    r = S.get("https://arxiv.org/search/", params=q, timeout=60)
                    if r.status_code != 200:
                        log.write("%s %s HTTP %s\n" % (inst, au, r.status_code)); break
                    got = parse_page(r.text, inst, au)
                    if not got:
                        break
                    n = 0
                    for x in got:
                        if x["arxiv_id"] in seen:
                            continue
                        seen.add(x["arxiv_id"]); recs.append(x); n += 1
                    got_n += n
                    if len(got) < per_page:
                        break
                except Exception as e:
                    log.write("%s %s ERR %s\n" % (inst, au, type(e).__name__)); break
                time.sleep(sleep)
            log.write("%s %s +%d total=%d\n" % (inst, au, got_n, len(recs)))
            time.sleep(sleep)
        json.dump(recs, open(path, "w"), ensure_ascii=False)
        log.write("DONE %s %d\n" % (inst, len(recs)))
        print(inst, len(recs))


if __name__ == "__main__":
    main()
