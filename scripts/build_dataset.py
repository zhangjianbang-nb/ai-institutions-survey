# -*- coding: utf-8 -*-
"""Merge seed catalog + curated landmarks + arXiv author harvest into papers.json."""
import json, os, re, sys
sys.path.insert(0, "scripts"); sys.path.insert(0, "data")
from taxonomy import classify, map_seed_fields, FIELD_ORDER
from knowledge_landmarks import LANDMARKS
from landmarks_ext1 import EXT

INSTS = ["googledeepmind","stanford","berkeley","mit","cmu","meta","openai","anthropic",
         "microsoft","nvidia","ai2","mila","eth","epfl","oxford","tsinghua","shanghai"]
INST_CN = {
 "googledeepmind":"Google DeepMind（含 Google Brain 传承）","stanford":"斯坦福大学 AI Lab",
 "berkeley":"UC Berkeley BAIR","mit":"MIT CSAIL","cmu":"CMU Robotics Institute",
 "meta":"Meta FAIR","openai":"OpenAI Research","anthropic":"Anthropic Research",
 "microsoft":"Microsoft Research","nvidia":"NVIDIA Research","ai2":"Allen Institute for AI",
 "mila":"Mila（蒙特利尔学习算法研究所）","eth":"ETH Zurich / ETH AI Center",
 "epfl":"EPFL","oxford":"University of Oxford","tsinghua":"清华大学人工智能研究院",
 "shanghai":"上海人工智能实验室",
}

# arXiv 作者补编的年代下限：机构成立年，避免把作者入职前的工作算成该机构产出
MIN_YEAR = {"googledeepmind":2010,"openai":2015,"anthropic":2021,"ai2":2014,
            "meta":2013,"nvidia":1993,"microsoft":1975,"mila":1993}

def norm(t):
    t = (t or "").lower()
    t = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", t)
    return " ".join(t.split())

# (inst, title substring) -> drop from that institution
CORRECTIONS = [
 ("stanford","generative adversarial nets"),("nvidia","generative adversarial nets"),
 ("stanford","bert:"),("oxford","bert:"),("stanford","clip:"),("stanford","dino:"),
 ("mit","deep residual"),("meta","deep residual"),("oxford","deep residual"),
 ("mit","attention is all you need"),("mila","attention is all you need"),
 ("tsinghua","attention is all you need"),
 ("googledeepmind","latent diffusion"),("mila","latent diffusion"),
 ("googledeepmind","scaling laws for neural language models"),
 ("googledeepmind","scaling laws for reward model overoptimization"),
 ("tsinghua","t5:"),("mila","jamba"),("epfl","loftr"),("epfl","efficientvit"),
 ("mit","efficientsam"),("mit","a survey of transformers"),
 ("mit","deep belief nets"),("stanford","rt-1:"),("cmu","instructgpt"),
 ("tsinghua","whole word masking"),("nvidia","diffusion transformer research"),
 ("mit","segment anything"),
]
YEAR_FIX = {
 ("ai2","sciscbert"):2019,("ai2","scibert"):2019,("mila","generative adversarial nets"):2014,
 ("meta","segment anything"):2023,("tsinghua","cogview"):2021,
}

def clean_note(n):
    n = (n or "").strip()
    if n in ("", "—", "-"): return ""
    return n

def add(store, inst, year, title, fields, note, source, **kw):
    title = (title or "").strip()
    if not title or title.endswith("?") or "?" in title[-2:]: return
    if any(k in title.lower() for k in ("research series","research and embodied","ai research","robotics research","frontier research","open models research")):
        return
    key = norm(title)
    if not key: return
    rec = {"inst": inst, "year": int(year), "title": title, "fields": fields,
           "note": clean_note(note), "source": source}
    rec.update({k:v for k,v in kw.items() if v})
    old = store.get((inst,key))
    if old is None or (rec["note"] and not old["note"]) or (source=="landmark" and old["source"]!="landmark"):
        store[(inst,key)] = rec

