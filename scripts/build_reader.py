#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the interactive reader (hash-routed SPA) for the institutions survey.

Inputs : data/papers.json + report_content.py (institution/field/era narratives)
Outputs: site/index.html + site/data/data.js

Routes : #/home #/orgs #/org/<slug> #/topics #/topic/<field> #/decade/<year>
         #/search #/paper/<id> #/timeline #/method #/report
"""
import json, os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from report_content import INST_INTRO, FIELD_INTRO, ERAS, PREHISTORY  # noqa: E402

FIELD_CN = {
    "physics": "物理", "math": "数学", "cv": "计算机视觉", "nlp": "自然语言处理",
    "audio": "音频与语音", "video": "视频", "image": "图像生成", "llm": "大语言模型",
    "coding": "代码智能", "lm": "语言建模", "agent": "智能体", "omni": "全模态",
    "multimodal": "多模态", "world-model": "世界模型", "vla": "视觉-语言-动作",
    "rl": "强化学习", "training": "训练与后训练", "robot": "机器人", "slam": "SLAM",
}
FIELD_ORDER = ["physics", "math", "cv", "nlp", "audio", "video", "image", "llm", "coding",
               "lm", "agent", "omni", "multimodal", "world-model", "vla", "rl",
               "training", "robot", "slam"]
SOURCE_CN = {"landmark": "人工核验", "seed": "种子目录", "arxiv_author": "arXiv 作者检索"}

D = json.load(open(os.path.join(ROOT, "data", "papers.json")))
PAPERS = D["papers"]
INST_CN = D["inst_cn"]
INSTS = D["institutions"]

# ---------------------------------------------------------------- ids + meta
seen = Counter()
for p in PAPERS:
    seen[p["inst"]] += 1
    p["_id"] = "%s-%04d" % (p["inst"], seen[p["inst"]])

cnt = Counter(p["inst"] for p in PAPERS)
fc = Counter(f for p in PAPERS for f in p["fields"])
dc = Counter((p["year"] // 10) * 10 for p in PAPERS)
sc = Counter(p["source"] for p in PAPERS)
Y0 = min(p["year"] for p in PAPERS)
Y1 = max(p["year"] for p in PAPERS)

inst_meta = []
for slug in sorted(INSTS, key=lambda x: -cnt[x]):
    ps = [p for p in PAPERS if p["inst"] == slug]
    dec = Counter((p["year"] // 10) * 10 for p in ps)
    ff = Counter(f for p in ps for f in p["fields"])
    inst_meta.append({
        "s": slug, "cn": INST_CN[slug], "n": len(ps),
        "y0": min(p["year"] for p in ps), "y1": max(p["year"] for p in ps),
        "dec": {str(k): v for k, v in sorted(dec.items())},
        "top": [f for f, _ in ff.most_common(3)],
        "intro": INST_INTRO.get(slug, []),
    })

field_meta = [{"s": f, "cn": FIELD_CN[f], "n": fc[f], "intro": FIELD_INTRO.get(f, "")}
              for f in FIELD_ORDER if fc[f]]

decade_meta = [{"d": d, "n": dc[d]} for d in sorted(dc)]

meta = {
    "total": len(PAPERS), "insts": inst_meta, "fields": field_meta,
    "decades": decade_meta, "sources": [{"s": k, "cn": SOURCE_CN[k], "n": sc[k]}
                                        for k in ("landmark", "seed", "arxiv_author")],
    "eras": [{"range": r, "title": t, "paras": ps} for r, t, ps in ERAS],
    "prehistory": [{"y": y, "t": t, "a": a, "n": n} for y, t, a, n in PREHISTORY],
    "y0": Y0, "y1": Y1, "pages": 185,
}

out = []
for p in PAPERS:
    out.append({
        "d": p["_id"], "inst": p["inst"], "y": p["year"], "t": p["title"],
        "f": p["fields"], "n": p.get("note", ""), "src": p["source"],
        "ax": p.get("arxiv_id", ""), "au": p.get("via_author", ""),
    })

os.makedirs(os.path.join(ROOT, "site", "data"), exist_ok=True)
data_js = ("window.META=" + json.dumps(meta, ensure_ascii=False, separators=(",", ":"))
           + ";\nwindow.PAPERS=" + json.dumps(out, ensure_ascii=False, separators=(",", ":"))
           + ";\n")
data_js = data_js.replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
with open(os.path.join(ROOT, "site", "data", "data.js"), "w", encoding="utf-8") as fh:
    fh.write(data_js)

# ---------------------------------------------------------------- html
CSS = r"""
:root{
  --paper:#fbfaf7; --card:#fff; --ink:#1b1b1b; --muted:#5c5c5c; --line:#d8d8d8;
  --line2:#c9c2b4; --accent:#8a1c1c; --accent2:#6d1414; --soft:#f1efe9;
  --serif:"Noto Serif CJK SC","Songti SC",Georgia,"Times New Roman",serif;
  --sans:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--serif);line-height:1.75;font-size:15.5px;-webkit-font-smoothing:antialiased}
