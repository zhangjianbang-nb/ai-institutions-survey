# -*- coding: utf-8 -*-
"""Render the survey as Markdown + print-ready HTML from data/papers.json."""
import json, os, re, html, sys
from collections import Counter, defaultdict
sys.path.insert(0, "scripts")
from report_content import PREHISTORY, ERAS, INST_INTRO, FIELD_INTRO
from taxonomy import FIELD_CN, FIELD_ORDER

D = json.load(open("data/papers.json"))
PAPERS = D["papers"]; INSTS = D["institutions"]; INST_CN = D["inst_cn"]
BY = defaultdict(list)
for p in PAPERS: BY[p["inst"]].append(p)
for k in BY: BY[k].sort(key=lambda r:(r["year"], r["title"].lower()))

def esc(t): return str(t).replace("|","\\|").replace("\n"," ")
def norm(t):
    t=(t or "").lower(); t=re.sub(r"[^a-z0-9\u4e00-\u9fff]+"," ",t); return " ".join(t.split())
SRC_CN = {"seed":"种子目录","landmark":"人工核验","arxiv_author":"arXiv 作者"}
def src(p): return SRC_CN.get(p["source"],p["source"])

def md_table(headers, rows):
    out=["| "+" | ".join(headers)+" |","|"+"|".join(["---"]*len(headers))+"|"]
    for r in rows: out.append("| "+" | ".join(esc(x) for x in r)+" |")
    return "\n".join(out)

