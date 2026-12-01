#!/usr/bin/env python3
"""Fetch recent arXiv papers mentioning each institution (metadata search)."""
import os, sys, time, urllib.parse, subprocess, xml.etree.ElementTree as ET, json

NAMES = {
 "googledeepmind": '"Google DeepMind"',
 "google": '"Google Research"',
 "stanford": '"Stanford University"',
 "berkeley": '"UC Berkeley"',
 "mit": '"MIT CSAIL"',
 "cmu": '"Carnegie Mellon"',
 "meta": '"Meta AI"',
 "openai": '"OpenAI"',
 "anthropic": '"Anthropic"',
 "microsoft": '"Microsoft Research"',
 "nvidia": '"NVIDIA Research"',
 "ai2": '"Allen Institute for AI"',
 "mila": '"Mila"',
 "eth": '"ETH Zurich"',
 "epfl": '"EPFL"',
 "oxford": '"University of Oxford"',
 "tsinghua": '"Tsinghua University"',
 "shanghai": '"Shanghai AI Laboratory"',
}
NS = {"a":"http://www.w3.org/2005/Atom"}

def fetch(inst, q, maxr=300):
    out = f"data/arxiv/{inst}.xml"
    if os.path.exists(out) and os.path.getsize(out) > 500: return
    url = ("https://export.arxiv.org/api/query?search_query=" + urllib.parse.quote("all:"+q)
           + f"&start=0&max_results={maxr}&sortBy=submittedDate&sortOrder=descending")
    for i in range(3):
        r = subprocess.run(["curl","--noproxy","*","-sSL","-m","120",url],capture_output=True,text=True)
        if r.returncode==0 and "<feed" in r.stdout:
            open(out,"w").write(r.stdout)
            print("OK",inst,len(r.stdout),flush=True); return
        print("ERR",inst,r.returncode,r.stdout[:100],flush=True); time.sleep(5)
    print("FAIL",inst,flush=True)

def parse_all():
    recs=[]
    for inst in NAMES:
        p=f"data/arxiv/{inst}.xml"
        if not os.path.exists(p): continue
        try: root=ET.parse(p).getroot()
        except Exception as e: print("parse err",inst,e); continue
        for e in root.findall("a:entry",NS):
            title=" ".join(e.find("a:title",NS).text.split())
            pub=e.find("a:published",NS).text[:10]
            summ=" ".join(e.find("a:summary",NS).text.split())
            authors=[a.find("a:name",NS).text for a in e.findall("a:author",NS)]
            cats=[c.get("term") for c in e.findall("a:category",NS)]
            recs.append(dict(inst=inst,title=title,date=pub,summary=summ[:1200],
                             authors=authors[:6],cats=cats,arxiv=e.find("a:id",NS).text))
    json.dump(recs,open("data/arxiv_all.json","w"),ensure_ascii=False)
    from collections import Counter
    print("total",len(recs),Counter(r["inst"] for r in recs))

if __name__=="__main__":
    only=sys.argv[1:] or list(NAMES)
    for inst in only: fetch(inst,NAMES[inst]); time.sleep(3)
    parse_all()
