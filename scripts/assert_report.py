# -*- coding: utf-8 -*-
"""Programmatic assertions for the survey dataset and rendered report."""
import json, re, sys
from collections import Counter
sys.path.insert(0,"scripts")
from taxonomy import FIELD_ORDER, FIELD_CN

D=json.load(open("data/papers.json")); P=D["papers"]; INSTS=D["institutions"]
fails=[]
def chk(cond,msg):
    print(("PASS " if cond else "FAIL ")+msg)
    if not cond: fails.append(msg)

chk(len(INSTS)==17,"17 institutions defined")
chk(set(INSTS)==set(D["inst_cn"]),"institution CN map complete")
per=Counter(p["inst"] for p in P)
for i in INSTS: chk(per[i]>=100,"%s >=100 (got %d)"%(i,per[i]))
chk(all(p["title"].strip() for p in P),"no empty titles")
chk(all(1940<=p["year"]<=2027 for p in P),"years within 1940-2027")
chk(len({(p["inst"],re.sub(r'[^a-z0-9\u4e00-\u9fff]+',' ',p["title"].lower()).strip()) for p in P})==len(P),"no duplicate (inst,title)")
fc=Counter(f for p in P for f in p["fields"])
for f in FIELD_ORDER: chk(fc[f]>=3,"field %s has >=3 papers (got %d)"%(FIELD_CN[f],fc[f]))
chk(all(1<=len(p["fields"])<=3 for p in P),"1-3 field tags per paper")
chk(all(f in FIELD_ORDER for p in P for f in p["fields"]),"all tags in taxonomy")

md=open("report/survey.md").read()
for token in ["1800—2027","1843","1943","1956","2012","2017","2023","2024","2026","2027"]:
    chk(token in md,"report mentions %s"%token)
chk("## 7. 17 家机构分卷" in md,"institution volume present")
chk("## 8. 19 领域交叉索引" in md,"field index present")
# table integrity
bad=0; tables=0
lines=md.split("\n"); i=0
while i<len(lines):
    if lines[i].startswith("|") and i+1<len(lines) and re.match(r"^\|[-| ]+\|$",lines[i+1]):
        ncol=len(lines[i].strip().strip("|").split("|")); tables+=1; i+=2
        while i<len(lines) and lines[i].startswith("|"):
            if len(lines[i].strip().strip("|").split("|"))!=ncol: bad+=1
            i+=1
    else: i+=1
chk(bad==0,"all markdown tables well-formed (%d tables, %d bad rows)"%(tables,bad))
print("----")
print("total",len(P),"inst",len(INSTS),"tables",tables,"fails",len(fails))
sys.exit(1 if fails else 0)
