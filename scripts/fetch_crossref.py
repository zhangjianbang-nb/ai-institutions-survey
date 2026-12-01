#!/usr/bin/env python3
"""Bulk-fetch works by author affiliation from Crossref (polite pool)."""
import json, os, sys, time, urllib.parse
import requests

SEL = "DOI,title,issued,container-title,author,type,is-referenced-by-count,abstract,subject,URL,publisher"
QUERIES = {
 "googledeepmind": ["Google DeepMind"],
 "google": ["Google Research", "Google Brain"],
 "stanford": ["Stanford University"],
 "berkeley": ["University of California, Berkeley"],
 "mit": ["Massachusetts Institute of Technology"],
 "cmu": ["Carnegie Mellon University"],
 "meta": ["Meta AI", "Facebook AI Research"],
 "openai": ["OpenAI"],
 "anthropic": ["Anthropic"],
 "microsoft": ["Microsoft Research"],
 "nvidia": ["NVIDIA"],
 "ai2": ["Allen Institute for AI"],
 "mila": ["Mila Quebec Artificial Intelligence Institute", "Mila"],
 "eth": ["ETH Zurich"],
 "epfl": ["Ecole Polytechnique Federale de Lausanne", "EPFL"],
 "oxford": ["University of Oxford"],
 "tsinghua": ["Tsinghua University"],
 "shanghai": ["Shanghai Artificial Intelligence Laboratory", "Shanghai AI Laboratory"],
}
PAGES = {"stanford":4,"berkeley":4,"mit":4,"cmu":4,"oxford":4,"tsinghua":4,"eth":4,"epfl":4,
         "microsoft":3,"google":3,"meta":3,"nvidia":3,"mila":3,"shanghai":3,"googledeepmind":2,
         "openai":2,"anthropic":2,"ai2":2}

def log(msg):
    print(msg, flush=True)
    with open("data/crossref_fetch.log","a") as f: f.write(msg+"\n")

def main():
    sess = requests.Session(); sess.trust_env = False
    only = sys.argv[1:] or list(QUERIES)
    for inst in only:
        for qi, q in enumerate(QUERIES[inst]):
            cursor = "*"
            for p in range(1, PAGES.get(inst,2)+1):
                out = f"data/crossref/{inst}_q{qi}_p{p}.json"
                if os.path.exists(out) and os.path.getsize(out) > 1000:
                    continue
                params = {"query.affiliation": q, "rows": 1000, "cursor": cursor,
                          "select": SEL, "mailto": "whdx072018@foxmail.com"}
                for attempt in range(3):
                    try:
                        r = sess.get("https://api.crossref.org/works", params=params, timeout=180)
                        if r.status_code == 200:
                            d = r.json()
                            json.dump(d, open(out,"w"))
                            cursor = d["message"].get("next-cursor","")
                            log(f"OK {inst} q{qi} p{p} total={d['message']['total-results']} n={len(d['message']['items'])}")
                            break
                        else:
                            log(f"ERR {inst} q{qi} p{p} code={r.status_code} {r.text[:100]}")
                    except Exception as e:
                        log(f"EXC {inst} q{qi} p{p} {e}")
                    time.sleep(4*(attempt+1))
                time.sleep(1.0)

if __name__ == "__main__":
    main()
