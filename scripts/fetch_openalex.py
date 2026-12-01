#!/usr/bin/env python3
"""Fetch AI-related works per institution from OpenAlex."""
import json, os, sys, time
import requests

KEY = os.environ.get("OA_KEY", "")
BASE = "https://api.openalex.org/works"
SEL = ("id,doi,title,publication_year,publication_date,primary_location,authorships,"
       "cited_by_count,type,concepts,topics,abstract_inverted_index")
AI_CONCEPTS = "C154945302|C119857082|C31972630|C204321447|C34413123|C90509273"

INSTS = {
    "googledeepmind": ["I4210090411"],
    "google": ["I1291425158"],
    "stanford": ["I97018004"],
    "berkeley": ["I95457486"],
    "mit": ["I63966007"],
    "cmu": ["I74973139"],
    "meta": ["I4210114444"],
    "openai": ["I4210161460"],
    "anthropic": ["I4387930290"],
    "microsoft": ["I4210113369", "I4210164937", "I4210124949"],
    "nvidia": ["I4210127875"],
    "ai2": ["I4210156221"],
    "mila": ["I4210164802"],
    "eth": ["I35440088"],
    "epfl": ["I5124864"],
    "oxford": ["PENDING"],
    "tsinghua": ["PENDING"],
    "shanghai": ["PENDING"],
}

def get(url, params, outfile, retries=3):
    for i in range(retries):
        try:
            r = requests.get(url, params=params, timeout=120)
            if r.status_code == 200:
                d = r.json()
                json.dump(d, open(outfile, "w"))
                m = d.get("meta", {})
                print(f"OK {outfile} count={m.get('count')} cost={m.get('cost_usd')} n={len(d.get('results',[]))}", flush=True)
                return True
            elif r.status_code in (429, 403):
                print(f"STOP {r.status_code} {r.text[:160]}", flush=True)
                return False
            else:
                print(f"ERR {r.status_code} {r.text[:120]}", flush=True)
        except Exception as e:
            print(f"EXC {e}", flush=True)
        time.sleep(3 * (i + 1))
    return False

def main():
    os.makedirs("data/raw", exist_ok=True)
    sess = requests.Session()
    sess.trust_env = False
    only = sys.argv[1:] or list(INSTS)
    for key in only:
        ids = INSTS[key]
        if ids == ["PENDING"]:
            print(f"SKIP {key} (id pending)", flush=True); continue
        inst_filter = "|".join(ids)
        base = f"institutions.id:{inst_filter},publication_year:1800-2027,concepts.id:{AI_CONCEPTS}"
        # top cited: up to 10 pages
        for page in range(1, 11):
            out = f"data/raw/{key}_top_p{page}.json"
            if os.path.exists(out):
                continue
            ok = get(BASE, {"filter": base, "sort": "cited_by_count:desc", "per-page": 200,
                            "page": page, "select": SEL, "api_key": KEY}, out)
            if not ok:
                break
        # recent 2024-2027 by date: up to 4 pages
        for page in range(1, 5):
            out = f"data/raw/{key}_recent_p{page}.json"
            if os.path.exists(out):
                continue
            ok = get(BASE, {"filter": base + ",publication_year:2024-2027",
                            "sort": "publication_date:desc", "per-page": 200,
                            "page": page, "select": SEL, "api_key": KEY}, out)
            if not ok:
                break

if __name__ == "__main__":
    main()
