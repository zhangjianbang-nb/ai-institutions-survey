#!/usr/bin/env python3
"""Keep retrying OpenAlex pages whenever the shared free budget has room."""
import json, os, time
import requests
KEY = os.environ.get("OA_KEY","")
SEL = ("id,doi,title,publication_year,publication_date,primary_location,authorships,"
       "cited_by_count,type,concepts,topics,abstract_inverted_index")
AI = "C154945302|C119857082|C31972630|C204321447|C34413123|C90509273"
INSTS = {
 "googledeepmind":["I4210090411"],"google":["I1291425158"],"stanford":["I97018004"],
 "berkeley":["I95457486"],"mit":["I63966007"],"cmu":["I74973139"],"meta":["I4210114444"],
 "openai":["I4210161460"],"anthropic":["I4387930290"],
 "microsoft":["I4210113369","I4210164937","I4210124949","I4400600948"],
 "nvidia":["I4210127875"],"ai2":["I4210156221"],"mila":["I4210164802"],
 "eth":["I35440088"],"epfl":["I5124864"],"oxford":["I40120149"],
 "tsinghua":["I99065089"],"shanghai":["I4391012619"],
}
def log(m):
    print(m,flush=True)
    open("data/openalex_fetch.log","a").write(m+"\n")
def try_page(inst, ids, page, recent):
    tag = "recent" if recent else "top"
    out=f"data/raw/{inst}_{tag}_p{page}.json"
    if os.path.exists(out) and os.path.getsize(out)>1000: return True
    f=f"institutions.id:{'|'.join(ids)},publication_year:1800-2027,concepts.id:{AI}"
    if recent: f+=",publication_year:2024-2027"
    params={"filter":f,"sort":"publication_date:desc" if recent else "cited_by_count:desc",
            "per-page":200,"page":page,"select":SEL}
    if KEY: params["api_key"]=KEY
    try:
        r=requests.get("https://api.openalex.org/works",params=params,timeout=120)
        if r.status_code==200:
            d=r.json(); json.dump(d,open(out,"w"))
            log(f"OK {inst} {tag} p{page} n={len(d.get('results',[]))} cost={d['meta'].get('cost_usd')}")
            return True
        log(f"WAIT {inst} {tag} p{page} code={r.status_code}")
        return False
    except Exception as e:
        log(f"EXC {inst} {tag} p{page} {e}"); return False
def main():
    os.makedirs("data/raw",exist_ok=True)
    for cycle in range(20):
        done=0; total=0
        for inst,ids in INSTS.items():
            for page in range(1,7):
                total+=1
                if try_page(inst,ids,page,False): done+=1
            for page in range(1,3):
                total+=1
                if try_page(inst,ids,page,True): done+=1
            time.sleep(2)
        log(f"CYCLE {cycle} done {done}/{total}")
        if done==total: break
        time.sleep(300)
if __name__=="__main__": main()
