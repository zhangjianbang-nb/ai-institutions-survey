#!/usr/bin/env python3
"""Strict affiliation post-filter for Crossref bulk data."""
import json, glob, re, sys
from collections import Counter
sys.path.insert(0,'scripts')
from taxonomy import classify

ALIASES = {
 "googledeepmind": [r"deepmind"],
 "google": [r"\bgoogle\b"],
 "stanford": [r"stanford"],
 "berkeley": [r"berkeley", r"university of california"],
 "mit": [r"massachusetts institute of technology", r"\bmit\b"],
 "cmu": [r"carnegie mellon"],
 "meta": [r"\bmeta\b", r"facebook ai", r"\bfair\b"],
 "openai": [r"openai"],
 "anthropic": [r"anthropic"],
 "microsoft": [r"microsoft"],
 "nvidia": [r"nvidia"],
 "ai2": [r"allen institute"],
 "mila": [r"\bmila\b", r"quebec artificial intelligence"],
 "eth": [r"eth zurich", r"eth zürich", r"swiss federal institute of technology"],
 "epfl": [r"\bepfl\b", r"polytechnique f[ée]d[ée]rale de lausanne"],
 "oxford": [r"university of oxford", r"\boxford\b"],
 "tsinghua": [r"tsinghua"],
 "shanghai": [r"shanghai ai lab", r"shanghai artificial intelligence"],
}
AI_RE = re.compile(r"machine learning|deep learning|neural|artificial intelligence|\bAI\b|computer vision|natural language|language model|robot|reinforcement|transformer|diffusion|generative|speech|image|video|agent|dataset|benchmark|classification|segmentation|detection|recognition|optimization|graph|embedding|translation|LLM|GPT|BERT|GAN|VAE|SLAM|localization|mapping|autonomous|self-driving|reasoning|planning|multimodal|multi-modal", re.I)

def norm_title(t):
    t = re.sub(r"<[^>]+>","",t or "")
    return re.sub(r"[^a-z0-9]+","",t.lower())[:90]

def affs(it):
    out=[]
    for a in it.get("author",[]) or []:
        for af in a.get("affiliation",[]) or []:
            if af.get("name"): out.append(af["name"])
    return " | ".join(out)

def year(it):
    for k in ("issued","published","created"):
        dp=it.get(k,{}).get("date-parts",[[None]])
        if dp and dp[0] and dp[0][0]: return dp[0][0]
    return None

def main():
    only=sys.argv[1:] or list(ALIASES)
    for inst in only:
        seen=set(); recs=[]; raw=0; aff_ok=0; ai_ok=0
        for f in glob.glob(f"data/crossref/{inst}_q*.json"):
            d=json.load(open(f))["message"]
            for it in d.get("items",[]):
                raw+=1
                a=affs(it)
                if not a: continue
                if not any(re.search(p,a,re.I) for p in ALIASES[inst]): continue
                aff_ok+=1
                title=(it.get("title") or [""])[0]
                if not AI_RE.search(title): continue
                ai_ok+=1
                t=norm_title(title); y=year(it)
                if not y or (t,y) in seen: continue
                seen.add((t,y))
                fields=classify(title)
                recs.append(dict(inst=inst,year=y,title=title,
                    venue=(it.get("container-title") or [""])[0],
                    doi=(it.get("DOI") or "").lower(),type=it.get("type",""),
                    cites=it.get("is-referenced-by-count",0),
                    authors=[(x.get("family","")+", "+x.get("given","")).strip(", ") for x in (it.get("author") or [])[:3]],
                    aff=a[:200], fields=fields, source="crossref"))
        json.dump(recs,open(f"data/cr_{inst}.json","w"),ensure_ascii=False)
        print(f"{inst}: raw={raw} aff_ok={aff_ok} ai={ai_ok} kept={len(recs)}",flush=True)

if __name__=="__main__": main()