a{color:var(--accent);text-decoration:none;border-bottom:1px solid rgba(138,28,28,.28)}
a:hover{color:var(--accent2);border-bottom-color:var(--accent2)}
.skip{position:absolute;left:-9999px}
.skip:focus{left:12px;top:12px;background:var(--card);padding:8px 12px;z-index:99}
.topbar{position:sticky;top:0;z-index:50;background:rgba(251,250,247,.95);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.tb{max-width:1180px;margin:0 auto;padding:10px 22px;display:flex;align-items:center;gap:16px;min-width:0}
.brand{display:flex;align-items:baseline;gap:9px;white-space:nowrap;flex:0 0 auto;border:0}
.brand b{font-size:18px;letter-spacing:.02em;color:var(--ink)}
.brand span{font-size:10px;letter-spacing:.15em;color:var(--muted);text-transform:uppercase}
.nav{display:flex;gap:2px;overflow-x:auto;scrollbar-width:none;flex:1;min-width:0}
.nav::-webkit-scrollbar{display:none}
.nav a{border:0;color:var(--muted);padding:5px 9px;border-radius:5px;font-size:13px;white-space:nowrap;font-family:var(--sans)}
.nav a:hover{background:var(--soft);color:var(--ink)}
.nav a.on{background:var(--ink);color:var(--paper)}
main{max-width:1180px;margin:0 auto;padding:0 22px 80px}
.hero{padding:46px 0 26px;border-bottom:1px solid var(--line)}
.eyebrow{font-family:var(--sans);font-size:11px;letter-spacing:.18em;color:var(--accent);text-transform:uppercase;font-weight:600}
.hero h1{font-size:clamp(30px,4.4vw,50px);line-height:1.12;margin:10px 0 12px;font-weight:600;letter-spacing:-.01em}
.lede{font-size:17.5px;line-height:1.75;max-width:860px;color:#33322c;margin:0}
.lede em{font-style:normal;background:linear-gradient(transparent 62%,rgba(138,28,28,.16) 62%)}
.stats{display:grid;grid-template-columns:repeat(5,1fr);gap:1px;background:var(--line);border:1px solid var(--line);margin:26px 0 6px}
.stat{background:var(--card);padding:14px 16px}
.stat b{display:block;font-size:26px;line-height:1.2;font-variant-numeric:tabular-nums}
.stat span{font-family:var(--sans);color:var(--muted);font-size:12px}
.section{padding:30px 0 4px;border-bottom:1px solid var(--line)}
.section:last-child{border-bottom:0}
.sec-head{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;margin-bottom:16px;flex-wrap:wrap}
.kicker{font-family:var(--sans);font-size:10.5px;letter-spacing:.16em;color:var(--accent);text-transform:uppercase;font-weight:600}
.sec-head h2{font-size:22px;margin:3px 0 0;font-weight:600}
.small{font-family:var(--sans);font-size:12.5px;color:var(--muted)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(232px,1fr));gap:12px}
.card{background:var(--card);border:1px solid var(--line);padding:14px 16px;display:block;border-bottom:1px solid var(--line)}
.card:hover{border-color:var(--line2);background:#fffdf8}
.card h3{margin:0 0 4px;font-size:16.5px;font-weight:600;color:var(--ink)}
.card .n{font-size:24px;font-variant-numeric:tabular-nums;line-height:1.15}
.card .sub{font-family:var(--sans);font-size:11.5px;color:var(--muted)}
.card .chips{margin-top:8px;display:flex;flex-wrap:wrap;gap:4px}
.chip{display:inline-block;font-family:var(--sans);font-size:11px;color:#4a4a44;background:var(--soft);border:1px solid var(--line);padding:1px 7px;border-radius:3px;white-space:nowrap}
.chip.sm{font-size:10.5px;padding:0 6px}
.chip.on{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.bars{display:grid;gap:6px;margin:4px 0 10px}
.bar{display:grid;grid-template-columns:64px 1fr 58px;align-items:center;gap:10px;font-family:var(--sans);font-size:12px}
.bar .fill{height:14px;background:linear-gradient(90deg,var(--accent),#b4503f);min-width:2px}
.bar .num{text-align:right;font-variant-numeric:tabular-nums;color:var(--muted)}
.crumb{font-family:var(--sans);font-size:12.5px;color:var(--muted);padding:18px 0 0}
.crumb a{border:0}
.pagehead{padding:14px 0 18px;border-bottom:1px solid var(--line);margin-bottom:6px}
.pagehead h1{font-size:clamp(24px,3vw,34px);margin:2px 0 6px;font-weight:600;line-height:1.2}
.pagehead .sub{font-family:var(--sans);font-size:13px;color:var(--muted)}
.intro{max-width:860px;margin:14px 0 8px}
.intro p{margin:0 0 10px;text-align:justify}
.listwrap{margin:10px 0 24px}
.dec-h{font-family:var(--sans);font-size:12px;letter-spacing:.1em;color:var(--muted);text-transform:uppercase;margin:20px 0 6px;border-bottom:1px solid var(--line);padding-bottom:4px}
.row{display:flex;gap:14px;padding:9px 2px;border-bottom:1px solid #ebe7dd;align-items:flex-start}
.row:hover{background:#fffdf8}
.yr{font-family:var(--sans);font-size:12.5px;color:var(--muted);font-variant-numeric:tabular-nums;flex:0 0 46px;padding-top:2px}
.rowmain{flex:1;min-width:0}
.ttl{font-size:15px;line-height:1.55;border:0;color:var(--ink);display:block}
.ttl:hover{color:var(--accent)}
.meta{display:flex;flex-wrap:wrap;gap:5px;margin-top:3px;align-items:center}
.src,.au{font-family:var(--sans);font-size:10.5px;color:#8a877c}
.au{font-style:italic}
.sentinel{font-family:var(--sans);font-size:12.5px;color:var(--muted);text-align:center;padding:14px 0;border-bottom:1px dashed var(--line)}
.searchbar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;background:var(--card);border:1px solid var(--line);padding:12px 14px;margin:16px 0 4px}
.searchbar input[type=search]{flex:1;min-width:180px;font-family:var(--sans);font-size:14px;padding:7px 10px;border:1px solid var(--line2);background:var(--paper);color:var(--ink);outline:none}
.searchbar input[type=search]:focus{border-color:var(--accent)}
.searchbar select{font-family:var(--sans);font-size:12.5px;padding:6px 8px;border:1px solid var(--line2);background:var(--card);color:var(--ink)}
.count{font-family:var(--sans);font-size:12.5px;color:var(--muted);margin:8px 0 0}
.paper{padding:20px 0 0;max-width:900px}
.paper h1{font-size:clamp(22px,2.8vw,32px);line-height:1.3;margin:6px 0 12px;font-weight:600}
.paper .kv{display:grid;grid-template-columns:96px 1fr;gap:4px 12px;font-size:14px;margin:14px 0}
.paper .kv dt{font-family:var(--sans);font-size:12.5px;color:var(--muted)}
.paper .kv dd{margin:0}
.note{background:var(--card);border:1px solid var(--line);padding:14px 16px;font-size:14px;margin:14px 0;color:#333}
.navrow{display:flex;justify-content:space-between;gap:12px;margin:22px 0 10px;font-family:var(--sans);font-size:13px}
.timeline{border-left:2px solid var(--line2);margin:10px 0 0 8px;padding-left:22px}
.tl-item{position:relative;padding:8px 0 10px}
.tl-item::before{content:"";position:absolute;left:-27px;top:14px;width:8px;height:8px;border-radius:50%;background:var(--accent)}
.tl-y{font-family:var(--sans);font-size:12px;color:var(--accent);font-variant-numeric:tabular-nums}
.tl-t{font-size:15px;font-weight:600;margin:1px 0 1px}
.tl-n{font-size:13.5px;color:#444}
.era{background:var(--card);border:1px solid var(--line);padding:16px 18px;margin:0 0 14px}
.era h3{margin:0 0 4px;font-size:17px}
.era .r{font-family:var(--sans);font-size:11.5px;letter-spacing:.08em;color:var(--accent)}
.era p{margin:6px 0 0;font-size:14px;text-align:justify}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin:18px 0 26px}
.btn{display:inline-block;padding:10px 20px;border:1.5px solid var(--ink);color:var(--ink);font-family:var(--sans);font-size:14px;border-bottom-width:1.5px}
.btn.primary{background:var(--ink);color:var(--paper)}
.btn:hover{background:var(--accent);border-color:var(--accent);color:#fff}
.toc{background:var(--card);border:1px solid var(--line);padding:16px 20px;font-size:14px}
.toc ol{margin:6px 0 0 20px;padding:0}
.toc li{margin:3px 0}
table.t{width:100%;border-collapse:collapse;font-size:13.5px;background:var(--card)}
table.t th,table.t td{border:1px solid var(--line);padding:6px 9px;text-align:left}
table.t th{background:var(--soft);font-family:var(--sans);font-size:12px;font-weight:600}
table.t td.n{text-align:right;font-variant-numeric:tabular-nums}
footer{max-width:1180px;margin:0 auto;padding:22px;border-top:1px solid var(--line);color:var(--muted);font-family:var(--sans);font-size:12px}
.empty{padding:30px 0;color:var(--muted);font-family:var(--sans);font-size:14px}
@media(max-width:820px){
  .stats{grid-template-columns:repeat(2,1fr)}
  .tb{padding:8px 14px;gap:10px}
  .brand span{display:none}
  .brand b{font-size:16px}
  main{padding:0 14px 60px}
  .row{gap:10px}
  .yr{flex-basis:40px}
  .paper .kv{grid-template-columns:1fr;gap:1px}
  .paper .kv dt{margin-top:6px}
}
@media print{
  .topbar,.nav,.searchbar,.sentinel,.navrow{display:none}
  body{background:#fff}
}
"""

JS = r"""
var META=window.META, PAPERS=window.PAPERS;
var byId={}, instMap={}, fieldMap={};
PAPERS.forEach(function(p){byId[p.d]=p});
META.insts.forEach(function(x){instMap[x.s]=x});
META.fields.forEach(function(x){fieldMap[x.s]=x});
var SRC={landmark:"人工核验",seed:"种子目录",arxiv_author:"arXiv 作者检索"};
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]})}
function fcn(f){return (fieldMap[f]||{cn:f}).cn}
function icn(s){return (instMap[s]||{cn:s}).cn}
function parseHash(){
  var raw=(location.hash||"#/home").replace(/^#\/?/,"");
  var qi=raw.indexOf("?");
  var path=(qi>=0?raw.slice(0,qi):raw).replace(/\/$/,"");
  var qs=qi>=0?raw.slice(qi+1):"";
  var params={};
  qs.split("&").forEach(function(kv){
    if(!kv)return;var a=kv.split("=");
    params[decodeURIComponent(a[0])]=decodeURIComponent((a[1]||"").replace(/\+/g," "));
  });
  return {parts:path.split("/"),params:params};
}
function chip(t){return '<span class="chip sm">'+esc(t)+'</span>'}
function paperRow(p){
  var tags=p.f.map(function(f){return chip(fcn(f))}).join("");
  return '<div class="row"><div class="yr">'+p.y+'</div><div class="rowmain">'
    +'<a class="ttl" href="#/paper/'+p.d+'">'+esc(p.t)+'</a>'
    +'<div class="meta">'+tags
    +'<span class="src">'+esc(SRC[p.src]||p.src)+'</span>'
    +(p.au?'<span class="au">via '+esc(p.au)+'</span>':'')
    +'</div></div></div>';
}
function mountList(el,items,batch){
  batch=batch||60;
  var i=0, done=false, sent=null, io=null;
  function more(){
    if(done)return;
    var end=Math.min(i+batch,items.length);
    var buf=[];
    for(;i<end;i++){buf.push(paperRow(items[i]))}
    el.insertAdjacentHTML("beforeend",buf.join(""));
    if(i>=items.length){done=true;if(sent){sent.remove();sent=null}if(io)io.disconnect()}
  }
  more();
  if(items.length>batch && !done){
    sent=document.createElement("div");
    sent.className="sentinel";sent.textContent="加载更多…";
    el.parentNode.insertBefore(sent,el.nextSibling);
    io=new IntersectionObserver(function(es){
      es.forEach(function(e){if(e.isIntersecting){more()}});
    },{rootMargin:"300px"});
    io.observe(sent);
  }
}
function groupByDecade(ps,dir){
  var g={};
  ps.forEach(function(p){var d=(Math.floor(p.y/10)*10)+"s";(g[d]=g[d]||[]).push(p)});
  var keys=Object.keys(g).sort();
  if(dir==="desc")keys.reverse();
  return keys.map(function(k){
    g[k].sort(function(a,b){return b.y-a.y});
    return {d:k,items:g[k]};
  });
}
function renderGroups(host,ps,dir){
  var groups=groupByDecade(ps,dir||"desc");
  groups.forEach(function(g){
    var sec=document.createElement("section");
    sec.innerHTML='<div class="dec-h">'+g.d+' · '+g.items.length+' 篇</div><div class="list"></div>';
    host.appendChild(sec);
    mountList(sec.querySelector(".list"),g.items);
  });
}
function statBar(){
  var max=Math.max.apply(null,META.decades.map(function(d){return d.n}));
  return '<div class="bars">'+META.decades.map(function(d){
    var pct=Math.max(1,Math.round(d.n/max*100));
    return '<div class="bar"><span>'+d.d+'s</span><span class="fill" style="width:'+pct+'%"></span><span class="num">'+d.n+'</span></div>';
  }).join("")+'</div>';
}
function crumbs(items){
  return '<div class="crumb">'+items.map(function(x,i){
    return (i?' <span style="color:#bbb">/</span> ':'')+(x[1]?'<a href="'+x[1]+'">'+esc(x[0])+'</a>':esc(x[0]));
  }).join("")+'</div>';
}
function renderHome(){
  var html='<div class="hero"><div class="eyebrow">Institutions Survey · 2026</div>'
    +'<h1>全球研究机构人工智能论文调研</h1>'
    +'<p class="lede">17 家机构，<em>3198 篇</em>论文与技术报告，按机构、年代、领域三条轴组织。每一条都能点开：看标题、年份、领域、来源与 arXiv 原文链接。</p>'
    +'<div class="stats">'
    +'<div class="stat"><b>'+META.total+'</b><span>收录论文</span></div>'
    +'<div class="stat"><b>'+META.insts.length+'</b><span>研究机构</span></div>'
    +'<div class="stat"><b>'+META.fields.length+'</b><span>领域标签</span></div>'
    +'<div class="stat"><b>'+META.pages+'</b><span>PDF 页数</span></div>'
    +'<div class="stat"><b>'+META.y0+'–'+META.y1+'</b><span>年份跨度</span></div>'
    +'</div></div>';
  html+='<div class="section"><div class="sec-head"><div><div class="kicker">Three layers</div><h2>三层数据，不是一份书单</h2></div></div>'
    +'<div class="grid">'+META.sources.map(function(s){
      return '<div class="card"><div class="n">'+s.n+'</div><h3>'+esc(s.cn)+'</h3><div class="sub">'
        +(s.s==="landmark"?"人工核验的学科里程碑与机构代表工作，含 1950 年前前史"
        :s.s==="seed"?"用户提供的 684 条机构目录，保留并做归属更正"
        :"按机构核心作者在 arXiv 精确检索，只保留 AI 相关分类，并做年代分层抽样")
        +'</div></div>';
    }).join("")+'</div></div>';
  html+='<div class="section"><div class="sec-head"><div><div class="kicker">17 institutions</div><h2>机构</h2></div><span class="small"><a href="#/orgs">机构总览 →</a></span></div>'
    +'<div class="grid">'+META.insts.map(function(x){
      return '<a class="card" href="#/org/'+x.s+'"><div class="n">'+x.n+'</div><h3>'+esc(x.cn)+'</h3>'
        +'<div class="sub">'+x.y0+'–'+x.y1+' · '+esc(x.s)+'</div>'
        +'<div class="chips">'+x.top.map(function(f){return chip(fcn(f))}).join("")+'</div></a>';
    }).join("")+'</div></div>';
  html+='<div class="section"><div class="sec-head"><div><div class="kicker">19 fields</div><h2>领域</h2></div><span class="small"><a href="#/topics">领域总览 →</a></span></div>'
    +'<div class="grid">'+META.fields.map(function(x){
      return '<a class="card" href="#/topic/'+x.s+'"><div class="n">'+x.n+'</div><h3>'+esc(x.cn)+'</h3><div class="sub">'+esc(x.s)+'</div></a>';
    }).join("")+'</div></div>';
  html+='<div class="section"><div class="sec-head"><div><div class="kicker">By decade</div><h2>年代分布</h2></div><span class="small"><a href="#/timeline">时间线 →</a></span></div>'+statBar()+'</div>';
  html+='<div class="section"><div class="sec-head"><div><div class="kicker">Read</div><h2>继续阅读</h2></div></div>'
    +'<div class="btns"><a class="btn primary" href="#/search">检索 3198 条</a><a class="btn" href="#/timeline">学科时间线</a><a class="btn" href="#/report">全文报告（185 页）</a></div></div>';
  document.getElementById("view").innerHTML=html;
}
function renderOrgs(){
  var html=crumbs([["总览","#/home"],["机构",""]])
    +'<div class="pagehead"><h1>17 家机构</h1><div class="sub">按收录规模排序 · 点击进入机构年表</div></div>';
  html+='<table class="t"><thead><tr><th>机构</th><th style="text-align:right">篇数</th><th>年代跨度</th><th>主要领域</th></tr></thead><tbody>';
  META.insts.forEach(function(x){
    html+='<tr><td><a href="#/org/'+x.s+'">'+esc(x.cn)+'</a></td><td class="n">'+x.n+'</td><td>'+x.y0+'–'+x.y1+'</td>'
      +'<td>'+x.top.map(function(f){return chip(fcn(f))}).join(" ")+'</td></tr>';
  });
  html+='</tbody></table>';
  html+='<div class="section"><div class="sec-head"><div><div class="kicker">By decade</div><h2>全部论文的年代分布</h2></div></div>'+statBar()+'</div>';
  document.getElementById("view").innerHTML=html;
}
function renderOrg(slug){
  var m=instMap[slug];
  if(!m){document.getElementById("view").innerHTML=crumbs([["总览","#/home"],["未找到",""]])+'<div class="empty">没有这个机构：'+esc(slug)+'</div>';return}
  var ps=PAPERS.filter(function(p){return p.inst===slug});
  var html=crumbs([["总览","#/home"],["机构","#/orgs"],[m.cn,""]])
    +'<div class="pagehead"><h1>'+esc(m.cn)+'</h1><div class="sub">'+esc(slug)+' · '+m.n+' 篇 · '+m.y0+'–'+m.y1+'</div></div>';
  html+='<div class="intro">'+m.intro.map(function(t){return '<p>'+esc(t)+'</p>'}).join("")+'</div>';
  html+='<div class="meta" style="margin:8px 0 4px">'+m.top.map(function(f){return '<a class="chip" href="#/topic/'+f+'">'+esc(fcn(f))+'</a>'}).join(" ")+'</div>';
  html+='<div class="listwrap" id="listhost"></div>';
  document.getElementById("view").innerHTML=html;
  renderGroups(document.getElementById("listhost"),ps,"desc");
}
function renderTopics(){
  var html=crumbs([["总览","#/home"],["领域",""]])
    +'<div class="pagehead"><h1>19 个领域</h1><div class="sub">按篇数排序 · 点击进入领域索引</div></div><div class="grid">';
  META.fields.slice().sort(function(a,b){return b.n-a.n}).forEach(function(x){
    html+='<a class="card" href="#/topic/'+x.s+'"><div class="n">'+x.n+'</div><h3>'+esc(x.cn)+'</h3><div class="sub">'+esc(x.s)+'</div></a>';
  });
  html+='</div>';
  document.getElementById("view").innerHTML=html;
}
function renderTopic(f){
  var m=fieldMap[f];
  if(!m){document.getElementById("view").innerHTML=crumbs([["总览","#/home"],["未找到",""]])+'<div class="empty">没有这个领域：'+esc(f)+'</div>';return}
  var ps=PAPERS.filter(function(p){return p.f.indexOf(f)>=0});
  var ic={};ps.forEach(function(p){ic[p.inst]=(ic[p.inst]||0)+1});
  var top=Object.keys(ic).sort(function(a,b){return ic[b]-ic[a]}).slice(0,6);
  var html=crumbs([["总览","#/home"],["领域","#/topics"],[m.cn,""]])
    +'<div class="pagehead"><h1>'+esc(m.cn)+'</h1><div class="sub">'+esc(f)+' · '+m.n+' 篇</div></div>';
  if(m.intro){html+='<div class="intro"><p>'+esc(m.intro)+'</p></div>'}
  html+='<div class="meta" style="margin:6px 0 4px"><span class="small">主要机构：</span>'
    +top.map(function(s){return '<a class="chip" href="#/org/'+s+'">'+esc(icn(s))+' '+ic[s]+'</a>'}).join(" ")+'</div>';
  html+='<div class="listwrap" id="listhost"></div>';
  document.getElementById("view").innerHTML=html;
  renderGroups(document.getElementById("listhost"),ps,"desc");
}
function renderDecade(d){
  var m=null;META.decades.forEach(function(x){if(String(x.d)===String(d))m=x});
  if(!m){document.getElementById("view").innerHTML=crumbs([["总览","#/home"],["未找到",""]])+'<div class="empty">没有这个年代：'+esc(d)+'</div>';return}
  var ps=PAPERS.filter(function(p){return Math.floor(p.y/10)*10===m.d});
  var html=crumbs([["总览","#/home"],["年代","#/timeline"],[m.d+"s",""]])
    +'<div class="pagehead"><h1>'+m.d+'s</h1><div class="sub">'+m.n+' 篇 · 占全部 '+(m.n/META.total*100).toFixed(1)+'%</div></div>'
    +'<div class="listwrap" id="listhost"></div>';
  document.getElementById("view").innerHTML=html;
  var host=document.getElementById("listhost");
  ps.sort(function(a,b){return b.y-a.y});
  var sec=document.createElement("section");
  sec.innerHTML='<div class="dec-h">'+m.d+'s · '+ps.length+' 篇</div><div class="list"></div>';
  host.appendChild(sec);
  mountList(sec.querySelector(".list"),ps);
}
function renderTimeline(){
  var html=crumbs([["总览","#/home"],["时间线",""]])
    +'<div class="pagehead"><h1>学科时间线</h1><div class="sub">前史 1843–1949 · 五个阶段 · 2027 为展望年</div></div>';
  html+='<div class="section" style="border-bottom:0;padding-top:14px"><div class="sec-head"><div><div class="kicker">Prehistory</div><h2>前史</h2></div></div><div class="timeline">';
  META.prehistory.forEach(function(x){
    html+='<div class="tl-item"><div class="tl-y">'+x.y+'</div><div class="tl-t">'+esc(x.t)+'</div><div class="tl-n">'+esc(x.a)+' — '+esc(x.n)+'</div></div>';
  });
  html+='</div></div>';
  html+='<div class="section" style="border-bottom:0"><div class="sec-head"><div><div class="kicker">Five eras</div><h2>五个阶段</h2></div></div>';
  META.eras.forEach(function(e){
    html+='<div class="era"><div class="r">'+esc(e.range)+'</div><h3>'+esc(e.title)+'</h3>'
      +e.paras.map(function(t){return '<p>'+esc(t)+'</p>'}).join("")+'</div>';
  });
  html+='</div>';
  document.getElementById("view").innerHTML=html;
}
function renderSearch(params){
  var html=crumbs([["总览","#/home"],["检索",""]])
    +'<div class="pagehead"><h1>检索</h1><div class="sub">关键词 + 机构 / 领域 / 年代 / 来源筛选 · 结果可直达单篇</div></div>'
    +'<div class="searchbar">'
    +'<input id="q" type="search" placeholder="搜索标题、作者、备注、arXiv ID…" autocomplete="off" value="'+esc(params.q||"")+'">'
    +'<select id="f-inst"><option value="">全部机构</option>'+META.insts.map(function(x){return '<option value="'+x.s+'">'+esc(x.cn)+'</option>'}).join("")+'</select>'
    +'<select id="f-field"><option value="">全部领域</option>'+META.fields.map(function(x){return '<option value="'+x.s+'">'+esc(x.cn)+'</option>'}).join("")+'</select>'
    +'<select id="f-decade"><option value="">全部年代</option>'+META.decades.map(function(x){return '<option value="'+x.d+'">'+x.d+'s</option>'}).join("")+'</select>'
    +'<select id="f-source"><option value="">全部来源</option>'+META.sources.map(function(x){return '<option value="'+x.s+'">'+esc(x.cn)+'</option>'}).join("")+'</select>'
    +'<select id="f-sort"><option value="year-desc">年份 ↓</option><option value="year-asc">年份 ↑</option><option value="title">标题 A–Z</option></select>'
    +'</div><div class="count" id="count"></div><div class="listwrap" id="list"></div>';
  document.getElementById("view").innerHTML=html;
  var q=document.getElementById("q"), fi=document.getElementById("f-inst"),
      ff=document.getElementById("f-field"), fd=document.getElementById("f-decade"),
      fs=document.getElementById("f-source"), so=document.getElementById("f-sort"),
      list=document.getElementById("list"), cntEl=document.getElementById("count");
  if(params.inst)fi.value=params.inst;
  if(params.field)ff.value=params.field;
  if(params.decade)fd.value=params.decade;
  if(params.source)fs.value=params.source;
  if(params.sort)so.value=params.sort;
  function filtered(){
    var text=(q.value||"").trim().toLowerCase();
    var arr=PAPERS.filter(function(p){
      if(text){
        var hay=(p.t+" "+(p.n||"")+" "+(p.au||"")+" "+(p.ax||"")).toLowerCase();
        if(hay.indexOf(text)<0)return false;
      }
      if(fi.value && p.inst!==fi.value)return false;
      if(ff.value && p.f.indexOf(ff.value)<0)return false;
      if(fd.value && String(Math.floor(p.y/10)*10)!==fd.value)return false;
      if(fs.value && p.src!==fs.value)return false;
      return true;
    });
    var s=so.value;
    if(s==="year-desc")arr.sort(function(a,b){return b.y-a.y});
    else if(s==="year-asc")arr.sort(function(a,b){return a.y-b.y});
    else arr.sort(function(a,b){return a.t.localeCompare(b.t)});
    return arr;
  }
  var cur=[];
  function apply(){
    cur=filtered();
    cntEl.textContent=cur.length+" 条结果";
    list.innerHTML="";
    var nx=list.nextElementSibling;
    while(nx && nx.className==="sentinel"){var t=nx;nx=nx.nextElementSibling;t.remove()}
    if(!cur.length){list.innerHTML='<div class="empty">没有匹配的条目。试试更短的关键词或清空筛选。</div>';syncURL();return}
    mountList(list,cur);
    syncURL();
  }
  function syncURL(){
    var parts=[];
    if(q.value.trim())parts.push("q="+encodeURIComponent(q.value.trim()));
    if(fi.value)parts.push("inst="+encodeURIComponent(fi.value));
    if(ff.value)parts.push("field="+encodeURIComponent(ff.value));
    if(fd.value)parts.push("decade="+encodeURIComponent(fd.value));
    if(fs.value)parts.push("source="+encodeURIComponent(fs.value));
    if(so.value && so.value!=="year-desc")parts.push("sort="+encodeURIComponent(so.value));
    try{history.replaceState(null,"","#/search"+(parts.length?"?"+parts.join("&"):""))}catch(e){}
  }
  var timer=null;
  q.addEventListener("input",function(){clearTimeout(timer);timer=setTimeout(apply,160)});
  [fi,ff,fd,fs,so].forEach(function(x){x.addEventListener("change",apply)});
  apply();
}
function renderPaper(id){
  var p=byId[id];
  if(!p){document.getElementById("view").innerHTML=crumbs([["总览","#/home"],["未找到",""]])+'<div class="empty">没有这个条目：'+esc(id)+'</div>';return}
  var sibs=PAPERS.filter(function(x){return x.inst===p.inst});
  var idx=sibs.findIndex(function(x){return x.d===p.d});
  var prev=idx>0?sibs[idx-1]:null, next=idx>=0&&idx<sibs.length-1?sibs[idx+1]:null;
  var ax=p.ax?p.ax.replace(/v\d+$/,""):"";
  var html=crumbs([["总览","#/home"],["机构","#/orgs"],[icn(p.inst),"#/org/"+p.inst],[String(p.y),""]])
    +'<div class="paper"><div class="eyebrow">'+esc(SRC[p.src]||p.src)+'</div>'
    +'<h1>'+esc(p.t)+'</h1>'
    +'<div class="meta">'+p.f.map(function(f){return '<a class="chip" href="#/topic/'+f+'">'+esc(fcn(f))+'</a>'}).join(" ")+'</div>'
    +'<dl class="kv">'
    +'<dt>年份</dt><dd>'+p.y+'</dd>'
    +'<dt>机构</dt><dd><a href="#/org/'+p.inst+'">'+esc(icn(p.inst))+'</a></dd>'
    +'<dt>领域</dt><dd>'+p.f.map(function(f){return '<a href="#/topic/'+f+'">'+esc(fcn(f))+'</a>'}).join(" · ")+'</dd>'
    +'<dt>来源</dt><dd>'+esc(SRC[p.src]||p.src)+'</dd>'
    +(p.au?'<dt>检索作者</dt><dd>'+esc(p.au)+'</dd>':'')
    +(ax?'<dt>arXiv</dt><dd><a href="https://arxiv.org/abs/'+ax.replace(/[^A-Za-z0-9._\\-\\/]/g,"")+'" target="_blank" rel="noopener">'+esc(ax)+' ↗</a></dd>':'')
    +'</dl>'
    +(p.n?'<div class="note">'+esc(p.n)+'</div>':'')
    +'<div class="navrow"><span>'+(prev?'<a href="#/paper/'+prev.d+'">← '+esc(prev.t)+'</a>':'')+'</span>'
    +'<span>'+(next?'<a href="#/paper/'+next.d+'">'+esc(next.t)+' →</a>':'')+'</span></div>'
    +'</div>';
  document.getElementById("view").innerHTML=html;
}
function renderMethod(){
  var html=crumbs([["总览","#/home"],["方法",""]])
    +'<div class="pagehead"><h1>方法与口径</h1><div class="sub">代表性目录 + 机构年表，不是全量穷尽</div></div>'
    +'<div class="intro">'
    +'<p>本报告是“代表性目录 + 机构年表”，不是“全量穷尽”。数据由三层构成：<b>里程碑层</b>（人工核验的学科里程碑与机构代表工作，含 1950 年前前史）、<b>种子目录层</b>（用户提供的 684 条机构目录，保留并做归属更正）、<b>实采补编层</b>（按机构核心作者在 arXiv 精确检索，只保留 AI 相关分类，并做年代分层抽样）。</p>'
    +'<p>arXiv 不提供机构字段，作者检索的归属依据是“该作者的已知主要机构”，可能包含其在其他机构期间的合著，报告中以来源列明示。对人工核验条目另做 arXiv 精确标题检索（标题相似度 ≥0.92），年份以首次提交年为准。</p>'
    +'</div>';
  html+='<div class="section"><div class="sec-head"><div><div class="kicker">Sources</div><h2>来源分布</h2></div></div><table class="t"><thead><tr><th>来源</th><th style="text-align:right">条数</th><th>说明</th></tr></thead><tbody>';
  META.sources.forEach(function(s){
    html+='<tr><td>'+esc(s.cn)+'</td><td class="n">'+s.n+'</td><td>'
      +(s.s==="landmark"?"人工核验，含前史与机构代表工作"
      :s.s==="seed"?"用户种子目录，保留并做归属更正"
      :"按机构核心作者在 arXiv 检索，年代分层抽样")
      +'</td></tr>';
  });
  html+='</tbody></table></div>';
  html+='<div class="section"><div class="sec-head"><div><div class="kicker">Limits</div><h2>已知局限</h2></div></div>'
    +'<div class="note">归属以“已知主要机构”为准，可能包含跨机构合著；arXiv 只覆盖有预印本的论文，书籍、期刊与工业技术报告可能缺失；2027 年为展望年，不虚构论文。逐条更正清单见全文报告附录 A。</div></div>';
  document.getElementById("view").innerHTML=html;
}
function renderReport(){
  var chapters=["摘要","目录","0. 方法与口径","1. 前史（1800–1949）","2. 1950–1989：符号主义、专家系统与连接主义的第一次浪潮","3. 1990–2011：统计学习、核方法与深度网络的前夜","4. 2012–2017：深度学习革命与注意力机制的崛起","5. 2018–2023：预训练、大模型与生成式 AI","6. 2024–2027：多模态、推理、智能体与世界模型","7. 17 家机构分卷","8. 19 领域交叉索引","9. 统计与方法学","附录 A：归属更正","附录 B：数据源与检索式","附录 C：局限与展望","附录 D：种子目录中的跨机构条目"];
  var html=crumbs([["总览","#/home"],["全文报告",""]])
    +'<div class="pagehead"><h1>全文报告</h1><div class="sub">185 页 · A4 · 中文宋体嵌入 · 含逐条来源与附录</div></div>'
    +'<div class="btns"><a class="btn primary" href="survey.html">在线阅读（HTML）</a><a class="btn" href="survey.pdf">下载 PDF（185 页）</a><a class="btn" href="survey.md">Markdown 源文</a><a class="btn" href="landing.html">原落地页</a></div>'
    +'<div class="toc"><b>报告目录</b><ol>'+chapters.map(function(c){return '<li><a href="survey.html">'+esc(c)+'</a></li>'}).join("")+'</ol></div>';
  document.getElementById("view").innerHTML=html;
}
function route(){
  var h=parseHash(), p=h.parts, v=document.getElementById("view");
  var top=p[0]||"home";
  document.querySelectorAll(".nav a").forEach(function(a){
    var k=(a.getAttribute("href")||"").replace(/^#\/?/,"").split("/")[0];
    a.classList.toggle("on",k===top || (top==="org"&&k==="orgs") || (top==="topic"&&k==="topics"));
  });
  try{
    if(top==="home")renderHome();
    else if(top==="orgs")renderOrgs();
    else if(top==="org")renderOrg(decodeURIComponent(p[1]||""));
    else if(top==="topics")renderTopics();
    else if(top==="topic")renderTopic(decodeURIComponent(p[1]||""));
    else if(top==="decade")renderDecade(decodeURIComponent(p[1]||""));
    else if(top==="timeline")renderTimeline();
    else if(top==="search")renderSearch(h.params);
    else if(top==="paper")renderPaper(decodeURIComponent(p[1]||""));
    else if(top==="method")renderMethod();
    else if(top==="report")renderReport();
    else {v.innerHTML=crumbs([["总览","#/home"],["未找到",""]])+'<div class="empty">没有这个页面：'+esc(p.join("/"))+'</div>'}
  }catch(e){
    v.innerHTML='<div class="empty">页面渲染出错：'+esc(e.message)+'　<a href="#/home">回总览</a></div>';
  }
  window.scrollTo(0,0);
}
window.addEventListener("hashchange",route);
route();
"""

HTML = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>全球研究机构人工智能论文调研 · 在线阅读</title>
<meta name="description" content="17 家研究机构、3198 篇 AI 论文与技术报告。按机构、年代、领域浏览，每条可直达单篇，附 arXiv 原文链接。">
<style>__CSS__</style>
</head>
<body>
<a class="skip" href="#/home">跳到正文</a>
<header class="topbar"><div class="tb">
<a class="brand" href="#/home"><b>全球研究机构 AI 论文调研</b><span>Institutions Survey</span></a>
<nav class="nav">
<a href="#/home">总览</a><a href="#/orgs">机构</a><a href="#/topics">领域</a><a href="#/timeline">时间线</a><a href="#/search">检索</a><a href="#/method">方法</a><a href="#/report">报告</a>
</nav>
</div></header>
<main id="view"></main>
<footer>调研截止 2026-12-02 · 数据 data/papers.json · 生成脚本 scripts/build_reader.py · 全文报告 185 页 · <a href="https://github.com/zhangjianbang-nb/ai-institutions-survey">GitHub</a></footer>
<script src="data/data.js"></script>
<script>__JS__</script>
</body>
</html>
"""

html_doc = HTML.replace("__CSS__", CSS).replace("__JS__", JS)
with open(os.path.join(ROOT, "site", "index.html"), "w", encoding="utf-8") as fh:
    fh.write(html_doc)

print("index.html  %d chars" % len(html_doc))
print("data.js     %d chars (%.1f KB)" % (len(data_js), len(data_js.encode("utf-8")) / 1024))
print("papers      %d   insts %d   fields %d   decades %d   sources %s"
      % (len(PAPERS), len(inst_meta), len(field_meta), len(decade_meta),
         dict(sc)))