def main():
    store = {}
    verified = {}
    if os.path.exists("data/landmark_verified.json"):
        verified = json.load(open("data/landmark_verified.json"))
    # 1) seed
    seed = json.load(open("data/seed_catalog.json"))
    dropped = 0; dropped_rows = []
    for r in seed["inst"]:
        inst = r["inst"]; t = r["title"]; tl = t.lower()
        hit = next((sub for i,sub in CORRECTIONS if i==inst and sub in tl), None)
        if hit:
            dropped += 1; dropped_rows.append({"inst":inst,"title":t,"reason":"归属更正/非具体论文"}); continue
        yr = r["year"]
        for (i,sub),y in YEAR_FIX.items():
            if i==inst and sub in norm(t): yr = y
        add(store, inst, yr, t, map_seed_fields(r.get("fields")), r.get("note",""), "seed")
    # 2) curated landmarks + ext
    for inst, rows in LANDMARKS.items():
        for y,t,f,n in rows:
            v = verified.get(norm(t)) or {}
            yy = v.get("year") or y
            add(store, inst, yy, t, [x for x in f.split("/") if x in FIELD_ORDER] or classify(t), n, "landmark", arxiv_id=v.get("arxiv_id"))
    for inst, rows in EXT.items():
        for y,t,f,n in rows:
            v = verified.get(norm(t)) or {}
            yy = v.get("year") or y
            add(store, inst, yy, t, [x for x in f.split("/") if x in FIELD_ORDER] or classify(t), n, "landmark", arxiv_id=v.get("arxiv_id"))
    # 3) arXiv author harvest
    adir = "data/arxiv_authors"
    if os.path.isdir(adir):
        for fn in os.listdir(adir):
            if not fn.endswith(".json"): continue
            inst = fn[:-5]
            if inst not in INSTS: continue
            recs = json.load(open(os.path.join(adir,fn)))
            # 年代分层抽样：每年最多 5 篇（老年代优先），剩余名额按最新补齐，
            # 避免 140 个名额被 2020s 独占（原先 2020s 占 89.6%）。
            by = {}
            miny = MIN_YEAR.get(inst, 1950)
            for r in recs:
                if not r.get("published"): continue
                y = int(r["published"][:4])
                if miny <= y <= 2027: by.setdefault(y, []).append(r)
            for y in by: by[y].sort(key=lambda r: r["published"], reverse=True)
            picked = []
            for y in sorted(by):
                picked.extend(by[y][:5])
            if len(picked) < 140:
                seen = {x.get("arxiv_id") for x in picked}
                rest = [r for r in recs if r.get("published") and r.get("arxiv_id") not in seen]
                rest.sort(key=lambda r: r["published"], reverse=True)
                picked.extend(rest[:140-len(picked)])
            for r in picked[:140]:
                y = int(r["published"][:4]) if r.get("published") else 0
                if y < 1950 or y > 2027: continue
                f = classify(r["title"], r.get("abstract",""))
                add(store, inst, y, r["title"], f, "", "arxiv_author",
                    arxiv_id=r.get("arxiv_id"), via_author=r.get("via_author"))
    rows = sorted(store.values(), key=lambda r:(r["inst"], r["year"], r["title"].lower()))
    json.dump({"institutions":INSTS,"inst_cn":INST_CN,"papers":rows,
               "cross":seed.get("cross",[]),"dropped_seed":dropped,"dropped_rows":dropped_rows},
              open("data/papers.json","w"), ensure_ascii=False, indent=1)
    from collections import Counter
    c = Counter(r["inst"] for r in rows)
    print("total",len(rows),"dropped",dropped)
    for i in INSTS: print(i,c[i])
    fc = Counter(f for r in rows for f in r["fields"])
    print("fields",dict(fc))
    print("years",min(r["year"] for r in rows),max(r["year"] for r in rows))

if __name__ == "__main__":
    main()