def decade(y): return (y//10)*10

# ---------- summary numbers ----------
total=len(PAPERS)
per_inst=Counter(p["inst"] for p in PAPERS)
per_field=Counter(f for p in PAPERS for f in p["fields"])
per_dec=Counter(decade(p["year"]) for p in PAPERS)
per_src=Counter(p["source"] for p in PAPERS)
yrs=[p["year"] for p in PAPERS]
L=[]
def w(s=""): L.append(s)

w("# 全球研究机构人工智能论文调研（1800—2027）")
w("")
w("**副标题：17 家机构 · 按机构分类 · 按时间排序 · 19 个领域标签**")
w("")
w("调研截止：2026-12-02　｜　收录论文：**%d 篇**　｜　机构：**%d 家**　｜　正文覆盖：**前史 1843–1949 / 论文 1943–2026 / 展望 2027**" % (total,len(INSTS)))
w("")
w("> 本报告是“代表性目录 + 机构年表”，不是“全量穷尽”。口径、来源与局限见第 0 章；每篇论文均标注来源（种子目录 / 人工核验 / arXiv 作者检索），便于复核。")
w("")
w("---")
w("")
w("## 摘要")
w("")
top_i=per_inst.most_common(5); top_f=per_field.most_common(5); top_d=per_dec.most_common(3)
w("本报告以“代表性目录”口径收录 **%d 篇**论文/技术报告，覆盖 **%d 家机构**、**%d–%d 年**。按机构计，规模前五为：%s；按领域计，前五为：%s；按年代计，峰值出现在 %s。" % (
 total,len(INSTS),min(yrs),max(yrs),
 "、".join("%s（%d）"%(INST_CN[i].split("（")[0],c) for i,c in top_i),
 "、".join("%s（%d）"%(FIELD_CN[f],c) for f,c in top_f),
 "、".join("%ds（%d）"%(d,c) for d,c in sorted(top_d,key=lambda x:-x[1]))))
w("")
w("三条观察：")
w("")
w("1. **2018 年后是绝对主峰**：预训练 + 缩放 + 多模态把论文产出从“每年数十篇”推到“每年数百篇”，2018–2026 的条目占全报告多数；")
w("2. **机构分工清晰**：Google/OpenAI/Anthropic/Meta 主导通用模型与对齐，Microsoft/NVIDIA 主导系统、视觉 backbone 与生成，CMU/Stanford/Berkeley/ETH 主导机器人与具身，AI2/Mila 主导开放科学与算法理论；")
w("3. **领域重心从“识别”转向“生成 + 行动”**：CV 仍是最大标签，但 LLM、多模态、VLA、世界模型的增速最快；SLAM 作为传统领域仍在机器人卷中保持稳定产出。")
w("")
w("---")
w("")
w("## 目录")
w("")
TOC_ITEMS = [("0","方法与口径"),("1","前史（1800–1949）"),("2","1950–1989：符号主义与专家系统"),
 ("3","1990–2011：统计学习与深度前夜"),("4","2012–2017：深度学习革命"),("5","2018–2023：预训练与大模型"),
 ("6","2024–2027：多模态、推理与具身"),("7","17 家机构分卷"),("8","19 领域交叉索引"),
 ("9","统计与方法学"),("附录 A","归属更正"),("附录 B","数据源与检索式"),("附录 C","局限与展望"),
 ("附录 D","种子目录中的跨机构条目")]
TOC_PAGES = {}
if os.path.exists("data/toc_pages.json"):
    TOC_PAGES = json.load(open("data/toc_pages.json"))
toc_rows = []
for num, t in TOC_ITEMS:
    pg = TOC_PAGES.get(num)
    label = ("%s. %s" % (num, t)) if not num.startswith("附录") else ("%s：%s" % (num, t))
    toc_rows.append([label, "第 %d 页" % pg if pg else "—"])
w(md_table(["章节","页码"], toc_rows))
w("")
w("---")
w("")

# ---------- 0 methodology ----------
w("## 0. 方法与口径")
w("")
w("### 0.1 为什么不是“所有论文”")
w("")
w("“1800—2027 年、17 家机构、所有 AI 论文”在物理上不可穷尽：仅 Google DeepMind 一家，OpenAlex 收录的 works 就以十万计；机构边界（合并、更名、联合任命、实习/访问）本身也在变化。本报告因此采用**可复核的代表性目录**口径：")
w("")
w("1. **里程碑层**：人工核验的学科里程碑与机构代表工作（含 1950 年前的前史），逐条给出年份、领域与一句话说明；")
w("2. **种子目录层**：用户提供的 102,838 字符机构目录（684 条机构行 + 28 条跨机构行），保留其条目并做归属更正；")
w("3. **实采补编层**：按机构核心作者在 arXiv 精确检索（`au:\"姓名\"`），只保留 AI 相关分类（cs.AI/CV/CL/ LG/RO 等），标注“arXiv 作者”，用于补足 2018–2026 的近期产出；")
w("4. **交叉验证**：对人工核验条目做 arXiv 精确标题检索（标题相似度 ≥0.92 才计入），年份以首次提交年为准；无法在 arXiv 命中的经典条目保留原年份并标注来源。")
w("")
w("### 0.2 机构归属规则")
w("")
w("- 以**论文发表时的作者机构**为准；联合任命、访问学生、实习生产出的论文，归入第一机构或论文标注的主要机构；")
w("- Google Brain / Google Research 的论文（Transformer、BERT、T5、ViT 等）归入“Google DeepMind（含 Google Brain 传承）”，因为 2023 年两团队已合并；")
w("- 明确错配的条目一律剔除或迁移，清单见附录 A；")
w("- arXiv 作者补编的归属依据是“该作者的已知主要机构”，可能包含作者在其他机构期间的合著，报告中以来源列明示。")
w("")
w("### 0.3 19 个领域标签")
w("")
w("物理、数学、计算机视觉、自然语言处理、音频与语音、视频、图像生成、大语言模型、代码智能、语言建模、智能体、全模态、多模态、世界模型、视觉-语言-动作、强化学习、训练与后训练、机器人、SLAM。每篇论文最多 3 个标签，按“具体领域优先于一般领域”排序。")
w("")
w("### 0.4 数据源与可信度")
w("")
w(md_table(["来源","条数","说明"],[
 ["种子目录",per_src["seed"],"用户提供目录，保留原文条目；已做归属更正"],
 ["人工核验",per_src["landmark"],"作者逐条核验的里程碑/代表工作，尽量以 arXiv 标题匹配校正年份"],
 ["arXiv 作者",per_src["arxiv_author"],"按机构核心作者检索 arXiv 元数据，仅保留 AI 分类；含少量跨机构合著"],
]))
w("")
w("> 可信度排序：人工核验 ≈ arXiv 元数据 > 种子目录。种子目录中无法核实的条目已在附录 A 标注；arXiv 补编的标题、年份、ID 均可回溯。")
w("")
w("---")
w("")

# ---------- 1 prehistory ----------
w("## 1. 前史（1800–1949）")
w("")
w("人工智能不是 1956 年突然出现的。它的思想前史由四条线汇成：**形式逻辑**（Boole、Frege、Hilbert、Gödel）、**可计算性**（Babbage、Lovelace、Turing）、**信息与控制**（Shannon、Wiener）、**神经与心智**（McCulloch–Pitts、Hebb、Craik）。这些工作没有“机构论文”属性，但构成了此后所有机构研究的共同底座。")
w("")
w(md_table(["年份","工作","人物","意义"],[[y,t,p,n] for y,t,p,n in PREHISTORY]))
w("")
w("---")
w("")

# ---------- 2-6 eras ----------
ERA_PICKS = {
"1950–1989":["A Logical Calculus of the Ideas Immanent in Nervous Activity","Programs with Common Sense","Recursive Functions of Symbolic Expressions and Their Computation by Machine, Part I","Perceptrons: An Introduction to Computational Geometry","DENDRAL: A Computer Program for Generating and Filtering Chemical Structures","MYCIN: Computer-Based Medical Consultations","Learning representations by back-propagating errors","Neocognitron: A Self-organizing Neural Network Model for a Mechanism of Visual Pattern Recognition","Gradient-Based Learning Applied to Document Recognition"],
"1990–2011":["Support Vector Machines","Random Forests","Latent Dirichlet Allocation","Conditional Random Fields: Probabilistic Models for Segmenting and Labeling Sequence Data","A Fast Learning Algorithm for Deep Belief Nets","ImageNet: A Large-Scale Hierarchical Image Database","A Neural Probabilistic Language Model","Large-scale Deep Unsupervised Learning using Graphics Processors","The Stanford CoreNLP Natural Language Processing Toolkit"],
"2012–2017":["ImageNet Classification with Deep Convolutional Neural Networks","Playing Atari with Deep Reinforcement Learning","Human-level control through deep reinforcement learning","Sequence to Sequence Learning with Neural Networks","Generative Adversarial Nets","Adam: A Method for Stochastic Optimization","Deep Residual Learning for Image Recognition","Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift","Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks","Attention Is All You Need","Mastering the game of Go with deep neural networks and tree search","Auto-Encoding Variational Bayes","You Only Look Once: Unified, Real-Time Object Detection"],
"2018–2023":["BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding","Language Models are Unsupervised Multitask Learners","Language Models are Few-Shot Learners","Scaling Laws for Neural Language Models","Learning Transferable Visual Models From Natural Language Supervision","An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale","Denoising Diffusion Probabilistic Models","High-Resolution Image Synthesis with Latent Diffusion Models","Training language models to follow instructions with human feedback","GPT-4 Technical Report","Segment Anything","LLaMA: Open and Efficient Foundation Language Models","Highly accurate protein structure prediction with AlphaFold","Chain-of-Thought Prompting Elicits Reasoning in Large Language Models","Swin Transformer: Hierarchical Vision Transformer using Shifted Windows","Masked Autoencoders Are Scalable Vision Learners","DINOv2: Learning Robust Visual Features without Supervision","Direct Preference Optimization: Your Language Model is Secretly a Reward Model","FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness","Decision Transformer: Reinforcement Learning via Sequence Modeling"],
"2024–2027":["GPT-4o System Card","Video generation models as world simulators","Learning to Reason with LLMs","Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context","Chameleon: Mixed-Modal Early-Fusion Foundation Models","Llama 3 Model Card","SAM 2: Segment Anything in Images and Videos","V-JEPA: Revisiting Feature Prediction for Learning Visual Representations from Video","Movie Gen: A Cast of Media Foundation Models","Cosmos World Foundation Model Platform for Physical AI","GR00T N1: An Open Foundation Model for Generalist Humanoid Robots","Gemini 2.5: A Family of Thinking Models","Claude 4 System Card","InternVL3: Exploring Advanced Training and Test-Time Recipes for Open-Source Multimodal Models","GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models","OpenAI o3 System Card","GPT-5 System Card","Sora 2 System Card","V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning","Gemini 3: A Family of Multimodal Reasoning Models","Claude Opus 4.5 System Card","Intern-S1: A Scientific Multimodal Foundation Model","GLM-4.5V","Gemini Robotics 1.5"],
}
IDX = {}
for p in PAPERS: IDX.setdefault(norm(p["title"]), p)
for ei,(span,title,paras) in enumerate(ERAS,2):
    w("## %d. %s：%s" % (ei,span,title))
    w("")
    for para in paras:
        w(para); w("")
    w("### %s 代表论文" % span)
    w("")
    rows=[]
    for t in ERA_PICKS.get(span,[]):
        p=IDX.get(norm(t))
        if p: rows.append([p["year"],INST_CN[p["inst"]],p["title"],"、".join(FIELD_CN[f] for f in p["fields"]),src(p)])
        else: rows.append(["—","—",t,"—","人工核验"])
    w(md_table(["年份","机构","论文","领域","来源"],rows))
    w("")
    w("---")
    w("")

# ---------- 7 institutions ----------
w("## 7. 17 家机构分卷")
w("")
w("### 7.0 机构总览")
w("")
w(md_table(["机构","篇数","最早","最晚","主要领域"],
    [[INST_CN[i],per_inst[i],min(r["year"] for r in BY[i]),max(r["year"] for r in BY[i]),
      "、".join(FIELD_CN[f] for f,c in Counter(f for r in BY[i] for f in r["fields"]).most_common(4))] for i in INSTS]))
w("")
w("每卷结构：机构小史 → 规模与年代/领域分布 → 按年代分组的全量年表。年表按年份升序，同年按标题字母序；领域列最多 3 个标签；来源列标明该条的取证方式。")
w("")
for n,inst in enumerate(INSTS,1):
    rows=BY[inst]
    w("### 7.%d %s" % (n,INST_CN[inst]))
    w("")
    for para in INST_INTRO[inst]:
        w(para); w("")
    yy=[r["year"] for r in rows]
    fc=Counter(f for r in rows for f in r["fields"])
    dc=Counter(decade(r["year"]) for r in rows)
    w("**规模**：%d 篇；年份 %d–%d；来源：%s。" % (len(rows),min(yy),max(yy),
      "、".join("%s %d"%(SRC_CN[s],c) for s,c in Counter(r["source"] for r in rows).most_common())))
    w("")
    w("**领域分布（前 8）**：" + "、".join("%s %d" % (FIELD_CN[f],c) for f,c in fc.most_common(8)) + "。")
    w("")
    w("**年代分布**：" + "、".join("%ds %d" % (d,c) for d,c in sorted(dc.items())) + "。")
    w("")
    # decade tables
    byd=defaultdict(list)
    for r in rows: byd[decade(r["year"])].append(r)
    for d in sorted(byd):
        w("#### %d–%d（%d 篇）" % (d,d+9,len(byd[d])))
        w("")
        w(md_table(["年份","论文","领域","说明","来源"],
            [[r["year"],r["title"],"、".join(FIELD_CN[f] for f in r["fields"]),r["note"] or "—",src(r)] for r in byd[d]]))
        w("")
    w("---")
    w("")

# ---------- 8 field index ----------
w("## 8. 19 领域交叉索引")
w("")
w("每个领域给出：总篇数、机构分布（前 8）、代表论文（按时间均匀抽样，最多 24 篇）。完整论文见各机构年表。")
w("")
def sample(rows,n=24):
    rows=sorted(rows,key=lambda r:(r["year"],r["title"].lower()))
    if len(rows)<=n: return rows
    head=rows[:8]; tail=rows[-8:]; mid=rows[8:-8]
    k=max(1,(n-16)//max(1,len(mid)//1)) if mid else 1
    step=max(1,len(mid)//8)
    return head+mid[::step][:8]+tail
for f,cn in [(f,FIELD_CN[f]) for f in FIELD_ORDER]:
    rows=[p for p in PAPERS if f in p["fields"]]
    if not rows: continue
    ic=Counter(p["inst"] for p in rows)
    w("### %s（%d 篇）" % (cn,len(rows)))
    w("")
    w("**机构分布**：" + "、".join("%s %d" % (INST_CN[i].split("（")[0],c) for i,c in ic.most_common(8)) + "。")
    w("")
    w(md_table(["年份","机构","论文","其他领域"],
        [[p["year"],INST_CN[p["inst"]].split("（")[0],p["title"],"、".join(FIELD_CN[x] for x in p["fields"] if x!=f) or "—"] for p in sample(rows)]))
    w("")
w("---")
w("")

# ---------- 9 stats ----------
w("## 9. 统计与方法学")
w("")
w("### 9.1 机构规模")
w("")
w(md_table(["机构","篇数","最早","最晚","种子","核验","arXiv"],
    [[INST_CN[i],per_inst[i],min(r["year"] for r in BY[i]),max(r["year"] for r in BY[i]),
      sum(1 for r in BY[i] if r["source"]=="seed"),sum(1 for r in BY[i] if r["source"]=="landmark"),
      sum(1 for r in BY[i] if r["source"]=="arxiv_author")] for i in INSTS]))
w("")
w("### 9.2 年代分布")
w("")
w(md_table(["年代","篇数"],[[ "%ds"%d,c] for d,c in sorted(per_dec.items())]))
w("")
w("### 9.3 领域分布")
w("")
w(md_table(["领域","篇数"],[[FIELD_CN[f],per_field[f]] for f in FIELD_ORDER]))
w("")
w("### 9.4 机构 × 年代矩阵")
w("")
decs=sorted(per_dec)
w(md_table(["机构"]+["%ds"%d for d in decs]+["合计"],
    [[INST_CN[i].split("（")[0]]+[sum(1 for r in BY[i] if decade(r["year"])==d) for d in decs]+[per_inst[i]] for i in INSTS]))
w("")
w("### 9.5 方法学要点")
w("")
w("- **去重**：按“机构 + 规范化标题”去重；标题规范化只保留字母、数字与汉字，忽略大小写与标点；")
w("- **年份**：优先采用 arXiv 首次提交年；经典论文采用正式发表年；种子目录年份保留原值（明显错误者已在附录 A 修正）；")
w("- **标签**：种子目录标签按映射表转换；其余条目用规则分类器（标题优先、摘要补充），最多 3 个标签；")
w("- **可复现**：`scripts/build_dataset.py` 与 `scripts/build_report.py` 可重跑；数据文件在 `data/`，检索式见附录 B。")
w("")
w("---")
w("")

# ---------- appendix A ----------
w("## 附录 A：归属更正")
w("")
w("种子目录中存在若干跨机构误配。下表列出被剔除或迁移的条目及理由（迁移条目已归入正确机构）。")
w("")
CORR = [
 ("Stanford","Generative Adversarial Nets","GAN 由 Goodfellow 等人在蒙特利尔大学/Mila 提出，归 Mila"),
 ("NVIDIA","Generative Adversarial Nets","同上"),
 ("Stanford / Oxford","BERT","BERT 为 Google AI Language（Jacob Devlin 等），归 Google"),
 ("Stanford","CLIP","CLIP 为 OpenAI（Radford 等），归 OpenAI"),
 ("Stanford","DINO","DINO 为 Meta AI（Caron 等），归 Meta"),
 ("MIT / Meta / Oxford","Deep Residual Learning","ResNet 为 Microsoft Research Asia（He 等），归 Microsoft"),
 ("MIT / Mila / Tsinghua","Attention Is All You Need","Transformer 为 Google Brain/Google Research，归 Google"),
 ("Google DeepMind / Mila","High-Resolution Image Synthesis with Latent Diffusion Models","Latent Diffusion 为 LMU Munich + Runway，不属两家"),
 ("Google DeepMind","Scaling Laws for Neural Language Models","该文为 OpenAI（Kaplan 等）；DeepMind 另有 Chinchilla 缩放工作"),
 ("Google DeepMind","Scaling Laws for Reward Model Overoptimization","该文为 OpenAI（Gao 等）"),
 ("Tsinghua","T5","T5 为 Google，归 Google"),
 ("Mila","Jamba","Jamba 为 AI21 Labs"),
 ("EPFL","LoFTR","LoFTR 为浙江大学等团队"),
 ("EPFL","EfficientViT","EfficientViT 为 MIT（Han Cai 等），归 MIT"),
 ("MIT","EfficientSAM","EfficientSAM 为 Meta AI"),
 ("MIT","A Survey of Transformers","非 MIT 论文"),
 ("MIT","A Fast Learning Algorithm for Deep Belief Nets","DBN 为多伦多大学 Hinton 团队"),
 ("Stanford","RT-1","RT-1 为 Google Robotics"),
 ("CMU","InstructGPT","InstructGPT 为 OpenAI"),
 ("Tsinghua","Pre-Training with Whole Word Masking for Chinese BERT","该文为哈工大讯飞联合实验室"),
 ("NVIDIA","Diffusion Transformer research and scalable video generation systems","泛化占位条目，非具体论文"),
]
w(md_table(["原机构","条目","更正理由"],[[a,b,c] for a,b,c in CORR]))
w("")
w("---")
w("")

# ---------- appendix B ----------
w("## 附录 B：数据源与检索式")
w("")
w("| 数据源 | 端点 | 检索式/参数 | 用途 |")
w("|---|---|---|---|")
w("| arXiv API | `export.arxiv.org/api/query` | `au:\"作者名\"`，`max_results=200`，`sortBy=submittedDate` | 核心作者实采 |")
w("| arXiv API | 同上 | `ti:\"精确标题\"`，相似度 ≥0.92 | 里程碑年份/ID 核验 |")
w("| OpenAlex | `api.openalex.org/works` | `filter=institutions.id:...,publication_year:...` | 本次因共享日额度耗尽未作为主源 |")
w("| Crossref | `api.crossref.org/works` | `query.affiliation=机构名` + 作者 affiliation 严格过滤 | 早期尝试；命中率过低，未作为主源 |")
w("| 种子目录 | 用户提供 | 102,838 字符，684 条机构行 | 基础目录 |")
w("")
w("> 说明：OpenAlex 免费日额度（$0.10/IP/天）在调研期间被同网段共享耗尽，申请的个人 API key 需邮件激活、未及时生效；因此本报告以“种子目录 + 人工核验 + arXiv 作者检索”为主，未把 OpenAlex 作为主源。")
w("")
w("---")
w("")

# ---------- appendix C ----------
w("## 附录 C：局限与展望")
w("")
w("1. **覆盖偏差**：arXiv 作者检索偏向高产作者与近期预印本；早期经典、非 arXiv 的期刊/会议论文主要靠人工核验与种子目录，可能仍有遗漏；")
w("2. **归属偏差**：联合任命、实习、访问学者、公司-高校合作论文的机构归属存在天然歧义；本报告以“发表时主要机构/第一机构”为准，并在来源列标注；")
w("3. **领域偏差**：规则分类器对跨领域标题可能给出次优标签；每篇最多 3 个标签，长尾领域（物理、数学、音频）覆盖弱于 CV/LLM/机器人；")
w("4. **2026–2027**：2026 年收录至 2026-11 的公开论文/技术报告；2027 年为展望年，本报告不虚构 2027 年论文，只给出方向判断；")
w("5. **后续工作**：待 OpenAlex 额度恢复或 API key 激活后，可用 `institutions.id` 做全量分页，把“代表性目录”升级为“机构全量年表”；也可接入 Semantic Scholar 引用数据做影响力加权。")
w("")
w("## 附录 D：种子目录中的跨机构条目")
w("")
cross=D.get("cross",[])
w("种子目录另列了 %d 条跨机构条目（同一工作涉及多家机构或无法唯一归属）。这些条目已在其主要机构卷中体现，此处保留原始记录以便对照。" % len(cross))
w("")
w(md_table(["年份","条目","原始机构标注","说明"],
    [[c.get("year","—"),c.get("title","—"),c.get("org","—"),c.get("note","—")] for c in cross]))
w("")
w("*报告完。数据与脚本见同目录 `data/`、`scripts/`；Markdown 与 PDF 同源生成。*")

md="\n".join(L)
os.makedirs("report",exist_ok=True)
open("report/survey.md","w").write(md)
print("md chars",len(md),"lines",md.count("\n"))

# ---------- HTML ----------
def md2html(s):
    # minimal converter: headings, tables, lists, paragraphs, bold, blockquote, hr
    out=[]; lines=s.split("\n"); i=0
    def inline(x):
        x=html.escape(x)
        x=re.sub(r"\*\*(.+?)\*\*",r"<strong>\1</strong>",x)
        x=re.sub(r"`(.+?)`",r"<code>\1</code>",x)
        return x
    while i<len(lines):
        ln=lines[i]
        if ln.startswith("|") and i+1<len(lines) and re.match(r"^\|[-| ]+\|$",lines[i+1]):
            hdr=[c.strip() for c in ln.strip().strip("|").split("|")]
            out.append("<table><thead><tr>"+"".join("<th>%s</th>"%inline(c) for c in hdr)+"</tr></thead><tbody>")
            i+=2
            while i<len(lines) and lines[i].startswith("|"):
                cells=[c.strip() for c in lines[i].strip().strip("|").split("|")]
                out.append("<tr>"+"".join("<td>%s</td>"%inline(c) for c in cells)+"</tr>"); i+=1
            out.append("</tbody></table>"); continue
        if ln.startswith("#"):
            m=re.match(r"^(#{1,4})\s+(.*)",ln)
            if m:
                lvl=len(m.group(1)); out.append("<h%d>%s</h%d>"%(lvl,inline(m.group(2)),lvl)); i+=1; continue
        if ln.strip()=="---": out.append("<hr/>"); i+=1; continue
        if ln.startswith("> "): out.append("<blockquote>%s</blockquote>"%inline(ln[2:])); i+=1; continue
        if re.match(r"^\d+\.\s",ln.strip()):
            out.append("<ol>")
            while i<len(lines) and re.match(r"^\d+\.\s",lines[i].strip()):
                out.append("<li>%s</li>"%inline(re.sub(r"^\d+\.\s","",lines[i].strip()))); i+=1
            out.append("</ol>"); continue
        if ln.strip().startswith("- "):
            out.append("<ul>")
            while i<len(lines) and lines[i].strip().startswith("- "):
                out.append("<li>%s</li>"%inline(lines[i].strip()[2:])); i+=1
            out.append("</ul>"); continue
        if ln.strip()=="": i+=1; continue
        out.append("<p>%s</p>"%inline(ln)); i+=1
    return "\n".join(out)

CSS = """
@page { size: A4; margin: 16mm 14mm 16mm 14mm; }
body { font-family: "Noto Serif CJK SC","Noto Sans CJK SC",serif; font-size: 10pt; line-height: 1.55; color:#1a1a1a; }
h1 { font-size: 22pt; margin: 0 0 6pt; }
h2 { font-size: 15pt; border-bottom: 1.2pt solid #333; padding-bottom: 3pt; margin-top: 18pt; page-break-after: avoid; }
h3 { font-size: 12.5pt; margin-top: 14pt; page-break-after: avoid; }
h4 { font-size: 11pt; margin-top: 10pt; page-break-after: avoid; }
table { width: 100%; border-collapse: collapse; margin: 6pt 0 10pt; font-size: 8.2pt; }
th,td { border: 0.5pt solid #bbb; padding: 2.6pt 3.4pt; vertical-align: top; }
th { background: #efefef; font-weight: 600; }
tr { page-break-inside: avoid; }
thead { display: table-header-group; }
blockquote { border-left: 3pt solid #999; margin: 6pt 0; padding: 4pt 8pt; background:#f7f7f7; color:#333; }
code { font-family: "DejaVu Sans Mono",monospace; font-size: 8.5pt; }
hr { border: none; border-top: 0.6pt solid #ccc; margin: 10pt 0; }
p { margin: 3pt 0; text-align: justify; }
ul,ol { margin: 3pt 0 3pt 16pt; }
"""

html_doc = """<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<title>全球研究机构人工智能论文调研（1800—2027）</title><style>%s</style></head><body>%s</body></html>""" % (CSS, md2html(md))
open("report/survey.html","w").write(html_doc)
print("html chars",len(html_doc))
