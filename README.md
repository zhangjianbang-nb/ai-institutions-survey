# 全球研究机构人工智能论文调研（1800—2027）

线上站点：**https://zhangjianbang-nb.github.io/ai-institutions-survey/**

17 家研究机构 · 3198 篇论文/技术报告 · 19 个领域标签 · 185 页 PDF

- 在线阅读：**https://zhangjianbang-nb.github.io/ai-institutions-survey/**（hash 路由阅读器，机构 / 领域 / 年代 / 单篇都有自己的 URL）
- 全文报告：**https://zhangjianbang-nb.github.io/ai-institutions-survey/survey.html**（HTML）· [survey.pdf](https://zhangjianbang-nb.github.io/ai-institutions-survey/survey.pdf)（185 页）· [survey.md](https://zhangjianbang-nb.github.io/ai-institutions-survey/survey.md)（Markdown 源文）
- 原落地页：https://zhangjianbang-nb.github.io/ai-institutions-survey/landing.html
- 数据：`data/papers.json`（3198 条，含机构、年份、领域标签、来源、arXiv ID）+ `data/data.js`（阅读器数据）
- 生成脚本：`scripts/`

## 在线阅读地址

在线（GitHub Pages）：

- 总览：https://zhangjianbang-nb.github.io/ai-institutions-survey/
- 机构页：https://zhangjianbang-nb.github.io/ai-institutions-survey/#/org/googledeepmind
- 单篇条目：https://zhangjianbang-nb.github.io/ai-institutions-survey/#/paper/googledeepmind-0001
- 检索：https://zhangjianbang-nb.github.io/ai-institutions-survey/#/search?q=transformer
- 时间线：https://zhangjianbang-nb.github.io/ai-institutions-survey/#/timeline
- 全文报告：https://zhangjianbang-nb.github.io/ai-institutions-survey/#/report

本地离线：下载仓库 zip 解压后直接双击 `index.html` 即可（`data/data.js` 需与 `index.html` 同目录保留），
`file://` 协议同样可用，内容与在线版一致。

## 阅读器路由

| 路由 | 内容 |
|---|---|
| `#/home` | 总览：统计、三层数据、17 机构、19 领域、年代分布 |
| `#/orgs` | 机构总览 |
| `#/org/<slug>` | 机构页：介绍 + 按年代分组的论文年表（如 `#/org/googledeepmind`） |
| `#/topics` | 领域总览 |
| `#/topic/<field>` | 领域页（如 `#/topic/llm`） |
| `#/decade/<year>` | 年代页（如 `#/decade/2020`） |
| `#/search` | 检索：关键词 + 机构/领域/年代/来源筛选（`#/search?q=transformer`） |
| `#/paper/<id>` | 单篇条目页（如 `#/paper/googledeepmind-0001`） |
| `#/timeline` | 学科时间线（前史 1843–1949 + 五个阶段） |
| `#/method` | 方法与口径 |
| `#/report` | 全文报告入口（survey.html / pdf / md / landing.html） |

## 收录机构

Google DeepMind（含 Google Brain 传承）、斯坦福大学 AI Lab、UC Berkeley BAIR、MIT CSAIL、
CMU Robotics Institute、Meta FAIR、OpenAI Research、Anthropic Research、Microsoft Research、
NVIDIA Research、Allen Institute for AI、Mila、ETH Zurich / ETH AI Center、EPFL、
University of Oxford、清华大学人工智能研究院、上海人工智能实验室。

## 口径（摘要）

本报告是“代表性目录 + 机构年表”，不是“全量穷尽”。数据分三层：

1. **里程碑层**：人工核验的学科里程碑与机构代表工作（含 1950 年前前史）；
2. **种子目录层**：用户提供的 684 条机构目录，保留并做归属更正（附录 A 列出更正清单）；
3. **实采补编层**：按机构核心作者在 arXiv 精确检索（`au:"姓名"`），只保留 AI 相关分类，
   并按年代分层抽样（每年最多 5 篇，剩余名额按最新补齐），避免近期论文独占名额。

arXiv 不提供机构字段，作者检索的归属依据是“该作者的已知主要机构”，可能包含其在其他机构
期间的合著；报告中以“来源”列明示。对人工核验条目另做 arXiv 精确标题检索（相似度 ≥0.92），
年份以首次提交年为准。

## 重新生成

```bash
python3 scripts/build_dataset.py     # 合并种子 + 里程碑 + arXiv 实采 → data/papers.json
python3 scripts/build_report.py      # → report/survey.md + report/survey.html
python3 scripts/toc_pages.py         # 首轮渲染后回填目录页码
python3 scripts/build_site.py        # → site/index.html（原落地页）
python3 scripts/build_reader.py      # → site/index.html + site/data/data.js（阅读器）
python3 scripts/verify_reader.py     # 31 项数据断言
node scripts/shot_reader.mjs http://127.0.0.1:8901 shots   # 19 项视觉/交互断言
```

PDF 渲染：

```bash
chromium --headless --no-pdf-header-footer \
  --print-to-pdf=report/survey.pdf report/survey.html
```

## 说明

仓库仅收录论文元数据（标题、年份、作者检索来源），不包含论文全文。标题与年份以 arXiv
记录为准；无法在 arXiv 命中的经典条目保留人工核验年份并在来源列标注。
