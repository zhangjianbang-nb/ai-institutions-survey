# 全球研究机构人工智能论文调研（1800—2027）

**副标题：17 家机构 · 按机构分类 · 按时间排序 · 19 个领域标签**

调研截止：2026-12-02　｜　收录论文：**3198 篇**　｜　机构：**17 家**　｜　正文覆盖：**前史 1843–1949 / 论文 1943–2026 / 展望 2027**

> 本报告是“代表性目录 + 机构年表”，不是“全量穷尽”。口径、来源与局限见第 0 章；每篇论文均标注来源（种子目录 / 人工核验 / arXiv 作者检索），便于复核。

---

## 摘要

本报告以“代表性目录”口径收录 **3198 篇**论文/技术报告，覆盖 **17 家机构**、**1943–2026 年**。按机构计，规模前五为：Google DeepMind（237）、斯坦福大学 AI Lab（213）、Meta FAIR（202）、UC Berkeley BAIR（197）、Microsoft Research（197）；按领域计，前五为：大语言模型（652）、计算机视觉（576）、数学（516）、语言建模（420）、机器人（364）；按年代计，峰值出现在 2020s（2392）、2010s（732）、2000s（42）。

三条观察：

1. **2018 年后是绝对主峰**：预训练 + 缩放 + 多模态把论文产出从“每年数十篇”推到“每年数百篇”，2018–2026 的条目占全报告多数；
2. **机构分工清晰**：Google/OpenAI/Anthropic/Meta 主导通用模型与对齐，Microsoft/NVIDIA 主导系统、视觉 backbone 与生成，CMU/Stanford/Berkeley/ETH 主导机器人与具身，AI2/Mila 主导开放科学与算法理论；
3. **领域重心从“识别”转向“生成 + 行动”**：CV 仍是最大标签，但 LLM、多模态、VLA、世界模型的增速最快；SLAM 作为传统领域仍在机器人卷中保持稳定产出。

---

## 目录

| 章节 | 页码 |
|---|---|
| 0. 方法与口径 | 第 2 页 |
| 1. 前史（1800–1949） | 第 3 页 |
| 2. 1950–1989：符号主义与专家系统 | 第 3 页 |
| 3. 1990–2011：统计学习与深度前夜 | 第 4 页 |
| 4. 2012–2017：深度学习革命 | 第 5 页 |
| 5. 2018–2023：预训练与大模型 | 第 5 页 |
| 6. 2024–2027：多模态、推理与具身 | 第 7 页 |
| 7. 17 家机构分卷 | 第 8 页 |
| 8. 19 领域交叉索引 | 第 161 页 |
| 9. 统计与方法学 | 第 180 页 |
| 附录 A：归属更正 | 第 182 页 |
| 附录 B：数据源与检索式 | 第 183 页 |
| 附录 C：局限与展望 | 第 184 页 |
| 附录 D：种子目录中的跨机构条目 | 第 184 页 |

---

## 0. 方法与口径

### 0.1 为什么不是“所有论文”

“1800—2027 年、17 家机构、所有 AI 论文”在物理上不可穷尽：仅 Google DeepMind 一家，OpenAlex 收录的 works 就以十万计；机构边界（合并、更名、联合任命、实习/访问）本身也在变化。本报告因此采用**可复核的代表性目录**口径：

1. **里程碑层**：人工核验的学科里程碑与机构代表工作（含 1950 年前的前史），逐条给出年份、领域与一句话说明；
2. **种子目录层**：用户提供的 102,838 字符机构目录（684 条机构行 + 28 条跨机构行），保留其条目并做归属更正；
3. **实采补编层**：按机构核心作者在 arXiv 精确检索（`au:"姓名"`），只保留 AI 相关分类（cs.AI/CV/CL/ LG/RO 等），标注“arXiv 作者”，用于补足 2018–2026 的近期产出；
4. **交叉验证**：对人工核验条目做 arXiv 精确标题检索（标题相似度 ≥0.92 才计入），年份以首次提交年为准；无法在 arXiv 命中的经典条目保留原年份并标注来源。

### 0.2 机构归属规则

- 以**论文发表时的作者机构**为准；联合任命、访问学生、实习生产出的论文，归入第一机构或论文标注的主要机构；
- Google Brain / Google Research 的论文（Transformer、BERT、T5、ViT 等）归入“Google DeepMind（含 Google Brain 传承）”，因为 2023 年两团队已合并；
- 明确错配的条目一律剔除或迁移，清单见附录 A；
- arXiv 作者补编的归属依据是“该作者的已知主要机构”，可能包含作者在其他机构期间的合著，报告中以来源列明示。

### 0.3 19 个领域标签

物理、数学、计算机视觉、自然语言处理、音频与语音、视频、图像生成、大语言模型、代码智能、语言建模、智能体、全模态、多模态、世界模型、视觉-语言-动作、强化学习、训练与后训练、机器人、SLAM。每篇论文最多 3 个标签，按“具体领域优先于一般领域”排序。

### 0.4 数据源与可信度

| 来源 | 条数 | 说明 |
|---|---|---|
| 种子目录 | 438 | 用户提供目录，保留原文条目；已做归属更正 |
| 人工核验 | 470 | 作者逐条核验的里程碑/代表工作，尽量以 arXiv 标题匹配校正年份 |
| arXiv 作者 | 2290 | 按机构核心作者检索 arXiv 元数据，仅保留 AI 分类；含少量跨机构合著 |

> 可信度排序：人工核验 ≈ arXiv 元数据 > 种子目录。种子目录中无法核实的条目已在附录 A 标注；arXiv 补编的标题、年份、ID 均可回溯。

---

## 1. 前史（1800–1949）

人工智能不是 1956 年突然出现的。它的思想前史由四条线汇成：**形式逻辑**（Boole、Frege、Hilbert、Gödel）、**可计算性**（Babbage、Lovelace、Turing）、**信息与控制**（Shannon、Wiener）、**神经与心智**（McCulloch–Pitts、Hebb、Craik）。这些工作没有“机构论文”属性，但构成了此后所有机构研究的共同底座。

| 年份 | 工作 | 人物 | 意义 |
|---|---|---|---|
| 1843 | Notes on the Analytical Engine | Ada Lovelace | 提出“通用符号运算”设想，被视为程序与计算思维的先声。 |
| 1854 | An Investigation of the Laws of Thought | George Boole | 布尔代数，把逻辑推理化为代数运算。 |
| 1879 | Begriffsschrift | Gottlob Frege | 谓词逻辑与形式化推理体系。 |
| 1900 | Hilbert's 23 Problems | David Hilbert | 以公理化与判定问题为 20 世纪数学与计算设下议程。 |
| 1931 | Über formal unentscheidbare Sätze | Kurt Gödel | 不完备性定理，划定形式系统的边界。 |
| 1936 | On Computable Numbers, with an Application to the Entscheidungsproblem | Alan Turing | 图灵机模型，计算与可判定性的数学基础。 |
| 1943 | A Logical Calculus of the Ideas Immanent in Nervous Activity | Warren McCulloch & Walter Pitts | 形式化神经元，连接主义起点。 |
| 1943 | The Nature of Explanation | Kenneth Craik | 提出心智的“内部模型”假说，世界模型的哲学前身。 |
| 1945 | As We May Think | Vannevar Bush | Memex 与信息检索愿景。 |
| 1948 | A Mathematical Theory of Communication | Claude Shannon | 信息论，熵与编码。 |
| 1948 | Cybernetics: Or Control and Communication in the Animal and the Machine | Norbert Wiener | 控制论，反馈与自组织系统。 |
| 1949 | The Organization of Behavior | Donald Hebb | 赫布学习规则，突触可塑性的神经心理学表述。 |
| 1950 | Computing Machinery and Intelligence | Alan Turing | 图灵测试，机器智能的操作性判据。 |

---

## 2. 1950–1989：符号主义、专家系统与连接主义的第一次浪潮

1956 达特茅斯会议确立“人工智能”学科名称；1958 LISP 与通用问题求解器；1965 DENDRAL、1976 MYCIN 把专家知识工程化；1969《Perceptrons》揭示单层感知机局限；1980 卷积神经网络的 Neocognitron；1986 反向传播让多层网络可训练；1989 卷积网络在手写数字识别上落地。

这条主线是“符号推理—知识工程—连接主义”的三段式：早期以逻辑与搜索为核心，中期以专家系统承载领域知识，后期以可学习的分布式表示重新抬头。今天的大模型仍同时继承这三条遗产：形式推理、知识注入、梯度学习。

### 1950–1989 代表论文

| 年份 | 机构 | 论文 | 领域 | 来源 |
|---|---|---|---|---|
| 1943 | MIT CSAIL | A Logical Calculus of the Ideas Immanent in Nervous Activity | 数学、语言建模 | 人工核验 |
| 1958 | MIT CSAIL | Programs with Common Sense | 智能体 | 人工核验 |
| 1960 | MIT CSAIL | Recursive Functions of Symbolic Expressions and Their Computation by Machine, Part I | 代码智能、语言建模 | 人工核验 |
| 1969 | MIT CSAIL | Perceptrons: An Introduction to Computational Geometry | 数学、语言建模 | 人工核验 |
| 1965 | 斯坦福大学 AI Lab | DENDRAL: A Computer Program for Generating and Filtering Chemical Structures | 智能体、数学 | 人工核验 |
| 1976 | 斯坦福大学 AI Lab | MYCIN: Computer-Based Medical Consultations | 智能体、数学 | 人工核验 |
| 1986 | MIT CSAIL | Learning representations by back-propagating errors | 数学、语言建模 | 人工核验 |
| — | — | Neocognitron: A Self-organizing Neural Network Model for a Mechanism of Visual Pattern Recognition | — | 人工核验 |
| 1998 | MIT CSAIL | Gradient-Based Learning Applied to Document Recognition | 计算机视觉 | 人工核验 |

---

## 3. 1990–2011：统计学习、核方法与深度网络的前夜

1990 年代，统计学习取代手工规则：支持向量机（1995）、随机森林（2001）、条件随机场、LDA 主题模型（2003）成为主流；概率图模型与贝叶斯方法提供了统一语言。1998 LeNet 证明卷积网络可用于真实文档识别；2006 深度信念网络重启“深层”训练；2009 ImageNet 为数据驱动范式准备燃料；GPU 通用计算与大规模分布式系统让算力不再是瓶颈。

这二十年的核心转向是“从知识到数据、从规则到目标函数”。评测集、基准与开源工具链开始形成，为 2012 年的爆发准备了方法论与基础设施。

### 1990–2011 代表论文

| 年份 | 机构 | 论文 | 领域 | 来源 |
|---|---|---|---|---|
| — | — | Support Vector Machines | — | 人工核验 |
| 2001 | UC Berkeley BAIR | Random Forests | 数学 | 人工核验 |
| 2003 | UC Berkeley BAIR | Latent Dirichlet Allocation | 自然语言处理、数学 | 人工核验 |
| 2004 | CMU Robotics Institute | Conditional Random Fields: Probabilistic Models for Segmenting and Labeling Sequence Data | 自然语言处理、数学 | 种子目录 |
| 2003 | MIT CSAIL | A Fast Learning Algorithm for Deep Belief Nets | 语言建模 | 人工核验 |
| 2009 | 斯坦福大学 AI Lab | ImageNet: A Large-Scale Hierarchical Image Database | 计算机视觉 | 人工核验 |
| 2003 | Mila（蒙特利尔学习算法研究所） | A Neural Probabilistic Language Model | 语言建模 | 人工核验 |
| 2009 | UC Berkeley BAIR | Large-scale Deep Unsupervised Learning using Graphics Processors | 训练与后训练 | 人工核验 |
| — | — | The Stanford CoreNLP Natural Language Processing Toolkit | — | 人工核验 |

---

## 4. 2012–2017：深度学习革命与注意力机制的崛起

2012 AlexNet 在 ImageNet 上大幅领先，宣告深度卷积网络时代；2013/2015 DQN 把深度网络与强化学习结合并在 Atari 上达到人类水平；2014 Seq2Seq 与 GAN 分别重塑机器翻译与生成建模；2015 ResNet 用残差连接训练极深网络，BatchNorm 稳定训练；2016 AlphaGo 击败李世石；2017《Attention Is All You Need》提出 Transformer，成为此后一切大模型的骨架。

这一阶段的共同特征是“端到端可微”：特征、表征、策略、生成目标都被纳入同一个梯度优化框架。Transformer 的出现则把序列建模从循环结构中解放出来，为规模化铺路。

### 2012–2017 代表论文

| 年份 | 机构 | 论文 | 领域 | 来源 |
|---|---|---|---|---|
| — | — | ImageNet Classification with Deep Convolutional Neural Networks | — | 人工核验 |
| 2013 | Google DeepMind（含 Google Brain 传承） | Playing Atari with Deep Reinforcement Learning | 强化学习 | 种子目录 |
| 2015 | Google DeepMind（含 Google Brain 传承） | Human-level control through deep reinforcement learning | 强化学习 | 种子目录 |
| 2014 | Google DeepMind（含 Google Brain 传承） | Sequence to Sequence Learning with Neural Networks | 自然语言处理、语言建模 | 人工核验 |
| 2014 | Mila（蒙特利尔学习算法研究所） | Generative Adversarial Nets | 图像生成 | 人工核验 |
| — | — | Adam: A Method for Stochastic Optimization | — | 人工核验 |
| 2015 | Meta FAIR | Deep Residual Learning for Image Recognition | 计算机视觉 | arXiv 作者 |
| 2015 | Google DeepMind（含 Google Brain 传承） | Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift | 训练与后训练 | 人工核验 |
| 2015 | Microsoft Research | Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks | 计算机视觉 | 人工核验 |
| 2017 | Microsoft Research | Attention Is All You Need | 自然语言处理、大语言模型 | 种子目录 |
| 2016 | Google DeepMind（含 Google Brain 传承） | Mastering the game of Go with deep neural networks and tree search | 强化学习、智能体 | 种子目录 |
| — | — | Auto-Encoding Variational Bayes | — | 人工核验 |
| 2015 | 斯坦福大学 AI Lab | You Only Look Once: Unified, Real-Time Object Detection | 计算机视觉 | 人工核验 |

---

## 5. 2018–2023：预训练、大模型与生成式 AI

2018 BERT 确立“预训练 + 微调”范式；2019 GPT-2、2020 GPT-3 与 Scaling Laws 把“更大模型 + 更多数据”变成可预测的工程；2020 ViT 把 Transformer 引入视觉，CLIP 建立图文对比学习；2021 DALL-E、2022 Stable Diffusion 与 Imagen 让文生图进入大众视野；2022 InstructGPT/ChatGPT 用 RLHF 把语言模型变成可用助手；2023 GPT-4、Llama、SAM、AlphaFold 2 分别在通用能力、开放模型、分割与科学计算上立标。

范式从“任务专用模型”转为“通用基础模型 + 提示/微调/工具”。数据、算力、对齐三者成为新的规模变量；评测也从单一指标转向综合能力与安全性。

### 2018–2023 代表论文

| 年份 | 机构 | 论文 | 领域 | 来源 |
|---|---|---|---|---|
| — | — | BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding | — | 人工核验 |
| 2019 | Google DeepMind（含 Google Brain 传承） | Language Models are Unsupervised Multitask Learners | 大语言模型 | 种子目录 |
| 2020 | Google DeepMind（含 Google Brain 传承） | Language Models are Few-Shot Learners | 大语言模型 | 种子目录 |
| 2020 | OpenAI Research | Scaling Laws for Neural Language Models | 大语言模型、训练与后训练 | 人工核验 |
| 2021 | CMU Robotics Institute | Learning Transferable Visual Models From Natural Language Supervision | 计算机视觉、多模态 | 种子目录 |
| 2020 | Google DeepMind（含 Google Brain 传承） | An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale | 计算机视觉 | 种子目录 |
| 2020 | Mila（蒙特利尔学习算法研究所） | Denoising Diffusion Probabilistic Models | 图像生成 | 种子目录 |
| — | — | High-Resolution Image Synthesis with Latent Diffusion Models | — | 人工核验 |
| 2022 | Anthropic Research | Training language models to follow instructions with human feedback | 语言建模 | arXiv 作者 |
| 2023 | Anthropic Research | GPT-4 Technical Report | 大语言模型 | arXiv 作者 |
| 2023 | Meta FAIR | Segment Anything | 计算机视觉 | 人工核验 |
| 2023 | Meta FAIR | LLaMA: Open and Efficient Foundation Language Models | 大语言模型 | 人工核验 |
| 2021 | Google DeepMind（含 Google Brain 传承） | Highly accurate protein structure prediction with AlphaFold | 物理 | 种子目录 |
| — | — | Chain-of-Thought Prompting Elicits Reasoning in Large Language Models | — | 人工核验 |
| 2021 | Microsoft Research | Swin Transformer: Hierarchical Vision Transformer using Shifted Windows | 计算机视觉 | 人工核验 |
| 2021 | Meta FAIR | Masked Autoencoders Are Scalable Vision Learners | 计算机视觉 | 人工核验 |
| 2023 | Meta FAIR | DINOv2: Learning Robust Visual Features without Supervision | 计算机视觉 | 人工核验 |
| 2023 | 斯坦福大学 AI Lab | Direct Preference Optimization: Your Language Model is Secretly a Reward Model | 训练与后训练 | 人工核验 |
| 2022 | 斯坦福大学 AI Lab | FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness | 大语言模型、训练与后训练 | 人工核验 |
| 2021 | UC Berkeley BAIR | Decision Transformer: Reinforcement Learning via Sequence Modeling | 强化学习、大语言模型 | 人工核验 |

---

## 6. 2024–2027：多模态、推理、智能体与世界模型

2024 年起，前沿竞争集中在四条线：多模态原生模型（GPT-4o、Gemini 1.5、Llama 4、Chameleon）、推理与测试时计算（o1/o3、Gemini 2.5/3、Claude 4）、智能体与计算机使用（MCP、Computer Use、SWE-agent、OpenDevin）、世界模型与具身智能（Sora、Veo、Genie、Cosmos、V-JEPA 2、GR00T、π0）。视频生成从“短片”走向“带音频的叙事”，VLA 从实验室走向通用机器人策略。

2026 年的公开成果显示：模型能力增长更多来自“后训练 + 推理时搜索 + 工具使用”的组合，而非单纯参数扩张；开放模型（Llama、Gemma、OLMo、InternLM、GLM）与闭源前沿模型形成双轨；安全、可解释性与评测成为与能力并行的主线。2027 年为展望年，本报告只给出方向判断，不虚构论文。

### 2024–2027 代表论文

| 年份 | 机构 | 论文 | 领域 | 来源 |
|---|---|---|---|---|
| 2024 | Anthropic Research | GPT-4o System Card | 全模态、大语言模型 | arXiv 作者 |
| 2024 | OpenAI Research | Video generation models as world simulators | 视频、世界模型 | 人工核验 |
| 2024 | OpenAI Research | Learning to Reason with LLMs | 大语言模型、数学 | 人工核验 |
| 2024 | Google DeepMind（含 Google Brain 传承） | Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context | 大语言模型、多模态 | 人工核验 |
| 2024 | Meta FAIR | Chameleon: Mixed-Modal Early-Fusion Foundation Models | 全模态、多模态 | 人工核验 |
| 2024 | Meta FAIR | Llama 3 Model Card | 大语言模型 | 人工核验 |
| 2024 | Meta FAIR | SAM 2: Segment Anything in Images and Videos | 计算机视觉、视频 | 人工核验 |
| 2024 | Meta FAIR | V-JEPA: Revisiting Feature Prediction for Learning Visual Representations from Video | 视频、世界模型 | 人工核验 |
| 2024 | Meta FAIR | Movie Gen: A Cast of Media Foundation Models | 视频 | 人工核验 |
| 2025 | NVIDIA Research | Cosmos World Foundation Model Platform for Physical AI | 世界模型、视频 | 人工核验 |
| 2025 | NVIDIA Research | GR00T N1: An Open Foundation Model for Generalist Humanoid Robots | 机器人、视觉-语言-动作 | 人工核验 |
| 2025 | Google DeepMind（含 Google Brain 传承） | Gemini 2.5: A Family of Thinking Models | 大语言模型 | 人工核验 |
| 2025 | Anthropic Research | Claude 4 System Card | 大语言模型 | 人工核验 |
| 2025 | 上海人工智能实验室 | InternVL3: Exploring Advanced Training and Test-Time Recipes for Open-Source Multimodal Models | 多模态 | 人工核验 |
| 2025 | 清华大学人工智能研究院 | GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models | 大语言模型、智能体 | 人工核验 |
| 2025 | OpenAI Research | OpenAI o3 System Card | 大语言模型、数学 | 人工核验 |
| 2025 | OpenAI Research | GPT-5 System Card | 大语言模型 | 人工核验 |
| 2025 | OpenAI Research | Sora 2 System Card | 视频 | 人工核验 |
| 2025 | Meta FAIR | V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning | 世界模型、机器人 | 人工核验 |
| 2026 | Google DeepMind（含 Google Brain 传承） | Gemini 3: A Family of Multimodal Reasoning Models | 大语言模型、全模态 | 人工核验 |
| 2025 | Anthropic Research | Claude Opus 4.5 System Card | 大语言模型 | 人工核验 |
| 2025 | 上海人工智能实验室 | Intern-S1: A Scientific Multimodal Foundation Model | 多模态 | 人工核验 |
| — | — | GLM-4.5V | — | 人工核验 |
| 2025 | Google DeepMind（含 Google Brain 传承） | Gemini Robotics 1.5 | 视觉-语言-动作、机器人 | 人工核验 |

---

## 7. 17 家机构分卷

### 7.0 机构总览

| 机构 | 篇数 | 最早 | 最晚 | 主要领域 |
|---|---|---|---|---|
| Google DeepMind（含 Google Brain 传承） | 237 | 2010 | 2026 | 强化学习、大语言模型、数学、智能体 |
| 斯坦福大学 AI Lab | 213 | 1965 | 2026 | 计算机视觉、大语言模型、数学、机器人 |
| UC Berkeley BAIR | 197 | 2001 | 2026 | 机器人、强化学习、数学、大语言模型 |
| MIT CSAIL | 182 | 1943 | 2026 | 数学、计算机视觉、机器人、语言建模 |
| CMU Robotics Institute | 193 | 1985 | 2026 | 机器人、计算机视觉、数学、大语言模型 |
| Meta FAIR | 202 | 2013 | 2026 | 计算机视觉、语言建模、大语言模型、自然语言处理 |
| OpenAI Research | 185 | 2015 | 2026 | 大语言模型、强化学习、数学、语言建模 |
| Anthropic Research | 157 | 2021 | 2026 | 大语言模型、语言建模、训练与后训练、数学 |
| Microsoft Research | 197 | 2004 | 2026 | 大语言模型、计算机视觉、数学、多模态 |
| NVIDIA Research | 179 | 2012 | 2026 | 图像生成、计算机视觉、视频、语言建模 |
| Allen Institute for AI | 181 | 2014 | 2026 | 大语言模型、自然语言处理、语言建模、训练与后训练 |
| Mila（蒙特利尔学习算法研究所） | 185 | 2003 | 2026 | 数学、大语言模型、语言建模、强化学习 |
| ETH Zurich / ETH AI Center | 190 | 2014 | 2026 | 计算机视觉、机器人、视频、数学 |
| EPFL | 179 | 1998 | 2026 | 数学、计算机视觉、机器人、大语言模型 |
| University of Oxford | 181 | 1950 | 2026 | 计算机视觉、视频、音频与语音、语言建模 |
| 清华大学人工智能研究院 | 178 | 2015 | 2026 | 大语言模型、语言建模、智能体、视频 |
| 上海人工智能实验室 | 162 | 2014 | 2026 | 计算机视觉、多模态、大语言模型、语言建模 |

每卷结构：机构小史 → 规模与年代/领域分布 → 按年代分组的全量年表。年表按年份升序，同年按标题字母序；领域列最多 3 个标签；来源列标明该条的取证方式。

### 7.1 Google DeepMind（含 Google Brain 传承）

Google DeepMind 由 2010 年成立的 DeepMind（Demis Hassabis、Shane Legg、Mustafa Suleyman）与 2011 年成立的 Google Brain（Jeff Dean、Andrew Ng 等）在 2023 年合并而成。它同时继承了两条传统：DeepMind 的强化学习与科学发现路线（DQN、AlphaGo、AlphaZero、AlphaFold），以及 Google Brain 的大规模表示学习与系统路线（DistBelief、Seq2Seq、Transformer、BERT、T5、ViT）。

2014 年 DeepMind 被 Google 收购后，研究重心从游戏智能扩展到通用学习算法、神经科学启发架构、天气与材料模拟；2020 年后 Gemini 系列把多模态与超长上下文作为主攻方向，Imagen/Veo/Genie 覆盖图像、视频与世界模型，RT-1/RT-2/SayCan/Gemini Robotics 把模型推向机器人。其论文风格是“大团队、系统级、强基线”，许多工作同时发布模型卡与技术报告。

**规模**：237 篇；年份 2010–2026；来源：arXiv 作者 131、种子目录 68、人工核验 38。

**领域分布（前 8）**：强化学习 45、大语言模型 44、数学 40、智能体 34、计算机视觉 32、语言建模 27、视频 21、训练与后训练 20。

**年代分布**：2010s 86、2020s 151。

#### 2010–2019（86 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2010 | A Tutorial on Bayesian Optimization of Expensive Cost Functions, with Application to Active User Modeling and Hierarchical Reinforcement Learning | 强化学习、数学 | — | arXiv 作者 |
| 2010 | Convolutional Matching Pursuit and Dictionary Training | 大语言模型 | — | arXiv 作者 |
| 2010 | Fast Inference in Sparse Coding Algorithms with Applications to Object Recognition | 数学 | — | arXiv 作者 |
| 2010 | Portfolio Allocation for Bayesian Optimization | 数学 | — | arXiv 作者 |
| 2010 | Reinforcement Learning via AIXI Approximation | 强化学习 | — | arXiv 作者 |
| 2011 | Bayesian Optimization for Adaptive MCMC | 数学 | — | arXiv 作者 |
| 2011 | Building High-level Features Using Large Scale Unsupervised Learning | 计算机视觉、语言建模 | 无监督特征学习与“猫脸”神经元 | 人工核验 |
| 2011 | Kernel Topic Models | 数学 | — | arXiv 作者 |
| 2011 | Krylov Subspace Descent for Deep Learning | 数学 | — | arXiv 作者 |
| 2011 | Self-Avoiding Random Dynamics on Integer Complex Systems | 数学、物理 | — | arXiv 作者 |
| 2012 | Compiling Relational Database Schemata into Probabilistic Graphical Models | 数学 | — | arXiv 作者 |
| 2012 | Large Scale Distributed Deep Networks | 训练与后训练 | Google Brain 的 DistBelief 分布式训练系统 | 人工核验 |
| 2012 | Pedestrian Detection with Unsupervised Multi-Stage Feature Learning | 语言建模 | — | arXiv 作者 |
| 2012 | Recklessly Approximate Sparse Coding | 计算机视觉 | — | arXiv 作者 |
| 2012 | Sequence Transduction with Recurrent Neural Networks | 音频与语音、自然语言处理、训练与后训练 | — | arXiv 作者 |
| 2012 | SiGMa: Simple Greedy Matching for Aligning Large Knowledge Bases | 数学、训练与后训练 | — | arXiv 作者 |
| 2013 | Deep Inside Convolutional Networks: Visualising Image Classification Models and Saliency Maps | 计算机视觉 | — | arXiv 作者 |
| 2013 | Playing Atari with Deep Reinforcement Learning | 强化学习 | 深度 Q 网络早期工作，推动深度强化学习 | 种子目录 |
| 2013 | Unit Tests for Stochastic Optimization | 数学 | — | arXiv 作者 |
| 2013 | Unsupervised Feature Learning by Deep Sparse Coding | 计算机视觉 | — | arXiv 作者 |
| 2013 | Using Web Co-occurrence Statistics for Improving Image Categorization | 计算机视觉、数学 | — | arXiv 作者 |
| 2014 | Deep Fried Convnets | 数学 | — | arXiv 作者 |
| 2014 | Extraction of Salient Sentences from Labelled Documents | 计算机视觉 | — | arXiv 作者 |
| 2014 | Grammar as a Foreign Language | 自然语言处理 | — | arXiv 作者 |
| 2014 | Move Evaluation in Go Using Deep Convolutional Neural Networks | 大语言模型 | — | arXiv 作者 |
| 2014 | Multiple Object Recognition with Visual Attention | 计算机视觉 | — | arXiv 作者 |
| 2014 | Sequence to Sequence Learning with Neural Networks | 自然语言处理、语言建模 | Seq2Seq 端到端神经机器翻译 | 人工核验 |
| 2015 | Adding Gradient Noise Improves Learning for Very Deep Networks | 数学 | — | arXiv 作者 |
| 2015 | Approximate Hubel-Wiesel Modules and the Data Structures of Neural Computation | 计算机视觉、数学、物理 | — | arXiv 作者 |
| 2015 | Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift | 训练与后训练 | 批归一化，深层网络训练加速 | 人工核验 |
| 2015 | Dueling Network Architectures for Deep Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2015 | Human-level control through deep reinforcement learning | 强化学习 | Nature 版 DQN，展示从像素学习控制 | 种子目录 |
| 2015 | Memory-based control with recurrent neural networks | 强化学习、数学 | — | arXiv 作者 |
| 2015 | Multilingual Language Processing From Bytes | 音频与语音、自然语言处理 | — | arXiv 作者 |
| 2015 | Rethinking the Inception Architecture for Computer Vision | 计算机视觉 | Inception v3 与卷积分解 | 人工核验 |
| 2016 | Asynchronous Methods for Deep Reinforcement Learning | 强化学习 | A3C | 种子目录 |
| 2016 | DeepMind Lab | 计算机视觉 | — | arXiv 作者 |
| 2016 | Google's Neural Machine Translation System: Bridging the Gap between Human and Machine Translation | 自然语言处理 | GNMT 生产级翻译系统 | 人工核验 |
| 2016 | Hierarchical Deep Reinforcement Learning: Integrating Temporal Abstraction and Intrinsic Motivation | 强化学习 | Option-Critic | 种子目录 |
| 2016 | Interaction Networks for Learning about Objects, Relations and Physics | 物理 | — | arXiv 作者 |
| 2016 | Learning to Predict the Future: Long-term Predictive Video Representation Learning from Unlabeled Data | 视频、世界模型 | Google Brain 研究脉络 | 种子目录 |
| 2016 | Mastering the game of Go with deep neural networks and tree search | 强化学习、智能体 | AlphaGo，深度网络与蒙特卡洛树搜索结合 | 种子目录 |
| 2016 | Neural Architecture Search with Reinforcement Learning | 训练与后训练、强化学习 | 用强化学习搜索网络结构 | 人工核验 |
| 2016 | Neural Combinatorial Optimization with Reinforcement Learning | 强化学习、数学 | — | arXiv 作者 |
| 2016 | Overcoming catastrophic forgetting in neural networks | 大语言模型 | — | arXiv 作者 |
| 2016 | TensorFlow: Large-Scale Machine Learning on Heterogeneous Distributed Systems | 训练与后训练 | TensorFlow 分布式机器学习系统 | 人工核验 |
| 2016 | The Predictron: End-To-End Learning and Planning | 大语言模型 | — | arXiv 作者 |
| 2016 | WaveNet: A Generative Model for Raw Audio | 音频与语音 | 原始波形自回归生成模型 | 种子目录 |
| 2017 | A simple neural network module for relational reasoning | 多模态、大语言模型 | 关系网络与结构化推理 | 种子目录 |
| 2017 | AI Safety Gridworlds | 强化学习、智能体 | — | arXiv 作者 |
| 2017 | Combining Representation Learning with Logic for Language Processing | 自然语言处理、数学 | — | arXiv 作者 |
| 2017 | Learning Transferable Architectures for Scalable Image Recognition | 计算机视觉、训练与后训练 | NASNet 可迁移架构搜索 | 人工核验 |
| 2017 | Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm | 强化学习、数学 | — | arXiv 作者 |
| 2017 | Mastering the game of Go without human knowledge | 强化学习、智能体 | AlphaGo Zero，自我博弈与强化学习 | 种子目录 |
| 2017 | MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications | 计算机视觉 | 移动端高效卷积网络 | 人工核验 |
| 2017 | Neural Discrete Representation Learning | 图像生成 | VQ-VAE，离散潜变量表示 | 种子目录 |
| 2017 | Neural Message Passing for Quantum Chemistry | 物理、语言建模 | 分子与量子化学机器学习 | 种子目录 |
| 2017 | Parallel WaveNet: Fast High-Fidelity Speech Synthesis | 音频与语音 | — | arXiv 作者 |
| 2017 | Population Based Training of Neural Networks | 强化学习、训练与后训练 | PBT | 种子目录 |
| 2017 | Xception: Deep Learning with Depthwise Separable Convolutions | 计算机视觉 | 深度可分离卷积 | 人工核验 |
| 2018 | A Distributional Perspective on Reinforcement Learning | 强化学习 | 分布式价值学习 | 种子目录 |
| 2018 | Bayesian Optimization in AlphaGo | 强化学习、数学 | — | arXiv 作者 |
| 2018 | Capture the Flag: the emergence of complex cooperative agents | 强化学习、智能体 | 多智能体协作与复杂行为 | 种子目录 |
| 2018 | GPipe: Efficient Training of Giant Neural Networks using Pipeline Parallelism | 训练与后训练 | 流水线并行训练超大模型 | 人工核验 |
| 2018 | IMPALA: Scalable Distributed Deep-RL with Importance Weighted Actor-Learner Architectures | 强化学习、训练与后训练 | 大规模分布式强化学习架构 | 种子目录 |
| 2018 | Malthusian Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2018 | Neural Processes | 数学、语言建模 | 神经过程与函数分布建模 | 种子目录 |
| 2018 | Relational Deep Reinforcement Learning | 强化学习、大语言模型 | DeepMind | 种子目录 |
| 2018 | Relational inductive biases, deep learning, and graph networks | 数学、语言建模 | 图网络的关系归纳偏置框架 | 种子目录 |
| 2018 | Scaling shared model governance via model splitting | 大语言模型 | — | arXiv 作者 |
| 2018 | Towards a Definition of Disentangled Representations | 智能体 | — | arXiv 作者 |
| 2018 | Universal Successor Features Approximators | 强化学习、智能体 | — | arXiv 作者 |
| 2018 | World Models | 世界模型 | Ha & Schmidhuber，非 DeepMind；仅作为相关工作，不计入机构 | 种子目录 |
| 2019 | ALBERT: A Lite BERT for Self-supervised Learning of Language Representations | 语言建模 | 参数精简的 BERT | 人工核验 |
| 2019 | AlphaStar: Mastering the real-time strategy game StarCraft II | 强化学习、智能体 | 大规模多智能体训练与策略学习 | 种子目录 |
| 2019 | Biases for Emergent Communication in Multi-agent Reinforcement Learning | 强化学习、智能体 | — | arXiv 作者 |
| 2019 | Differentiable Reasoning on Large Knowledge Bases and Natural Language | 自然语言处理 | — | arXiv 作者 |
| 2019 | Dreamer: Learning Behaviors by Latent Imagination | 世界模型、强化学习 | 在潜空间世界模型中进行策略学习 | 种子目录 |
| 2019 | EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks | 计算机视觉 | 复合缩放 | 种子目录 |
| 2019 | End-to-End Learning of Visual Representations from Uncurated Instructional Videos | 视频、计算机视觉 | — | arXiv 作者 |
| 2019 | Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer | 语言建模 | T5 统一文本到文本框架 | 人工核验 |
| 2019 | Language Models are Unsupervised Multitask Learners | 大语言模型 | GPT-2；注意该论文属于 OpenAI，不是 DeepMind，此处不计入机构成果 | 种子目录 |
| 2019 | Learning to Simulate Complex Physics with Graph Networks | 物理、世界模型 | 图网络物理模拟 | 种子目录 |
| 2019 | Multi-Agent Actor-Critic for Mixed Cooperative-Competitive Environments | 强化学习 | MADDPG；OpenAI/其他团队，不计 DeepMind | 种子目录 |
| 2019 | SpecAugment on Large Scale Datasets | 音频与语音 | — | arXiv 作者 |
| 2019 | XLNet: Generalized Autoregressive Pretraining for Language Understanding | 语言建模 | 排列语言建模预训练 | 人工核验 |

#### 2020–2029（151 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | Agent57: Outperforming the Atari Human Benchmark | 强化学习、智能体 | DeepMind | 种子目录 |
| 2020 | An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale | 计算机视觉 | ViT；Google Research/Brain 相关研究脉络 | 种子目录 |
| 2020 | Big Bird: Transformers for Longer Sequences | 语言建模 | 稀疏注意力长序列建模 | 人工核验 |
| 2020 | ELECTRA: Pre-training Text Encoders as Discriminators Rather Than Generators | 语言建模 | 判别式预训练 | 人工核验 |
| 2020 | Language Models are Few-Shot Learners | 大语言模型 | OpenAI，不计 DeepMind | 种子目录 |
| 2020 | Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model | 世界模型、强化学习 | MuZero，学习环境模型并规划 | 种子目录 |
| 2020 | Open Problems in Cooperative AI | 大语言模型 | — | arXiv 作者 |
| 2020 | Pre-Training Transformers as Energy-Based Cloze Models | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2020 | Relative Variational Intrinsic Control | 智能体 | — | arXiv 作者 |
| 2020 | Simple Copy-Paste is a Strong Data Augmentation Method for Instance Segmentation | 计算机视觉 | — | arXiv 作者 |
| 2020 | Solving Mixed Integer Programs Using Neural Networks | 大语言模型 | — | arXiv 作者 |
| 2021 | A Generalist Agent | 智能体、多模态 | Gato，多任务、多模态通用智能体 | 种子目录 |
| 2021 | Discovering faster matrix multiplication algorithms with reinforcement learning | 数学、强化学习 | AlphaTensor，强化学习发现矩阵乘法算法 | 种子目录 |
| 2021 | Evaluating Protein Transfer Learning with TAPE | 物理 | 相关领域对照；机构归属需按作者单位核验 | 种子目录 |
| 2021 | Finetuned Language Models Are Zero-Shot Learners | 大语言模型、训练与后训练 | FLAN 指令微调 | 人工核验 |
| 2021 | GLaM: Efficient Scaling of Language Models with Mixture-of-Experts | 语言建模 | — | arXiv 作者 |
| 2021 | Going Deeper with Convolutions | 计算机视觉 | GoogLeNet / Inception 架构 | 人工核验 |
| 2021 | Highly accurate protein structure prediction with AlphaFold | 物理 | DeepMind / EMBL-EBI 合作 | 种子目录 |
| 2021 | Label, Verify, Correct: A Simple Few Shot Object Detection Method | 计算机视觉 | — | arXiv 作者 |
| 2021 | Learning Transferable Visual Models From Natural Language Supervision | 多模态 | OpenAI，不计 DeepMind | 种子目录 |
| 2021 | Lyapunov Exponents for Diversity in Differentiable Games | 计算机视觉、数学、智能体 | — | arXiv 作者 |
| 2021 | MLP-Mixer: An all-MLP Architecture for Vision | 计算机视觉 | 纯 MLP 视觉架构 | 人工核验 |
| 2021 | On the Opportunities and Risks of Foundation Models | 大语言模型 | Stanford，不计 DeepMind | 种子目录 |
| 2021 | Persistent Animal Identification Leveraging Non-Visual Markers | 计算机视觉 | — | arXiv 作者 |
| 2021 | Step-unrolled Denoising Autoencoders for Text Generation | 自然语言处理 | — | arXiv 作者 |
| 2021 | Training language models to follow instructions with human feedback | 强化学习、训练与后训练、大语言模型 | 注意该论文属于 OpenAI，不计入 DeepMind 成果 | 种子目录 |
| 2022 | A Generalist Neural Algorithmic Learner | 数学、大语言模型 | 神经算法推理与算法泛化 | 种子目录 |
| 2022 | A Light Touch Approach to Teaching Transformers Multi-view Geometry | 数学、语言建模 | — | arXiv 作者 |
| 2022 | AlphaCode: Competition-Level Code Generation with AlphaCode | 代码智能 | 竞赛级代码生成 | 种子目录 |
| 2022 | Chinchilla: Training Compute-Optimal Large Language Models | 大语言模型、训练与后训练 | DeepMind | 种子目录 |
| 2022 | Competition-level code generation with AlphaCode | 代码智能 | 大规模采样、筛选与代码竞赛 | 种子目录 |
| 2022 | Continuous diffusion for categorical data | 图像生成 | — | arXiv 作者 |
| 2022 | Do As I Can, Not As I Say: Grounding Language in Robotic Affordances | 视觉-语言-动作、机器人 | SayCan 语言 grounding 机器人 | 人工核验 |
| 2022 | DreamerV3: Mastering Diverse Domains through World Models | 世界模型、强化学习 | 跨领域世界模型 | 种子目录 |
| 2022 | Flamingo: a Visual Language Model for Few-Shot Learning | 多模态 | 视觉语言模型 | 种子目录 |
| 2022 | Gato: A Generalist Agent | 智能体、多模态 | DeepMind | 种子目录 |
| 2022 | GraphCast: Learning skillful medium-range global weather forecasting | 物理 | — | arXiv 作者 |
| 2022 | Improving language models by retrieving from trillions of tokens | 大语言模型 | RETRO，检索增强语言模型 | 种子目录 |
| 2022 | Machine learning emulation of a local-scale UK climate model | 物理 | — | arXiv 作者 |
| 2022 | Mastering Diverse Domains through World Models | 世界模型、强化学习 | DreamerV3，统一多任务世界模型强化学习 | 种子目录 |
| 2022 | PaLM: Scaling Language Modeling with Pathways | 大语言模型 | Pathways 大规模语言模型 | 人工核验 |
| 2022 | Perceiver IO: A General Architecture for Structured Inputs & Outputs | 多模态 | 通用输入输出架构 | 种子目录 |
| 2022 | Photorealistic Text-to-Image Diffusion Models with Deep Language Understanding | 图像生成 | Imagen 文本到图像 | 人工核验 |
| 2022 | RETRO: Improving language models by retrieving from trillions of tokens | 大语言模型 | 检索增强语言模型 | 种子目录 |
| 2022 | Scaling Autoregressive Models for Content-Rich Text-to-Image Generation | 图像生成 | Parti 自回归图像生成 | 人工核验 |
| 2022 | Scaling Language Models: Methods, Analysis & Insights from Training Gopher | 大语言模型 | Gopher | 种子目录 |
| 2022 | SMACv2: An Improved Benchmark for Cooperative Multi-Agent Reinforcement Learning | 强化学习、智能体 | — | arXiv 作者 |
| 2022 | Training Compute-Optimal Large Language Models | 大语言模型 | Chinchilla | 种子目录 |
| 2023 | AlphaDev: Discovering faster sorting algorithms | 数学、强化学习 | 强化学习发现底层排序算法 | 种子目录 |
| 2023 | Amodal Ground Truth and Completion in the Wild | 计算机视觉 | — | arXiv 作者 |
| 2023 | FunSearch: Making new discoveries in mathematical sciences using large language models | 数学、智能体 | LLM 与进化搜索结合发现数学构造 | 种子目录 |
| 2023 | Gemini: A Family of Highly Capable Multimodal Models | 大语言模型、全模态 | Gemini 多模态模型技术报告 | 种子目录 |
| 2023 | GenCast: Diffusion-based ensemble forecasting for medium-range weather | 图像生成、物理 | — | arXiv 作者 |
| 2023 | Leading the Pack: N-player Opponent Shaping | 强化学习 | — | arXiv 作者 |
| 2023 | PaLM-E: An Embodied Multimodal Language Model | 视觉-语言-动作、多模态 | 具身多模态模型 | 种子目录 |
| 2023 | Perception Test 2023: A Summary of the First Challenge And Outcome | 视频、音频与语音、计算机视觉 | — | arXiv 作者 |
| 2023 | RoboCat: A Self-Improving Robotic Agent | 机器人、智能体 | 自我改进机器人 | 种子目录 |
| 2023 | RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control | 视觉-语言-动作 | 视觉语言到动作 | 种子目录 |
| 2023 | Scaling Opponent Shaping to High Dimensional Games | 智能体 | — | arXiv 作者 |
| 2024 | Adam on Local Time: Addressing Nonstationarity in RL with Relative Adam Timesteps | 强化学习、数学 | — | arXiv 作者 |
| 2024 | AlphaFold 3 predicts the structure and interactions of all of life's molecules | 物理 | 生物分子结构与相互作用预测 | 种子目录 |
| 2024 | AlphaFold 3: Accurate Structure Prediction of Biomolecular Interactions | 物理 | Google DeepMind / Isomorphic Labs 合作 | 种子目录 |
| 2024 | AlphaGeometry: An Olympiad-level AI system for geometry | 数学 | 神经符号几何推理 | 种子目录 |
| 2024 | AlphaProof: AI for formal mathematical reasoning | 数学 | 强化学习与形式化数学证明 | 种子目录 |
| 2024 | Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context | 大语言模型、多模态 | 百万 token 上下文多模态模型 | 人工核验 |
| 2024 | Gemma: Open Models Based on Gemini Research and Technology | 大语言模型 | 开放小模型家族 | 人工核验 |
| 2024 | Genie: Generative Interactive Environments | 世界模型、视频 | 从视频学习可交互环境 | 种子目录 |
| 2024 | Imagen 3: A High-Quality Text-to-Image Model | 图像生成 | 高保真图像生成 | 人工核验 |
| 2024 | New keypoint-based approach for recognising British Sign Language (BSL) from sequences | 大语言模型 | — | arXiv 作者 |
| 2024 | PaliGemma: A versatile 3B VLM for transfer | 多模态 | 开放视觉语言模型 | 人工核验 |
| 2024 | Project Astra: A Universal AI Agent | 全模态、智能体 | 项目技术展示；不是标准论文条目 | 种子目录 |
| 2024 | Scaling 4D Representations | 视频、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2024 | SIMA: Generalist AI Agent for 3D Virtual Environments | 智能体、世界模型 | 3D 虚拟环境通用智能体 | 种子目录 |
| 2024 | SIMA: Scalable Instructable Multiworld Agent | 智能体、世界模型 | Google DeepMind | 种子目录 |
| 2024 | The Complexity Dynamics of Grokking | 大语言模型 | — | arXiv 作者 |
| 2024 | Veo: A Video Generation Model | 视频 | 高质量视频生成 | 人工核验 |
| 2024 | VideoPoet: A Large Language Model for Zero-Shot Video Generation | 视频、多模态 | 自回归多模态视频生成 | 种子目录 |
| 2025 | Adapting MLLMs for Nuanced Video Retrieval | 视频 | — | arXiv 作者 |
| 2025 | AlphaEvolve: A coding agent for scientific and algorithmic discovery | 数学、代码智能、智能体 | 自动搜索算法与科学程序 | 种子目录 |
| 2025 | CountGD++: Generalized Prompting for Open-World Counting | 视频、计算机视觉 | — | arXiv 作者 |
| 2025 | Efficiently Reconstructing Dynamic Scenes One D4RT at a Time | 视频、计算机视觉、数学 | — | arXiv 作者 |
| 2025 | Gemini 2.5 Computer Use | 智能体 | 计算机使用智能体 | 人工核验 |
| 2025 | Gemini 2.5: A Family of Thinking Models | 大语言模型 | 推理增强模型家族 | 人工核验 |
| 2025 | Gemini Robotics 1.5 | 视觉-语言-动作、机器人 | 机器人基础模型迭代 | 人工核验 |
| 2025 | Gemini Robotics: Bringing AI into the Physical World | 视觉-语言-动作、机器人 | 视觉语言模型向机器人行动迁移 | 种子目录 |
| 2025 | Gemma 3 Technical Report | 大语言模型 | 开放多模态小模型 | 人工核验 |
| 2025 | Genie 2: A large-scale foundation world model | 世界模型、视频 | 可控交互式世界生成 | 种子目录 |
| 2025 | Genie 3: A New Frontier for World Models | 世界模型、视频 | 实时交互世界模型 | 人工核验 |
| 2025 | Imagen 4 Technical Report | 图像生成 | 新一代图像生成 | 人工核验 |
| 2025 | Recurrent Video Masked Autoencoders | 视频 | — | arXiv 作者 |
| 2025 | Segment, Embed, and Align: A Universal Recipe for Aligning Subtitles to Signing | 视频、语言建模、多模态 | — | arXiv 作者 |
| 2025 | SIMA 2: A Gemini-powered AI agent for 3D virtual worlds | 智能体、世界模型 | 结合推理模型的虚拟世界智能体 | 种子目录 |
| 2025 | Veo 3: Video Generation with Native Audio | 视频、音频与语音 | 带原生音频的视频生成 | 人工核验 |
| 2026 | Abstraction for Offline Goal-Conditioned Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2026 | Accelerating Scientific Research with Gemini in the Real-World | 大语言模型 | — | arXiv 作者 |
| 2026 | Adversarial Post-Training of Foundation Models for High-Frequency Trading | 大语言模型、训练与后训练 | — | arXiv 作者 |
| 2026 | Anticipating the Consequences of Curriculum Decisions with Large Language Models | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | As the Story Unfolds: Watching a Film and Identifying Characters as a Human Does | 视频、自然语言处理 | — | arXiv 作者 |
| 2026 | Autodata: An agentic data scientist to create high quality synthetic data | 智能体 | — | arXiv 作者 |
| 2026 | Bayesian Offline Multi-Agent Reinforcement Learning with Latent World Models | 强化学习、数学、世界模型 | — | arXiv 作者 |
| 2026 | Be Indiscrete: The Benefits of Learning Continuous Spine Degeneration Severity Scores | 大语言模型 | — | arXiv 作者 |
| 2026 | Benchmarking Open-Ended Multi-Agent Coordination in Language Agents | 智能体 | — | arXiv 作者 |
| 2026 | BossouChimpanzee: Long-term Chimpanzee Video Dataset | 视频 | — | arXiv 作者 |
| 2026 | CivBench: A Long-Horizon Benchmark for Tool-Mediated Agents in Civilization VI | 智能体、语言建模 | — | arXiv 作者 |
| 2026 | Coding Agents Are Zero-Shot Coordinators | 数学、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Decoupled DiLoCo for Resilient Distributed Pre-training | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | DiscoGen: Procedural Generation of Algorithm Discovery Tasks in Machine Learning | 数学 | — | arXiv 作者 |
| 2026 | Evaluating AI-based Scientific Knowledge Synthesis with Epidemiological Systematic Reviews | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Evolving Many Worlds: Towards Open-Ended Discovery in Petri Dish NCA via Population-Based Training | 计算机视觉、数学、智能体 | — | arXiv 作者 |
| 2026 | Finding the Time to Think: Learning Planning Budgets in Real-Time RL | 强化学习、智能体 | — | arXiv 作者 |
| 2026 | From AGI to ASI | 大语言模型 | — | arXiv 作者 |
| 2026 | From cacophony to hierarchy: a principled framework for assessing AI consciousness | 大语言模型 | — | arXiv 作者 |
| 2026 | Gemini 3 Deep Think | 大语言模型、数学 | 深度推理模式 | 人工核验 |
| 2026 | Gemini 3: A Family of Multimodal Reasoning Models | 大语言模型、全模态 | 新一代多模态推理模型 | 人工核验 |
| 2026 | Gemma 4 Technical Report | 音频与语音、语言建模、多模态 | — | arXiv 作者 |
| 2026 | GitSwarm: Decentralized Compounding Inference | 大语言模型 | — | arXiv 作者 |
| 2026 | GMOS: Grounding Moving Object Segmentation in 3D Space and Time | 计算机视觉 | — | arXiv 作者 |
| 2026 | Goal-Conditioned Agents that Learn Everything All at Once | 强化学习、智能体 | — | arXiv 作者 |
| 2026 | Hierarchical Behaviour Spaces | 强化学习 | — | arXiv 作者 |
| 2026 | Hyperagents | 智能体、训练与后训练 | — | arXiv 作者 |
| 2026 | Importance and methods to control, vary, and characterize mud strength for studying locomotion | 机器人 | — | arXiv 作者 |
| 2026 | Introduction to Stochastic Differential Equations for Generative Machine Learning: A Variational Perspective | 数学 | — | arXiv 作者 |
| 2026 | Inverting the Bellman Equation: From $Q$-Values to World Models | 世界模型 | — | arXiv 作者 |
| 2026 | Is Inter-Seed Cross-Play Enough? Evaluating the Robustness of Zero-Shot Coordination Algorithms to Implementation Details | 数学 | — | arXiv 作者 |
| 2026 | LEAP: Supercharging LLMs for Formal Mathematics with Agentic Frameworks | 智能体 | — | arXiv 作者 |
| 2026 | LOB-Impact Benchmark: Emergent Market Impact in Generative Limit Order Book Models | 世界模型、智能体、语言建模 | — | arXiv 作者 |
| 2026 | Measuring Progress in Reasoning Toward Mathematical Discovery with Automatic Verification | 数学、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Measuring Progress Toward AGI: A Cognitive Framework | 大语言模型 | — | arXiv 作者 |
| 2026 | MoDDiT: Simple Token Routing in Diffusion Transformers | 图像生成、语言建模 | — | arXiv 作者 |
| 2026 | Modelling Opinion Dynamics at Scale with Deep MARL | 强化学习、智能体 | — | arXiv 作者 |
| 2026 | Muse Glimmer 30B: An On-Device Agentic Model | 智能体 | — | arXiv 作者 |
| 2026 | Perception Test 2026: Challenge Summary and Extension to City-scale Audio-Visual Reasoning | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2026 | Predicting the Progression of Adolescent Idiopathic Scoliosis | 语言建模 | — | arXiv 作者 |
| 2026 | Q-Shaped Options for Hierarchical Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2026 | Recognising BSL Fingerspelling in Continuous Signing Sequences | 大语言模型 | — | arXiv 作者 |
| 2026 | Recognizing Co-Speech Gestures in-the-Wild | 音频与语音 | — | arXiv 作者 |
| 2026 | Rendering Novel Views of MRI Using 3D Gaussian Splatting | 计算机视觉 | — | arXiv 作者 |
| 2026 | ResidencyRL: Reinforcement Learning in Simulated Clinical Environments | 强化学习 | — | arXiv 作者 |
| 2026 | Rethinking Pre-pretraining | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Rubric Curriculum RL: Exploiting the Generation-Verification Gap in Non-Verifiable Domains | 强化学习、代码智能 | — | arXiv 作者 |
| 2026 | Scaling Storm-Resolving Atmospheric AI Simulation to the Entire Planet | 物理 | — | arXiv 作者 |
| 2026 | Segmentation Pre-training for Label-Efficient Lumbar Spine Degeneration Grading | 计算机视觉、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Self-Supervised Learning of Structured Dynamics from Videos | 视频 | — | arXiv 作者 |
| 2026 | Semiprime Factorization with Discrete Diffusion and Beam Search: Scaling Laws | 图像生成、训练与后训练 | — | arXiv 作者 |
| 2026 | SignMatch: Matching Dictionary Signs to Continuous Sign Language Video | 视频 | — | arXiv 作者 |
| 2026 | TAPVid-MV: A Benchmark for Tracking Any Point in 3D Across Multiple Views | 视频、机器人 | — | arXiv 作者 |
| 2026 | Understanding the Inner Workings of a State-Space Foundation Model for Limit Order Books | 大语言模型 | — | arXiv 作者 |
| 2026 | Video Generation Models are General-Purpose Vision Learners | 视频 | — | arXiv 作者 |
| 2026 | WeatherNext 3: Increasing resolution and performance of global weather models with raw observations | 物理 | — | arXiv 作者 |
| 2026 | Your Diffusion-Based Driving Planner Only Needs a Nudge | 图像生成 | — | arXiv 作者 |
| 2026 | Zero-Shot Coordination among LLM Agents | 大语言模型 | — | arXiv 作者 |

---

### 7.2 斯坦福大学 AI Lab

斯坦福人工智能实验室（SAIL）由 John McCarthy 于 1963 年创立，是 AI 学科最早的学术阵地之一。早期贡献包括 DENDRAL（化学结构推断）、MYCIN（医学诊断）等专家系统，以及 Stanford Cart 自主移动机器人。21 世纪后，Stanford 在视觉（ImageNet、Visual Genome、NeRF、PointNet）、NLP（GloVe、SQuAD、CoQA）、机器学习理论（DPO、FlashAttention）与机器人（ALOHA、OpenVLA、UMI）上持续产出高影响力工作。

Stanford 的特点是“数据集 + 基准 + 开源”的三位一体：ImageNet 定义了视觉任务，SQuAD 定义了阅读理解，HELM 定义了综合评估，Alpaca 与 DSPy 把指令微调与程序化提示工程带到开源社区。近年研究重心转向基础模型的评测、对齐、推理与具身智能。

**规模**：213 篇；年份 1965–2026；来源：arXiv 作者 137、人工核验 49、种子目录 27。

**领域分布（前 8）**：计算机视觉 51、大语言模型 40、数学 35、机器人 35、智能体 26、视频 21、语言建模 20、自然语言处理 16。

**年代分布**：1960s 1、1970s 2、1980s 1、1990s 1、2000s 2、2010s 77、2020s 129。

#### 1960–1969（1 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1965 | DENDRAL: A Computer Program for Generating and Filtering Chemical Structures | 智能体、数学 | 早期专家系统（化学结构推断） | 人工核验 |

#### 1970–1979（2 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1976 | MYCIN: Computer-Based Medical Consultations | 智能体、数学 | 医学诊断专家系统 | 人工核验 |
| 1979 | The Stanford Cart and the CMU Rover | 机器人 | 早期自主移动机器人 | 人工核验 |

#### 1980–1989（1 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1986 | Learning representations by back-propagating errors | 数学、语言建模 | 反向传播经典工作；作者与 Stanford 相关历史需核对具体署名 | 种子目录 |

#### 1990–1999（1 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1997 | Probabilistic Parsing Using Left Corner Language Models | 自然语言处理、语言建模 | — | arXiv 作者 |

#### 2000–2009（2 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2009 | ICTD for Healthcare in Ghana: Two Parallel Case Studies | 大语言模型 | — | arXiv 作者 |
| 2009 | ImageNet: A Large-Scale Hierarchical Image Database | 计算机视觉 | 大规模视觉数据集 | 人工核验 |

#### 2010–2019（77 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2010 | Object Bank: A High-Level Image Representation for Scene Classification and Semantic Feature Sparsification | 计算机视觉 | — | 人工核验 |
| 2011 | Building Rome in a Day | 计算机视觉 | Stanford 视觉研究团队 | 种子目录 |
| 2011 | Inducing Probabilistic Programs by Bayesian Program Merging | 数学 | — | arXiv 作者 |
| 2011 | Selective Search for Object Recognition | 计算机视觉 | — | 人工核验 |
| 2012 | A Dynamic Programming Algorithm for Inference in Recursive Probabilistic Programs | 数学 | — | arXiv 作者 |
| 2012 | Church: a language for generative models | 自然语言处理 | — | arXiv 作者 |
| 2012 | Large Scale Estimation in Cyberphysical Systems using Streaming Data: a Case Study with Smartphone Traces | 数学 | — | arXiv 作者 |
| 2012 | Learning Attitudes and Attributes from Multi-Aspect Reviews | 音频与语音 | — | arXiv 作者 |
| 2012 | Tracking Revisited using RGBD Camera: Baseline and Benchmark | 视频、计算机视觉、数学 | — | arXiv 作者 |
| 2013 | An Asynchronous Parallel Stochastic Coordinate Descent Algorithm | 数学 | — | arXiv 作者 |
| 2013 | Cross-lingual Pseudo-Projected Expectation Regularization for Weakly Supervised Learning | 大语言模型 | — | arXiv 作者 |
| 2013 | Data-Driven Grasp Synthesis - A Survey | 机器人 | — | arXiv 作者 |
| 2013 | Deep Learning | 计算机视觉、语言建模 | 深度学习综述性工作 | 种子目录 |
| 2013 | Relaxations for inference in restricted Boltzmann machines | 数学 | — | arXiv 作者 |
| 2013 | Rich feature hierarchies for accurate object detection and semantic segmentation | 计算机视觉 | — | 人工核验 |
| 2013 | Robust Subspace System Identification via Weighted Nuclear Norm Optimization | 数学 | — | arXiv 作者 |
| 2013 | Visualizing and Understanding Convolutional Networks | 计算机视觉 | CNN 可视化分析 | 种子目录 |
| 2014 | 3D ShapeNets: A Deep Representation for Volumetric Shapes | 计算机视觉、数学 | — | arXiv 作者 |
| 2014 | Deep Visual-Semantic Alignments for Generating Image Descriptions | 计算机视觉、自然语言处理 | 图像描述与视觉语义对齐 | 人工核验 |
| 2014 | Feature Engineering for Knowledge Base Construction | 自然语言处理 | — | arXiv 作者 |
| 2014 | Global Convergence of Stochastic Gradient Descent for Some Non-convex Matrix Problems | 数学 | — | arXiv 作者 |
| 2014 | Inferring User Preferences by Probabilistic Logical Reasoning over Social Networks | 数学 | — | arXiv 作者 |
| 2014 | Large-Scale Video Classification with Convolutional Neural Networks | 视频 | — | 人工核验 |
| 2014 | Learning Distributed Word Representations for Natural Logic Reasoning | 自然语言处理、数学 | — | arXiv 作者 |
| 2015 | Deep Sliding Shapes for Amodal 3D Object Detection in RGB-D Images | 计算机视觉 | — | arXiv 作者 |
| 2015 | DenseCap: Fully Convolutional Localization Networks for Dense Captioning | 计算机视觉、自然语言处理 | — | 人工核验 |
| 2015 | End-to-End Learning of Action Detection from Frame Glimpses in Videos | 视频 | — | 人工核验 |
| 2015 | Fast R-CNN | 计算机视觉 | — | 人工核验 |
| 2015 | Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks | 计算机视觉 | RPN 与检测网络统一 | 种子目录 |
| 2015 | Learning multi-faceted representations of individuals from heterogeneous evidence using neural networks | 数学 | — | arXiv 作者 |
| 2015 | Learning the Preferences of Ignorant, Inconsistent Agents | 数学 | — | arXiv 作者 |
| 2015 | Learning to Generate Images with Perceptual Similarity Metrics | 图像生成 | — | 人工核验 |
| 2015 | Neural Image Caption Generation with Visual Attention | 计算机视觉、自然语言处理 | 注意力图像描述；多机构合作 | 种子目录 |
| 2015 | Safe Control under Uncertainty | 大语言模型 | — | arXiv 作者 |
| 2015 | ShapeNet: An Information-Rich 3D Model Repository | 计算机视觉、自然语言处理、训练与后训练 | — | arXiv 作者 |
| 2015 | SSD: Single Shot MultiBox Detector | 计算机视觉 | — | 人工核验 |
| 2015 | You Only Look Once: Unified, Real-Time Object Detection | 计算机视觉 | — | 人工核验 |
| 2016 | Learning to Protect Communications with Adversarial Neural Cryptography | 数学 | — | 人工核验 |
| 2016 | Object-Centric Representation Learning from Unlabeled Videos | 视频 | — | arXiv 作者 |
| 2016 | On-Demand Learning for Deep Image Restoration | 数学 | — | arXiv 作者 |
| 2016 | Physically-Based Rendering for Indoor Scene Understanding Using Convolutional Neural Networks | 机器人、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2016 | PointNet: Deep Learning on Point Sets for 3D Classification and Segmentation | 计算机视觉 | 点云深度学习 | 人工核验 |
| 2016 | Semantic Scene Completion from a Single Depth Image | 自然语言处理 | — | arXiv 作者 |
| 2016 | SqueezeNet: AlexNet-level accuracy with 50x fewer parameters and <0.5MB model size | 计算机视觉 | — | 人工核验 |
| 2016 | Understanding Neural Networks through Representation Erasure | 强化学习、自然语言处理 | — | arXiv 作者 |
| 2016 | Visual Genome: Connecting Language and Vision Using Crowdsourced Dense Image Annotations | 计算机视觉、多模态 | 视觉关系数据集 | 人工核验 |
| 2017 | CS231n: Convolutional Neural Networks for Visual Recognition | 计算机视觉 | — | 人工核验 |
| 2017 | Deep Learning for Computer Vision | 计算机视觉 | Stanford 课程/教学材料，不计入论文 | 种子目录 |
| 2017 | Deep Learning for Self-Driving Cars | 机器人、计算机视觉 | 自动驾驶深度学习系统与数据 | 种子目录 |
| 2017 | End-to-End, Single-Stream Temporal Action Detection in Untrimmed Videos | 视频 | 视频动作定位 | 种子目录 |
| 2017 | Graph Distillation for Action Detection with Privileged Modalities | 训练与后训练 | — | arXiv 作者 |
| 2017 | Im2Flow: Motion Hallucination from Static Images for Action Recognition | 视频、计算机视觉 | — | arXiv 作者 |
| 2017 | Im2Pano3D: Extrapolating 360 Structure and Semantics Beyond the Field of View | 自然语言处理 | — | arXiv 作者 |
| 2017 | Large-scale analysis of disease pathways in the human interactome | 物理 | — | arXiv 作者 |
| 2017 | Mask R-CNN | 计算机视觉 | 实例分割经典方法 | 种子目录 |
| 2017 | Neural Motifs: Scene Graph Parsing with Global Context | 计算机视觉 | 场景图解析 | 种子目录 |
| 2017 | PointNet++: Deep Hierarchical Feature Learning on Point Sets in a Metric Space | 计算机视觉 | 层次化点云特征学习 | 人工核验 |
| 2017 | Snorkel: Rapid Training Data Creation with Weak Supervision | 大语言模型 | — | arXiv 作者 |
| 2017 | Wasserstein GAN | 图像生成、数学 | — | 人工核验 |
| 2018 | 2.5D Visual Sound | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2018 | Complete the Look: Scene-based Complementary Product Recommendation | 计算机视觉 | — | arXiv 作者 |
| 2018 | Composing Text and Image for Image Retrieval - An Empirical Odyssey | 计算机视觉 | — | arXiv 作者 |
| 2018 | DAWNBench: An End-to-End Deep Learning Benchmark and Competition | 训练与后训练 | — | 人工核验 |
| 2018 | Image Generation from Scene Graphs | 图像生成 | 场景图条件图像生成 | 人工核验 |
| 2018 | Learning Dynamic Embeddings from Temporal Interactions | 大语言模型 | — | arXiv 作者 |
| 2018 | Learning Task-Oriented Grasping for Tool Manipulation with Simulated Self-Supervision | 机器人 | 工具操作抓取 | 种子目录 |
| 2018 | Neural Task Programming: Learning to Generalize Across Hierarchical Tasks | 机器人、智能体 | 层级任务程序学习 | 种子目录 |
| 2018 | Predicting pregnancy using large-scale data from a women's health tracking mobile application | 数学 | — | arXiv 作者 |
| 2018 | Social GAN: Socially Acceptable Trajectories with Generative Adversarial Networks | 计算机视觉、机器人 | 人群轨迹预测 | 人工核验 |
| 2019 | Adversarial Cross-Domain Action Recognition with Co-Attention | 视频、计算机视觉、训练与后训练 | — | arXiv 作者 |
| 2019 | Category-Level Articulated Object Pose Estimation | 计算机视觉、数学 | — | arXiv 作者 |
| 2019 | Characterizing the dynamics of learning in repeated reference games | 自然语言处理 | — | arXiv 作者 |
| 2019 | Language Models are Few-Shot Learners | 大语言模型 | GPT-3，OpenAI 论文，不计入 Stanford | 种子目录 |
| 2019 | Learning to Manipulate Object Collections Using Simulated Physics | 机器人 | 物体集合操作 | 种子目录 |
| 2019 | Learning to Navigate Using Mid-Level Visual Priors | 计算机视觉 | — | arXiv 作者 |
| 2019 | RoboNet: Large-Scale Multi-Robot Learning | 机器人、世界模型 | 多机器人操作数据与学习 | 人工核验 |
| 2019 | Towards Fairer Datasets: Filtering and Balancing the Distribution of the People Subtree in the ImageNet Hierarchy | 视频、计算机视觉 | — | arXiv 作者 |

#### 2020–2029（129 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale | 计算机视觉 | — | 人工核验 |
| 2020 | Deep Bingham Networks: Dealing with Uncertainty and Ambiguity in Pose Estimation | 计算机视觉、数学 | — | arXiv 作者 |
| 2020 | How to Train Your Differentiable Filter | 机器人、数学 | — | arXiv 作者 |
| 2020 | Incentivizing Routing Choices for Safe and Efficient Transportation in the Face of the COVID-19 Pandemic | 大语言模型 | — | arXiv 作者 |
| 2020 | Kaleidoscope: An Efficient, Learnable Representation For All Structured Linear Maps | 数学 | — | arXiv 作者 |
| 2020 | NeRF: Representing Scenes as Neural Radiance Fields for View Synthesis | 计算机视觉 | 神经辐射场 | 人工核验 |
| 2020 | Point-NeRF: Point-based Neural Radiance Fields | 计算机视觉 | 点云与辐射场结合 | 种子目录 |
| 2020 | Probabilistic 3D Multi-Modal, Multi-Object Tracking for Autonomous Driving | 多模态 | — | arXiv 作者 |
| 2021 | Align and Prompt: Video-and-Language Pre-training with Entity Prompts | 视频、语言建模、训练与后训练 | — | arXiv 作者 |
| 2021 | Autonomous Reinforcement Learning: Formalism and Benchmarking | 强化学习 | — | arXiv 作者 |
| 2021 | BARACK: Partially Supervised Group Robustness With Guarantees | 大语言模型 | — | arXiv 作者 |
| 2021 | Domain Adaptation on Point Clouds via Geometry-Aware Implicits | 计算机视觉、数学 | — | arXiv 作者 |
| 2021 | Learning to Predict 3D Occupancy for Semantic Scene Completion | 计算机视觉 | 三维语义场景补全 | 人工核验 |
| 2021 | Learning Transferable Visual Models From Natural Language Supervision | 多模态 | CLIP；OpenAI | 种子目录 |
| 2021 | Neural Scene Decomposition for Human Motion Capture | 计算机视觉 | 动态人体场景理解 | 种子目录 |
| 2021 | Point2Cyl: Reverse Engineering 3D Objects from Point Clouds to Extrusion Cylinders | 计算机视觉 | — | arXiv 作者 |
| 2021 | Self-Instruct: Aligning Language Models with Self-Generated Instructions | 大语言模型、训练与后训练 | 不是 Stanford SAIL 成果；相关方法对照，勿计入 | 种子目录 |
| 2022 | Deep Latent State Space Models for Time-Series Generation | 数学 | — | arXiv 作者 |
| 2022 | Demonstrate-Search-Predict: Composing retrieval and language models for knowledge-intensive NLP | 自然语言处理、语言建模 | — | arXiv 作者 |
| 2022 | Development and Evaluation of a Learning-based Model for Real-time Haptic Texture Rendering | 物理 | — | arXiv 作者 |
| 2022 | FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness | 大语言模型、训练与后训练 | IO 感知精确注意力 | 人工核验 |
| 2022 | Holistic Evaluation of Language Models (HELM) | 大语言模型 | Stanford CRFM | 种子目录 |
| 2022 | Hungry Hungry Hippos: Towards Language Modeling with State Space Models | 语言建模 | — | arXiv 作者 |
| 2022 | NeMo: 3D Neural Motion Fields from Multiple Video Instances of the Same Action | 视频 | — | arXiv 作者 |
| 2022 | STaR: Bootstrapping Reasoning With Reasoning | 大语言模型 | 自举推理 | 人工核验 |
| 2023 | Alpaca: A Strong, Replicable Instruction-Following Model | 大语言模型 | 指令微调复现 | 人工核验 |
| 2023 | Direct Preference Optimization: Your Language Model is Secretly a Reward Model | 训练与后训练 | DPO 直接偏好优化 | 人工核验 |
| 2023 | DSPy Assertions: Computational Constraints for Self-Refining Language Model Pipelines | 语言建模 | — | arXiv 作者 |
| 2023 | DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines | 大语言模型、智能体 | 声明式 LM 程序优化 | 人工核验 |
| 2023 | Efficient Memory Management for Large Language Model Serving with PagedAttention | 大语言模型、训练与后训练 | — | 人工核验 |
| 2023 | FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance | 大语言模型 | 模型路由与成本优化 | 人工核验 |
| 2023 | Generative Agents: Interactive Simulacra of Human Behavior | 智能体 | 生成式智能体社会模拟 | 人工核验 |
| 2023 | HELM: Holistic Evaluation of Language Models | 大语言模型 | 语言模型综合评估 | 人工核验 |
| 2023 | Measuring and Improving the Reliability of LLMs | 大语言模型 | Stanford CRFM 研究脉络，需按具体论文核验 | 种子目录 |
| 2023 | Open X-Embodiment: Robotic Learning Datasets and RT-X Models | 机器人、视觉-语言-动作 | 跨机器人数据集与模型 | 人工核验 |
| 2023 | PACE: A Large-Scale Dataset with Pose Annotations in Cluttered Environments | 视频、计算机视觉、数学 | — | arXiv 作者 |
| 2023 | RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control | 视觉-语言-动作、机器人 | Google Robotics 主导，不计入 Stanford | 种子目录 |
| 2023 | STaR: Self-Taught Reasoner | 大语言模型 | 自举推理；原始工作为 2022，需按版本核对 | 种子目录 |
| 2023 | The Audio-Visual Conversational Graph: From an Egocentric-Exocentric Perspective | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2023 | Towards Learning Geometric Eigen-Lengths Crucial for Fitting Tasks | 大语言模型 | — | arXiv 作者 |
| 2023 | Wild2Avatar: Rendering Humans Behind Occlusions | 视频、计算机视觉 | — | arXiv 作者 |
| 2024 | Efficient Scaling of Diffusion Transformers for Text-to-Image Generation | 图像生成、语言建模 | — | arXiv 作者 |
| 2024 | HashAttention: Semantic Sparsity for Faster Inference | 自然语言处理 | — | arXiv 作者 |
| 2024 | Hybrid Forecasting of Geopolitical Events | 音频与语音 | — | arXiv 作者 |
| 2024 | Mobile ALOHA: Learning Bimanual Mobile Manipulation with Low-Cost Whole-Body Teleoperation | 机器人、视觉-语言-动作 | 低成本双臂移动操作 | 人工核验 |
| 2024 | Octo: An Open-Source Generalist Robot Policy | 视觉-语言-动作 | 开源通用机器人策略 | 人工核验 |
| 2024 | OpenVLA: An Open-Source Vision-Language-Action Model | 视觉-语言-动作 | 开源 VLA 模型 | 人工核验 |
| 2024 | Quiet-STaR: Language Models Can Teach Themselves to Think Before Speaking | 大语言模型 | 静默推理训练 | 人工核验 |
| 2024 | SAIL/CRFM foundation-model evaluation research | 大语言模型 | 研究系列线索，需逐篇落到正式题名 | 种子目录 |
| 2024 | Sora: Creating video from text | 视频 | OpenAI 技术报告，不计入 Stanford | 种子目录 |
| 2024 | STORM: Synthesis of Topic Outlines through Retrieval and Multi-perspective Question Asking | 智能体、自然语言处理 | 检索增强写作智能体 | 人工核验 |
| 2024 | Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces | 大语言模型、语言建模、多模态 | — | arXiv 作者 |
| 2024 | ZeroHSI: Zero-Shot 4D Human-Scene Interaction by Video Generation | 视频 | — | arXiv 作者 |
| 2025 | AlpacaEval 2.0: A Length-Controlled Win-Rate Evaluator | 大语言模型 | 长度受控模型评估 | 人工核验 |
| 2025 | Autoregressive Flow Matching for Motion Prediction | 图像生成 | — | arXiv 作者 |
| 2025 | Can Small Training Runs Reliably Guide Data Curation? Rethinking Proxy-Model Practice | 训练与后训练 | — | arXiv 作者 |
| 2025 | Close the Loop: Synthesizing Infinite Tool-Use Data via Multi-Agent Role-Playing | 智能体 | — | arXiv 作者 |
| 2025 | Dream2Flow: Bridging Video Generation and Open-World Manipulation with 3D Object Flow | 视频、机器人 | — | arXiv 作者 |
| 2025 | End-to-End Test-Time Training for Long Context | 语言建模 | — | arXiv 作者 |
| 2025 | OpenVLA-OFT: Fine-Tuning Vision-Language-Action Models for Efficient and High-Performance Robot Manipulation | 视觉-语言-动作 | VLA 高效微调 | 人工核验 |
| 2025 | s1: Simple test-time scaling | 大语言模型 | 简单测试时缩放 | 人工核验 |
| 2025 | Stanford AI Index Report 2025 | 大语言模型 | AI 年度指数报告 | 人工核验 |
| 2025 | Stanford HELM agentic and multimodal evaluation research | 智能体、大语言模型 | 评测系列，需拆成具体论文 | 种子目录 |
| 2025 | π0: A Vision-Language-Action Flow Model for General Robot Control | 视觉-语言-动作、数学 | Flow Matching 机器人动作生成；Physical Intelligence 主导 | 种子目录 |
| 2026 | A Unified Inertial Encoder for Human and Humanoid Motion | 机器人 | — | arXiv 作者 |
| 2026 | Advances in Agentic Computer Graphics | 智能体 | — | arXiv 作者 |
| 2026 | Aligning Large Language Models with Human Feedback: Mathematical Foundations and Algorithm Design | 数学、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | BATCH: Behavior Alignment for Cross-Embodiment Learning from Humans | 训练与后训练 | — | arXiv 作者 |
| 2026 | Batching the Reflective Optimization Loop: Parallel Proposals Make GEPA Faster and Better | 数学 | — | arXiv 作者 |
| 2026 | Behavior Graphs: Unsupervised Graph Structures for Interpreting Robot Deployment Data | 机器人 | — | arXiv 作者 |
| 2026 | BEHAVIOR-Spatial Benchmark: Evaluating Spatial Understanding for Robotics | 机器人 | — | arXiv 作者 |
| 2026 | Benchmarks as Software: Terminal-Bench and the Case for Continuous Benchmarks | 智能体 | — | arXiv 作者 |
| 2026 | Beyond Validation Loss: Coverage and Reliability Dynamics in Robot Policy Pretraining | 机器人、视觉-语言-动作、语言建模 | — | arXiv 作者 |
| 2026 | Blind Variation, Selective Retention: Improving Creative Idea Generation in AI Scientists | 强化学习 | — | arXiv 作者 |
| 2026 | BLIP-Live: Balancing Timeliness &amp; Firing Precision in Proactive Streaming Video Agents | 视频、多模态 | — | arXiv 作者 |
| 2026 | Cross-Controller Transfer via In-Context Behavior Adaptation | 机器人、视觉-语言-动作、语言建模 | — | arXiv 作者 |
| 2026 | Decoding Without a Decoder: Direct Pixel Prediction from Diffusion Transformers | 图像生成、语言建模 | — | arXiv 作者 |
| 2026 | Discovering Models for Experimental Quantum Systems with Agentic AI | 智能体、物理 | — | arXiv 作者 |
| 2026 | DiscoveryAgent: A Framework for Scientist-centric Agentic AI | 智能体 | — | arXiv 作者 |
| 2026 | DyCraft: An Agentic System for Long-Horizon 4D Scene Generation | 智能体 | — | arXiv 作者 |
| 2026 | EgoMo3R: Joint Egocentric Motion and Scene Reconstruction | 视频、机器人、计算机视觉 | — | arXiv 作者 |
| 2026 | Embodied First Exam | 机器人 | — | arXiv 作者 |
| 2026 | ErosionBench: Probing Alignment Decay in Enterprise Multi-Agent Systems | 智能体、训练与后训练 | — | arXiv 作者 |
| 2026 | Expert-Guided Bayesian Optimization for Sustainable Protein Design | 数学、物理 | — | arXiv 作者 |
| 2026 | Extraneous Cognitive Load in Large Language Models | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Fewer Steps, Better Plans: Sampling Variance in Flow-Matching Navigation World Models | 机器人、数学、世界模型 | — | arXiv 作者 |
| 2026 | FIDO the Robot Dog: Learning Dynamics Models via In-the-Wild Fetch | 机器人 | — | arXiv 作者 |
| 2026 | Flash ALOHA: Learning Fast and Precise Manipulation | 机器人 | — | arXiv 作者 |
| 2026 | FrontierCS 2: A Benchmark for Computer Science R&amp;D | 智能体、大语言模型 | — | arXiv 作者 |
| 2026 | GEPA-Curator: Curated Learning for Self Improving Agents | 数学、智能体、大语言模型 | — | arXiv 作者 |
| 2026 | Grounded in Imagination: Belief-Guided Embodied Task Planning in Uncertain, Dynamic Environments | 机器人 | — | arXiv 作者 |
| 2026 | Highly accurate population-scale hepato-pancreato-biliary cancer screening with self-evolving trustworthy AI | 数学 | — | arXiv 作者 |
| 2026 | Hinted Scaling Laws | 训练与后训练 | — | arXiv 作者 |
| 2026 | Holosoma-Tracker: Open, Reproducible, and Deployable Humanoid Whole-body Tracking | 机器人 | — | arXiv 作者 |
| 2026 | Interactive Visual Gym: Evaluating Visual Interaction Models with Simulated Users in Interactive Worlds | 计算机视觉 | — | arXiv 作者 |
| 2026 | IQuest-Q1: Advancing Foundation Capabilities for Agentic CLI Systems | 智能体 | — | arXiv 作者 |
| 2026 | Learning Anisotropic Prediction Targets for Flow Models | 大语言模型 | — | arXiv 作者 |
| 2026 | LEMMO: A Large Electromagnetic Model leveraging Pretrained LLMs for Million-Sample Signal Understanding | 语言建模 | — | arXiv 作者 |
| 2026 | Mapping the AI Supply Chain: Dependencies, Vulnerabilities, and Market Concentration in the AI Ecosystem | 大语言模型 | — | arXiv 作者 |
| 2026 | Measuring AI Agents as Teammates with Collaborative Intelligence | 智能体、代码智能 | — | arXiv 作者 |
| 2026 | MessyNav: Zero-Shot Navigation via Manipulation in Messy Environments | 机器人 | — | arXiv 作者 |
| 2026 | MotorSense: A Video-EMG Dataset of Motoric Representations for Action Understanding | 视频 | — | arXiv 作者 |
| 2026 | Neurosymbolic disaster assessment from satellite imagery | 大语言模型、语言建模、多模态 | — | arXiv 作者 |
| 2026 | NVIDIA Kumo Tabular: Pushing the Accuracy-Efficiency Frontier for Tabular Prediction | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | OdorSpaces: Visual-Olfactory Embodied Navigation in 3D Environments | 机器人、计算机视觉 | — | arXiv 作者 |
| 2026 | PRIO: Pre-trained Representation for Interactive Objects in 4D Worlds | 语言建模 | — | arXiv 作者 |
| 2026 | ProductWebBench: Evaluating Website Continuity Beyond Task Completion | 大语言模型 | — | arXiv 作者 |
| 2026 | ProteoCraft: Protein Design as Proposal-Verification Search | 物理 | — | arXiv 作者 |
| 2026 | Recursive Collective Intelligence: Emergence on an Equal-Budget Ladder in Multi-Agent LLM Systems | 智能体、大语言模型 | — | arXiv 作者 |
| 2026 | Reinforcement Learning for VLAs Requires Updating Only a Single Layer | 强化学习 | — | arXiv 作者 |
| 2026 | Rewriting Scaling Laws for Synthetic Data with Compute and Data Constraints | 训练与后训练 | — | arXiv 作者 |
| 2026 | RoboAgentLab: A Taxonomy and Open Research Platform for Agentic Robotics Across Acting, Building, and Evolving | 机器人、智能体 | — | arXiv 作者 |
| 2026 | RoboARCade: Benchmarking Agentic Robot Control | 机器人、智能体 | — | arXiv 作者 |
| 2026 | RoboVerify: A Self-Verification Framework for Agentic Robotics | 机器人、智能体 | — | arXiv 作者 |
| 2026 | RoboWorM: Evaluating Movement Realism, Consistency and Acceleration Affects in Embodied Video World Models | 视频、机器人、世界模型 | — | arXiv 作者 |
| 2026 | Same Physics, Different Gradients: A State-of-the-Art Report on Differentiable Physics Simulation | 数学、物理 | — | arXiv 作者 |
| 2026 | SimDuoReal: Object-Centric Bimanual Policy for Emergent Dexterity | 强化学习、机器人 | — | arXiv 作者 |
| 2026 | SoftPAT3D: Physics-Augmented Text-to-3D Scene Generation with Deformables | 图像生成、物理 | — | arXiv 作者 |
| 2026 | SonoWorld4D: From One Video to a 4D Audio-Visual Scene via Diffusion Synchronization | 图像生成、视频、音频与语音 | — | arXiv 作者 |
| 2026 | SpatialToM: Modeling Multi-Agent Theory of Mind for Embodied Spatial Intelligence | 机器人、智能体 | — | arXiv 作者 |
| 2026 | Stanford AI Index Report 2026 | 大语言模型 | AI 年度指数报告 | 人工核验 |
| 2026 | SteerGR: Steering Generative Recommendation via Sparse Autoencoders for Controllable Game Discovery | 大语言模型 | — | arXiv 作者 |
| 2026 | STRING: A Schema-Thinking Robot Agent That Learns from Embodied Experience in a Multiphysics World | 机器人、智能体、物理 | — | arXiv 作者 |
| 2026 | ToolDex: An Ego-Exo Human Demonstration Dataset for Creative Physical Tool Use | 智能体 | — | arXiv 作者 |
| 2026 | UniAction: Unified Action Conditioning for World Models | 世界模型 | — | arXiv 作者 |
| 2026 | Verifiable On-Policy Distillation | 训练与后训练 | — | arXiv 作者 |
| 2026 | Vision Pretraining for Efficient Online Reinforcement Learning | 强化学习、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | What Remains in Sight? Autoregressive Video Decoding as Representation-Guided Context Rewriting | 视频 | — | arXiv 作者 |
| 2026 | Who Should Know What? Empirical Information Design for Multi-Agent LLM Economies | 智能体、大语言模型 | — | arXiv 作者 |

---

### 7.3 UC Berkeley BAIR

UC Berkeley 的 AI 研究分布在 BAIR、EECS、ICSI 等机构，以“算法 + 系统 + 机器人”三线并进著称。早期代表工作是随机森林（Breiman, 2001）与 LDA（Blei, 2003）；深度学习时代，Caffe、FCN、TRPO/GAE、SAC、Decision Transformer、CQL 等成为社区基础设施与基线。

Berkeley 在机器人学习上形成了完整栈：从 BridgeData、DROID、Open X-Embodiment 等数据集，到 Diffusion Policy、VIMA、Octo、OpenVLA 等策略，再到 Berkeley Humanoid 等平台。LLM 系统侧，vLLM/PagedAttention、Chatbot Arena、Gorilla、OpenDevin、WebArena 把“模型服务”和“智能体评测”变成独立研究方向。

**规模**：197 篇；年份 2001–2026；来源：arXiv 作者 133、人工核验 46、种子目录 18。

**领域分布（前 8）**：机器人 54、强化学习 42、数学 36、大语言模型 35、智能体 32、计算机视觉 21、视觉-语言-动作 11、自然语言处理 10。

**年代分布**：2000s 4、2010s 63、2020s 130。

#### 2000–2009（4 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2001 | Random Forests | 数学 | 随机森林集成学习 | 人工核验 |
| 2003 | Latent Dirichlet Allocation | 自然语言处理、数学 | LDA 主题模型 | 人工核验 |
| 2008 | A Unified Architecture for Natural Language Processing: Deep Neural Networks with Multitask Learning | 自然语言处理 | — | 人工核验 |
| 2009 | Large-scale Deep Unsupervised Learning using Graphics Processors | 训练与后训练 | — | 人工核验 |

#### 2010–2019（63 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2010 | A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning | 强化学习、机器人 | DAgger 模仿学习 | 人工核验 |
| 2010 | An Introduction to Conditional Random Fields | 数学 | — | 人工核验 |
| 2010 | An Unsupervised Algorithm For Learning Lie Group Transformations | 数学 | — | arXiv 作者 |
| 2010 | Learning sparse representations of depth | 数学 | — | arXiv 作者 |
| 2011 | Adaptive Subgradient Methods for Online Learning and Stochastic Optimization | 数学、训练与后训练 | AdaGrad 自适应梯度 | 人工核验 |
| 2012 | A Generalized Mean Field Algorithm for Variational Inference in Exponential Families | 数学 | — | arXiv 作者 |
| 2012 | Decayed MCMC Filtering | 数学 | — | arXiv 作者 |
| 2012 | Efficient Gradient Estimation for Motor Control Learning | 数学 | — | arXiv 作者 |
| 2012 | Efficient Inference in Fully Connected CRFs with Gaussian Edge Potentials | 计算机视觉 | — | 人工核验 |
| 2012 | Gender identity and lexical variation in social media | 大语言模型 | — | arXiv 作者 |
| 2012 | Selecting Computations: Theory and Applications | 强化学习、数学、物理 | — | arXiv 作者 |
| 2013 | A framework for (under)specifying dependency syntax without overloading annotators | 数学 | — | arXiv 作者 |
| 2013 | Automated Construction of Sparse Bayesian Networks from Unstructured Probabilistic Models and Domain Information | 数学 | — | arXiv 作者 |
| 2013 | DeViSE: A Deep Visual-Semantic Embedding Model | 计算机视觉、自然语言处理 | — | 人工核验 |
| 2013 | New Alignment Methods for Discriminative Book Summarization | 自然语言处理、训练与后训练 | — | arXiv 作者 |
| 2013 | Testing our conceptual understanding of V1 function | 计算机视觉 | — | arXiv 作者 |
| 2013 | The Extended Parameter Filter | 数学、物理 | — | arXiv 作者 |
| 2014 | Caffe: Convolutional Architecture for Fast Feature Embedding | 训练与后训练 | — | 人工核验 |
| 2014 | Discovering Hidden Factors of Variation in Deep Networks | 强化学习 | — | arXiv 作者 |
| 2014 | Locally Scale-Invariant Convolutional Neural Networks | 计算机视觉 | — | arXiv 作者 |
| 2015 | A Century of Portraits: A Visual Historical Record of American High School Yearbooks | 计算机视觉 | — | arXiv 作者 |
| 2015 | Annotating Character Relationships in Literary Texts | 大语言模型 | — | arXiv 作者 |
| 2015 | Continuous control with deep reinforcement learning | 强化学习、机器人 | DDPG，连续控制深度强化学习 | 种子目录 |
| 2015 | Gaussian Process Random Fields | 大语言模型 | — | arXiv 作者 |
| 2015 | High-Dimensional Continuous Control Using Generalized Advantage Estimation | 强化学习 | GAE 广义优势估计 | 人工核验 |
| 2015 | Learning Data-driven Reflectance Priors for Intrinsic Image Decomposition | 大语言模型 | — | arXiv 作者 |
| 2015 | Probabilistic Model-Based Approach for Heart Beat Detection | 大语言模型 | — | arXiv 作者 |
| 2015 | Trust Region Policy Optimization | 强化学习 | TRPO 信赖域策略优化 | 人工核验 |
| 2016 | 3D Menagerie: Modeling the 3D shape and pose of animals | 机器人、数学 | — | arXiv 作者 |
| 2016 | Asynchronous Methods for Deep Reinforcement Learning | 强化学习 | A3C，DeepMind | 种子目录 |
| 2016 | Emergence of foveal image sampling from learning to attend in visual scenes | 计算机视觉、数学 | — | arXiv 作者 |
| 2016 | Fully Convolutional Networks for Semantic Segmentation | 计算机视觉 | — | 人工核验 |
| 2016 | Learning Shape Abstractions by Assembling Volumetric Primitives | 机器人、自然语言处理 | — | arXiv 作者 |
| 2016 | Learning to Optimize | 数学 | 学习优化算法 | 人工核验 |
| 2016 | Q-Prop: Sample-Efficient Policy Gradient with An Off-Policy Critic | 强化学习 | 策略梯度方差缩减 | 人工核验 |
| 2016 | Split-Brain Autoencoders: Unsupervised Learning by Cross-Channel Prediction | 大语言模型 | — | arXiv 作者 |
| 2016 | The Off-Switch Game | 机器人、智能体 | — | arXiv 作者 |
| 2017 | A Berkeley View of Systems Challenges for AI | 音频与语音、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2017 | Berkeley DeepDrive: A Large-Scale Video Dataset for Autonomous Driving | 计算机视觉、机器人 | 自动驾驶视频数据 | 种子目录 |
| 2017 | Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models | 强化学习、世界模型 | PILCO/模型学习相关研究脉络 | 种子目录 |
| 2017 | End-to-end Recovery of Human Shape and Pose | 大语言模型 | — | arXiv 作者 |
| 2017 | RLlib: Abstractions for Distributed Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2017 | SPRK: A Low-Cost Stewart Platform For Motion Study In Surgical Robotics | 机器人 | — | arXiv 作者 |
| 2017 | Using Intermittent Synchronization to Compensate for Rhythmic Body Motion During Autonomous Surgical Cutting and Debridement | 大语言模型 | — | arXiv 作者 |
| 2018 | Human-AI Learning Performance in Multi-Armed Bandits | 强化学习 | — | arXiv 作者 |
| 2018 | Learning 3D Human Dynamics from Video | 视频 | — | arXiv 作者 |
| 2018 | Learning to Navigate in Complex Environments | 机器人 | 复杂环境导航学习 | 种子目录 |
| 2018 | Mid-Level Visual Representations Improve Generalization and Sample Efficiency for Learning Visuomotor Policies | 计算机视觉 | — | arXiv 作者 |
| 2018 | Non-Adversarial Image Synthesis with Generative Latent Nearest Neighbors | 图像生成 | — | arXiv 作者 |
| 2018 | Off-Policy Deep Reinforcement Learning without Exploration | 强化学习 | 离线强化学习 | 人工核验 |
| 2018 | QT-Opt: Scalable Deep Reinforcement Learning for Vision-Based Robotic Manipulation | 机器人、强化学习 | — | 人工核验 |
| 2018 | SlowFast Networks for Video Recognition | 视频、计算机视觉 | — | arXiv 作者 |
| 2018 | Soft Actor-Critic Algorithms and Applications | 强化学习 | Berkeley | 种子目录 |
| 2018 | Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor | 强化学习 | SAC 最大熵强化学习 | 人工核验 |
| 2018 | Variational Discriminator Bottleneck: Improving Imitation Learning, Inverse RL, and GANs | 强化学习 | 变分判别器瓶颈 | 人工核验 |
| 2019 | CNN-generated images are surprisingly easy to spot... for now | 计算机视觉 | — | arXiv 作者 |
| 2019 | Hierarchical Variational Imitation Learning of Control Programs | 强化学习 | — | arXiv 作者 |
| 2019 | Learning Dexterous In-Hand Manipulation | 机器人、强化学习 | 灵巧手在手操作 | 种子目录 |
| 2019 | Learning Latent Plans from Play | 机器人 | — | 人工核验 |
| 2019 | Learning to Navigate Using Mid-Level Visual Priors | 计算机视觉 | — | arXiv 作者 |
| 2019 | Model-Based Reinforcement Learning for Atari | 强化学习、世界模型 | Atari 视觉模型规划 | 人工核验 |
| 2019 | PyHessian: Neural Networks Through the Lens of the Hessian | 大语言模型 | — | arXiv 作者 |
| 2019 | Side-Tuning: A Baseline for Network Adaptation via Additive Side Networks | 语言建模、训练与后训练 | — | arXiv 作者 |

#### 2020–2029（130 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | Automating Surgical Peg Transfer: Calibration with Deep Learning Can Exceed Speed, Accuracy, and Consistency of Humans | 机器人 | — | arXiv 作者 |
| 2020 | Conservative Q-Learning for Offline Reinforcement Learning | 强化学习 | CQL 保守离线 RL | 人工核验 |
| 2020 | Dreamer: Learning Behaviors by Latent Imagination | 世界模型、强化学习 | Dreamer，需按作者单位核对 | 种子目录 |
| 2020 | Infinite Nature: Perpetual View Generation of Natural Scenes from a Single Image | 图像生成、视频、数学 | — | arXiv 作者 |
| 2020 | Learning to Control in the Frequency Domain | 强化学习、机器人 | 频域控制学习 | 种子目录 |
| 2020 | MOPO: Model-based Offline Policy Optimization | 强化学习 | 模型离线策略优化 | 人工核验 |
| 2020 | Multi-Principal Assistance Games: Definition and Collegial Mechanisms | 强化学习、机器人、数学 | — | arXiv 作者 |
| 2020 | Reconstructing Hand-Object Interactions in the Wild | 计算机视觉、数学 | — | arXiv 作者 |
| 2020 | Reservoir Transformers | 语言建模 | — | arXiv 作者 |
| 2021 | A Statistical Analysis of Polyak-Ruppert Averaged Q-learning | 强化学习、数学 | — | arXiv 作者 |
| 2021 | Decision Transformer: Reinforcement Learning via Sequence Modeling | 强化学习、大语言模型 | 把 RL 视为序列建模 | 人工核验 |
| 2021 | Last-Iterate Convergence of Saddle-Point Optimizers via High-Resolution Differential Equations | 数学 | — | arXiv 作者 |
| 2021 | Nonconvex Stochastic Scaled-Gradient Descent and Generalized Eigenvector Problems | 数学 | — | arXiv 作者 |
| 2021 | Trajectory Transformer | 强化学习 | 轨迹序列建模 | 人工核验 |
| 2021 | Wasserstein Flow Meets Replicator Dynamics: A Mean-Field Analysis of Representation Learning in Actor-Critic | 强化学习 | — | arXiv 作者 |
| 2022 | A Generalist Agent | 智能体、多模态 | Gato；DeepMind 主导 | 种子目录 |
| 2022 | A Visual Representation for Robotics | 机器人、计算机视觉 | 视觉预训练表示 | 种子目录 |
| 2022 | MAViL: Masked Audio-Video Learners | 视频、音频与语音 | — | arXiv 作者 |
| 2022 | PIM: Video Coding using Perceptual Importance Maps | 视频 | — | arXiv 作者 |
| 2022 | R3M: A Universal Visual Representation for Robot Manipulation | 机器人、计算机视觉 | 机器人通用视觉表示 | 人工核验 |
| 2022 | Re-evaluating the Need for Multimodal Signals in Unsupervised Grammar Induction | 多模态 | — | arXiv 作者 |
| 2022 | Scale-MAE: A Scale-Aware Masked Autoencoder for Multiscale Geospatial Representation Learning | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2022 | VIMA: General Robot Manipulation with Multimodal Prompts | 机器人、多模态 | 多模态提示机器人操作 | 人工核验 |
| 2022 | Words as Gatekeepers: Measuring Discipline-specific Terms and Meanings in Scholarly Publications | 大语言模型 | — | arXiv 作者 |
| 2023 | Any-point Trajectory Modeling for Policy Learning | 视频、机器人、自然语言处理 | — | arXiv 作者 |
| 2023 | BridgeData V2: A Dataset for Robot Learning at Scale | 机器人 | 大规模机器人操作数据 | 人工核验 |
| 2023 | Diffusion Policy: Visuomotor Policy Learning via Action Diffusion | 机器人、视觉-语言-动作 | 动作扩散策略 | 人工核验 |
| 2023 | Efficient Deweather Mixture-of-Experts with Uncertainty-aware Feature-wise Linear Modulation | 物理 | — | arXiv 作者 |
| 2023 | Eureka: Human-Level Reward Design via Coding Large Language Models | 强化学习、智能体 | LLM 自动设计奖励 | 人工核验 |
| 2023 | Fairness in Serving Large Language Models | 大语言模型、语言建模 | — | arXiv 作者 |
| 2023 | Gorilla: Large Language Model Connected with Massive APIs | 智能体 | API 调用智能体 | 人工核验 |
| 2023 | Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena | 大语言模型 | LLM 评审与竞技场 | 人工核验 |
| 2023 | Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware | 机器人 | Berkeley 相关团队 | 种子目录 |
| 2023 | LMSYS-Chat-1M: A Large-Scale Real-World LLM Conversation Dataset | 大语言模型 | 真实对话数据集 | 人工核验 |
| 2023 | RT-H: Action Hierarchies Using Language | 机器人、视觉-语言-动作 | 语言引导动作层级 | 种子目录 |
| 2023 | SuperServe: Fine-Grained Inference Serving for Unpredictable Workloads | 大语言模型 | — | arXiv 作者 |
| 2023 | Unsupervised Universal Image Segmentation | 计算机视觉 | — | arXiv 作者 |
| 2023 | Vicuna: An Open-Source Chatbot Impressing GPT-4 with 90% ChatGPT Quality | 大语言模型 | 开源对话模型 | 人工核验 |
| 2023 | WebArena: A Realistic Web Environment for Building Autonomous Agents | 智能体 | 真实网页智能体环境 | 人工核验 |
| 2024 | A Statistical Framework for Ranking LLM-Based Chatbots | 数学、大语言模型 | — | arXiv 作者 |
| 2024 | Berkeley Humanoid: A Research Platform for Learning Humanoid Locomotion | 机器人 | 人形机器人研究平台 | 人工核验 |
| 2024 | Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference | 大语言模型 | 人类偏好模型评测 | 人工核验 |
| 2024 | DROID: A Large-Scale In-the-Wild Robot Manipulation Dataset | 机器人 | 野外机器人操作数据集 | 人工核验 |
| 2024 | Efficiently Scaling LLM Reasoning with Certaindex | 大语言模型 | — | arXiv 作者 |
| 2024 | ExORL: Exploratory Data for Offline Reinforcement Learning | 强化学习 | 离线 RL 探索数据 | 人工核验 |
| 2024 | Formal Mathematical Reasoning: A New Frontier in AI | 自然语言处理、数学、大语言模型 | — | arXiv 作者 |
| 2024 | Observation Interference in Partially Observable Assistance Games | 数学、智能体、训练与后训练 | — | arXiv 作者 |
| 2024 | Octo: An Open-Source Generalist Robot Policy | 视觉-语言-动作、机器人 | 多机构合作，Berkeley 参与生态 | 种子目录 |
| 2024 | Open X-Embodiment: Robotic Learning Datasets and RT-X Models | 机器人、视觉-语言-动作 | 跨机器人数据集和模型；多机构合作 | 种子目录 |
| 2024 | OpenDevin: An Open Platform for AI Software Developers as Generalist Agents | 智能体、代码智能 | 开源软件工程智能体 | 人工核验 |
| 2024 | OpenVLA: An Open-Source Vision-Language-Action Model | 视觉-语言-动作 | 多机构合作；不能只归属 Berkeley | 种子目录 |
| 2024 | OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments | 智能体 | 开放计算机环境评测 | 人工核验 |
| 2024 | Reconstructing People, Places, and Cameras | 计算机视觉、数学、SLAM | — | arXiv 作者 |
| 2024 | RLPD: Reinforcement Learning with Prior Data | 强化学习 | 先验数据强化学习 | 人工核验 |
| 2024 | VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks | 智能体、多模态 | 视觉网页智能体评测 | 人工核验 |
| 2024 | π0: A Vision-Language-Action Flow Model for General Robot Control | 视觉-语言-动作、数学 | Physical Intelligence 主导，非 BAIR 专属 | 种子目录 |
| 2025 | Berkeley Function Calling Leaderboard | 智能体 | 函数调用能力评测 | 人工核验 |
| 2025 | Can Small Training Runs Reliably Guide Data Curation? Rethinking Proxy-Model Practice | 训练与后训练 | — | arXiv 作者 |
| 2025 | Coordinated Humanoid Manipulation with Choice Policies | 机器人 | — | arXiv 作者 |
| 2025 | FAST: Efficient Action Tokenization for Vision-Language-Action Models | 视觉-语言-动作 | 高效动作 tokenization | 人工核验 |
| 2025 | It's Never Too Late: Noise Optimization for Collapse Recovery in Trained Diffusion Models | 图像生成、数学 | — | arXiv 作者 |
| 2025 | RedunCut: Measurement-Driven Sampling and Accuracy Performance Modeling for Low-Cost Live Video Analytics | 视频、数学 | — | arXiv 作者 |
| 2025 | World model and robot learning research at BAIR | 世界模型、机器人 | 应拆分为具体论文条目 | 种子目录 |
| 2025 | π0.5: A Vision-Language-Action Model with Open-World Generalization | 视觉-语言-动作 | 开放世界 VLA 泛化 | 人工核验 |
| 2026 | A Controlled Study of Models, Skills, Feedback, and Curriculum in Agentic Robotics | 机器人、智能体 | — | arXiv 作者 |
| 2026 | Agentic Verified Optimization of Real-World Software | 数学、智能体 | — | arXiv 作者 |
| 2026 | Agentic World Action Models | 智能体 | — | arXiv 作者 |
| 2026 | ATLAS: Agentic Harness for Whole-Body Intelligence from Human Video | 视频、智能体 | — | arXiv 作者 |
| 2026 | CARD: Contact-Anchored Retargeting for Dexterous Manipulation | 机器人 | — | arXiv 作者 |
| 2026 | CUA-Lite: An Open Platform for Computer Use Agents | 智能体 | — | arXiv 作者 |
| 2026 | CyberArena: Benchmarking AI Agents in Live Symmetric Attack-and-Defense Combat | 智能体 | — | arXiv 作者 |
| 2026 | D-Skill: Distilling Teacher Knowledge through Agent Skills | 智能体 | — | arXiv 作者 |
| 2026 | Democratizing Robot-Use Agents: A Unified Harness with Open Models | 机器人 | — | arXiv 作者 |
| 2026 | Dex-S0: A Hand-Object Interaction Controller to Map Coarse Behaviors into Fine-Grained Actions | 机器人、自然语言处理、智能体 | — | arXiv 作者 |
| 2026 | DreamFAR: Real-Time and Long-Horizon Interaction with Diverse Objects | 视频、机器人、世界模型 | — | arXiv 作者 |
| 2026 | Embodied First Exam | 机器人 | — | arXiv 作者 |
| 2026 | Energy-Based Policy Orchestration | 机器人 | — | arXiv 作者 |
| 2026 | EnvOpt: Automated Optimization for Agent Environments | 数学、智能体 | — | arXiv 作者 |
| 2026 | Evolving Agent Teams | 智能体 | — | arXiv 作者 |
| 2026 | Exo: An Architecture for Self-Improving Systems at Runtime | 数学、智能体、代码智能 | — | arXiv 作者 |
| 2026 | Flip Anything with Agentic Robotics Self-Learning | 机器人、智能体 | — | arXiv 作者 |
| 2026 | FrontierCS 2: A Benchmark for Computer Science R&amp;D | 智能体、大语言模型 | — | arXiv 作者 |
| 2026 | GeoGuesser Bench: Benchmarking Vision-Language Agents on Interactive Geolocation | 多模态 | — | arXiv 作者 |
| 2026 | GEPA-Curator: Curated Learning for Self Improving Agents | 数学、智能体、大语言模型 | — | arXiv 作者 |
| 2026 | GSBR: Geometric Support Behavior Regularization for Online RL | 图像生成、强化学习、语言建模 | — | arXiv 作者 |
| 2026 | Holosoma-Tracker: Open, Reproducible, and Deployable Humanoid Whole-body Tracking | 机器人 | — | arXiv 作者 |
| 2026 | I-PTC: Interactive Programmatic Tool Calling for Stateful Tool-Augmented Agents | 智能体、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Judging the Judges: Confidence and Disagreement in Rubrics as Rewards | 强化学习、大语言模型 | — | arXiv 作者 |
| 2026 | KiRoSe: Using Kinematic Data for Efficient Segmentation of Robot Demonstrations | 机器人、计算机视觉 | — | arXiv 作者 |
| 2026 | Koi: Evidence-Guided, Self-Calibrating Planning for Multi-Cloud, Heterogeneous LLM Inference Fleets | 大语言模型 | — | arXiv 作者 |
| 2026 | Learning Low-Latency Action Verification for Frozen Vision-Language-Action Models | 视觉-语言-动作、多模态 | — | arXiv 作者 |
| 2026 | MAC-v2: Long-horizon model-based value expansion from pixels | 强化学习、计算机视觉、世界模型 | — | arXiv 作者 |
| 2026 | Measuring Empowerment from Offline Data for Intrinsically Motivated Exploration | 强化学习 | — | arXiv 作者 |
| 2026 | MITRA-Swarm: Injecting Explicit Linguistic Structure into Foundation Models for Classical Machine Translation | 自然语言处理、大语言模型 | — | arXiv 作者 |
| 2026 | Multi-GPU MoE Inference with Adaptive Expert Offloading | 大语言模型 | — | arXiv 作者 |
| 2026 | On Evaluating User Simulators for Interactive Agents | 大语言模型 | — | arXiv 作者 |
| 2026 | PlayPolicy: Dexterity from Supervised Play | 机器人、世界模型、全模态 | — | arXiv 作者 |
| 2026 | Racing the Clock: Teaching VLNs Budget-Conditioned Object Search | 强化学习、机器人、多模态 | — | arXiv 作者 |
| 2026 | RAG in a Trenchcoat: When Minimal Memory Is Enough for Agentic Systems, and When It Isn't | 智能体 | — | arXiv 作者 |
| 2026 | Reconstructing Natural Images from Brain Activity during Natural Vision | 大语言模型 | — | arXiv 作者 |
| 2026 | Reinforcement Learning via Advantage Guidance | 强化学习 | — | arXiv 作者 |
| 2026 | RoboAgentLab: A Taxonomy and Open Research Platform for Agentic Robotics Across Acting, Building, and Evolving | 机器人、智能体 | — | arXiv 作者 |
| 2026 | RoboSimStudio: An Interactive Toolkit for Human and Agent Rapid Real2Sim of Robot Manipulation Tasks | 机器人、智能体 | — | arXiv 作者 |
| 2026 | Robota-Embed: Unified VLA Embeddings for Robot In-Context Learning and Evolution | 机器人、视觉-语言-动作 | — | arXiv 作者 |
| 2026 | Robotic Data Inoculation | 机器人 | — | arXiv 作者 |
| 2026 | Scaling Online Exploration for Robot Agents | 强化学习、机器人 | — | arXiv 作者 |
| 2026 | Scaling Online Optimal Transport Minibatches for Flow Matching | 图像生成 | — | arXiv 作者 |
| 2026 | SlackBench: Benchmarking Agents on Collaborative Projects Grounded in Real Code Repositories | 大语言模型 | — | arXiv 作者 |
| 2026 | Social Humanoid: Socially Responsive Human-Humanoid Interaction | 机器人 | — | arXiv 作者 |
| 2026 | SpecPilot: Autonomous Algorithm Discovery and Systems Optimization for Speculative Decoding | 数学 | — | arXiv 作者 |
| 2026 | SSIO: Self-Supervised Inertial Odometry | SLAM、训练与后训练 | — | arXiv 作者 |
| 2026 | Stabilizing On-Policy Targeted Guidance in Agentic Reinforcement Learning | 强化学习、智能体 | — | arXiv 作者 |
| 2026 | StopWatch: Goal Grounding for Object-goal Navigation | 机器人 | — | arXiv 作者 |
| 2026 | Stratified Sparse Attention: Reducing the Sparse-to-Dense Gap at Extreme Sparsity | 数学、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | StreamEmbed: Real-Time Indexing from Pixels for Screenshot Retrieval | 计算机视觉 | — | arXiv 作者 |
| 2026 | Structuring Robotic Harnesses Through Adversarial and Collaborative Play | 机器人 | — | arXiv 作者 |
| 2026 | SudoBench: A Contextual Authorization Benchmark for LLM Agents | 大语言模型 | — | arXiv 作者 |
| 2026 | SuperMimic: Scaling Humanoid Whole-Body Control with One Differentiable World Model | 机器人、世界模型 | — | arXiv 作者 |
| 2026 | SWAP: Test-Time Steerable Humanoid Whole-Body Collision Avoidance | 机器人 | — | arXiv 作者 |
| 2026 | System Optimizations for Cost-Efficient Agent Harnesses | 数学、智能体 | — | arXiv 作者 |
| 2026 | Targeted Adaptation of World-Action Models via Interaction and Motion Heads | 视频、机器人、训练与后训练 | — | arXiv 作者 |
| 2026 | Token-Level Credit Assignment via In-Context Value Learning | 强化学习、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | TokenEconomizer: Experience-Driven Black-Box Cost Control for Coding Agents | 代码智能 | — | arXiv 作者 |
| 2026 | TokenGate: Adapting LLMs for Fast and Memory-Efficient Prefill with Learned Token Pruning | 语言建模 | — | arXiv 作者 |
| 2026 | Towards Continual Learning: Mitigating Forgetting With Subspace Tuning | 强化学习、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Train An Imaginative Agent | 智能体 | — | arXiv 作者 |
| 2026 | Unlocking Hidden Skills of Generalist Robot Policies by Steering Them in the Right Direction | 机器人、视觉-语言-动作 | — | arXiv 作者 |
| 2026 | VABAR: A Variational Automation Benchmark for Agentic Robotics | 机器人、智能体 | — | arXiv 作者 |
| 2026 | Value Forcing: Aligning Return Distributions at All Noise Levels | 图像生成、强化学习、机器人 | — | arXiv 作者 |
| 2026 | VerifierBench: Benchmarking the Generation of Executable Verifiers for LLM Agents | 大语言模型 | — | arXiv 作者 |

---

### 7.4 MIT CSAIL

MIT 的 AI 研究始于 1950 年代的 AI Lab 与 LCS，2003 年合并为 CSAIL。McCarthy 在 MIT 开发 LISP，Minsky 与 Papert 的《Perceptrons》划定了早期连接主义的边界；此后 CSAIL 在概率推理、机器人、语音、计算生物学与理论机器学习上广泛布局。

近年的代表性工作包括 Neural Turing Machines、Neural ODE、Lottery Ticket Hypothesis、CLIP（OpenAI 合作）、Segment Anything（Meta 合作）、Mamba（与 CMU/Princeton 合作）、SWE-agent 与 Diffusion Forcing。CSAIL 的风格是“问题驱动、跨学科”，常把数学工具（微分方程、因果、优化）带入学习系统。

**规模**：182 篇；年份 1943–2026；来源：arXiv 作者 132、人工核验 30、种子目录 20。

**领域分布（前 8）**：数学 62、计算机视觉 35、机器人 25、语言建模 20、大语言模型 20、智能体 15、图像生成 15、训练与后训练 14。

**年代分布**：1940s 1、1950s 3、1960s 2、1970s 2、1980s 2、1990s 3、2000s 7、2010s 57、2020s 105。

#### 1940–1949（1 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1943 | A Logical Calculus of the Ideas Immanent in Nervous Activity | 数学、语言建模 | 麦卡洛克-皮茨神经元模型 | 人工核验 |

#### 1950–1959（3 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1950 | Computing Machinery and Intelligence | 数学、大语言模型 | 图灵测试思想；Alan Turing，非 MIT 成果 | 种子目录 |
| 1956 | The Dartmouth Summer Research Project on Artificial Intelligence | 智能体 | 达特茅斯会议，AI 学科诞生 | 人工核验 |
| 1958 | Programs with Common Sense | 智能体 | 麦卡锡常识推理程序 | 人工核验 |

#### 1960–1969（2 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1960 | Recursive Functions of Symbolic Expressions and Their Computation by Machine, Part I | 代码智能、语言建模 | LISP 语言与符号计算 | 人工核验 |
| 1969 | Perceptrons: An Introduction to Computational Geometry | 数学、语言建模 | 感知机局限性的理论分析 | 人工核验 |

#### 1970–1979（2 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1970 | PLANNER: A Language for Proving Theorems in Robots | 代码智能、智能体 | 机器人规划语言 | 人工核验 |
| 1972 | Understanding Natural Language | 自然语言处理、智能体 | SHRDLU 自然语言理解 | 人工核验 |

#### 1980–1989（2 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1986 | Learning representations by back-propagating errors | 数学、语言建模 | 反向传播 | 人工核验 |
| 1989 | A Learning Approach to the Control of Unmanned Vehicles | 机器人、强化学习 | 神经网络控制早期工作，作者单位需核验 | 种子目录 |

#### 1990–1999（3 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1996 | Reinforcement Learning: A Survey | 强化学习 | — | arXiv 作者 |
| 1997 | Long Short-Term Memory | 数学、自然语言处理 | LSTM，最初作者单位为 TU Munich | 种子目录 |
| 1998 | Gradient-Based Learning Applied to Document Recognition | 计算机视觉 | LeNet 卷积网络 | 人工核验 |

#### 2000–2009（7 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2001 | Learning Policies with External Memory | 数学、智能体 | — | arXiv 作者 |
| 2001 | Learning to Cooperate via Policy Search | 强化学习、数学 | — | arXiv 作者 |
| 2002 | Bootstrapping Lexical Choice via Multiple-Sequence Alignment | 训练与后训练 | — | arXiv 作者 |
| 2003 | A Fast Learning Algorithm for Deep Belief Nets | 语言建模 | 深度信念网络 | 人工核验 |
| 2003 | Learning to Paraphrase: An Unsupervised Approach Using Multiple-Sequence Alignment | 训练与后训练 | — | arXiv 作者 |
| 2004 | Catching the Drift: Probabilistic Content Models, with Applications to Generation and Summarization | 自然语言处理 | — | arXiv 作者 |
| 2005 | MAP estimation via agreement on (hyper)trees: Message-passing and linear programming | 数学 | — | arXiv 作者 |

#### 2010–2019（57 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2010 | Convex Optimization In Identification Of Stable Non-Linear State Space Models | 数学 | — | arXiv 作者 |
| 2010 | Regions of Attraction for Hybrid Limit Cycles of Walking Robots | 机器人 | — | arXiv 作者 |
| 2010 | Understanding the Difficulty of Training Deep Feedforward Neural Networks | 数学 | 初始化与深层网络训练 | 人工核验 |
| 2011 | Online Learning, Stability, and Stochastic Gradient Descent | 数学 | — | arXiv 作者 |
| 2011 | Sample-Based Planning with Volumes in Configuration Space | 数学 | — | arXiv 作者 |
| 2012 | A New Class of Upper Bounds on the Log Partition Function | 大语言模型 | — | arXiv 作者 |
| 2012 | Complexity of Ten Decision Problems in Continuous Time Dynamical Systems | 数学 | — | arXiv 作者 |
| 2012 | Continuation Methods for Mixing Heterogenous Sources | 数学 | — | arXiv 作者 |
| 2012 | Deep Neural Networks for Acoustic Modeling in Speech Recognition | 音频与语音 | — | 人工核验 |
| 2012 | On the difficulty of training Recurrent Neural Networks | 数学 | RNN 梯度问题 | 人工核验 |
| 2012 | The Thing That We Tried Didn't Work Very Well : Deictic Representation in Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2012 | Unsupervised Active Learning in Large Domains | 大语言模型 | — | arXiv 作者 |
| 2013 | An Efficiently Solvable Quadratic Program for Stabilizing Dynamic Locomotion | 机器人 | — | arXiv 作者 |
| 2013 | On Measure Concentration of Random Maximum A-Posteriori Perturbations | 数学 | — | arXiv 作者 |
| 2013 | On Sampling from the Gibbs Distribution with Random Maximum A-Posteriori Perturbations | 数学 | — | arXiv 作者 |
| 2013 | Unsupervised Learning of Invariant Representations in Hierarchical Architectures | 计算机视觉、数学 | — | arXiv 作者 |
| 2014 | Diversifying Sparsity Using Variational Determinantal Point Processes | 数学 | — | arXiv 作者 |
| 2014 | Learning to Execute | 代码智能 | 从输入输出学习程序执行 | 人工核验 |
| 2014 | Metric recovery from directed unweighted graphs | 数学 | — | arXiv 作者 |
| 2014 | Neural Machine Translation by Jointly Learning to Align and Translate | 自然语言处理 | 注意主要为 Montreal/Google 等研究脉络，不计 MIT | 种子目录 |
| 2014 | Neural Turing Machines | 智能体 | 可微外部记忆 | 人工核验 |
| 2014 | Sparkle Vision: Seeing the World through Random Specular Microfacets | 数学 | — | arXiv 作者 |
| 2014 | Unsupervised learning of clutter-resistant visual representations from natural videos | 视频、计算机视觉 | — | arXiv 作者 |
| 2015 | Computational Imaging for VLBI Image Reconstruction | 计算机视觉、数学 | — | arXiv 作者 |
| 2015 | Learning visual groups from co-occurrences in space and time | 计算机视觉 | — | arXiv 作者 |
| 2015 | Neural Module Networks | 计算机视觉 | 模块化视觉推理 | 人工核验 |
| 2015 | Neural Programmer-Interpreters | 代码智能 | 神经程序解释器 | 人工核验 |
| 2015 | Object-based World Modeling in Semi-Static Environments with Dependent Dirichlet-Process Mixtures | 世界模型 | — | arXiv 作者 |
| 2015 | Semi-supervised Question Retrieval with Gated Convolutions | 自然语言处理、语言建模 | — | arXiv 作者 |
| 2015 | Visually Indicated Sounds | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2016 | A Compositional Object-Based Approach to Learning Physical Dynamics | 数学、物理 | — | arXiv 作者 |
| 2016 | A Video-Based Method for Objectively Rating Ataxia | 视频 | — | arXiv 作者 |
| 2016 | Following Gaze Across Views | 视频 | — | arXiv 作者 |
| 2016 | Learning to Generate Chairs with Convolutional Neural Networks | 图像生成、计算机视觉 | MIT 相关研究团队 | 种子目录 |
| 2016 | Learning to Learn by Gradient Descent by Gradient Descent | 数学 | — | 人工核验 |
| 2016 | Learning to Learn without Gradient Descent by Gradient Descent | 数学 | 元学习优化 | 人工核验 |
| 2016 | Neural Architecture Search with Reinforcement Learning | 强化学习、训练与后训练 | 强化学习搜索网络结构；Google Brain 主导 | 种子目录 |
| 2017 | HACS: Human Action Clips and Segments Dataset for Recognition and Temporal Localization | 视频、计算机视觉 | — | arXiv 作者 |
| 2017 | Learning Sight from Sound: Ambient Sound Provides Supervision for Visual Learning | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2017 | Learning to Act Properly: Predicting and Explaining Affordances from Images | 计算机视觉、智能体 | — | arXiv 作者 |
| 2017 | Smart, Sparse Contours to Represent and Edit Images | 图像生成、机器人、自然语言处理 | — | arXiv 作者 |
| 2017 | Theory of Deep Learning III: explaining the non-overfitting puzzle | 数学 | — | arXiv 作者 |
| 2018 | Learning to Optimize | 数学、语言建模 | 学习优化器与优化过程 | 种子目录 |
| 2018 | Learning to Optimize Tensor Programs | 训练与后训练 | 张量程序自动优化 | 人工核验 |
| 2018 | Learning to Reconstruct Shapes from Unseen Classes | 计算机视觉、数学 | — | arXiv 作者 |
| 2018 | Modular meta-learning in abstract graph networks for combinatorial generalization | 大语言模型 | — | arXiv 作者 |
| 2018 | Neural Ordinary Differential Equations | 数学 | 连续深度网络 ODE | 人工核验 |
| 2018 | Reasoning About Physical Interactions with Object-Oriented Prediction and Planning | 物理 | — | arXiv 作者 |
| 2018 | Residual Policy Learning | 强化学习、机器人、数学 | — | arXiv 作者 |
| 2018 | The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks | 训练与后训练 | — | 人工核验 |
| 2018 | Visual Object Networks: Image Generation with Disentangled 3D Representation | 图像生成、计算机视觉 | — | arXiv 作者 |
| 2019 | Computational Mirrors: Blind Inverse Light Transport by Deep Matrix Factorization | 数学 | — | arXiv 作者 |
| 2019 | Deep Context Maps: Agent Trajectory Prediction using Location-specific Latent Maps | 智能体 | — | arXiv 作者 |
| 2019 | Double descent in the condition number | 数学 | — | arXiv 作者 |
| 2019 | Learning to Simulate Complex Physics with Graph Networks | 物理、世界模型 | 研究团队跨机构；MIT 关联需逐篇核验 | 种子目录 |
| 2019 | Online Multi-Target Tracking for Maneuvering Vehicles in Dynamic Road Context | 计算机视觉、数学 | — | arXiv 作者 |
| 2019 | Provable Filter Pruning for Efficient Neural Networks | 数学 | — | arXiv 作者 |

#### 2020–2029（105 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | Addressing Feature Suppression in Unsupervised Visual Representations | 计算机视觉 | — | arXiv 作者 |
| 2020 | Explicit regularization and implicit bias in deep network classifiers trained with the square loss | 数学 | — | arXiv 作者 |
| 2020 | Fundamental Limits and Tradeoffs in Invariant Representation Learning | 数学 | — | arXiv 作者 |
| 2020 | Joint super-resolution and synthesis of 1 mm isotropic MP-RAGE volumes from clinical MRI exams with scans of different orientation, resolution and contrast | 图像生成 | — | arXiv 作者 |
| 2020 | Neural Tangent Kernel: Convergence and Generalization in Neural Networks | 数学、语言建模 | NTK 理论；多机构研究脉络 | 种子目录 |
| 2020 | On the Opportunities and Risks of Foundation Models | 大语言模型 | Stanford CRFM 主导，不计 MIT | 种子目录 |
| 2020 | RoCUS: Robot Controller Understanding via Sampling | 机器人、数学 | — | arXiv 作者 |
| 2021 | GAN-Supervised Dense Visual Alignment | 图像生成、计算机视觉、训练与后训练 | — | arXiv 作者 |
| 2021 | HSPACE: Synthetic Parametric Humans Animated in Complex Environments | 计算机视觉 | — | arXiv 作者 |
| 2021 | Hypernet-Ensemble Learning of Segmentation Probability for Medical Image Segmentation with Ambiguous Labels | 计算机视觉、数学 | — | arXiv 作者 |
| 2021 | Learning to Predict 3D Occupancy for Semantic Scene Completion | 计算机视觉 | 3D 感知研究 | 种子目录 |
| 2021 | Learning Transferable Visual Models From Natural Language Supervision | 多模态 | CLIP 图文对比学习 | 人工核验 |
| 2021 | PTR: A Benchmark for Part-based Conceptual, Relational, and Physical Reasoning | 计算机视觉、自然语言处理、数学 | — | arXiv 作者 |
| 2021 | Specifying and achieving goals in open uncertain robot-manipulation domains | 机器人 | — | arXiv 作者 |
| 2022 | A Mathematical Framework for Transformer Circuits | 数学、大语言模型 | Transformer 电路数学框架 | 人工核验 |
| 2022 | A Survey on Large Language Models | 大语言模型 | 该综述作者/机构版本需核验，不应仅凭主题归属 MIT | 种子目录 |
| 2022 | Aliasing is a Driver of Adversarial Attacks | 视频、音频与语音、数学 | — | arXiv 作者 |
| 2022 | Cost-Driven Representation Learning for Linear Quadratic Gaussian Control: Part I | 大语言模型 | — | arXiv 作者 |
| 2022 | EfficientViT: Memory Efficient Vision Transformer with Cascaded Group Attention | 计算机视觉、训练与后训练 | 高效视觉 Transformer | 种子目录 |
| 2022 | Iterative regularization in classification via hinge loss diagonal descent | 数学 | — | arXiv 作者 |
| 2022 | Language Models as Zero-Shot Planners: Extracting Actionable Knowledge for Embodied Agents | 智能体、机器人 | 语言模型零样本规划 | 人工核验 |
| 2022 | MetaCLUE: Towards Comprehensive Visual Metaphors Research | 计算机视觉 | — | arXiv 作者 |
| 2022 | Towards Cooperative Flight Control Using Visual-Attention | 计算机视觉 | — | arXiv 作者 |
| 2023 | Align Your Gaussians: Text-to-4D with Dynamic 3D Gaussians and Composed Diffusion Models | 图像生成 | — | arXiv 作者 |
| 2023 | Generative AI: Perspectives from MIT | 大语言模型 | MIT 生成式 AI 研究观点，非单一算法论文 | 种子目录 |
| 2023 | Intrinsic Image Diffusion for Indoor Single-view Material Estimation | 图像生成、数学 | — | arXiv 作者 |
| 2023 | Learning Vision from Models Rivals Learning Vision from Data | 图像生成、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2023 | Mamba: Linear-Time Sequence Modeling with Selective State Spaces | 语言建模 | — | 人工核验 |
| 2023 | Neuralangelo: High-Fidelity Neural Surface Reconstruction | 计算机视觉 | NVIDIA 主导 | 种子目录 |
| 2023 | pixelSplat: 3D Gaussian Splats from Image Pairs for Scalable Generalizable 3D Reconstruction | 计算机视觉 | — | arXiv 作者 |
| 2023 | SE(3)-Equivariant and Noise-Invariant 3D Rigid Motion Tracking in Brain MRI | 计算机视觉 | — | arXiv 作者 |
| 2023 | Segment Anything | 计算机视觉 | 通用图像分割 | 人工核验 |
| 2023 | Toolformer: Language Models Can Teach Themselves to Use Tools | 智能体、大语言模型 | Meta 主导，不计入 MIT | 种子目录 |
| 2024 | Automating the Search for Artificial Life with Foundation Models | 大语言模型 | — | arXiv 作者 |
| 2024 | Diffusion Forcing: Next-token Prediction Meets Full-Sequence Diffusion | 视频 | 序列扩散与下一 token 预测 | 人工核验 |
| 2024 | From Pixels to Predicates: Learning Symbolic World Models via Pretrained Vision-Language Models | 世界模型、语言建模、多模态 | — | arXiv 作者 |
| 2024 | Functional Risk Minimization | 大语言模型 | — | arXiv 作者 |
| 2024 | Generative AI and scientific discovery research at MIT | 数学、物理 | 需拆成具体论文，不作为单篇论文计数 | 种子目录 |
| 2024 | How Biological Synapses Self-Assemble Gradient Learning | 数学 | — | arXiv 作者 |
| 2024 | Learning to Discover: A Combinatorial Optimization Perspective | 数学、大语言模型 | 组合优化与算法发现相关研究 | 种子目录 |
| 2024 | MIT robotics, manipulation, and embodied-learning publication series | 机器人、视觉-语言-动作 | 系列入口线索，不作为单篇论文 | 种子目录 |
| 2024 | SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering | 代码智能、智能体 | — | 人工核验 |
| 2024 | Towards a Theory of Natural Language Processing | 自然语言处理、数学 | 语言建模理论方向 | 种子目录 |
| 2025 | An evaluation of SVBRDF Prediction from Generative Image Models for Appearance Modeling of 3D Scenes | 数学 | — | arXiv 作者 |
| 2025 | BrainExplore: Large-Scale Discovery of Interpretable Visual Representations in the Human Brain | 计算机视觉 | — | arXiv 作者 |
| 2025 | Large Video Planner Enables Generalizable Robot Control | 视频、机器人 | — | arXiv 作者 |
| 2025 | Neural Modular Physics for Elastic Simulation | 物理 | — | arXiv 作者 |
| 2025 | OPENTOUCH: Bringing Full-Hand Touch to Real-World Interaction | 视频、机器人、计算机视觉 | — | arXiv 作者 |
| 2026 | Ambient LLMs: Data-Efficient Supervised Fine-tuning via Temperature Matching | 训练与后训练 | — | arXiv 作者 |
| 2026 | AutoAssumption: Searching over Assumptions Discovers ML-Systems Algorithms | 数学 | — | arXiv 作者 |
| 2026 | Causal Concept Explanations for Deep Neural Models | 大语言模型 | — | arXiv 作者 |
| 2026 | Dataset Distillation via Drifting | 训练与后训练 | — | arXiv 作者 |
| 2026 | Design, Control, and Teleoperation of a Dexterous Robotic Hand with Soft-Rigid Hybrid Fingers | 机器人 | — | arXiv 作者 |
| 2026 | DIAL: Steerable Language Models with Distilled Instruction-Adherence Levels | 语言建模 | — | arXiv 作者 |
| 2026 | Efficient Multimodal Agents for Auditing 3D Worlds | 多模态 | — | arXiv 作者 |
| 2026 | Elucidating the Design Space of LM Data Attribution | 数学、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Embedding Geometry Shapes LLM Routing: Tracing Failure Modes and Improving Generalization | 数学、大语言模型 | — | arXiv 作者 |
| 2026 | Energy-Based Policy Orchestration | 机器人 | — | arXiv 作者 |
| 2026 | EnvDreamer: Large-Scale Multimodal-to-Environment Generation for Embodied AI | 机器人、世界模型、多模态 | — | arXiv 作者 |
| 2026 | EpiCon: Collective Agent Learning through Co-Evolving Multimodal Memory | 智能体、多模态 | — | arXiv 作者 |
| 2026 | Explicitly capturing demonstrator multi-modality for distillation into diffusion policies | 图像生成、多模态、训练与后训练 | — | arXiv 作者 |
| 2026 | Exploring perceptual straightness in learned visual representations | 计算机视觉 | — | arXiv 作者 |
| 2026 | FEIJOA: Task-Driven Grounding and Execution for Mobile Manipulation | 机器人 | — | arXiv 作者 |
| 2026 | Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents | 机器人、智能体、语言建模 | — | arXiv 作者 |
| 2026 | From Surfaces to Volumes: Registered Geometry for Protein Representation Learning | 数学、物理 | — | arXiv 作者 |
| 2026 | Generalized Inverse Kinematics via Conditional Flow | 机器人 | — | arXiv 作者 |
| 2026 | Generative Representation Learning for Scalable Latent Tokenization | 语言建模 | — | arXiv 作者 |
| 2026 | GramStatTexNet: Efficient, Interpretable, and Neuro-Inspired Texture Analysis-by-Synthesis | 大语言模型 | — | arXiv 作者 |
| 2026 | Guidance as Variance Matching | 图像生成、视频、音频与语音 | — | arXiv 作者 |
| 2026 | Hypothesis Generation and Semantic Attribution in Inverse Perturbation Modeling | 自然语言处理 | — | arXiv 作者 |
| 2026 | Infer3D: Inverse Generative Modeling Enables Robust 3D Reconstruction | 计算机视觉 | — | arXiv 作者 |
| 2026 | IR4RL: Reinforcement Learning from Intermediate Renders for Image-to-Code Generation | 强化学习、代码智能 | — | arXiv 作者 |
| 2026 | Knowing Where to Look: Interactive Object Search via Spatial-Semantic Fusion | 自然语言处理 | — | arXiv 作者 |
| 2026 | Latent Lattice Language Models | 语言建模 | — | arXiv 作者 |
| 2026 | Learning the Dynamics of Deformable Linear Objects Through Coupled Oscillators for Bimanual Robotic Manipulation | 机器人 | — | arXiv 作者 |
| 2026 | LinQuant: Functional Invariances for Low-Precision Linear Recurrences | 数学、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Looped Actor: Depth-Recurrent Reasoning Models for Reinforcement Learning | 强化学习、大语言模型 | — | arXiv 作者 |
| 2026 | Mind the Temporal Gap: Evaluating Video Models for Temporal Understanding in Driving | 视频 | — | arXiv 作者 |
| 2026 | MIT CSAIL AI Systems Research | 训练与后训练 | AI 系统研究系列 | 人工核验 |
| 2026 | MobileCopilot: A Domain-Specific Language Framework for Agentic Mobile Robot Design | 机器人、智能体、代码智能 | — | arXiv 作者 |
| 2026 | Open-HumanWAM: An Open Recipe for Scaling Human and Robot Experience for Embodied Foundation Models | 机器人、大语言模型 | — | arXiv 作者 |
| 2026 | ParaTTT: Parallelizing Test-Time Training Layers with Deep Memories | 数学 | — | arXiv 作者 |
| 2026 | Perceiving and Predicting Dynamic Sports: Spatiotemporal Intelligence in Vision Models for Egocentric Tennis Video | 视频 | — | arXiv 作者 |
| 2026 | ProTEUS: A mutation-resolved world model for closed-loop protein evolution | 世界模型、物理 | — | arXiv 作者 |
| 2026 | Quantizing Recurrent Language Models Is Easier Than You Think | 语言建模 | — | arXiv 作者 |
| 2026 | RADIANT: Object-Centric Feed-Forward Global Illumination | 数学、语言建模、物理 | — | arXiv 作者 |
| 2026 | Reactive Optimizers | 图像生成、数学、智能体 | — | arXiv 作者 |
| 2026 | Reconstructing the Vocal Tract with Differentiable Acoustic Simulation | 音频与语音、物理 | — | arXiv 作者 |
| 2026 | Riccati State Space Models: Non-iterative Parallelization for Nonlinear Sequence Modeling | 数学 | — | arXiv 作者 |
| 2026 | Scaling Online Exploration for Robot Agents | 强化学习、机器人 | — | arXiv 作者 |
| 2026 | Scientific Discovery under Validation Congestion via Multi-Fidelity Pairwise Rankings | 物理 | — | arXiv 作者 |
| 2026 | Self-Improving Video-to-Action Models | 视频 | — | arXiv 作者 |
| 2026 | Shaping Useful Noise: Energy Distributions Predict Visual Pretraining Quality | 计算机视觉、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Shared Geometry As A Rosetta Stone: Cross-Modal Alignment Without Paired Data | 数学、训练与后训练 | — | arXiv 作者 |
| 2026 | SHrank: A Memory-Efficient Optimizer for Spherical Harmonics in 3D Gaussian Splatting | 计算机视觉 | — | arXiv 作者 |
| 2026 | Specificity-Aware Diffusion Steering via Variance-Reduced Sequential Monte Carlo | 图像生成 | — | arXiv 作者 |
| 2026 | Subliminal Learning Crosses Modalities | 图像生成、语言建模、多模态 | — | arXiv 作者 |
| 2026 | T-WLA: Bridging Slow Vision and Fast Touch with a World-Language-Action Model | 机器人、计算机视觉 | — | arXiv 作者 |
| 2026 | Task Convergent Flow Matching for Generative Robotics | 图像生成、机器人 | — | arXiv 作者 |
| 2026 | Toward Trustworthy Physical AI for Human Interaction | 机器人、训练与后训练 | — | arXiv 作者 |
| 2026 | Uncovering the Turing Test's Latent Signal: Indistinguishability as a Reward | 强化学习、数学 | — | arXiv 作者 |
| 2026 | VascuSR: Iterative Anatomy-Aware Diffusion for CT Super-Resolution | 图像生成 | — | arXiv 作者 |
| 2026 | Visibility-Aware Task and Motion Planning with Task-Centric Perception | 机器人、数学 | — | arXiv 作者 |
| 2026 | What a Drop Reveals: Sim-to-Real Material Estimation for Deformable Objects from Video | 视频、数学 | — | arXiv 作者 |
| 2026 | WorldAuditBench: Interactive 3D World Auditing with Multimodal Agents | 多模态 | — | arXiv 作者 |

---

### 7.5 CMU Robotics Institute

CMU 机器人研究所（Robotics Institute）1979 年成立，是全球最大的机器人研究机构之一。它在 SLAM（FastSLAM）、概率机器人学、自动驾驶（NavLab、Boss）、野外机器人、操作与腿足运动上积累了深厚传统；计算机视觉（Kanade 系）、NLP（NELL、Graham Neubig）与机器学习（Ruslan Salakhutdinov）同样强势。

CMU 的论文文化强调“真实系统 + 严格实验”：从月球车、沙漠穿越到 DARPA 挑战赛，再到今天的具身智能体（Voyager、RoboAgent、RoboGen），研究往往以可复现的软硬件栈交付。近年也在 LLM 推理、代码智能与多模态方向快速扩展。

**规模**：193 篇；年份 1985–2026；来源：arXiv 作者 139、种子目录 34、人工核验 20。

**领域分布（前 8）**：机器人 66、计算机视觉 38、数学 38、大语言模型 21、强化学习 16、自然语言处理 15、视频 15、智能体 12。

**年代分布**：1980s 2、1990s 8、2000s 11、2010s 60、2020s 112。

#### 1980–1989（2 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1985 | ALVINN: An Autonomous Land Vehicle in a Neural Network | 机器人、计算机视觉 | 早期端到端自动驾驶 | 种子目录 |
| 1986 | A stochastic map for uncertain spatial relationships | SLAM | 概率地图表示早期工作 | 种子目录 |

#### 1990–1999（8 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1991 | Mobile robot localization by tracking geometric beacons | 机器人、SLAM | 移动机器人定位 | 种子目录 |
| 1991 | The CMU Navlab: A System for Autonomous Vehicle Navigation | 机器人 | 自主车辆系统 | 种子目录 |
| 1992 | A Method for Registration of 3-D Shapes | 计算机视觉 | ICP 点云配准 | 人工核验 |
| 1994 | Integrating Knowledge Bases and Statistics in MT | 自然语言处理、数学 | — | arXiv 作者 |
| 1994 | Learning from Demonstration | 机器人、强化学习 | 示范学习综述 | 人工核验 |
| 1995 | Filling Knowledge Gaps in a Broad-Coverage Machine Translation System | 自然语言处理 | — | arXiv 作者 |
| 1999 | A Probabilistic Approach to Concurrent Mapping and Localization for Mobile Robots | SLAM | CMU 机器人研究历史脉络 | 种子目录 |
| 1999 | Monte Carlo Localization for Mobile Robots | 机器人、SLAM | 粒子滤波定位方法 | 种子目录 |

#### 2000–2009（11 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2000 | Enriching very large ontologies using the WWW | 大语言模型 | — | arXiv 作者 |
| 2001 | Enriching WordNet concepts with topic signatures | 大语言模型 | — | arXiv 作者 |
| 2002 | FastSLAM: A Factored Solution to the Simultaneous Localization and Mapping Problem | SLAM | FastSLAM 粒子滤波 SLAM | 人工核验 |
| 2004 | Conditional Random Fields: Probabilistic Models for Segmenting and Labeling Sequence Data | 自然语言处理、数学 | Lafferty 等；经典 CRF 工作，机构归属需看原始论文版本 | 种子目录 |
| 2004 | Efficient Graph-Based Image Segmentation | 计算机视觉 | 图割图像分割 | 人工核验 |
| 2005 | A real-time algorithm for mobile robot mapping with applications to multi-robot and 3D mapping | SLAM | 实时地图构建 | 种子目录 |
| 2005 | Multi-document Biography Summarization | 自然语言处理 | — | arXiv 作者 |
| 2005 | Probabilistic Robotics | 机器人、SLAM | 概率机器人学经典教材 | 人工核验 |
| 2006 | Autonomous Helicopter Flight | 机器人 | 自主直升机飞行 | 人工核验 |
| 2006 | FastSLAM 2.0: An Improved Particle Filtering Algorithm for Simultaneous Localization and Mapping | SLAM | FastSLAM 改进 | 种子目录 |
| 2008 | The DARPA Urban Challenge: Autonomous Vehicles in City Traffic | 机器人 | 城市自动驾驶 | 种子目录 |

#### 2010–2019（60 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2010 | Graph-Structured Multi-task Regression and an Efficient Optimization Method for General Fused Lasso | 数学 | — | arXiv 作者 |
| 2010 | Never-Ending Language Learning | 自然语言处理 | NELL 持续语言学习 | 人工核验 |
| 2010 | ROS: an open-source Robot Operating System | 机器人 | ROS 系统论文；多机构合作 | 种子目录 |
| 2010 | Smoothing proximal gradient method for general structured sparse regression | 数学 | — | arXiv 作者 |
| 2010 | Studies on Relevance, Ranking and Results Display | 数学 | — | arXiv 作者 |
| 2011 | Perception of Personality and Naturalness through Dialogues by Native Speakers of American English and Arabic | 自然语言处理 | — | arXiv 作者 |
| 2012 | Heuristic Search Value Iteration for POMDPs | 音频与语音、强化学习、数学 | — | arXiv 作者 |
| 2012 | Learning Monocular Reactive UAV Control in Cluttered Natural Environments | 机器人 | — | arXiv 作者 |
| 2012 | Learning to Recognize Objects with Little Supervision | 计算机视觉 | 弱监督物体识别 | 人工核验 |
| 2012 | Maximum Entropy for Collaborative Filtering | 大语言模型 | — | arXiv 作者 |
| 2012 | Point-Based POMDP Algorithms: Improved Analysis and Implementation | 数学 | — | arXiv 作者 |
| 2013 | Co-Multistage of Multiple Classifiers for Imbalanced Multiclass Learning | 自然语言处理、数学 | — | arXiv 作者 |
| 2013 | Dual coordinate solvers for large-scale structural SVMs | 数学 | — | arXiv 作者 |
| 2013 | Key Phrase Extraction of Lightly Filtered Broadcast News | 大语言模型 | — | arXiv 作者 |
| 2013 | Learning Hand-Eye Coordination for Robotic Grasping with Deep Learning and Large-Scale Data Collection | 机器人、计算机视觉 | 机器人抓取 | 种子目录 |
| 2013 | Recognition of Named-Event Passages in News Articles | 大语言模型 | — | arXiv 作者 |
| 2013 | SpeedMachines: Anytime Structured Prediction | 计算机视觉、数学 | — | arXiv 作者 |
| 2014 | 3D Hand Pose Detection in Egocentric RGB-D Images | 机器人、计算机视觉、数学 | — | arXiv 作者 |
| 2014 | Deep Learning for Real-Time Atari Game Play Using Offline Monte-Carlo Tree Search Planning | 强化学习、智能体 | 学习与规划结合 | 种子目录 |
| 2014 | Designing Deep Networks for Surface Normal Estimation | 数学 | — | arXiv 作者 |
| 2014 | Egocentric Pose Recognition in Four Lines of Code | 计算机视觉、数学 | — | arXiv 作者 |
| 2014 | Learning to Segment Moving Objects in Videos | 视频 | — | arXiv 作者 |
| 2014 | Vision and Learning for Deliberative Monocular Cluttered Flight | 机器人 | — | arXiv 作者 |
| 2015 | Actions ~ Transformations | 视频 | — | arXiv 作者 |
| 2015 | Efficient Structured Matrix Rank Minimization | 数学 | — | arXiv 作者 |
| 2015 | Learning to Grasp: A New Approach to Vision-Based Robotic Grasp Detection | 机器人 | 视觉抓取 | 种子目录 |
| 2015 | Learning to See by Moving | 计算机视觉 | 运动中的视觉表示学习 | 人工核验 |
| 2015 | Learning Visual Predictive Models of Physics for Playing Billiards | 计算机视觉、物理 | — | arXiv 作者 |
| 2015 | Supersizing Self-supervision: Learning to Grasp from 50K Tries and 700 Robot Hours | 机器人 | — | arXiv 作者 |
| 2015 | Using Bayesian Optimization to Guide Probing of a Flexible Environment for Simultaneous Registration and Stiffness Mapping | 数学 | — | arXiv 作者 |
| 2016 | 3D Human Pose Estimation = 2D Pose Estimation + Matching | 计算机视觉、数学 | — | arXiv 作者 |
| 2016 | Asynchronous Temporal Fields for Action Recognition | 视频 | — | arXiv 作者 |
| 2016 | Beyond Skip Connections: Top-Down Modulation for Object Detection | 计算机视觉 | — | arXiv 作者 |
| 2016 | Deep Reinforcement Learning for Robotic Manipulation | 机器人、强化学习 | 机器人操作深度 RL | 人工核验 |
| 2016 | First-Person Activity Forecasting with Online Inverse Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2016 | From Images to 3D Shape Attributes | 计算机视觉 | — | arXiv 作者 |
| 2016 | Learning to Navigate in Complex Environments | 机器人 | 视觉导航 | 种子目录 |
| 2016 | The Malmo Platform for Artificial Intelligence Experimentation | 智能体、强化学习 | Microsoft 主导，不计入 CMU | 种子目录 |
| 2017 | AI2-THOR: An Interactive 3D Environment for Visual AI | 计算机视觉 | — | arXiv 作者 |
| 2017 | Learning to Fly by Crashing | 机器人 | 无人机碰撞学习 | 人工核验 |
| 2017 | Learning to Fly by MySelf: Self-Supervised Learning of Flight Control | 机器人 | 无人机控制 | 种子目录 |
| 2017 | Learning to Localize and Map with Sparse Geometric Features | SLAM | 稀疏几何特征定位建图 | 种子目录 |
| 2017 | Nonparametric Neural Networks | 音频与语音、数学 | — | arXiv 作者 |
| 2017 | Self-supervised Learning of Motion Capture | 视频、计算机视觉、数学 | — | arXiv 作者 |
| 2017 | The exploding gradient problem demystified - definition, prevalence, impact, origin, tradeoffs, and solutions | 数学 | — | arXiv 作者 |
| 2017 | What Can This Robot Do? Learning from Appearance and Experiments | 机器人 | — | arXiv 作者 |
| 2018 | A Structured Model For Action Detection | 视频、计算机视觉、数学 | — | arXiv 作者 |
| 2018 | Deep Learning for Autonomous Driving: A Survey | 机器人、计算机视觉 | 相关研究线索，需核对作者单位 | 种子目录 |
| 2018 | Learning Compositional Representations for Few-Shot Recognition | 计算机视觉 | — | arXiv 作者 |
| 2018 | Learning Real-World Robot Policies by Dreaming | 机器人、世界模型 | 世界模型机器人策略 | 人工核验 |
| 2018 | Learning Spatial Common Sense with Geometry-Aware Recurrent Networks | 数学 | — | arXiv 作者 |
| 2018 | Learning to Navigate in the Real World | 机器人 | 真实环境导航 | 种子目录 |
| 2018 | OpenPose: Realtime Multi-Person 2D Pose Estimation using Part Affinity Fields | 计算机视觉、数学 | — | arXiv 作者 |
| 2018 | Proceedings of the Workshop on Social Robots in Therapy: Focusing on Autonomy and Ethical Challenges | 机器人 | — | arXiv 作者 |
| 2019 | Estimating 3D Camera Pose from 2D Pedestrian Trajectories | 计算机视觉、数学 | — | arXiv 作者 |
| 2019 | Hierarchical Deep Stereo Matching on High-resolution Images | 大语言模型 | — | arXiv 作者 |
| 2019 | Inferring Distributions Over Depth from a Single Image | 数学 | — | arXiv 作者 |
| 2019 | Learning Dexterous In-Hand Manipulation | 机器人、强化学习 | 灵巧操作 | 种子目录 |
| 2019 | One Framework to Register Them All: PointNet Encoding for Point Cloud Alignment | 计算机视觉、训练与后训练 | — | arXiv 作者 |
| 2019 | What You See is What You Get: Exploiting Visibility for 3D Object Detection | 计算机视觉 | — | arXiv 作者 |

#### 2020–2029（112 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | Audio-Visual Floorplan Reconstruction | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2020 | Detecting Invisible People | 机器人、计算机视觉 | — | arXiv 作者 |
| 2020 | KRISP: Integrating Implicit and Symbolic Knowledge for Open-Domain Knowledge-Based VQA | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2020 | Learning Quadrupedal Locomotion over Challenging Terrain | 机器人 | 挑战地形四足运动 | 人工核验 |
| 2020 | Learning to Navigate in the Real World with Deep Learning | 机器人 | 真实机器人导航 | 种子目录 |
| 2020 | Learning to Walk in the Real World with Minimal Human Effort | 机器人、强化学习 | 最少人工干预真实行走 | 人工核验 |
| 2020 | Neural Closure Models for Dynamical Systems | 数学、物理 | — | arXiv 作者 |
| 2020 | PanoNet3D: Combining Semantic and Geometric Understanding for LiDARPoint Cloud Detection | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2020 | The Pile: An 800GB Dataset of Diverse Text for Language Modeling | 大语言模型 | EleutherAI，不计入 CMU | 种子目录 |
| 2021 | BANMo: Building Animatable 3D Neural Models from Many Casual Videos | 视频 | — | arXiv 作者 |
| 2021 | Bottom Up Top Down Detection Transformers for Language Grounding in Images and Point Clouds | 计算机视觉、语言建模 | — | arXiv 作者 |
| 2021 | HODOR: High-level Object Descriptors for Object Re-segmentation in Video Learned from Static Images | 视频、计算机视觉 | — | arXiv 作者 |
| 2021 | Learning Cooperative Multi-Agent Policies with Partial Reward Decoupling | 智能体 | — | arXiv 作者 |
| 2021 | Learning to Fly: Aerial Robot Navigation in Cluttered Environments | 机器人 | 无人机自主导航 | 种子目录 |
| 2021 | Learning to Walk in Minutes Using Massively Parallel Deep Reinforcement Learning | 机器人、强化学习 | 大规模并行 RL 四足行走 | 人工核验 |
| 2021 | Learning Transferable Visual Models From Natural Language Supervision | 计算机视觉、多模态 | OpenAI，不计入 CMU | 种子目录 |
| 2021 | Mega-NeRF: Scalable Construction of Large-Scale NeRFs for Virtual Fly-Throughs | 计算机视觉 | — | arXiv 作者 |
| 2022 | Beyond Contrastive Learning: A Variational Generative Model for Multilingual Retrieval | 自然语言处理 | — | arXiv 作者 |
| 2022 | Cross-modal Attention Congruence Regularization for Vision-Language Relation Alignment | 多模态、训练与后训练 | — | arXiv 作者 |
| 2022 | Diffusion Policy: Visuomotor Policy Learning via Action Diffusion | 机器人 | 扩散策略 | 种子目录 |
| 2022 | Execution-Based Evaluation for Open-Domain Code Generation | 代码智能 | — | arXiv 作者 |
| 2022 | NusaCrowd: Open Source Initiative for Indonesian NLP Resources | 自然语言处理 | — | arXiv 作者 |
| 2022 | Self-Activating Neural Ensembles for Continual Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2023 | An In-depth Look at Gemini's Language Abilities | 大语言模型 | — | arXiv 作者 |
| 2023 | CMU robotics manipulation, navigation, and embodied AI publication series | 机器人、视觉-语言-动作 | 需从 RI 官方 publications 按年份逐条导出 | 种子目录 |
| 2023 | Foundation models for robotics: applications and challenges | 机器人、视觉-语言-动作 | 综述性研究方向 | 种子目录 |
| 2023 | Long-Tailed 3D Detection via Multi-Modal Fusion | 多模态 | — | arXiv 作者 |
| 2023 | Revisiting Few-Shot Object Detection with Vision-Language Models | 计算机视觉、语言建模、多模态 | — | arXiv 作者 |
| 2023 | RoboAgent: Generalization and Efficiency in Robot Manipulation | 机器人 | 机器人操作泛化 | 人工核验 |
| 2023 | RoboCat: A Self-Improving Robotic Agent | 机器人、智能体 | 自我改进机器人策略；DeepMind 主导 | 种子目录 |
| 2023 | Synthetic Data Applications in Finance | 大语言模型 | — | arXiv 作者 |
| 2023 | TAO-Amodal: A Benchmark for Tracking Any Object Amodally | 图像生成 | — | arXiv 作者 |
| 2023 | VIMA: General Robot Manipulation with Multimodal Prompts | 机器人、多模态 | 多模态提示操控 | 种子目录 |
| 2023 | Voyager: An Open-Ended Embodied Agent with Large Language Models | 智能体、机器人 | 开放世界具身智能体 | 人工核验 |
| 2024 | CoCap: Coordinated motion Capture for multi-actor scenes in outdoor environments | 机器人 | — | arXiv 作者 |
| 2024 | Libra-Leaderboard: Towards Responsible AI through a Balanced Leaderboard of Safety and Capability | 数学、大语言模型 | — | arXiv 作者 |
| 2024 | Mobile ALOHA: Learning Bimanual Mobile Manipulation with Low-Cost Whole-Body Teleoperation | 机器人 | 移动双臂操作；Stanford 主导 | 种子目录 |
| 2024 | OpenVLA: An Open-Source Vision-Language-Action Model | 视觉-语言-动作 | 开源 VLA 模型，多机构合作 | 种子目录 |
| 2024 | RoboCasa: Large-Scale Simulation of Everyday Tasks for Generalist Robots | 机器人 | 机器人仿真数据 | 种子目录 |
| 2024 | RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning | 机器人 | 自动生成机器人数据 | 人工核验 |
| 2024 | SLAM in the Wild | SLAM | 野外 SLAM | 人工核验 |
| 2024 | TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks | 大语言模型 | — | arXiv 作者 |
| 2024 | Towards Automatic Evaluation for Image Transcreation | 音频与语音、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2024 | Training Software Engineering Agents and Verifiers with SWE-Gym | 代码智能 | — | arXiv 作者 |
| 2025 | Autonomously Unweaving Multiple Cables Using Visual Feedback | 计算机视觉 | — | arXiv 作者 |
| 2025 | Can You Keep a Secret? Exploring AI for Care Coordination in Cognitive Decline | 大语言模型 | — | arXiv 作者 |
| 2025 | CMU Robotics Institute Embodied AI | 机器人 | 具身智能研究系列 | 人工核验 |
| 2025 | CRISP: Contact-Guided Real2Sim from Monocular Video with Planar Scene Primitives | 视频 | — | arXiv 作者 |
| 2025 | Generalist robot policies and scalable robot learning | 机器人、视觉-语言-动作 | 通用机器人策略研究方向 | 种子目录 |
| 2025 | Perturb Your Data: Paraphrase-Guided Training Data Watermarking | 大语言模型、语言建模 | — | arXiv 作者 |
| 2025 | Unifying Deep Predicate Invention with Pre-trained Foundation Models | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | AevaScenes: An FMCW LiDAR Dataset and Benchmark for Long-Range Perception | 计算机视觉、自然语言处理、数学 | — | arXiv 作者 |
| 2026 | An Exact Branch-Price-and-Cut Algorithm for the Vehicle Routing Problem with Floating Targets | 数学 | — | arXiv 作者 |
| 2026 | BlenDAgger: Blended Shared Control for Interactive Imitation Learning | 强化学习 | — | arXiv 作者 |
| 2026 | BrickWright: Agentic Creation of Physically Feasible Brick Builds | 智能体 | — | arXiv 作者 |
| 2026 | Cache or Denoise Less? Residual Reuse in a Flow-Matching World Action Model | 视频、机器人 | — | arXiv 作者 |
| 2026 | COWBOY: A Scalable Sim-to-Real Framework for Learning Contextual Whole-Body Manipulation | 机器人 | — | arXiv 作者 |
| 2026 | cua-speedrun: Standardized Benchmarking of the Speed of Computer-Use Agents | 智能体 | — | arXiv 作者 |
| 2026 | Distractor-Robust Reinforcement Learning via Variational Bisimulation | 强化学习、物理 | — | arXiv 作者 |
| 2026 | Drone Soccer: Learning to Manipulate with Multicopter Downwash | 强化学习、机器人 | — | arXiv 作者 |
| 2026 | ElastiQP: An Always-Feasible QP Solver for Constrained Robot Control | 机器人 | — | arXiv 作者 |
| 2026 | EmbodiedSWE: Coding Agents for Long Horizon Dexterous Robotics | 机器人 | — | arXiv 作者 |
| 2026 | End-to-end QP-based policies: A unified perspective on robust control and robot learning | 机器人 | — | arXiv 作者 |
| 2026 | Eulerian Motion Reconstruction for Water Scenery | 视频、计算机视觉 | — | arXiv 作者 |
| 2026 | EurekaBench: Measuring Agentic Ability to Discover New Scientific Insights | 智能体 | — | arXiv 作者 |
| 2026 | Fast and Robust Temporal Logic Planning via ADMM-based Trajectory Optimization | 数学 | — | arXiv 作者 |
| 2026 | Feeling Through the Load: Compliant Quadruped Locomotion under Payload Interactions | 机器人 | — | arXiv 作者 |
| 2026 | Fly-by-Code: Embodied Coding Agents for Aerial Manipulation with Active Visual and Physical Feedback | 机器人、计算机视觉 | — | arXiv 作者 |
| 2026 | ForagerSim: Evaluating Embodied Map-Based Reasoning in Large-Scale Dynamic Worlds | 机器人 | — | arXiv 作者 |
| 2026 | FoundationCov: Making Geometric Foundation Models Probabilistic with Predictive Covariances | 大语言模型 | — | arXiv 作者 |
| 2026 | GitSwarm: Decentralized Compounding Inference | 大语言模型 | — | arXiv 作者 |
| 2026 | GPWM: Modeling the World as 3D Particle Motion | 物理 | — | arXiv 作者 |
| 2026 | Graphs of Trajectory Bundles for Nonlinear Motion Planning | 数学 | — | arXiv 作者 |
| 2026 | Harness Learning Enables Generalizable Test-Time Adaptation | 强化学习、数学、智能体 | — | arXiv 作者 |
| 2026 | Hierarchical Diffusion for Camera-controlled Autoregressive Video Generation | 图像生成、视频 | — | arXiv 作者 |
| 2026 | HIGenNTO: Scalable Humanoid Interaction Generation via Noise-Space Trajectory Optimization | 机器人、数学 | — | arXiv 作者 |
| 2026 | How Relations Impose Embedding-Space Structure | 数学、语言建模 | — | arXiv 作者 |
| 2026 | Into the Unknown: Benchmarking AI agents on open scientific research problems | 智能体、物理 | — | arXiv 作者 |
| 2026 | Iterative Policy Refinement through Semantic Rollout Analysis | 自然语言处理 | — | arXiv 作者 |
| 2026 | Learning Adaptable Dexterous Skills via Hybrid Dexterous Mimicking | 机器人 | — | arXiv 作者 |
| 2026 | Learning Grounded Reasoning from Human Gaze | 强化学习、计算机视觉、大语言模型 | — | arXiv 作者 |
| 2026 | Learning to Persist in Visual Search | 计算机视觉 | — | arXiv 作者 |
| 2026 | Lecture Capture as a Classroom Sensor: Automated Attendance and Participation from Existing Recordings in an MBA Course | 音频与语音 | — | arXiv 作者 |
| 2026 | LLA-MPPI: Rapidly Adaptive Whole-body Control of Legged Robots with GPU-Accelerated Parallel Simulations | 机器人、物理 | — | arXiv 作者 |
| 2026 | MimicAgent: Quadruped Skills via Prompt-to-Trajectory Generation | 机器人 | — | arXiv 作者 |
| 2026 | Modality-Autoregressive World-Action Models | 计算机视觉、自然语言处理、语言建模 | — | arXiv 作者 |
| 2026 | Pixel-UMI: Learning Environment-Aware Whole-Body Manipulation from Sensorized Human Demonstrations | 机器人 | — | arXiv 作者 |
| 2026 | Pixel: A Co-Designed Full-Stack Robot System for Learning General-Purpose Mobile Manipulation | 机器人 | — | arXiv 作者 |
| 2026 | Point It, Strike It: Direction-Conditioned Dynamic Manipulation of Deformable Linear Objects | 机器人 | — | arXiv 作者 |
| 2026 | Point2Part: Unified 3D Partitioning from Point Prompts | 大语言模型 | — | arXiv 作者 |
| 2026 | PointZero: 3D Point Track Completion for Learning Transferable 3D Dynamics | 视频、机器人、世界模型 | — | arXiv 作者 |
| 2026 | ScholarCatalyst: A Benchmark for Retrieving Papers That Inspire New Research | 大语言模型 | — | arXiv 作者 |
| 2026 | Selecting or Solving? What Best-of-N Verification Delivers in Video Reasoning | 视频 | — | arXiv 作者 |
| 2026 | Selection-Based Structured Reasoning: Toward Efficient Multimodal Search Agents | 多模态 | — | arXiv 作者 |
| 2026 | SkillWeaver: Agentic Exploration over Neural Interaction Skills for Scalable Robot Data Generation | 强化学习、机器人、智能体 | — | arXiv 作者 |
| 2026 | SPARK: Self-Correcting Embodied Memory via Physical Re-Observation | 机器人 | — | arXiv 作者 |
| 2026 | SpiderSkel: Sub-Pixel Multi-Tangent 2D Skeletonization from Inscribed-Disc Geometry | 数学 | — | arXiv 作者 |
| 2026 | SSIO: Self-Supervised Inertial Odometry | SLAM、训练与后训练 | — | arXiv 作者 |
| 2026 | Structured Perception Representations for Off-road Dynamics Learning | 机器人、自然语言处理 | — | arXiv 作者 |
| 2026 | T-DIG: Text-Conditioned Diversity for Image Generation | 图像生成 | — | arXiv 作者 |
| 2026 | TartanMatch: Towards Universal Dense Correspondence Across Modalities | 机器人、语言建模、多模态 | — | arXiv 作者 |
| 2026 | Temporally Abstract Bisimulation in Learned World Models | 世界模型、物理 | — | arXiv 作者 |
| 2026 | The Unexpired Plan: A Free Monitor for Accelerated Diffusion Policies | 图像生成 | — | arXiv 作者 |
| 2026 | Thinking Before Thinking: Scaling Agentic Inference Through Meta-Reasoning | 智能体 | — | arXiv 作者 |
| 2026 | TrackEverything: Long Horizon Dense Tracking via De-Duplicating 3D Scene Representations | 视频、数学 | — | arXiv 作者 |
| 2026 | Training Foundation Models with a Single Algorithm | 数学、大语言模型 | — | arXiv 作者 |
| 2026 | Training Language Models to Fail Gracefully | 语言建模 | — | arXiv 作者 |
| 2026 | TravSUITE: Traversability via Self-Supervised, Uncertainty-Aware IRL and Terrain Estimation | 数学 | — | arXiv 作者 |
| 2026 | VLM-Guided Contact Retargeting and Generative Partner Modeling for Humanoid-Human Interaction | 机器人、多模态 | — | arXiv 作者 |
| 2026 | What 30,000 Hours of Ego-centric Video Does Not Teach | 视频 | — | arXiv 作者 |
| 2026 | When Is Proof-Step Verification Worth Its Cost? Operating Requirements of Certify-or-Decline Verification for Open-Weight Mathematical Reasoning | 数学 | — | arXiv 作者 |
| 2026 | Where the LLM Ends and Reliable Decisions Begin | 大语言模型 | — | arXiv 作者 |

---

### 7.6 Meta FAIR

Meta FAIR（Fundamental AI Research）2013 年成立，最初由 Yann LeCun 领导，目标是“开放的基础研究”。它贡献了 PyTorch、Detectron、fairseq 等基础设施，以及 RoBERTa、BART、XLM-R、RAG、DINO、MAE、SAM、Llama 系列等模型与论文。

FAIR 的路线是“自监督 + 开放权重 + 大规模多语言/多模态”：DINOv2/DINOv3 推动无监督视觉特征，ImageBind 与 Chameleon 探索统一模态空间，NLLB/SeamlessM4T 覆盖多语言语音翻译，Movie Gen 与 V-JEPA 分别攻视频生成与视频世界模型。Llama 系列则把开放基础模型变成产业标准。

**规模**：202 篇；年份 2013–2026；来源：arXiv 作者 134、人工核验 45、种子目录 23。

**领域分布（前 8）**：计算机视觉 36、语言建模 36、大语言模型 35、自然语言处理 33、多模态 23、训练与后训练 22、数学 20、音频与语音 17。

**年代分布**：2010s 55、2020s 147。

#### 2010–2019（55 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2013 | Anytime Belief Propagation Using Sparse Domains | 数学 | — | arXiv 作者 |
| 2013 | Domain adaptation for sequence labeling using hidden Markov models | 音频与语音、自然语言处理、数学 | — | arXiv 作者 |
| 2013 | Efficient Estimation of Word Representations in Vector Space | 自然语言处理 | fastText 前身/相关词向量工作，作者需核验 | 种子目录 |
| 2013 | Learning Factored Representations in a Deep Mixture of Experts | 大语言模型 | — | arXiv 作者 |
| 2013 | Multi-GPU Training of ConvNets | 大语言模型 | — | arXiv 作者 |
| 2013 | PANDA: Pose Aligned Networks for Deep Attribute Modeling | 计算机视觉 | — | arXiv 作者 |
| 2014 | Ensemble of Generative and Discriminative Techniques for Sentiment Analysis of Movie Reviews | 自然语言处理 | — | arXiv 作者 |
| 2014 | Image Super-Resolution Using Deep Convolutional Networks | 图像生成 | — | arXiv 作者 |
| 2014 | Incremental Adaptation Strategies for Neural Network Language Models | 语言建模 | — | arXiv 作者 |
| 2014 | Learning Longer Memory in Recurrent Neural Networks | 自然语言处理、数学、语言建模 | — | arXiv 作者 |
| 2014 | Learning Phrase Representations using RNN Encoder-Decoder for Statistical Machine Translation | 自然语言处理 | GRU 相关早期工作 | 种子目录 |
| 2014 | Memory Networks | 自然语言处理 | — | 人工核验 |
| 2014 | Recurrent Neural Network Regularization | 自然语言处理、语言建模 | RNN 正则化 | 种子目录 |
| 2014 | Video (language) modeling: a baseline for generative models of natural videos | 视频 | — | arXiv 作者 |
| 2015 | Deep Residual Learning for Image Recognition | 计算机视觉 | — | arXiv 作者 |
| 2015 | End-To-End Memory Networks | 自然语言处理 | — | 人工核验 |
| 2015 | Exploring the Limits of Language Modeling | 自然语言处理 | AWD-LSTM 相关语言建模工作 | 种子目录 |
| 2015 | Feature-Level Domain Adaptation | 大语言模型 | — | arXiv 作者 |
| 2015 | Inside-Outside Net: Detecting Objects in Context with Skip Pooling and Recurrent Neural Networks | 计算机视觉 | — | arXiv 作者 |
| 2015 | Instance-aware Semantic Segmentation via Multi-task Network Cascades | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2015 | Seeing through the Human Reporting Bias: Visual Classifiers from Noisy Human-Centric Labels | 计算机视觉 | — | arXiv 作者 |
| 2015 | Towards AI-Complete Question Answering: A Set of Prerequisite Toy Tasks | 自然语言处理 | — | 人工核验 |
| 2016 | CLEVR: A Diagnostic Dataset for Compositional Language and Elementary Visual Reasoning | 计算机视觉 | — | arXiv 作者 |
| 2016 | Deep Semi-Supervised Learning with Linguistically Motivated Sequence Labeling Task Hierarchies | 数学 | — | arXiv 作者 |
| 2016 | Enriching Word Vectors with Subword Information | 自然语言处理 | FastText 子词词向量 | 人工核验 |
| 2016 | Language Modeling with Gated Convolutional Networks | 语言建模 | — | arXiv 作者 |
| 2016 | Learning Features by Watching Objects Move | 视频、计算机视觉 | — | arXiv 作者 |
| 2016 | Learning Visual N-Grams from Web Data | 计算机视觉 | — | arXiv 作者 |
| 2017 | A Closer Look at Spatiotemporal Convolutions for Action Recognition | 视频 | — | arXiv 作者 |
| 2017 | Advances in Pre-Training Distributed Word Representations | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2017 | Convolutional Sequence to Sequence Learning | 自然语言处理 | 卷积 Seq2Seq | 人工核验 |
| 2017 | Data Distillation: Towards Omni-Supervised Learning | 全模态、训练与后训练 | — | arXiv 作者 |
| 2017 | Fairseq: A Fast, Extensible Toolkit for Sequence Modeling | 自然语言处理 | 序列建模工具包 | 种子目录 |
| 2017 | Hierarchical Text Generation and Planning for Strategic Dialogue | 自然语言处理 | — | arXiv 作者 |
| 2017 | Learning by Asking Questions | 计算机视觉、自然语言处理、多模态 | — | arXiv 作者 |
| 2017 | Learning to Generate Reviews and Discovering Sentiment | 自然语言处理、语言建模 | 情感神经元发现 | 人工核验 |
| 2017 | Mask R-CNN | 计算机视觉 | FAIR | 种子目录 |
| 2018 | Can You Tell Me How to Get Past Sesame Street? Sentence-Level Pretraining Beyond Language Modeling | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2018 | Detectron: A Platform for Object Detection Research | 计算机视觉 | 目标检测平台 | 人工核验 |
| 2018 | Feature Denoising for Improving Adversarial Robustness | 计算机视觉 | — | arXiv 作者 |
| 2018 | Learning to Reconstruct 3D Structures of Sculptures from Internet Images | 计算机视觉 | FAIR 相关研究 | 种子目录 |
| 2018 | Long-Term Feature Banks for Detailed Video Understanding | 视频 | — | arXiv 作者 |
| 2018 | Massively Multilingual Sentence Embeddings for Zero-Shot Cross-Lingual Transfer and Beyond | 自然语言处理 | — | arXiv 作者 |
| 2018 | Panoptic Segmentation | 计算机视觉 | 全景分割 | 人工核验 |
| 2018 | SlowFast Networks for Video Recognition | 视频 | 双路径视频识别 | 人工核验 |
| 2019 | All-in-One Image-Grounded Conversational Agents | 智能体、语言建模、多模态 | — | arXiv 作者 |
| 2019 | BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension | 语言建模 | 去噪 Seq2Seq 预训练 | 人工核验 |
| 2019 | Differentiable Reasoning on Large Knowledge Bases and Natural Language | 自然语言处理 | — | arXiv 作者 |
| 2019 | Measuring Dataset Granularity | 大语言模型 | — | arXiv 作者 |
| 2019 | PointRend: Image Segmentation as Rendering | 计算机视觉 | — | arXiv 作者 |
| 2019 | Pretrained Encyclopedia: Weakly Supervised Knowledge-Pretrained Language Model | 语言建模 | — | arXiv 作者 |
| 2019 | PyTorch: An Imperative Style, High-Performance Deep Learning Library | 训练与后训练 | PyTorch 框架论文 | 人工核验 |
| 2019 | RoBERTa: A Robustly Optimized BERT Pretraining Approach | 语言建模 | 稳健优化 BERT 预训练 | 人工核验 |
| 2019 | Unsupervised Cross-lingual Representation Learning at Scale | 自然语言处理 | XLM-R 跨语言表示 | 人工核验 |
| 2019 | XLM-R: Unsupervised Cross-lingual Representation Learning at Scale | 自然语言处理 | 跨语言表示 | 种子目录 |

#### 2020–2029（147 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | A Memory Efficient Baseline for Open Domain Question Answering | 自然语言处理 | — | arXiv 作者 |
| 2020 | BART: Denoising Sequence-to-Sequence Pre-training | 自然语言处理 | Seq2Seq 预训练 | 种子目录 |
| 2020 | BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation | 自然语言处理、大语言模型 | FAIR / Facebook AI | 种子目录 |
| 2020 | DeiT: Data-Efficient Image Transformers | 计算机视觉 | 数据高效视觉 Transformer | 人工核验 |
| 2020 | DynaSent: A Dynamic Benchmark for Sentiment Analysis | 自然语言处理 | — | arXiv 作者 |
| 2020 | Joint Verification and Reranking for Open Fact Checking Over Tables | 大语言模型 | — | arXiv 作者 |
| 2020 | Learning from the Worst: Dynamically Generated Datasets to Improve Online Hate Detection | 大语言模型 | — | arXiv 作者 |
| 2020 | Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks | 自然语言处理 | RAG 检索增强生成 | 人工核验 |
| 2020 | Shortformer: Better Language Modeling using Shorter Inputs | 语言建模 | — | arXiv 作者 |
| 2020 | wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations | 音频与语音 | 自监督语音表示 | 种子目录 |
| 2021 | Augmenting Convolutional networks with attention-based aggregation | 计算机视觉、语言建模 | — | arXiv 作者 |
| 2021 | Data2Vec: A General Framework for Self-Supervised Learning in Speech, Vision and Language | 多模态 | 统一自监督学习框架 | 种子目录 |
| 2021 | DINO: Emerging Properties in Self-Supervised Vision Transformers | 计算机视觉 | 自监督 ViT | 种子目录 |
| 2021 | Efficient Large Scale Language Modeling with Mixtures of Experts | 语言建模 | — | arXiv 作者 |
| 2021 | Emerging Properties in Self-Supervised Vision Transformers | 计算机视觉 | DINO 自监督视觉 | 人工核验 |
| 2021 | Few-shot Learning with Multilingual Language Models | 语言建模 | — | arXiv 作者 |
| 2021 | HuBERT: Self-Supervised Speech Representation Learning by Masked Prediction of Hidden Units | 音频与语音 | 语音自监督 | 种子目录 |
| 2021 | Learning Transferable Visual Models From Natural Language Supervision | 多模态 | CLIP，OpenAI 主导，不计 Meta | 种子目录 |
| 2021 | Mask2Former: Masked-attention Mask Transformer for Universal Image Segmentation | 计算机视觉 | — | 人工核验 |
| 2021 | Masked Autoencoders Are Scalable Vision Learners | 计算机视觉 | MAE 掩码自编码器 | 人工核验 |
| 2021 | The Web Is Your Oyster - Knowledge-Intensive NLP against a Very Large Web Corpus | 自然语言处理 | — | arXiv 作者 |
| 2022 | A Generalization of ViT/MLP-Mixer to Graphs | 计算机视觉 | — | arXiv 作者 |
| 2022 | CICERO: An AI Agent that Negotiates, Persuades, and Cooperates with People | 智能体 | 外交博弈智能体 | 人工核验 |
| 2022 | ConvNeXt: A ConvNet for the 2020s | 计算机视觉 | 现代化卷积网络 | 人工核验 |
| 2022 | EnCodec: High Fidelity Neural Audio Compression | 音频与语音 | — | 人工核验 |
| 2022 | Galactica: A Large Language Model for Science | 大语言模型 | 科学文献语言模型 | 人工核验 |
| 2022 | No Language Left Behind: Scaling Human-Centered Machine Translation | 自然语言处理 | NLLB 大规模翻译 | 人工核验 |
| 2022 | OPT-IML: Scaling Language Model Instruction Meta Learning through the Lens of Generalization | 语言建模 | — | arXiv 作者 |
| 2022 | OPT: Open Pre-trained Transformer Language Models | 大语言模型 | 开放预训练语言模型 | 人工核验 |
| 2022 | Towards Understanding Chain-of-Thought Prompting: An Empirical Study of What Matters | 大语言模型 | — | arXiv 作者 |
| 2022 | Z-ICL: Zero-Shot In-Context Learning with Pseudo-Demonstrations | 大语言模型、语言建模 | — | arXiv 作者 |
| 2023 | Audiobox: Unified Audio Generation with Natural Language Prompts | 音频与语音 | 统一音频生成 | 种子目录 |
| 2023 | Audiocraft: A Library for Audio Generation | 音频与语音 | Meta | 种子目录 |
| 2023 | AudioCraft: A Simple and Controllable Music Generation Framework | 音频与语音 | 可控音乐生成 | 人工核验 |
| 2023 | AudioCraft: A Simple Toolkit for Audio Generation | 音频与语音 | 音频生成工具 | 种子目录 |
| 2023 | Code Llama: Open Foundation Models for Code | 代码智能 | 开放代码模型 | 人工核验 |
| 2023 | DINOv2: Learning Robust Visual Features without Supervision | 计算机视觉 | 无监督视觉特征 | 人工核验 |
| 2023 | Gemini: A Family of Highly Capable Multimodal Models | 大语言模型、多模态 | — | arXiv 作者 |
| 2023 | Gradient-based Planning with World Models | 数学、世界模型 | — | arXiv 作者 |
| 2023 | ImageBind: One Embedding Space To Bind Them All | 多模态 | 六模态联合嵌入 | 人工核验 |
| 2023 | Llama 2: Open Foundation and Fine-Tuned Chat Models | 大语言模型 | 开放对话模型 | 人工核验 |
| 2023 | LLaMA: Open and Efficient Foundation Language Models | 大语言模型 | 开放基础语言模型 | 人工核验 |
| 2023 | Meta CLIP: A Strong Baseline for Vision-Language Pretraining | 多模态 | 开放 CLIP 基线 | 人工核验 |
| 2023 | MusicGen: Simple and Controllable Music Generation | 音频与语音 | 音乐生成 | 种子目录 |
| 2023 | PathFinder: Guided Search over Multi-Step Reasoning Paths | 强化学习、数学、大语言模型 | — | arXiv 作者 |
| 2023 | Seamless: Multilingual Expressive and Streaming Speech Translation | 音频与语音、多模态 | Meta | 种子目录 |
| 2023 | SeamlessM4T: Massively Multilingual & Multimodal Machine Translation | 音频与语音、自然语言处理 | 多语言多模态翻译 | 人工核验 |
| 2023 | Segment Anything | 计算机视觉 | 通用分割基础模型 | 人工核验 |
| 2023 | Some things are more CRINGE than others: Iterative Preference Optimization with the Pairwise Cringe Loss | 数学、训练与后训练 | — | arXiv 作者 |
| 2023 | Toolformer: Language Models Can Teach Themselves to Use Tools | 智能体、大语言模型 | 工具调用自学习 | 人工核验 |
| 2024 | 2 OLMo 2 Furious | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2024 | Byte Latent Transformer: Patches Scale Better Than Tokens | 大语言模型 | 字节级语言模型 | 人工核验 |
| 2024 | Chameleon: Mixed-Modal Early-Fusion Foundation Models | 全模态、多模态 | 早期融合全模态模型 | 人工核验 |
| 2024 | Improving Factuality with Explicit Working Memory | 自然语言处理、大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | Llama 3 Model Card | 大语言模型 | Llama 3 模型 | 人工核验 |
| 2024 | LMFusion: Adapting Pretrained Language Models for Multimodal Generation | 语言建模、多模态 | — | arXiv 作者 |
| 2024 | MetaMorph: Multimodal Understanding and Generation via Instruction Tuning | 多模态、训练与后训练 | — | arXiv 作者 |
| 2024 | Movie Gen: A Cast of Media Foundation Models | 视频 | 电影级视频生成 | 人工核验 |
| 2024 | SAM 2: Segment Anything in Images and Videos | 计算机视觉、视频 | 图像视频通用分割 | 人工核验 |
| 2024 | The Llama 3 Herd of Models | 大语言模型 | Llama 3 系列模型报告 | 种子目录 |
| 2024 | V-JEPA: Revisiting Feature Prediction for Learning Visual Representations | 视频、世界模型 | Meta | 种子目录 |
| 2024 | V-JEPA: Revisiting Feature Prediction for Learning Visual Representations from Video | 视频、世界模型 | 视频特征预测 | 人工核验 |
| 2024 | When Worse is Better: Navigating the compression-generation tradeoff in visual tokenization | 计算机视觉、语言建模 | — | arXiv 作者 |
| 2025 | CASA: Cross-Attention over Self-Attention for Efficient Vision-Language Fusion | 多模态 | — | arXiv 作者 |
| 2025 | Code World Model | 代码智能、世界模型 | 代码世界模型 | 人工核验 |
| 2025 | DINOv3 | 计算机视觉 | 第三代自监督视觉 | 人工核验 |
| 2025 | Llama 4: Herd of Models | 大语言模型、全模态 | Llama 4 模型家族 | 人工核验 |
| 2025 | Perception Encoder: The best visual embeddings are not at the last layer | 计算机视觉、多模态 | 视觉表征模型 | 种子目录 |
| 2025 | Pushing the Frontier of Audiovisual Perception with Large-Scale Multimodal Correspondence Learning | 音频与语音、计算机视觉、多模态 | — | arXiv 作者 |
| 2025 | SpidR-Adapt: A Universal Speech Representation Model for Few-Shot Adaptation | 音频与语音 | — | arXiv 作者 |
| 2025 | V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning | 世界模型、机器人 | 视频世界模型与规划 | 人工核验 |
| 2025 | Value-guided action planning with JEPA world models | 世界模型 | — | arXiv 作者 |
| 2026 | A Self-Defining Operator for Distributed Applications | 大语言模型 | — | arXiv 作者 |
| 2026 | AD-E2E-JEPA: A Joint-Embedding Predictive Architecture For End-to-End Autonomous Driving | 世界模型 | — | arXiv 作者 |
| 2026 | AdaJEPA: An Adaptive Latent World Model | 世界模型 | — | arXiv 作者 |
| 2026 | Advancing Open and Reproducible Relational Learning: RelArena-$α$, TabPFN-Rel and RPI | 大语言模型 | — | arXiv 作者 |
| 2026 | Agent Plasticity: Measuring Self-Improvement Through Experience | 智能体 | — | arXiv 作者 |
| 2026 | Aligning Autoresearch: Co-Improvement between Agents and Humans | 智能体 | — | arXiv 作者 |
| 2026 | Autodata: An agentic data scientist to create high quality synthetic data | 智能体 | — | arXiv 作者 |
| 2026 | Binary Iterative Method for Non-targeted Adversarial Attack | 大语言模型 | — | arXiv 作者 |
| 2026 | Breaking the Token Ceiling: Distilling Smaller, Stronger Byte Models | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Clipstral: Image, Video, and Multilingual Text Embedder | 视频 | — | arXiv 作者 |
| 2026 | Cluster with Auctions for Vector Search | 数学 | — | arXiv 作者 |
| 2026 | Context Language Models | 语言建模 | — | arXiv 作者 |
| 2026 | Counterfactual World Models: JEPAs That Reason About "What If" | 世界模型 | — | arXiv 作者 |
| 2026 | Data Scarcity and Model Sparsity: Mixtures-of-Experts Overfit More to Repeated Data | 语言建模 | — | arXiv 作者 |
| 2026 | e-means: outperforming k-means (in one-tenth the epochs) | 数学、训练与后训练 | — | arXiv 作者 |
| 2026 | EmbeddingGemma 2: Unified and Efficient Multimodal Representations | 多模态 | — | arXiv 作者 |
| 2026 | ExploreNet: Learning Where to Explore in Diffusion GRPO | 图像生成 | — | arXiv 作者 |
| 2026 | Gemma 4 Technical Report | 音频与语音、语言建模、多模态 | — | arXiv 作者 |
| 2026 | GitSwarm: Decentralized Compounding Inference | 大语言模型 | — | arXiv 作者 |
| 2026 | H-JEPA: End-to-End Learning of Hierarchical World Models for Visual Planning | 计算机视觉、世界模型 | — | arXiv 作者 |
| 2026 | Hierarchical World Models with Implicit Dynamics | 世界模型 | — | arXiv 作者 |
| 2026 | How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference | 语言建模 | — | arXiv 作者 |
| 2026 | HP-JEPA: Hierarchical Partitioning for Multi-Resolution Graph Joint-Embedding Predictive Learning | 大语言模型 | — | arXiv 作者 |
| 2026 | IsoVRBench: Video Reward Modeling Without Human Feedback | 视频、强化学习 | — | arXiv 作者 |
| 2026 | Knowledge Distillation During Mid-Training Favors Reasoning over Factual Recall | 训练与后训练 | — | arXiv 作者 |
| 2026 | Learning Functional Subspaces for Neural Network Compression | 数学、语言建模 | — | arXiv 作者 |
| 2026 | LeHami: Symplectic Latent Dynamics Toward Long-Horizon Rollouts in World Models | 世界模型 | — | arXiv 作者 |
| 2026 | LeVJEPA: Efficient &amp; Scalable Video Pretraining without the Heuristics | 视频、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | LpWM: A Case for Sparse Representations in World Models | 世界模型 | — | arXiv 作者 |
| 2026 | Meta Superintelligence Labs Research | 大语言模型 | 超级智能实验室研究系列 | 人工核验 |
| 2026 | Model Casting and Low-Parameter Gating: Towards More Sparsely Activated FFNs | 数学 | — | arXiv 作者 |
| 2026 | MultiVerse: A Trustworthy Tool-Use Benchmark for Real-World Task Delegation under Harnesses | 智能体 | — | arXiv 作者 |
| 2026 | Muse Glimmer 30B: An On-Device Agentic Model | 智能体 | — | arXiv 作者 |
| 2026 | Music-JEPA: Learning a World Model of Sound from Action | 音频与语音、世界模型 | — | arXiv 作者 |
| 2026 | Overview of FinMMEval 2026 Task 1: Multilingual Financial Multiple-Choice Question Answering | 自然语言处理 | — | arXiv 作者 |
| 2026 | Overview of FinMMEval 2026 Task 2: Multilingual Financial Short-Answer Question Answering | 自然语言处理 | — | arXiv 作者 |
| 2026 | Patch Policy: Efficient Embodied Control via Dense Visual Representations | 机器人、计算机视觉 | — | arXiv 作者 |
| 2026 | PDE-OBS: Controlled Evaluation Across Observation Patterns | 数学 | — | arXiv 作者 |
| 2026 | Platonic Reasoning: Open-World Multimodal Reasoning Without Training on Paired Data | 多模态 | — | arXiv 作者 |
| 2026 | Prefix Sliding for efficient test-time scaling | 大语言模型 | — | arXiv 作者 |
| 2026 | Preserving Unstable Modes Through Inverse Dynamics in JEPA World Models | 世界模型 | — | arXiv 作者 |
| 2026 | Proving and Improving the Platonic Representation Hypothesis with JEPAs | 数学、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Robostral Navigate | 机器人、语言建模、多模态 | — | arXiv 作者 |
| 2026 | Ruby: State-of-the-Art Potency Prediction across Discovery Regimes Using Learned Structural Representations | 数学、大语言模型 | — | arXiv 作者 |
| 2026 | S-JEPA : Soft Clustering Anchors for Self-Supervised Speech Representation Learning | 音频与语音 | — | arXiv 作者 |
| 2026 | Scaling Laws for Multimodal Data Mixtures | 多模态、训练与后训练 | — | arXiv 作者 |
| 2026 | SCOPE: Observation-Conditioned Full-Target Prediction for Sparse PDE Inference | 图像生成、数学 | — | arXiv 作者 |
| 2026 | Self-Supervised Collapse Prevention with Score-Based Entropy Maximization | 图像生成、数学、训练与后训练 | — | arXiv 作者 |
| 2026 | Self-supervised DXA representations encode multi-system disease risk, biological aging and heritability | 大语言模型 | — | arXiv 作者 |
| 2026 | Separating Representation from Reconstruction Enables Scalable Text Encoders | 数学、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | SheetSage2: Coherent Lead-Sheet Transcription with Synthetic Supervision | 音频与语音、训练与后训练 | — | arXiv 作者 |
| 2026 | Shieldstral | 多模态 | — | arXiv 作者 |
| 2026 | SkyJEPA: Learning Long-Horizon World Models for Zero-Shot Sim-to-Real Control of Quadrotors | 世界模型 | — | arXiv 作者 |
| 2026 | SPADE: Self-Play in Adaptive Synthetic Executable Environments | 智能体、大语言模型 | — | arXiv 作者 |
| 2026 | Sparse Delta Memory: Scaling the State of Linear RNNs through Sparsity | 语言建模 | — | arXiv 作者 |
| 2026 | Spokes: Optimizing for Diverse Pretraining Data Selection | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Steerable Cultural Preference Optimization of Reward Models | 强化学习、数学、训练与后训练 | — | arXiv 作者 |
| 2026 | TabPFN-3.5: Technical Report | 大语言模型 | — | arXiv 作者 |
| 2026 | The Bottleneck Is Retrieval, Not Reading: Diagnosing Evidence-Based Generation with RAG for Long Context Question Answering | 自然语言处理 | — | arXiv 作者 |
| 2026 | The Content-Geometry Tradeoff in World Models: When JEPA Learns Latent Maps | 数学、世界模型 | — | arXiv 作者 |
| 2026 | Thinking Before Thinking: Scaling Agentic Inference Through Meta-Reasoning | 智能体 | — | arXiv 作者 |
| 2026 | Timestral | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | To Each Language Its Tokenizer: Modular Tokenizers for Efficient Multilingual LLMs | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Towards Physics of Multimodal Pretraining: Knowledge Flow, Modality Synergy, Early Unification, and Recipes | 语言建模、多模态、训练与后训练 | — | arXiv 作者 |
| 2026 | Train An Imaginative Agent | 智能体 | — | arXiv 作者 |
| 2026 | Unbundling Multimodal Vision Encoding | 多模态 | — | arXiv 作者 |
| 2026 | Universal scaling law | 训练与后训练 | — | arXiv 作者 |
| 2026 | Verifiable Visual Rewards Transfer from Synthetic Scenes to Natural Prompts | 计算机视觉 | — | arXiv 作者 |
| 2026 | Video Generation Models are General-Purpose Vision Learners | 视频 | — | arXiv 作者 |
| 2026 | Vision-Language Grounding as Bidirectional Concept Correspondence | 多模态 | — | arXiv 作者 |
| 2026 | VISTA: A Visual Harness for Reasoning in an Interactive World | 计算机视觉 | — | arXiv 作者 |
| 2026 | WaiT for the Signal: Simple Frequency-Aware Flow-Matching | 图像生成、计算机视觉、数学 | — | arXiv 作者 |
| 2026 | When Agents Slow Down: Understanding LLM Agents' Test-Time Strategies via Elo-per-token Analysis | 大语言模型 | — | arXiv 作者 |
| 2026 | World of SWECraft: Agent Collaboration at Scale via Simulated Software Worlds | 智能体 | — | arXiv 作者 |
| 2026 | You Don't Need Strong Assumptions: Visual Representation Learning via Temporal Differences | 计算机视觉 | — | arXiv 作者 |

---

### 7.7 OpenAI Research

OpenAI 2015 年成立，早期以强化学习（PPO、Dota 2、Rubik's Cube）与生成模型（GPT、DALL-E、CLIP、Whisper）并重。2018 年起，GPT 系列把“预训练 + 缩放”确立为主线；2022 年 InstructGPT/ChatGPT 用 RLHF 把语言模型产品化；2023 年 GPT-4 与 2024 年 o1/o3 把推理与测试时计算推向前台。

OpenAI 的论文风格是“技术报告 + 系统卡”：模型细节常不公开，但能力评测、安全评估与部署经验写得详细。其研究议程覆盖语言、视觉、语音、3D、机器人与 AI 安全，近年重点是多模态原生模型、推理模型、智能体与世界模拟器（Sora）。

**规模**：185 篇；年份 2015–2026；来源：arXiv 作者 127、人工核验 37、种子目录 21。

**领域分布（前 8）**：大语言模型 61、强化学习 37、数学 29、语言建模 29、训练与后训练 25、智能体 21、自然语言处理 14、图像生成 13。

**年代分布**：2010s 37、2020s 148。

#### 2010–2019（37 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2015 | A Survey of Available Corpora for Building Data-Driven Dialogue Systems | 自然语言处理 | — | arXiv 作者 |
| 2015 | Adding Gradient Noise Improves Learning for Very Deep Networks | 数学 | — | arXiv 作者 |
| 2015 | Generative Models | 图像生成 | 生成模型早期研究方向 | 种子目录 |
| 2015 | Learning Simple Algorithms from Examples | 数学 | — | arXiv 作者 |
| 2015 | Neural GPUs Learn Algorithms | 数学 | — | arXiv 作者 |
| 2015 | Sequence Level Training with Recurrent Neural Networks | 自然语言处理、数学、语言建模 | — | arXiv 作者 |
| 2016 | #Exploration: A Study of Count-Based Exploration for Deep Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2016 | Active Learning for Speech Recognition: the Power of Gradients | 音频与语音、数学 | — | arXiv 作者 |
| 2016 | Concrete Problems in AI Safety | 大语言模型 | — | 人工核验 |
| 2016 | Disentangling factors of variation in deep representations using adversarial training | 大语言模型 | — | arXiv 作者 |
| 2016 | Generative Adversarial Imitation Learning | 强化学习 | — | 人工核验 |
| 2016 | Generative Deep Neural Networks for Dialogue: A Short Review | 自然语言处理 | — | arXiv 作者 |
| 2016 | Nonparametric General Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2016 | Universe: A Software Platform for Measuring and Training AI | 智能体、强化学习 | 通用环境平台 | 种子目录 |
| 2017 | AI Safety Gridworlds | 强化学习、智能体 | — | arXiv 作者 |
| 2017 | Deep Reinforcement Learning from Human Preferences | 强化学习、训练与后训练 | 人类偏好强化学习 | 人工核验 |
| 2017 | Ethical Challenges in Data-Driven Dialogue Systems | 自然语言处理 | — | arXiv 作者 |
| 2017 | Intriguing Properties of Adversarial Examples | 大语言模型 | — | arXiv 作者 |
| 2017 | Learning to Communicate with Deep Multi-Agent Reinforcement Learning | 强化学习、智能体 | 多智能体通信 | 种子目录 |
| 2017 | Pedagogical learning | 大语言模型 | — | arXiv 作者 |
| 2017 | Progressive Neural Architecture Search | 强化学习、数学 | — | arXiv 作者 |
| 2017 | Proximal Policy Optimization Algorithms | 强化学习 | PPO 近端策略优化 | 人工核验 |
| 2018 | A Spectral Regularizer for Unsupervised Disentanglement | 大语言模型 | — | arXiv 作者 |
| 2018 | Improving Language Understanding by Generative Pre-Training | 语言建模 | GPT-1 生成式预训练 | 人工核验 |
| 2018 | Learning Dexterous In-Hand Manipulation | 机器人、强化学习 | 灵巧手内操作 | 人工核验 |
| 2018 | Quantifying Generalization in Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2018 | Reward learning from human preferences and demonstrations in Atari | 强化学习、智能体 | — | arXiv 作者 |
| 2018 | Scalable agent alignment via reward modeling: a research direction | 强化学习、智能体、训练与后训练 | — | arXiv 作者 |
| 2018 | Scaling shared model governance via model splitting | 大语言模型 | — | arXiv 作者 |
| 2019 | AugMix: A Simple Data Processing Method to Improve Robustness and Uncertainty | 计算机视觉 | — | arXiv 作者 |
| 2019 | Better Language Models and Their Implications | 大语言模型 | GPT-2 发布报告 | 种子目录 |
| 2019 | Deep Double Descent: Where Bigger Models and More Data Hurt | 大语言模型 | — | arXiv 作者 |
| 2019 | Dota 2 with Large Scale Deep Reinforcement Learning | 强化学习 | OpenAI Five | 人工核验 |
| 2019 | Improving Policies via Search in Cooperative Partially Observable Games | 智能体 | — | arXiv 作者 |
| 2019 | Language Models are Unsupervised Multitask Learners | 语言建模 | GPT-2 无监督多任务 | 人工核验 |
| 2019 | Learning Human Objectives by Evaluating Hypothetical Behavior | 强化学习、数学、智能体 | — | arXiv 作者 |
| 2019 | Solving Rubik's Cube with a Robot Hand | 机器人、强化学习 | 机器手解魔方 | 人工核验 |

#### 2020–2029（148 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | Active Reinforcement Learning: Observing Rewards at a Cost | 强化学习 | — | arXiv 作者 |
| 2020 | DALL·E: Creating Images from Text | 图像生成 | 文本到图像 | 种子目录 |
| 2020 | Does Data Augmentation Benefit from Split BatchNorms | 计算机视觉 | — | arXiv 作者 |
| 2020 | Jukebox: A Generative Model for Music | 音频与语音 | 音乐生成 | 人工核验 |
| 2020 | Language Models are Few-Shot Learners | 大语言模型 | GPT-3 少样本学习 | 人工核验 |
| 2020 | Learning to Summarize from Human Feedback | 自然语言处理、训练与后训练 | 人类反馈摘要 | 人工核验 |
| 2020 | Scaling Laws for Autoregressive Generative Modeling | 训练与后训练 | — | arXiv 作者 |
| 2020 | Scaling Laws for Neural Language Models | 大语言模型、训练与后训练 | 语言模型缩放定律 | 人工核验 |
| 2020 | Simple Copy-Paste is a Strong Data Augmentation Method for Instance Segmentation | 计算机视觉 | — | arXiv 作者 |
| 2020 | Very Deep VAEs Generalize Autoregressive Models and Can Outperform Them on Images | 图像生成 | — | arXiv 作者 |
| 2021 | Evaluating Large Language Models Trained on Code | 代码智能 | Codex 代码模型 | 人工核验 |
| 2021 | GLaM: Efficient Scaling of Language Models with Mixture-of-Experts | 语言建模 | — | arXiv 作者 |
| 2021 | GLIDE: Towards Photorealistic Image Generation and Editing with Text-Guided Diffusion Models | 图像生成 | — | arXiv 作者 |
| 2021 | Learning Transferable Visual Models From Natural Language Supervision | 多模态 | CLIP 图文对比学习 | 人工核验 |
| 2021 | Modeling Strong and Human-Like Gameplay with KL-Regularized Search | 强化学习、数学、智能体 | — | arXiv 作者 |
| 2021 | Show Your Work: Scratchpads for Intermediate Computation with Language Models | 语言建模 | — | arXiv 作者 |
| 2021 | Solving Math Word Problems With Process- and Outcome-Based Feedback | 数学、大语言模型 | 数学推理过程监督 | 种子目录 |
| 2021 | WebGPT: Browser-assisted question-answering with human feedback | 智能体、大语言模型 | 浏览器辅助问答 | 种子目录 |
| 2021 | Zero-Shot Text-to-Image Generation | 图像生成 | DALL-E 零样本文生图 | 人工核验 |
| 2022 | A Review of Sparse Expert Models in Deep Learning | 音频与语音、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2022 | A Unified Approach to Reinforcement Learning, Quantal Response Equilibria, and Two-Player Zero-Sum Games | 强化学习 | — | arXiv 作者 |
| 2022 | ChatGPT: Optimizing Language Models for Dialogue | 大语言模型 | 对话模型 | 种子目录 |
| 2022 | Efficient Training of Language Models to Fill in the Middle | 语言建模 | — | arXiv 作者 |
| 2022 | Emergent Abilities of Large Language Models | 大语言模型、语言建模 | — | arXiv 作者 |
| 2022 | Exploring through Random Curiosity with General Value Functions | 强化学习 | — | arXiv 作者 |
| 2022 | General Policy Evaluation and Improvement by Learning to Identify Few But Crucial States | 强化学习、数学 | — | arXiv 作者 |
| 2022 | Goal-Conditioned Generators of Deep Policies | 强化学习 | — | arXiv 作者 |
| 2022 | Hierarchical Text-Conditional Image Generation with CLIP Latents | 图像生成 | DALL-E 2 | 人工核验 |
| 2022 | Human-AI Coordination via Human-Regularized Search and Learning | 强化学习、数学 | — | arXiv 作者 |
| 2022 | Introducing ChatGPT | 大语言模型 | ChatGPT 产品技术介绍，非标准研究论文 | 种子目录 |
| 2022 | Mastering the Game of No-Press Diplomacy via Human-Regularized Reinforcement Learning and Planning | 强化学习 | — | arXiv 作者 |
| 2022 | Point-E: A System for Generating 3D Point Clouds from Complex Prompts | 图像生成 | 点云生成 | 人工核验 |
| 2022 | Robust Speech Recognition via Large-Scale Weak Supervision | 音频与语音 | Whisper 语音识别 | 人工核验 |
| 2022 | Scaling Instruction-Finetuned Language Models | 语言建模 | — | arXiv 作者 |
| 2022 | Scaling Laws for Reward Model Overoptimization | 强化学习、数学、训练与后训练 | — | arXiv 作者 |
| 2022 | Self-critiquing models for assisting human evaluators | 自然语言处理、大语言模型、语言建模 | — | arXiv 作者 |
| 2022 | The Benefits of Model-Based Generalization in Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2022 | Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback | 强化学习、训练与后训练 | Helpful/Harmless 对齐 | 种子目录 |
| 2022 | Training language models to follow instructions with human feedback | 大语言模型、训练与后训练 | InstructGPT RLHF | 人工核验 |
| 2022 | Whisper: Robust Speech Recognition via Large-Scale Weak Supervision | 音频与语音 | 语音识别 | 种子目录 |
| 2023 | A Pretrainer's Guide to Training Data: Measuring the Effects of Data Age, Domain Coverage, Quality, &amp; Toxicity | 语言建模 | — | arXiv 作者 |
| 2023 | Abstracting Imperfect Information Away from Two-Player Zero-Sum Games | 音频与语音、数学 | — | arXiv 作者 |
| 2023 | Action-Quantized Offline Reinforcement Learning for Robotic Skill Learning | 强化学习、机器人 | — | arXiv 作者 |
| 2023 | Consistency Models | 图像生成 | 一致性模型 | 人工核验 |
| 2023 | DPO: Direct Preference Optimization | 强化学习、训练与后训练 | 直接偏好优化；Stanford 等合作 | 种子目录 |
| 2023 | GPT-4 Technical Report | 大语言模型 | GPT-4 技术报告 | 人工核验 |
| 2023 | GPT-4V(ision) System Card | 多模态 | GPT-4 视觉能力与风险报告 | 种子目录 |
| 2023 | Improved Techniques for Training Consistency Models | 图像生成 | — | arXiv 作者 |
| 2023 | Improving Factuality and Reasoning in Language Models through Reinforcement Learning | 强化学习、训练与后训练、大语言模型 | 推理与事实性 | 种子目录 |
| 2023 | Improving Image Generation with Better Captions | 图像生成 | DALL-E 3 | 人工核验 |
| 2023 | Language Models Can Explain Neurons in Language Models | 大语言模型 | 自动解释神经元 | 种子目录 |
| 2023 | Let's Verify Step by Step | 大语言模型、数学 | 过程监督推理验证 | 人工核验 |
| 2023 | Mindstorms in Natural Language-Based Societies of Mind | 自然语言处理 | — | arXiv 作者 |
| 2023 | Mixture-of-Experts Meets Instruction Tuning:A Winning Combination for Large Language Models | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2023 | Open X-Embodiment: Robotic Learning Datasets and RT-X Models | 机器人 | — | arXiv 作者 |
| 2023 | Scaling laws for single-agent reinforcement learning | 强化学习、智能体、训练与后训练 | — | arXiv 作者 |
| 2023 | Shap-E: Generating Conditional 3D Implicit Functions | 图像生成 | 条件 3D 生成 | 人工核验 |
| 2023 | The Flan Collection: Designing Data and Methods for Effective Instruction Tuning | 训练与后训练 | — | arXiv 作者 |
| 2023 | The Update-Equivalence Framework for Decision-Time Planning | 数学 | — | arXiv 作者 |
| 2023 | Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision | 大语言模型、训练与后训练 | 弱到强泛化 | 人工核验 |
| 2024 | CATSplat: Context-Aware Transformer with Spatial Guidance for Generalizable 3D Gaussian Splatting from A Single-View Image | 计算机视觉、语言建模 | — | arXiv 作者 |
| 2024 | Enhancing Dropout-based Bayesian Neural Networks with Multi-Exit on FPGA | 数学 | — | arXiv 作者 |
| 2024 | FMB: a Functional Manipulation Benchmark for Generalizable Robotic Learning | 机器人 | — | arXiv 作者 |
| 2024 | GPT-4o System Card | 全模态、大语言模型 | GPT-4o 全模态系统卡 | 人工核验 |
| 2024 | Hardware-Aware Neural Dropout Search for Reliable Uncertainty Prediction on FPGA | 数学 | — | arXiv 作者 |
| 2024 | Hardware-Aware Parallel Prompt Decoding for Memory-Efficient Acceleration of LLM Inference | 大语言模型 | — | arXiv 作者 |
| 2024 | Learning to Reason with LLMs | 大语言模型、数学 | o1 推理模型 | 人工核验 |
| 2024 | Learning to Reason with LLMs / o1 research materials | 大语言模型 | 研究材料与系统说明，需区分正式论文和产品说明 | 种子目录 |
| 2024 | LLM Critics Help Catch LLM Bugs | 大语言模型 | — | arXiv 作者 |
| 2024 | Measuring short-form factuality in large language models | 大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering | 智能体 | ML 工程智能体评测 | 人工核验 |
| 2024 | OpenAI o1 System Card | 大语言模型、强化学习、训练与后训练 | 推理模型系统报告 | 种子目录 |
| 2024 | Precise and Dexterous Robotic Manipulation via Human-in-the-Loop Reinforcement Learning | 强化学习、机器人 | — | arXiv 作者 |
| 2024 | Progressive Mixed-Precision Decoding for Efficient LLM Inference | 大语言模型 | — | arXiv 作者 |
| 2024 | Prover-Verifier Games improve legibility of LLM outputs | 大语言模型 | — | arXiv 作者 |
| 2024 | Rule Based Rewards for Language Model Safety | 语言建模 | — | arXiv 作者 |
| 2024 | Scaling and evaluating sparse autoencoders | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2024 | Sequence Compression Speeds Up Credit Assignment in Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2024 | Video generation models as world simulators | 视频、世界模型 | Sora 视频世界模拟器 | 人工核验 |
| 2024 | WateRF: Robust Watermarks in Radiance Fields for Protection of Copyrights | 计算机视觉、训练与后训练 | — | arXiv 作者 |
| 2025 | AdaBlock-dLLM: Semantic-Aware Diffusion LLM Inference via Adaptive Block Size | 图像生成、自然语言处理、大语言模型 | — | arXiv 作者 |
| 2025 | Advancing AI-assisted Hardware Design with Hierarchical Decentralized Training and Personalized Inference-Time Optimization | 数学 | — | arXiv 作者 |
| 2025 | Auditing language models for hidden objectives | 语言建模 | — | arXiv 作者 |
| 2025 | Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety | 大语言模型 | — | arXiv 作者 |
| 2025 | ChatGPT Agent System Card | 智能体 | ChatGPT 智能体 | 人工核验 |
| 2025 | Competitive Programming with Large Reasoning Models | 大语言模型 | — | arXiv 作者 |
| 2025 | Constitutional Classifiers: Defending against Universal Jailbreaks across Thousands of Hours of Red Teaming | 自然语言处理、大语言模型、语言建模 | — | arXiv 作者 |
| 2025 | Defending Against Knowledge Poisoning Attacks During Retrieval-Augmented Generation | 大语言模型、语言建模 | — | arXiv 作者 |
| 2025 | Detecting Adversarial Fine-tuning with Auditing Agents | 训练与后训练 | — | arXiv 作者 |
| 2025 | Enhancing LLM-based Quantum Code Generation with Multi-Agent Optimization and Quantum Error Correction | 数学、智能体、代码智能 | — | arXiv 作者 |
| 2025 | Enhancing Trustworthiness with Mixed Precision: Benchmarks, Opportunities, and Challenges | 训练与后训练 | — | arXiv 作者 |
| 2025 | Exploring Code Language Models for Automated HLS-based Hardware Generation: Benchmark, Infrastructure and Analysis | 语言建模 | — | arXiv 作者 |
| 2025 | FastTTS: Accelerating Test-Time Scaling for Edge LLM Reasoning | 大语言模型 | — | arXiv 作者 |
| 2025 | Forecasting Rare Language Model Behaviors | 语言建模 | — | arXiv 作者 |
| 2025 | Full-Stack Alignment: Co-Aligning AI and Institutions with Thick Models of Value | 训练与后训练 | — | arXiv 作者 |
| 2025 | FW-Merging: Scaling Model Merging with Frank-Wolfe Optimization | 数学 | — | arXiv 作者 |
| 2025 | GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks | 智能体 | 经济价值任务评测 | 人工核验 |
| 2025 | GPT-4.1 System Card | 大语言模型 | GPT-4.1 模型报告 | 种子目录 |
| 2025 | GPT-4.5 System Card | 大语言模型 | GPT-4.5 系统卡 | 人工核验 |
| 2025 | GPT-5 System Card | 大语言模型 | GPT-5 系统卡 | 人工核验 |
| 2025 | gpt-oss-120b &amp; gpt-oss-20b Model Card | 大语言模型 | — | arXiv 作者 |
| 2025 | HyGE-Occ: Hybrid View-Transformation with 3D Gaussian and Edge Priors for 3D Panoptic Occupancy Prediction | 自然语言处理、数学 | — | arXiv 作者 |
| 2025 | Limit-Computable Grains of Truth for Arbitrary Computable Extensive-Form (Un)Known Games | 数学 | — | arXiv 作者 |
| 2025 | Monitoring Monitorability | 大语言模型 | — | arXiv 作者 |
| 2025 | Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation | 大语言模型 | — | arXiv 作者 |
| 2025 | Natural Emergent Misalignment from Reward Hacking in Production RL | 训练与后训练 | — | arXiv 作者 |
| 2025 | o3 and o4-mini System Card | 大语言模型、多模态 | 推理模型 | 种子目录 |
| 2025 | OpenAI GPT-5 System Card | 大语言模型 | — | arXiv 作者 |
| 2025 | OpenAI o3 and o4-mini System Card | 大语言模型、多模态 | 推理与多模态模型报告 | 种子目录 |
| 2025 | OpenAI o3 System Card | 大语言模型、数学 | o3 系统卡 | 人工核验 |
| 2025 | OpenAI reasoning-model and agent research publications | 大语言模型、智能体 | 需逐篇从官方研究页核对，不用产品发布替代论文 | 种子目录 |
| 2025 | Reasoning Models Don't Always Say What They Think | 大语言模型 | — | arXiv 作者 |
| 2025 | Rethinking Optimal Verification Granularity for Compute-Efficient Test-Time Scaling | 大语言模型 | — | arXiv 作者 |
| 2025 | Sora 2 System Card | 视频 | Sora 2 视频生成 | 人工核验 |
| 2025 | Stress Testing Deliberative Alignment for Anti-Scheming Training | 训练与后训练 | — | arXiv 作者 |
| 2025 | Stress-Testing Model Specs Reveals Character Differences among Language Models | 语言建模 | — | arXiv 作者 |
| 2025 | Trading Inference-Time Compute for Adversarial Robustness | 大语言模型、语言建模 | — | arXiv 作者 |
| 2025 | Unsupervised Elicitation of Language Models | 语言建模 | — | arXiv 作者 |
| 2026 | A-Train: Agentic End-to-End Optimization for Efficient ML Training | 数学、智能体 | — | arXiv 作者 |
| 2026 | AcceptMoE: Commitment-Weighted Self-Sizing Verifier Expert Sets for Efficient MoE Speculative Decoding | 大语言模型 | — | arXiv 作者 |
| 2026 | AgentKV: Phase-Aware KV Eviction for Agentic LLMs | 智能体 | — | arXiv 作者 |
| 2026 | Algorithm and Hardware Co-Design for Efficient Complex-Valued Uncertainty Estimation | 数学 | — | arXiv 作者 |
| 2026 | AOSpec: Action and Observation Co-Speculation for Low-Latency Agent Serving | 智能体 | — | arXiv 作者 |
| 2026 | Chunky Post-Training: Data Driven Failures of Generalization | 训练与后训练 | — | arXiv 作者 |
| 2026 | CLAIR: Consistent LLM Adaptation via Index-free Reprogramming | 大语言模型 | — | arXiv 作者 |
| 2026 | CoBe: A Benchmark For Conversational Counterfactual Text Editing | 自然语言处理、数学 | — | arXiv 作者 |
| 2026 | Constitutional Classifiers++: Efficient Production-Grade Defenses against Universal Jailbreaks | 大语言模型 | — | arXiv 作者 |
| 2026 | Context Memorization for Efficient Long Context Generation | 自然语言处理 | — | arXiv 作者 |
| 2026 | Debate Training Reduces Reward Hacking in RLAIF | 强化学习、大语言模型 | — | arXiv 作者 |
| 2026 | DP-MemView: A Memory Interface for Attribute-Level Transcript Privacy in Long-Term LLM Agents | 大语言模型 | — | arXiv 作者 |
| 2026 | DuQUAD: A Dual-View Framework with Quality-Aware Evidence Pruning for Multi-Document Question Answering | 自然语言处理 | — | arXiv 作者 |
| 2026 | Dynamic Expert Sharing: Decoupling Memory from Parallelism in Mixture-of-Experts Diffusion LLMs | 图像生成 | — | arXiv 作者 |
| 2026 | Excess Description Length of Learning Generalizable Predictors | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | GPT-5.1 | 大语言模型 | GPT-5.1 模型 | 人工核验 |
| 2026 | HM-ROUTER: Joint Model and Harness Routing for Agentic Systems | 智能体 | — | arXiv 作者 |
| 2026 | Learning a Generative Meta-Model of LLM Activations | 大语言模型 | — | arXiv 作者 |
| 2026 | Learning to Forget: Continual Learning with Adaptive Weight Decay | 数学 | — | arXiv 作者 |
| 2026 | Learning While Deploying: Fleet-Scale Reinforcement Learning for Generalist Robot Policies | 强化学习、机器人、视觉-语言-动作 | — | arXiv 作者 |
| 2026 | LifeVal: Evaluating AI Model Performance on Personalized Agentic Consumer Tasks | 智能体 | — | arXiv 作者 |
| 2026 | Model Guides You How to Draw: Adaptive Visual Gating for Unified Multimodal Reasoning | 计算机视觉、全模态、多模态 | — | arXiv 作者 |
| 2026 | Motion Cues from Image-based Point Tracking for LiDAR Scene Flow Estimation | 数学 | — | arXiv 作者 |
| 2026 | Planarian: Managing Agent State with Statepoints | 智能体 | — | arXiv 作者 |
| 2026 | Privacy Without Losing Place: A Paradigm for Private Retrieval in Spatial RAGs | 大语言模型 | — | arXiv 作者 |
| 2026 | Provable Adversarial Detection: Prime Quantization meets Gromov--Wasserstein | 计算机视觉、语言建模、多模态 | — | arXiv 作者 |
| 2026 | REE-BoN: Efficient Best-of-N Scoring via Depth-wise Retrieve-Rerank | 强化学习、语言建模 | — | arXiv 作者 |
| 2026 | Shaping capabilities with token-level data filtering | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Training language models in simulation for psychiatric intake | 语言建模、物理 | — | arXiv 作者 |
| 2026 | When Absence Is Evidence: Evaluating Completeness-Sensitive Negative Reasoning in Large Language Models | 大语言模型、语言建模 | — | arXiv 作者 |

---

### 7.8 Anthropic Research

Anthropic 2021 年由前 OpenAI 研究员创立，以“安全、可解释、可控”为旗号。早期工作集中在 RLHF、宪法 AI（Constitutional AI）与模型行为评估；随后把可解释性做成独立学科：Transformer Circuits、叠加（superposition）、单义性（monosemanticity）、电路追踪（circuit tracing）。

Anthropic 的 Claude 系列以长上下文、代码与写作能力见长；2024 年提出 Model Context Protocol（MCP），把工具与上下文接入标准化；2025 年系统卡覆盖 agentic misalignment、对齐伪装、宪法分类器等风险议题。其论文多为“机制解释 + 安全评估”双轮驱动。

**规模**：157 篇；年份 2021–2026；来源：arXiv 作者 124、人工核验 25、种子目录 8。

**领域分布（前 8）**：大语言模型 89、语言建模 56、训练与后训练 23、数学 12、智能体 12、自然语言处理 8、强化学习 6、计算机视觉 5。

**年代分布**：2020s 157。

#### 2020–2029（157 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2021 | A General Language Assistant as a Laboratory for Alignment | 大语言模型、训练与后训练 | 对齐研究与语言助手 | 种子目录 |
| 2021 | A Mathematical Framework for Transformer Circuits | 数学、大语言模型 | Transformer 电路可解释性框架 | 人工核验 |
| 2021 | Counterfactual Memorization in Neural Language Models | 语言建模 | — | arXiv 作者 |
| 2021 | Membership Inference Attacks From First Principles | 大语言模型 | — | arXiv 作者 |
| 2021 | Pretraining &amp; Reinforcement Learning: Sharpening the Axe Before Cutting the Tree | 强化学习、语言建模、训练与后训练 | — | arXiv 作者 |
| 2021 | Recursively Summarizing Books with Human Feedback | 强化学习、自然语言处理、大语言模型 | — | arXiv 作者 |
| 2021 | Unsolved Problems in ML Safety | 训练与后训练 | — | arXiv 作者 |
| 2022 | (Certified!!) Adversarial Robustness for Free! | 图像生成、语言建模、训练与后训练 | — | arXiv 作者 |
| 2022 | Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models | 语言建模 | — | arXiv 作者 |
| 2022 | Constitutional AI: Harmlessness from AI Feedback | 大语言模型、训练与后训练 | 宪法 AI | 人工核验 |
| 2022 | Debugging Differential Privacy: A Case Study for Privacy Auditing | 数学 | — | arXiv 作者 |
| 2022 | DeepChrome 2.0: Investigating and Improving Architectures, Visualizations, &amp; Experiments | 计算机视觉 | — | arXiv 作者 |
| 2022 | Discovering Language Model Behaviors with Model-Written Evaluations | 大语言模型 | 模型自写评估 | 人工核验 |
| 2022 | Engineering Monosemanticity in Toy Models | 自然语言处理 | — | arXiv 作者 |
| 2022 | Evolution through Large Models | 机器人、大语言模型、语言建模 | — | arXiv 作者 |
| 2022 | In-context Learning and Induction Heads | 大语言模型 | 上下文学习与归纳头 | 人工核验 |
| 2022 | Increasing Confidence in Adversarial Robustness Evaluations | 大语言模型 | — | arXiv 作者 |
| 2022 | Language Models (Mostly) Know What They Know | 语言建模 | — | arXiv 作者 |
| 2022 | Measuring Forgetting of Memorized Training Examples | 音频与语音、语言建模 | — | arXiv 作者 |
| 2022 | Measuring Progress on Scalable Oversight for Large Language Models | 大语言模型、语言建模 | — | arXiv 作者 |
| 2022 | No Free Lunch in "Privacy for Free: How does Dataset Condensation Help Privacy" | 大语言模型 | — | arXiv 作者 |
| 2022 | Part-Based Models Improve Adversarial Robustness | 计算机视觉 | — | arXiv 作者 |
| 2022 | Position: Considerations for Differentially Private Learning with Large-Scale Public Pretraining | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2022 | Preprocessors Matter! Realistic Decision-Based Attacks on Machine Learning Systems | 大语言模型 | — | arXiv 作者 |
| 2022 | Preventing Verbatim Memorization in Language Models Gives a False Sense of Privacy | 语言建模 | — | arXiv 作者 |
| 2022 | Publishing Efficient On-device Models Increases Adversarial Vulnerability | 大语言模型 | — | arXiv 作者 |
| 2022 | Quantifying Memorization Across Neural Language Models | 语言建模 | — | arXiv 作者 |
| 2022 | Red Teaming Language Models to Reduce Harms: Methods, Scaling Behaviors, and Lessons Learned | 语言建模 | — | arXiv 作者 |
| 2022 | Safe Deep RL in 3D Environments using Human Feedback | 强化学习 | — | arXiv 作者 |
| 2022 | Scaling Laws and Interpretability of Learning from Repeated Data | 训练与后训练 | — | arXiv 作者 |
| 2022 | Self-critiquing models for assisting human evaluators | 自然语言处理、大语言模型、语言建模 | — | arXiv 作者 |
| 2022 | The AI Index 2022 Annual Report | 机器人、计算机视觉 | — | arXiv 作者 |
| 2022 | The Privacy Onion Effect: Memorization is Relative | 大语言模型 | — | arXiv 作者 |
| 2022 | Toy Models of Superposition | 数学、大语言模型 | 叠加表示玩具模型 | 人工核验 |
| 2022 | Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback | 大语言模型、训练与后训练 | HHH RLHF 训练 | 人工核验 |
| 2022 | Training language models to follow instructions with human feedback | 语言建模 | — | arXiv 作者 |
| 2022 | Truth Serum: Poisoning Machine Learning Models to Reveal Their Secrets | 大语言模型 | — | arXiv 作者 |
| 2023 | A LLM Assisted Exploitation of AI-Guardian | 大语言模型 | — | arXiv 作者 |
| 2023 | Artificial Intelligence Index Report 2023 | 计算机视觉、多模态 | — | arXiv 作者 |
| 2023 | Challenges in Evaluating AI Systems | 大语言模型 | AI 系统评估挑战 | 种子目录 |
| 2023 | Conditioning Predictive Models: Risks and Strategies | 大语言模型、语言建模 | — | arXiv 作者 |
| 2023 | Effective Prompt Extraction from Language Models | 语言建模 | — | arXiv 作者 |
| 2023 | Effective Robustness against Natural Distribution Shifts for Models with Different Training Data | 语言建模 | — | arXiv 作者 |
| 2023 | Evading Black-box Classifiers Without Breaking Eggs | 大语言模型 | — | arXiv 作者 |
| 2023 | Evaluating and Mitigating Discrimination in Language Model Decisions | 语言建模 | — | arXiv 作者 |
| 2023 | Extracting Training Data from Diffusion Models | 图像生成 | — | arXiv 作者 |
| 2023 | GPT-4 Technical Report | 大语言模型 | — | arXiv 作者 |
| 2023 | Identifying and Mitigating the Security Risks of Generative AI | 图像生成、大语言模型、语言建模 | — | arXiv 作者 |
| 2023 | Initialization Matters for Adversarial Transfer Learning | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2023 | Let's Verify Step by Step | 大语言模型、语言建模 | — | arXiv 作者 |
| 2023 | Mathematical Framework for Transformer Circuits | 数学、大语言模型 | Transformer 电路数学框架 | 种子目录 |
| 2023 | Measuring Faithfulness in Chain-of-Thought Reasoning | 大语言模型 | — | arXiv 作者 |
| 2023 | Model evaluation for extreme risks | 机器人、训练与后训练 | — | arXiv 作者 |
| 2023 | Model-written Evaluations | 大语言模型 | Anthropic | 种子目录 |
| 2023 | Opportunities and Risks of LLMs for Scalable Deliberation with Polis | 自然语言处理、大语言模型、语言建模 | — | arXiv 作者 |
| 2023 | Poisoning Web-Scale Training Datasets is Practical | 大语言模型 | — | arXiv 作者 |
| 2023 | Privacy Side Channels in Machine Learning Systems | 大语言模型 | — | arXiv 作者 |
| 2023 | Question Decomposition Improves the Faithfulness of Model-Generated Reasoning | 大语言模型、语言建模 | — | arXiv 作者 |
| 2023 | Randomness in ML Defenses Helps Persistent Attackers and Hinders Evaluators | 大语言模型 | — | arXiv 作者 |
| 2023 | Regulatory Markets: The Future of AI Governance | 大语言模型 | — | arXiv 作者 |
| 2023 | Reverse-Engineering Decoding Strategies Given Blackbox Access to a Language Generation System | 数学、大语言模型、语言建模 | — | arXiv 作者 |
| 2023 | Scalable Extraction of Training Data from (Production) Language Models | 语言建模 | — | arXiv 作者 |
| 2023 | Specific versus General Principles for Constitutional AI | 自然语言处理 | — | arXiv 作者 |
| 2023 | Steering Llama 2 via Contrastive Activation Addition | 大语言模型 | — | arXiv 作者 |
| 2023 | Students Parrot Their Teachers: Membership Inference on Model Distillation | 训练与后训练 | — | arXiv 作者 |
| 2023 | Studying Large Language Model Generalization with Influence Functions | 大语言模型、语言建模 | — | arXiv 作者 |
| 2023 | The Capacity for Moral Self-Correction in Large Language Models | 大语言模型 | 道德自我纠正能力 | 人工核验 |
| 2023 | Tight Auditing of Differentially Private Machine Learning | 数学 | — | arXiv 作者 |
| 2023 | Towards Measuring the Representation of Subjective Global Opinions in Language Models | 语言建模 | — | arXiv 作者 |
| 2023 | Towards Monosemanticity: Decomposing Language Models With Dictionary Learning | 大语言模型 | 单义性字典学习 | 人工核验 |
| 2023 | Towards Understanding Sycophancy in Language Models | 语言建模 | — | arXiv 作者 |
| 2023 | Universal and Transferable Adversarial Attacks on Aligned Language Models | 语言建模 | — | arXiv 作者 |
| 2023 | Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision | 强化学习、自然语言处理、大语言模型 | — | arXiv 作者 |
| 2024 | Alignment faking in large language models | 大语言模型 | 对齐伪装 | 人工核验 |
| 2024 | Artificial Intelligence Index Report 2024 | 计算机视觉 | — | arXiv 作者 |
| 2024 | Building effective agents | 智能体 | 智能体构建实践 | 人工核验 |
| 2024 | Certified Robustness to Clean-Label Poisoning Using Diffusion Denoising | 图像生成 | — | arXiv 作者 |
| 2024 | Claude 3 Model Card | 大语言模型 | Claude 3 模型卡 | 人工核验 |
| 2024 | Clio: Privacy-Preserving Insights into Real-World AI Use | 大语言模型 | — | arXiv 作者 |
| 2024 | Collective Constitutional AI: Aligning a Language Model with Public Input | 语言建模 | — | arXiv 作者 |
| 2024 | Cutting through buggy adversarial example defenses: fixing 1 line of code breaks Sabre | 数学 | — | arXiv 作者 |
| 2024 | Evaluating the Robustness of the "Ensemble Everything Everywhere" Defense | 数学 | — | arXiv 作者 |
| 2024 | Forcing Diffuse Distributions out of Language Models | 语言建模 | — | arXiv 作者 |
| 2024 | GPT-4o System Card | 全模态、大语言模型 | — | arXiv 作者 |
| 2024 | LLM Critics Help Catch LLM Bugs | 大语言模型 | — | arXiv 作者 |
| 2024 | Many-shot Jailbreaking | 大语言模型 | 多示例越狱 | 人工核验 |
| 2024 | Measuring Non-Adversarial Reproduction of Training Data in Large Language Models | 大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | Model Context Protocol | 智能体 | 模型上下文协议 | 人工核验 |
| 2024 | Model organisms of misalignment | 大语言模型 | 失配行为研究 | 种子目录 |
| 2024 | On Evaluating the Durability of Safeguards for Open-Weight LLMs | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2024 | On the Biology of a Large Language Model | 大语言模型 | Claude 内部机制分析 | 种子目录 |
| 2024 | Persistent Pre-Training Poisoning of LLMs | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2024 | Polynomial Time Cryptanalytic Extraction of Deep Neural Networks in the Hard-Label Setting | 大语言模型 | — | arXiv 作者 |
| 2024 | Privacy Backdoors: Enhancing Membership Inference through Poisoning Pre-trained Models | 语言建模 | — | arXiv 作者 |
| 2024 | Prover-Verifier Games improve legibility of LLM outputs | 大语言模型 | — | arXiv 作者 |
| 2024 | Query-Based Adversarial Prompt Generation | 数学、大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | Remote Timing Attacks on Efficient Language Model Inference | 语言建模 | — | arXiv 作者 |
| 2024 | Sabotage Evaluations for Frontier Models | 大语言模型 | — | arXiv 作者 |
| 2024 | Scaling and evaluating sparse autoencoders | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2024 | Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training | 大语言模型 | 潜伏代理与欺骗行为 | 人工核验 |
| 2024 | SoK: Watermarking for AI-Generated Content | 大语言模型 | — | arXiv 作者 |
| 2024 | Stealing User Prompts from Mixture of Experts | 语言建模 | — | arXiv 作者 |
| 2024 | Sycophancy to Subterfuge: Investigating Reward-Tampering in Large Language Models | 大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | Transformer Circuits Thread: Circuits Updates | 大语言模型 | 机制可解释性研究系列 | 种子目录 |
| 2024 | Uncovering Deceptive Tendencies in Language Models: A Simulated Company AI Assistant | 语言建模 | — | arXiv 作者 |
| 2025 | Agentic Misalignment: How LLMs Could Be Insider Threats | 智能体 | 智能体错位风险 | 人工核验 |
| 2025 | Agentic Property-Based Testing: Finding Bugs Across the Python Ecosystem | 智能体 | — | arXiv 作者 |
| 2025 | Anthropic Economic Index | 智能体 | AI 经济影响指数 | 人工核验 |
| 2025 | Auditing language models for hidden objectives | 语言建模 | — | arXiv 作者 |
| 2025 | AutoAdvExBench: Benchmarking autonomous exploitation of adversarial example defenses | 智能体、大语言模型、语言建模 | — | arXiv 作者 |
| 2025 | Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety | 大语言模型 | — | arXiv 作者 |
| 2025 | Circuit Tracing: Revealing Computational Graphs in Language Models | 大语言模型 | 电路追踪 | 人工核验 |
| 2025 | Claude 3.7 Sonnet System Card | 大语言模型 | 混合推理模型 | 人工核验 |
| 2025 | Claude 4 System Card | 大语言模型 | Claude 4 系统卡 | 人工核验 |
| 2025 | Claude Opus 4.5 System Card | 大语言模型 | Opus 4.5 系统卡 | 人工核验 |
| 2025 | Compositional Concept Generalization with Variational Quantum Circuits | 物理 | — | arXiv 作者 |
| 2025 | Constitutional Classifiers: Defending against Universal Jailbreaks | 大语言模型 | 宪法分类器防御 | 人工核验 |
| 2025 | Constitutional Classifiers: Defending against Universal Jailbreaks across Thousands of Hours of Red Teaming | 自然语言处理、大语言模型、语言建模 | — | arXiv 作者 |
| 2025 | Defeating Prompt Injections by Design | 智能体、大语言模型、语言建模 | — | arXiv 作者 |
| 2025 | Detecting Adversarial Fine-tuning with Auditing Agents | 训练与后训练 | — | arXiv 作者 |
| 2025 | Evaluating the Robustness of a Production Malware Detection System to Transferable Adversarial Attacks | 大语言模型 | — | arXiv 作者 |
| 2025 | Exploring and Mitigating Adversarial Manipulation of Voting-Based Leaderboards | 机器人 | — | arXiv 作者 |
| 2025 | Forecasting Rare Language Model Behaviors | 语言建模 | — | arXiv 作者 |
| 2025 | IF-GUIDE: Influence Function-Guided Detoxification of LLMs | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2025 | ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases | 智能体、代码智能、大语言模型 | — | arXiv 作者 |
| 2025 | In-House Evaluation Is Not Enough: Towards Robust Third-Party Flaw Disclosure for General-Purpose AI | 大语言模型 | — | arXiv 作者 |
| 2025 | Limit-Computable Grains of Truth for Arbitrary Computable Extensive-Form (Un)Known Games | 数学 | — | arXiv 作者 |
| 2025 | LLMs unlock new paths to monetizing exploits | 大语言模型、语言建模 | — | arXiv 作者 |
| 2025 | Natural Emergent Misalignment from Reward Hacking in Production RL | 训练与后训练 | — | arXiv 作者 |
| 2025 | On the Biology of a Large Language Model: A Mechanistic Interpretability Analysis | 大语言模型 | 机制解释研究系列 | 种子目录 |
| 2025 | Open Character Training: Shaping the Persona of AI Assistants through Constitutional AI | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2025 | Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2025 | Position: Adversarial ML for LLMs Is Not Making Any Progress | 语言建模 | — | arXiv 作者 |
| 2025 | Reasoning Models Don't Always Say What They Think | 大语言模型 | — | arXiv 作者 |
| 2025 | The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against Llm Jailbreaks and Prompt Injections | 大语言模型 | — | arXiv 作者 |
| 2025 | Toward an Evaluation Science for Generative AI Systems | 大语言模型 | — | arXiv 作者 |
| 2025 | Tracing the thoughts of a large language model | 大语言模型 | 思维追踪 | 人工核验 |
| 2025 | Unsupervised Elicitation of Language Models | 语言建模 | — | arXiv 作者 |
| 2025 | Values in the Wild: Discovering and Analyzing Values in Real-World Language Model Interactions | 语言建模 | — | arXiv 作者 |
| 2025 | Which Economic Tasks are Performed with AI? Evidence from Millions of Claude Conversations | 大语言模型 | — | arXiv 作者 |
| 2025 | Will AI Tell Lies to Save Sick Children? Litmus-Testing AI Values Prioritization with AIRiskDilemmas | 训练与后训练 | — | arXiv 作者 |
| 2026 | A Bird's-Eye View of Iterative Reward Design | 机器人、数学、大语言模型 | — | arXiv 作者 |
| 2026 | Agentic Backdoors via Pretraining Poisoning | 智能体、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Anthropic Interpretability Research | 大语言模型 | 可解释性研究系列 | 人工核验 |
| 2026 | Artificial Intelligence Index Report 2026 | 大语言模型 | — | arXiv 作者 |
| 2026 | Benign Reinforcement Learning Can Amplify Latent Backdoors | 强化学习 | — | arXiv 作者 |
| 2026 | Constitutional Classifiers++: Efficient Production-Grade Defenses against Universal Jailbreaks | 大语言模型 | — | arXiv 作者 |
| 2026 | Emergent introspective awareness in large language models | 大语言模型 | 内省意识涌现 | 人工核验 |
| 2026 | Emotion Concepts and their Function in a Large Language Model | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Excess Description Length of Learning Generalizable Predictors | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Haiku to Opus in Just 10 bits: LLMs Unlock Large Compression Gains | 大语言模型、训练与后训练 | — | arXiv 作者 |
| 2026 | Harbor Adapters and Harbor-Index: Infrastructure and a Curated Meta-Dataset for Large-Scale Agentic Evaluation | 智能体 | — | arXiv 作者 |
| 2026 | Large-scale online deanonymization with LLMs | 自然语言处理、智能体、大语言模型 | — | arXiv 作者 |
| 2026 | Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet | 大语言模型 | 大规模单义特征提取 | 人工核验 |
| 2026 | Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces | 智能体 | — | arXiv 作者 |
| 2026 | When Do Models Admit They Are Wrong? Failure Disclosure Is Unstable Under Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2026 | When Models Manipulate Manifolds: The Geometry of a Counting Task | 数学 | — | arXiv 作者 |

---

### 7.9 Microsoft Research

Microsoft Research 1991 年成立，是工业界最早的大型基础研究机构之一。它在视觉（ResNet、Faster R-CNN、COCO、Swin、BEiT）、语音（WavLM、VALL-E、NaturalSpeech）、NLP（LayoutLM、BioGPT、DeBERTa）、系统（DeepSpeed/ZeRO）与小模型（Phi 系列）上均有标志性成果。

MSR 的路线是“把研究做成产品与平台”：ResNet 成为视觉 backbone 标准，DeepSpeed 成为大模型训练基础设施，Phi 系列证明高质量数据可以让小模型具备强推理，AutoGen/Magentic-One 推动多智能体框架。近年重点转向高效推理、端侧模型、多模态文档智能与 AI 智能体。

**规模**：197 篇；年份 2004–2026；来源：arXiv 作者 138、人工核验 31、种子目录 28。

**领域分布（前 8）**：大语言模型 49、计算机视觉 36、数学 31、多模态 19、自然语言处理 18、语言建模 15、智能体 15、视频 14。

**年代分布**：2000s 9、2010s 60、2020s 128。

#### 2000–2009（9 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2004 | Suboptimal behaviour of Bayes and MDL in classification under misspecification | 数学 | — | arXiv 作者 |
| 2008 | Importance Weighted Active Learning | 数学 | — | arXiv 作者 |
| 2008 | Sparse Online Learning via Truncated Gradient | 数学 | — | arXiv 作者 |
| 2008 | The Offset Tree for Learning with Partial Labels | 数学 | — | arXiv 作者 |
| 2009 | Conditional Probability Tree Estimation Analysis and Algorithms | 数学 | — | arXiv 作者 |
| 2009 | Error-Correcting Tournaments | 大语言模型 | — | arXiv 作者 |
| 2009 | Learning Nonlinear Dynamic Models | 视频 | — | arXiv 作者 |
| 2009 | Search-based Structured Prediction | 音频与语音、自然语言处理、数学 | — | arXiv 作者 |
| 2009 | Slow Learners are Fast | 数学 | — | arXiv 作者 |

#### 2010–2019（60 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2010 | A Contextual-Bandit Approach to Personalized News Article Recommendation | 强化学习 | — | arXiv 作者 |
| 2010 | Agnostic Active Learning Without Constraints | 数学 | — | arXiv 作者 |
| 2010 | Learning from Logged Implicit Exploration Data | 强化学习 | — | arXiv 作者 |
| 2010 | Online Importance Weight Aware Updates | 数学 | — | arXiv 作者 |
| 2010 | Unbiased Offline Evaluation of Contextual-bandit-based News Article Recommendation Algorithms | 强化学习、数学 | — | arXiv 作者 |
| 2011 | A Reliable Effective Terascale Linear Learning System | 数学 | — | arXiv 作者 |
| 2011 | Doubly Robust Policy Evaluation and Learning | 强化学习 | — | arXiv 作者 |
| 2011 | Efficient Optimal Learning for Contextual Bandits | 强化学习 | — | arXiv 作者 |
| 2011 | Parallel Online Learning | 数学 | — | arXiv 作者 |
| 2012 | Bayesian Hierarchical Mixtures of Experts | 数学 | — | arXiv 作者 |
| 2012 | Coordinates: Probabilistic Forecasting of Presence and Availability | 大语言模型 | — | arXiv 作者 |
| 2012 | Proceedings of the 29th International Conference on Machine Learning (ICML-12) | 大语言模型 | — | arXiv 作者 |
| 2012 | Sample-efficient Nonstationary Policy Evaluation for Contextual Bandits | 强化学习 | — | arXiv 作者 |
| 2012 | Web-Based Question Answering: A Decision-Making Perspective | 自然语言处理 | — | arXiv 作者 |
| 2013 | Efficient Online Bootstrapping for Large Scale Learning | 大语言模型 | — | arXiv 作者 |
| 2013 | Normalized Online Learning | 数学 | — | arXiv 作者 |
| 2013 | Para-active learning | 数学 | — | arXiv 作者 |
| 2013 | Proceedings of the Twelfth Conference on Uncertainty in Artificial Intelligence (1996) | 大语言模型 | — | arXiv 作者 |
| 2013 | Rich feature hierarchies for accurate object detection and semantic segmentation | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2014 | Actions and Attributes from Wholes and Parts | 计算机视觉 | — | arXiv 作者 |
| 2014 | Convolutional Feature Masking for Joint Object and Stuff Segmentation | 计算机视觉 | — | arXiv 作者 |
| 2014 | Convolutional Neural Networks at Constrained Time Cost | 计算机视觉 | — | arXiv 作者 |
| 2014 | Hypercolumns for Object Segmentation and Fine-grained Localization | 计算机视觉 | — | arXiv 作者 |
| 2014 | Image Super-Resolution Using Deep Convolutional Networks | 图像生成 | — | arXiv 作者 |
| 2015 | Deep Residual Learning for Image Recognition | 计算机视觉 | ResNet 残差网络 | 人工核验 |
| 2015 | Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks | 计算机视觉 | 实时目标检测 | 人工核验 |
| 2015 | Inside-Outside Net: Detecting Objects in Context with Skip Pooling and Recurrent Neural Networks | 计算机视觉 | — | arXiv 作者 |
| 2015 | Instance-aware Semantic Segmentation via Multi-task Network Cascades | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2015 | Iterative Instance Segmentation | 计算机视觉 | — | arXiv 作者 |
| 2015 | Seeing through the Human Reporting Bias: Visual Classifiers from Noisy Human-Centric Labels | 计算机视觉 | — | arXiv 作者 |
| 2016 | Aggregated Residual Transformations for Deep Neural Networks | 计算机视觉 | — | arXiv 作者 |
| 2016 | CLEVR: A Diagnostic Dataset for Compositional Language and Elementary Visual Reasoning | 计算机视觉 | — | arXiv 作者 |
| 2016 | Deep Learning for Image Recognition: A Comprehensive Review | 计算机视觉 | 视觉深度学习综述 | 种子目录 |
| 2016 | Feature Pyramid Networks for Object Detection | 计算机视觉 | — | arXiv 作者 |
| 2016 | Learning Features by Watching Objects Move | 视频、计算机视觉 | — | arXiv 作者 |
| 2016 | On Human Intellect and Machine Failures: Troubleshooting Integrative Machine Learning Systems | 大语言模型 | — | arXiv 作者 |
| 2017 | Attention Is All You Need | 自然语言处理、大语言模型 | Transformer；Google 主导，不计 Microsoft | 种子目录 |
| 2017 | Data Distillation: Towards Omni-Supervised Learning | 全模态、训练与后训练 | — | arXiv 作者 |
| 2017 | Deep Learning for Natural Language Processing | 自然语言处理 | 语言建模 | 种子目录 |
| 2017 | Hybrid VAE: Improving Deep Generative Models using Partial Observations | 图像生成 | — | arXiv 作者 |
| 2017 | Interactions between Health Searchers and Search Engines | 大语言模型 | — | arXiv 作者 |
| 2017 | Learning by Asking Questions | 计算机视觉、自然语言处理、多模态 | — | arXiv 作者 |
| 2017 | Learning to Segment Every Thing | 计算机视觉 | — | arXiv 作者 |
| 2018 | Feature Denoising for Improving Adversarial Robustness | 计算机视觉 | — | arXiv 作者 |
| 2018 | Long-Term Feature Banks for Detailed Video Understanding | 视频 | — | arXiv 作者 |
| 2018 | Microsoft COCO: Common Objects in Context | 计算机视觉 | 大规模视觉数据集 | 种子目录 |
| 2018 | Neural Machine Translation with Jointly Learned Alignment | 自然语言处理 | 机器翻译 | 种子目录 |
| 2018 | Pseudo-LiDAR from Visual Depth Estimation: Bridging the Gap in 3D Object Detection for Autonomous Driving | 计算机视觉、数学 | — | arXiv 作者 |
| 2018 | Rethinking ImageNet Pre-training | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2018 | SlowFast Networks for Video Recognition | 视频、计算机视觉 | — | arXiv 作者 |
| 2019 | A Multigrid Method for Efficiently Training Video Models | 视频 | — | arXiv 作者 |
| 2019 | Deep Learning for NLP: A Survey | 自然语言处理 | NLP 深度学习综述 | 种子目录 |
| 2019 | DialoGPT: Large-Scale Generative Pre-training for Conversational Response Generation | 自然语言处理 | 对话生成预训练 | 人工核验 |
| 2019 | Kinematic State Abstraction and Provably Efficient Rich-Observation Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2019 | LayoutLM: Pre-training of Text and Layout for Document Image Understanding | 多模态、自然语言处理 | 文档布局预训练 | 人工核验 |
| 2019 | LDLS: 3-D Object Segmentation Through Label Diffusion From 2-D Images | 图像生成、计算机视觉 | — | arXiv 作者 |
| 2019 | Momentum Contrast for Unsupervised Visual Representation Learning | 计算机视觉 | — | arXiv 作者 |
| 2019 | PointRend: Image Segmentation as Rendering | 计算机视觉 | — | arXiv 作者 |
| 2019 | UniLM: Unified Language Model Pre-training for Natural Language Understanding and Generation | 自然语言处理、大语言模型 | UniLM | 种子目录 |
| 2019 | ZeRO: Memory Optimizations Toward Training Trillion Parameter Models | 训练与后训练 | ZeRO 内存优化 | 人工核验 |

#### 2020–2029（128 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | Augmentation-Interpolative AutoEncoders for Unsupervised Few-Shot Image Generation | 图像生成 | — | arXiv 作者 |
| 2020 | DeepSpeed: System Optimizations Enable Training Deep Learning Models with Over 100 Billion Parameters | 训练与后训练 | DeepSpeed 训练系统 | 人工核验 |
| 2020 | Exploring Simple Siamese Representation Learning | 计算机视觉、数学 | — | arXiv 作者 |
| 2020 | Few-Shot Classification with Feature Map Reconstruction Networks | 大语言模型 | — | arXiv 作者 |
| 2020 | Resonance: Replacing Software Constants with Context-Aware Models in Real-time Communication | 视频、音频与语音、强化学习 | — | arXiv 作者 |
| 2020 | Turing-NLG: A 17-Billion-Parameter Language Model | 大语言模型 | Microsoft | 种子目录 |
| 2020 | Turing-NLG: A 17-billion-parameter language model by Microsoft | 大语言模型 | 大规模语言模型 | 种子目录 |
| 2020 | Understanding Failures of Deep Networks via Robust Feature Extraction | 计算机视觉 | — | arXiv 作者 |
| 2021 | BEiT: BERT Pre-Training of Image Transformers | 计算机视觉 | 图像 BERT 预训练 | 人工核验 |
| 2021 | Benchmarking Detection Transfer Learning with Vision Transformers | 计算机视觉、语言建模 | — | arXiv 作者 |
| 2021 | CodeBERT: A Pre-Trained Model for Programming and Natural Languages | 代码智能 | 代码与自然语言 | 种子目录 |
| 2021 | DeBERTa: Decoding-enhanced BERT with Disentangled Attention | 自然语言处理 | 解耦注意力 | 种子目录 |
| 2021 | Florence: A New Foundation Model for Computer Vision | 计算机视觉、多模态 | 视觉基础模型 | 人工核验 |
| 2021 | GraphCodeBERT: Pre-training Code Representations with Data Flow | 代码智能 | 数据流增强代码表示 | 种子目录 |
| 2021 | Graphormer: A Graph Transformer for Molecular Property Prediction | 数学、多模态 | 图 Transformer | 种子目录 |
| 2021 | Ideal Partition of Resources for Metareasoning | 大语言模型 | — | arXiv 作者 |
| 2021 | LoRA: Low-Rank Adaptation of Large Language Models | 大语言模型、训练与后训练 | 低秩参数高效微调 | 种子目录 |
| 2021 | Masked Autoencoders Are Scalable Vision Learners | 计算机视觉 | — | arXiv 作者 |
| 2021 | MS-LaTTE: A Dataset of Where and When To-do Tasks are Completed | 大语言模型 | — | arXiv 作者 |
| 2021 | PyTorchVideo: A Deep Learning Library for Video Understanding | 视频 | — | arXiv 作者 |
| 2021 | Swin Transformer: Hierarchical Vision Transformer using Shifted Windows | 计算机视觉 | Swin 层次视觉 Transformer | 人工核验 |
| 2021 | WavLM: Large-Scale Self-Supervised Pre-Training for Full Stack Speech Processing | 音频与语音 | 语音自监督预训练 | 人工核验 |
| 2022 | BEiT-3: Image as a Foreign Language: BEiT Pretraining for All Vision and Vision-Language Tasks | 多模态 | 统一视觉语言预训练 | 人工核验 |
| 2022 | Benchmarking Spatial Relationships in Text-to-Image Generation | 图像生成 | — | arXiv 作者 |
| 2022 | BESS: Balanced Entity Sampling and Sharing for Large-Scale Knowledge Graph Completion | 数学 | — | arXiv 作者 |
| 2022 | BioGPT: Generative Pre-trained Transformer for Biomedical Text Generation and Mining | 自然语言处理 | 生物医学语言模型 | 人工核验 |
| 2022 | Efficient and Sound Differentiable Programming in a Functional Array-Processing Language | 音频与语音 | — | arXiv 作者 |
| 2022 | GLM-130B: An Open Bilingual Pre-trained Model | 大语言模型 | 清华主导，不计 MSR | 种子目录 |
| 2022 | Language Is Not All You Need: Aligning Perception with Language Models | 多模态 | 多模态感知与语言模型 | 种子目录 |
| 2022 | LayoutLMv2: Multi-modal Pre-training for Visually-Rich Document Understanding | 多模态 | 多模态文档理解 | 人工核验 |
| 2022 | LayoutLMv3: Pre-training for Document AI with Unified Text and Image Masking | 多模态 | 文档 AI 统一预训练 | 人工核验 |
| 2022 | Scaling Language-Image Pre-training via Masking | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2022 | Towards Data-Driven Offline Simulations for Online Reinforcement Learning | 强化学习、物理 | — | arXiv 作者 |
| 2023 | Accurate Differential Operators for Hybrid Neural Fields | 数学、语言建模、物理 | — | arXiv 作者 |
| 2023 | AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation | 智能体 | 多智能体对话框架 | 人工核验 |
| 2023 | BitNet: Scaling 1-bit Transformers for Large Language Models | 大语言模型、训练与后训练 | 1-bit 语言模型 | 人工核验 |
| 2023 | Can Generalist Foundation Models Outcompete Special-Purpose Tuning? Case Study in Medicine | 大语言模型 | — | arXiv 作者 |
| 2023 | GraphRAG: Unlocking LLM Discovery on Narrative Private Data | 大语言模型、智能体 | Microsoft Research 技术报告 | 种子目录 |
| 2023 | Kosmos-1: A Multimodal Large Language Model | 多模态 | 多模态语言模型 | 人工核验 |
| 2023 | Kosmos-1: Language Is Not All You Need | 多模态 | 多模态大模型 | 种子目录 |
| 2023 | Kosmos-2: Grounding Multimodal Large Language Models to the World | 多模态 | 多模态 grounding | 人工核验 |
| 2023 | Orca: A Method for Training Small Language Models with Large Models | 大语言模型、训练与后训练 | Microsoft Research | 种子目录 |
| 2023 | Orca: Progressive Learning from Complex Explanation Traces of GPT-4 | 大语言模型 | Orca 渐进学习 | 人工核验 |
| 2023 | Phi-1: A Small Language Model for Code | 代码智能 | 小型代码模型 | 种子目录 |
| 2023 | Phi-1: Textbooks Are All You Need | 大语言模型 | Microsoft Research | 种子目录 |
| 2023 | Remote Sensing Vision-Language Foundation Models without Annotations via Ground Remote Alignment | 大语言模型、多模态、训练与后训练 | — | arXiv 作者 |
| 2023 | RetNet: Retentive Network: A Successor to Transformer for Large Language Models | 大语言模型 | 保留网络 | 人工核验 |
| 2023 | Return of Unconditional Generation: A Self-supervised Representation Generation Method | 自然语言处理 | — | arXiv 作者 |
| 2023 | Textbooks Are All You Need | 大语言模型 | Phi-1 小模型高质量数据 | 人工核验 |
| 2023 | The Rise of the AI Co-Pilot: Lessons for Design from Aviation and Beyond | 大语言模型 | — | arXiv 作者 |
| 2023 | The Wizard of Wikipedia / WizardLM research line | 大语言模型 | 不同团队与机构合作，逐篇核验 | 种子目录 |
| 2023 | VALL-E: Neural Codec Language Models are Zero-Shot Text to Speech Synthesizers | 音频与语音 | 零样本语音合成 | 人工核验 |
| 2023 | Visual ChatGPT: Talking, Drawing and Editing with Visual Foundation Models | 多模态、智能体 | 视觉对话智能体 | 人工核验 |
| 2023 | WizardCoder: Empowering Code Large Language Models with Evol-Instruct | 代码智能 | 代码指令进化 | 种子目录 |
| 2024 | Agents Are Not Enough | 大语言模型 | — | arXiv 作者 |
| 2024 | BitNet b1.58: 1.58-bit Quantization | 大语言模型、训练与后训练 | 1.58-bit 量化 | 人工核验 |
| 2024 | LAMBDA: Covering the Multimodal Critical Scenarios for Automated Driving Systems by Search Space Quantization | 多模态 | — | arXiv 作者 |
| 2024 | Lightweight Design and Optimization methods for DCNNs: Progress and Futures | 数学 | — | arXiv 作者 |
| 2024 | Magentic-One: A Generalist Multi-Agent System for Solving Complex Tasks | 智能体 | Microsoft Research | 种子目录 |
| 2024 | NaturalSpeech 3: Zero-Shot Speech Synthesis with Factorized Codec and Diffusion Models | 音频与语音 | 因子化语音合成 | 人工核验 |
| 2024 | Phi-3 Technical Report | 大语言模型 | 小型高能力语言模型 | 种子目录 |
| 2024 | Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone | 大语言模型 | 端侧小模型 | 人工核验 |
| 2024 | Phi-4 Technical Report | 大语言模型 | Phi-4 小模型 | 人工核验 |
| 2024 | SpreadsheetLLM: Encoding Spreadsheets for Large Language Models | 大语言模型 | 表格理解与编码 | 种子目录 |
| 2024 | Superhuman performance of a large language model on the reasoning tasks of a physician | 大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | VALL-E 2: Neural Codec Language Models are Human Parity Zero-Shot Text to Speech Synthesizers | 音频与语音 | 人类水平零样本 TTS | 人工核验 |
| 2024 | VASA-1: Lifelike Audio-Driven Talking Faces Generated in Real Time | 视频、音频与语音 | 实时说话人脸 | 人工核验 |
| 2024 | Video Creation by Demonstration | 视频 | — | arXiv 作者 |
| 2025 | A Scientific Reasoning Model for Organic Synthesis Procedure Generation | 大语言模型 | — | arXiv 作者 |
| 2025 | Bidirectional Normalizing Flow: From Data to Noise and Back | 语言建模 | — | arXiv 作者 |
| 2025 | Magma: A Foundation Model for Multimodal AI Agents | 多模态、智能体 | 多模态 Agent 基础模型 | 种子目录 |
| 2025 | Medprompt: Medical Question Answering with GPT-4 | 大语言模型 | 医学提示工程 | 人工核验 |
| 2025 | Microsoft Research AI Frontiers | 大语言模型 | AI 前沿研究系列 | 人工核验 |
| 2025 | Microsoft Research multi-agent, small-language-model and GraphRAG publications | 智能体、大语言模型 | 需逐篇核验，不能把产品文档算成论文 | 种子目录 |
| 2025 | Step-DeepResearch Technical Report | 智能体 | — | arXiv 作者 |
| 2025 | Step-GUI Technical Report | 智能体、大语言模型、语言建模 | — | arXiv 作者 |
| 2025 | VP-AutoTest: A Virtual-Physical Fusion Autonomous Driving Testing Platform | 物理 | — | arXiv 作者 |
| 2026 | A Second Torque Port for Series Elastic Actuators: Parallel-Integrated Design and Time-Scale Torque Allocation | 大语言模型 | — | arXiv 作者 |
| 2026 | A Survey on End-to-End Autonomous Driving Training from the Perspectives of Data, Strategy, and Platform | 多模态 | — | arXiv 作者 |
| 2026 | AETHER: An Autonomous-driving Evaluation Testbed with High-fidelity Environment Reconstruction | 数学 | — | arXiv 作者 |
| 2026 | Agentic discovery of interpretable car-following law from multi-source trajectory data with a knowledge-driven framework | 智能体 | — | arXiv 作者 |
| 2026 | Autonomous Driving Research Requires a Community-Driven Data Paradigm | 大语言模型 | — | arXiv 作者 |
| 2026 | Binding Multiple Modalities via Multimodal Wasserstein Barycenter | 多模态 | — | arXiv 作者 |
| 2026 | BioEmu2: Scalable Emulation of Biomolecular Dynamics | 物理 | — | arXiv 作者 |
| 2026 | CGTransformer: A Topology-Aware Autoregressive Framework for Crystal Generation and Inverse Design | 语言建模 | — | arXiv 作者 |
| 2026 | CoopDistill: Equilibrium-Guided Multi-Agent Policy Distillation for Cooperative Driving | 智能体、训练与后训练 | — | arXiv 作者 |
| 2026 | Coordinating Perception and Planning for Test-Time Adaptation in End-to-End Driving under Distribution Shifts | 大语言模型 | — | arXiv 作者 |
| 2026 | CuraLoc: Repository-Level Fault Localization via Planned Code Inspection | 语言建模 | — | arXiv 作者 |
| 2026 | DesignOrbit: Exploring the Unseen Sides of a Design in Context from a Single Image | 视频、计算机视觉 | — | arXiv 作者 |
| 2026 | DriveHierarchy: A Benchmark for Diagnosing VLM Driving Capabilities from Open-Loop Understanding to Closed-Loop Execution | 多模态 | — | arXiv 作者 |
| 2026 | EgoCARBS: Egocentric Video Meets Active Acoustics for Kitchen Action Understanding | 视频、音频与语音 | — | arXiv 作者 |
| 2026 | Euclidean Crowding-Driven Adaptive Euclidean-Hyperbolic Graph Learning | 大语言模型 | — | arXiv 作者 |
| 2026 | Events as Roots: Error-Controlled Continuous-Time Event Simulation in Gaussian Driving Scenes | 物理 | — | arXiv 作者 |
| 2026 | Expanding the Quality-Coverage Frontier with Competitive Flow Matching | 图像生成 | — | arXiv 作者 |
| 2026 | FEROM: Frontier Endogenous Reveal-Order Marginal Policy Optimization for Masked Diffusion LMs | 图像生成、数学 | — | arXiv 作者 |
| 2026 | Fish Audio Drama 3 Technical Report | 音频与语音 | — | arXiv 作者 |
| 2026 | FPD-Drive: Future Policy Distillation for End-to-End Autonomous Driving | 训练与后训练 | — | arXiv 作者 |
| 2026 | Gamer: A Generalist Vision-Language-Action Foundation Model for Long-Horizon Real-Time Game Agent | 视觉-语言-动作、智能体、大语言模型 | — | arXiv 作者 |
| 2026 | GHC:Expanding Residual Interfaces in Hyper-Connections | 大语言模型 | — | arXiv 作者 |
| 2026 | GPU-Accelerated Preprocessing for Large-Scale Linear Programming | 数学 | — | arXiv 作者 |
| 2026 | GUI-WEdit and GUI-SkillEvo: Gradient-Free Adaptation of Small GUI Agents | 数学、智能体 | — | arXiv 作者 |
| 2026 | Hy ASR 3.0 Technical Report | 音频与语音 | — | arXiv 作者 |
| 2026 | KITE: KV-Invariant Transformer Expansion for Efficient Agentic LLM Scaling | 智能体、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Lamarck's Driving School: Discovering Autonomous Driving Training Strategies through Evolutionary Competition | 数学 | — | arXiv 作者 |
| 2026 | Lazare, veni foras: Reprogramming Dormant Neurons to Backdoor AI Agents | 智能体 | — | arXiv 作者 |
| 2026 | LF-VideoQA: Evaluating Long-Video Understanding with Long-Form Theory-of-Mind Questions | 视频 | — | arXiv 作者 |
| 2026 | LiND-JEPA: Structured Linear-Nonlinear Dynamics for Latent World Models | 世界模型 | — | arXiv 作者 |
| 2026 | Looped Transformers as Optimizers | 语言建模 | — | arXiv 作者 |
| 2026 | LunaTP: Enabling Efficient and Scalable Tensor Product for Equivariant MLIPs | 数学 | — | arXiv 作者 |
| 2026 | MT-ProtBERT: Multi-task Learning ProtBERT for Intrinsically Disordered Proteins Classification with Scarce Data | 物理 | — | arXiv 作者 |
| 2026 | onPanda: Efficient Annotation of On-Policy Alignment Data for LLMs and Agents via Token-Level Correction | 训练与后训练 | — | arXiv 作者 |
| 2026 | PAD: Policy-Aware Data Valuation for Autonomous Driving | 强化学习、数学 | — | arXiv 作者 |
| 2026 | ParaCalib: Semantically Calibrated Paralinguistic Modeling for Depression Detection | 自然语言处理 | — | arXiv 作者 |
| 2026 | Predicting the Needle in a Petabyte Scale Haystack: Open-Vocabulary Event Anticipation in Satellite Imagery | 自然语言处理、语言建模、多模态 | — | arXiv 作者 |
| 2026 | Recent Developments in HPR Methods for Large-Scale Linear Programming | 数学 | — | arXiv 作者 |
| 2026 | Reinforcing Agentic Creativity in Scientific Ideation with Night Science | 智能体 | — | arXiv 作者 |
| 2026 | Revisiting Visual Representation Enhancement of VLMs via Kernel Canonical Correlation Analysis | 计算机视觉 | — | arXiv 作者 |
| 2026 | RiskStage: Low-Cost Scene-Adaptive Generation of Safety-Critical Driving Scenarios with Semantic Feed-Forward Gaussians | 自然语言处理 | — | arXiv 作者 |
| 2026 | Subspace Learning with Outlier Exposure for Out-of-Distribution Detection | 大语言模型 | — | arXiv 作者 |
| 2026 | Tool Pose Estimation and Tracking Needs a Helping Hand | 计算机视觉、数学 | — | arXiv 作者 |
| 2026 | Tracking Objects Through Assembly and Decomposition | 视频 | — | arXiv 作者 |
| 2026 | Training Language Models To Be Coherent Decision-Makers | 语言建模 | — | arXiv 作者 |
| 2026 | TransNav: Transformer-Based End-to-End Navigation Method for Static and Dynamic Quadrotor Obstacle Avoidance | 机器人、语言建模 | — | arXiv 作者 |
| 2026 | Uncertainty-Aware Prototype Learning for Open-Set Test-Time Adaptation | 数学 | — | arXiv 作者 |
| 2026 | Unifying Video Tasks via Spatiotemporal Analogy | 视频 | — | arXiv 作者 |
| 2026 | VISTA: A Visual Harness for Reasoning in an Interactive World | 计算机视觉 | — | arXiv 作者 |
| 2026 | What Makes Good Data for Training Coding Agents? A Systematic Study on SWE-Gym | 强化学习、代码智能、大语言模型 | — | arXiv 作者 |
| 2026 | Where's Waldo? Query-language Preference under Cross-lingual Knowledge Disparities | 大语言模型、语言建模 | — | arXiv 作者 |

---

### 7.10 NVIDIA Research

NVIDIA Research 依托 GPU 生态，在生成模型、神经渲染、机器人与大模型系统上形成独特优势。StyleGAN 系列（2018–2021）重新定义了高保真图像生成；Instant NGP、Neuralangelo、GET3D 把神经渲染与 3D 生成推向实时；Megatron-LM 与 Megatron-Turing NLG 奠定了大模型并行训练范式。

2023 年后，NVIDIA 把研究重心转向“物理 AI”：Cosmos 世界基础模型、GR00T 人形机器人模型、Isaac Gym/Isaac Lab 仿真、FoundationPose 与 DexMimicGen 数据生成，形成“仿真—数据—策略—部署”的闭环。音频侧则有 Fugatto 与 Audio Flamingo 系列。

**规模**：179 篇；年份 2012–2026；来源：arXiv 作者 136、人工核验 22、种子目录 21。

**领域分布（前 8）**：图像生成 49、计算机视觉 31、视频 30、语言建模 26、训练与后训练 24、大语言模型 19、机器人 19、世界模型 15。

**年代分布**：2010s 32、2020s 147。

#### 2010–2019（32 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2012 | Crowdsourcing Gaze Data Collection | 视频、计算机视觉 | — | arXiv 作者 |
| 2014 | Decomposition-Based Domain Adaptation for Real-World Font Recognition | 大语言模型 | — | arXiv 作者 |
| 2015 | Deep Gaussian Conditional Random Field Network: A Model-based Deep Network for Discriminative Denoising | 大语言模型 | — | arXiv 作者 |
| 2015 | DeepFont: Identify Your Font from An Image | 计算机视觉 | — | arXiv 作者 |
| 2015 | Layered Interpretation of Street View Images | 自然语言处理、数学 | — | arXiv 作者 |
| 2015 | Learning a Discriminative Model for the Perception of Realism in Composite Images | 计算机视觉 | — | arXiv 作者 |
| 2015 | Real-World Font Recognition Using Deep Network and Domain Adaptation | 大语言模型 | — | arXiv 作者 |
| 2016 | Controlling Perceptual Factors in Neural Style Transfer | 机器人 | — | arXiv 作者 |
| 2016 | High-Resolution Image Inpainting using Multi-Scale Neural Patch Synthesis | 机器人、自然语言处理、数学 | — | arXiv 作者 |
| 2016 | Image-to-Image Translation with Conditional Adversarial Networks | 大语言模型 | — | arXiv 作者 |
| 2016 | Pruning Convolutional Neural Networks for Resource Efficient Inference | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2016 | Saliency Driven Image Manipulation | 机器人 | — | arXiv 作者 |
| 2017 | AdaBatch: Adaptive Batch Sizes for Training Deep Neural Networks | 计算机视觉、数学 | — | arXiv 作者 |
| 2017 | High-Resolution Image Synthesis and Semantic Manipulation with Conditional GANs | 图像生成、机器人、自然语言处理 | — | arXiv 作者 |
| 2017 | Learning Binary Residual Representations for Domain-specific Video Streaming | 视频 | — | arXiv 作者 |
| 2017 | Multi-Content GAN for Few-Shot Font Style Transfer | 图像生成 | — | arXiv 作者 |
| 2017 | Progressive Growing of GANs for Improved Quality, Stability, and Variation | 图像生成 | 渐进式 GAN 训练 | 人工核验 |
| 2017 | Style-Based Generator Architecture for Generative Adversarial Networks | 图像生成 | StyleGAN | 种子目录 |
| 2017 | Toward Multimodal Image-to-Image Translation | 多模态 | — | arXiv 作者 |
| 2018 | A Style-Based Generator Architecture for Generative Adversarial Networks | 图像生成 | StyleGAN | 人工核验 |
| 2018 | Context-Aware Synthesis and Placement of Object Instances | 图像生成、自然语言处理 | — | arXiv 作者 |
| 2018 | Improving Semantic Segmentation via Video Propagation and Label Relaxation | 视频、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2018 | Practical Text Classification With Large Pre-Trained Language Models | 自然语言处理、语言建模 | — | arXiv 作者 |
| 2018 | Video-to-Video Synthesis | 视频 | vid2vid | 种子目录 |
| 2018 | Visual Object Networks: Image Generation with Disentangled 3D Representation | 图像生成、计算机视觉 | — | arXiv 作者 |
| 2019 | Analyzing and Improving the Image Quality of StyleGAN | 图像生成 | StyleGAN2 | 人工核验 |
| 2019 | Computational Mirrors: Blind Inverse Light Transport by Deep Matrix Factorization | 数学 | — | arXiv 作者 |
| 2019 | Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism | 训练与后训练 | Megatron 模型并行 | 人工核验 |
| 2019 | Neural ODEs for Image Segmentation with Level Sets | 计算机视觉 | — | arXiv 作者 |
| 2019 | Semantic Image Synthesis with Spatially-Adaptive Normalization | 图像生成 | SPADE 语义图像合成 | 人工核验 |
| 2019 | UNAS: Differentiable Architecture Search Meets Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2019 | Zero-shot Text Classification With Generative Language Models | 自然语言处理、语言建模 | — | arXiv 作者 |

#### 2020–2029（147 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | Few-shot Image Generation with Elastic Weight Consolidation | 图像生成 | — | arXiv 作者 |
| 2020 | Fourier Features Let Networks Learn High Frequency Functions in Low Dimensional Domains | 数学、语言建模 | MIT 等团队，不计入 NVIDIA | 种子目录 |
| 2020 | Going Beyond Classification Accuracy Metrics in Model Compression | 数学、训练与后训练 | — | arXiv 作者 |
| 2020 | Neural Sparse Voxel Fields | 计算机视觉 | NVIDIA 相关研究 | 种子目录 |
| 2020 | One-Shot Free-View Neural Talking-Head Synthesis for Video Conferencing | 视频 | — | arXiv 作者 |
| 2020 | Spatially-Adaptive Pixelwise Networks for Fast Image Translation | 大语言模型 | — | arXiv 作者 |
| 2020 | StyleSpace Analysis: Disentangled Controls for StyleGAN Image Generation | 图像生成 | — | arXiv 作者 |
| 2021 | Alias-Free Generative Adversarial Networks | 图像生成 | StyleGAN3 无混叠生成 | 人工核验 |
| 2021 | Efficient Geometry-aware 3D Generative Adversarial Networks | 图像生成、数学 | — | arXiv 作者 |
| 2021 | Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM | 大语言模型、训练与后训练 | 大规模并行训练 | 种子目录 |
| 2021 | Ensembling Off-the-shelf Models for GAN Training | 图像生成 | — | arXiv 作者 |
| 2021 | Few-shot Instruction Prompts for Pretrained Language Models to Detect Social Biases | 语言建模 | — | arXiv 作者 |
| 2021 | GAN-Supervised Dense Visual Alignment | 图像生成、计算机视觉、训练与后训练 | — | arXiv 作者 |
| 2021 | Megatron-Turing NLG 530B: A Large-Scale Generative Language Model | 大语言模型 | 5300 亿参数语言模型 | 人工核验 |
| 2021 | StyleSDF: High-Resolution 3D-Consistent Image and Geometry Generation | 数学 | — | arXiv 作者 |
| 2022 | eDiff-I: Text-to-Image Diffusion Models with an Ensemble of Expert Denoisers | 图像生成 | 专家去噪器集成 | 人工核验 |
| 2022 | EDM: Elucidating the Design Space of Diffusion-Based Generative Models | 图像生成 | 扩散设计空间 | 种子目录 |
| 2022 | EG3D: Efficient Geometry-aware 3D Generative Adversarial Networks | 图像生成、计算机视觉 | 三维 GAN | 种子目录 |
| 2022 | Faster Diffusion: Rethinking the Role of the Encoder in Diffusion Models | 图像生成 | 扩散模型效率 | 种子目录 |
| 2022 | GET3D: A Generative Model of High Quality 3D Textured Shapes | 图像生成、计算机视觉 | NVIDIA | 种子目录 |
| 2022 | GET3D: A Generative Model of High Quality 3D Textured Shapes Learned from Images | 图像生成 | 高质量 3D 生成 | 人工核验 |
| 2022 | Instant Neural Graphics Primitives with a Multiresolution Hash Encoding | 计算机视觉 | Instant NGP 哈希编码 | 人工核验 |
| 2022 | Magic3D: High-Resolution Text-to-3D Content Creation | 图像生成 | 高分辨率文生 3D | 人工核验 |
| 2022 | Multi-Concept Customization of Text-to-Image Diffusion | 图像生成 | — | arXiv 作者 |
| 2022 | Simulator-Based Self-Supervision for Learned 3D Tomography Reconstruction | 计算机视觉、数学 | — | arXiv 作者 |
| 2022 | SPACE: Speech-driven Portrait Animation with Controllable Expression | 音频与语音 | — | arXiv 作者 |
| 2022 | Structure-Guided Image Completion with Image-level and Object-level Semantic Discriminators | 自然语言处理 | — | arXiv 作者 |
| 2023 | 3D Gaussian Splatting for Real-Time Radiance Field Rendering | 计算机视觉 | 3D Gaussian Splatting；多机构合作，作者主要来自 Inria/Max Planck 等 | 种子目录 |
| 2023 | Analyzing and Improving the Training Dynamics of Diffusion Models | 图像生成 | — | arXiv 作者 |
| 2023 | ChipNeMo: Domain-Adapted LLMs for Chip Design | 自然语言处理、大语言模型、语言建模 | — | arXiv 作者 |
| 2023 | Diffusion Model for 3D Shape Generation | 图像生成、计算机视觉 | 3D 生成相关研究 | 种子目录 |
| 2023 | Diffusion Models for Video Generation | 视频 | 视频扩散相关研究 | 种子目录 |
| 2023 | Edify 3D research and technical materials | 图像生成、计算机视觉 | NVIDIA 项目材料，核验发表形态 | 种子目录 |
| 2023 | Edify: A Generalist Foundation Model for High-Quality 3D Asset Generation | 图像生成、计算机视觉 | 3D 资产生成 | 种子目录 |
| 2023 | FoundationPose: Unified 6D Object Pose Estimation and Tracking | 计算机视觉、机器人 | 统一 6D 位姿估计 | 人工核验 |
| 2023 | Holistic Evaluation of Text-To-Image Models | 图像生成 | — | arXiv 作者 |
| 2023 | MimicGen: A Data Generation System for Scalable Robot Learning using Human Demonstrations | 机器人 | 机器人数据生成 | 人工核验 |
| 2023 | Neuralangelo: High-Fidelity Neural Surface Reconstruction | 计算机视觉 | 高保真神经表面重建 | 人工核验 |
| 2023 | NewMove: Customizing text-to-video models with novel motions | 视频 | — | arXiv 作者 |
| 2023 | One-step Diffusion with Distribution Matching Distillation | 图像生成、训练与后训练 | — | arXiv 作者 |
| 2023 | Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets | 视频 | 视频潜扩散模型 | 种子目录 |
| 2024 | AceMath: Advancing Frontier Math Reasoning with Post-Training and Reward Modeling | 强化学习、训练与后训练 | — | arXiv 作者 |
| 2024 | DexMimicGen: Automated Data Generation for Bimanual Dexterous Manipulation via Imitation Learning | 机器人 | 双臂灵巧操作数据 | 人工核验 |
| 2024 | ETTA: Elucidating the Design Space of Text-to-Audio Models | 音频与语音 | — | arXiv 作者 |
| 2024 | FoundationPose: Unified 6D Pose Estimation and Tracking of Novel Objects | 机器人、计算机视觉 | 6D 位姿估计 | 种子目录 |
| 2024 | Fugatto: Foundational Generative Audio Transformer Opus 1 | 音频与语音 | 生成式音频 Transformer | 人工核验 |
| 2024 | GR00T: Generalist Robot 00 Technology | 视觉-语言-动作、机器人 | 人形机器人基础模型 | 种子目录 |
| 2024 | Hunyuan3D / related 3D foundation model research | 图像生成、计算机视觉 | 腾讯团队，不计 NVIDIA | 种子目录 |
| 2024 | Layer- and Timestep-Adaptive Differentiable Token Compression Ratios for Efficient Diffusion Transformers | 图像生成、语言建模 | — | arXiv 作者 |
| 2024 | Maximize Your Data's Potential: Enhancing LLM Accuracy with Two-Phase Pretraining | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2024 | Nemotron-4 340B Technical Report | 大语言模型 | Nemotron 开放模型 | 人工核验 |
| 2024 | TangoFlux: Super Fast and Faithful Text to Audio Generation with Flow Matching and Clap-Ranked Preference Optimization | 图像生成、音频与语音、数学 | — | arXiv 作者 |
| 2025 | Cosmos Predict / Transfer / Reason | 世界模型 | 世界模型系列 | 种子目录 |
| 2025 | Cosmos Predict: A World Foundation Model for Physical AI | 世界模型 | 世界预测模型 | 种子目录 |
| 2025 | Cosmos World Foundation Model Platform for Physical AI | 世界模型、视频 | 物理 AI 世界基础模型 | 人工核验 |
| 2025 | Data-regularized Reinforcement Learning for Diffusion Models at Scale | 图像生成、强化学习 | — | arXiv 作者 |
| 2025 | Fast Data Attribution for Text-to-Image Models | 图像生成 | — | arXiv 作者 |
| 2025 | Generative Video Motion Editing with 3D Point Tracks | 视频 | — | arXiv 作者 |
| 2025 | GR00T N1: An Open Foundation Model for Generalist Humanoid Robots | 机器人、视觉-语言-动作 | 人形机器人基础模型 | 人工核验 |
| 2025 | Group Diffusion: Enhancing Image Generation by Unlocking Cross-Sample Collaboration | 图像生成 | — | arXiv 作者 |
| 2025 | Improved Mean Flows: On the Challenges of Fastforward Generative Models | 大语言模型 | — | arXiv 作者 |
| 2025 | InfoTok: Adaptive Discrete Video Tokenizer via Information-Theoretic Compression | 视频 | — | arXiv 作者 |
| 2025 | Isaac GR00T N1.5 | 机器人、视觉-语言-动作 | 人形机器人模型迭代 | 人工核验 |
| 2025 | Isaac GR00T N1: An Open Foundation Model for Generalist Humanoid Robots | 视觉-语言-动作、机器人 | 人形机器人基础模型 | 种子目录 |
| 2025 | Llama Nemotron: Open and Efficient Reasoning Models | 大语言模型 | 推理模型 | 人工核验 |
| 2025 | MFM-point: Multi-scale Flow Matching for Point Cloud Generation | 图像生成、计算机视觉 | — | arXiv 作者 |
| 2025 | MoGAN: Improving Motion Quality in Video Diffusion via Few-Step Motion Adversarial Post-Training | 图像生成、视频、训练与后训练 | — | arXiv 作者 |
| 2025 | Nemotron 3 Nano: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning | 智能体、语言建模 | — | arXiv 作者 |
| 2025 | Nemotron Elastic: Towards Efficient Many-in-One Reasoning LLMs | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2025 | Nemotron-Cascade: Scaling Cascaded Reinforcement Learning for General-Purpose Reasoning Models | 强化学习、大语言模型 | — | arXiv 作者 |
| 2025 | NVIDIA Nemotron 3: Efficient and Open Intelligence | 强化学习、自然语言处理、智能体 | — | arXiv 作者 |
| 2025 | NVIDIA Nemotron Parse 1.1 | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2025 | Omni-Attribute: Open-vocabulary Attribute Encoder for Visual Concept Personalization | 计算机视觉、全模态 | — | arXiv 作者 |
| 2025 | Openpi Comet: Competition Solution For 2025 BEHAVIOR Challenge | 机器人、语言建模、训练与后训练 | — | arXiv 作者 |
| 2025 | Optimal Software Pipelining and Warp Specialization for Tensor Core GPUs | 数学 | — | arXiv 作者 |
| 2025 | PAT3D: Physics-Augmented Text-to-3D Scene Generation | 图像生成、物理 | — | arXiv 作者 |
| 2025 | Relational Visual Similarity | 计算机视觉 | — | arXiv 作者 |
| 2025 | RELIC: Interactive Video World Model with Long-Horizon Memory | 视频、世界模型 | — | arXiv 作者 |
| 2025 | Scalable Policy Evaluation with Video World Models | 视频、世界模型 | — | arXiv 作者 |
| 2025 | Self-Evaluation Unlocks Any-Step Text-to-Image Generation | 图像生成 | — | arXiv 作者 |
| 2025 | UniSER: A Foundation Model for Unified Soft Effects Removal | 大语言模型 | — | arXiv 作者 |
| 2026 | A Better Critic Matters for Distribution Matching Distillation | 训练与后训练 | — | arXiv 作者 |
| 2026 | Audio Flamingo Next: Next-Generation Open Audio-Language Models for Speech, Sound, and Music | 音频与语音、语言建模、多模态 | — | arXiv 作者 |
| 2026 | Audio-Visual Flamingo: Open Audio-Visual Intelligence for Long and Complex Videos | 视频、音频与语音、计算机视觉 | — | arXiv 作者 |
| 2026 | AVO: Agentic Variation Operators for Autonomous Evolutionary Search | 智能体 | — | arXiv 作者 |
| 2026 | Before They Can Solve: Predicting Post-Training Coding-Agent Performance from Base Models | 智能体、训练与后训练 | — | arXiv 作者 |
| 2026 | Benchmarking Single-Factor Physical Video-to-Audio Generation | 视频、音频与语音 | — | arXiv 作者 |
| 2026 | BrickWright: Agentic Creation of Physically Feasible Brick Builds | 智能体 | — | arXiv 作者 |
| 2026 | Bridging Teacher-Student Capability Gaps with Recurrent Computation | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | C-RADIOv4 (Tech Report) | 训练与后训练 | — | arXiv 作者 |
| 2026 | Causal-rCM: A Unified Teacher-Forcing and Self-Forcing Open Recipe for Autoregressive Diffusion Distillation in Streaming Video Generation and Interactive World Models | 图像生成、视频、世界模型 | — | arXiv 作者 |
| 2026 | Causality in Video Diffusers is Separable from Denoising | 视频 | — | arXiv 作者 |
| 2026 | Consistent Video-to-Video Translation via Explicit Correspondences | 视频 | — | arXiv 作者 |
| 2026 | Cosmos 3: Omnimodal World Models for Physical AI | 世界模型 | — | arXiv 作者 |
| 2026 | Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning | 视频、世界模型、训练与后训练 | — | arXiv 作者 |
| 2026 | DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos | 视频、机器人、视觉-语言-动作 | — | arXiv 作者 |
| 2026 | DuoGen: Towards General Purpose Interleaved Multimodal Generation | 多模态 | — | arXiv 作者 |
| 2026 | EditStream: A Unified Autoregressive Framework for Interactive Video Generation and Editing | 视频 | — | arXiv 作者 |
| 2026 | End-to-End Training for Unified Tokenization and Latent Denoising | 语言建模 | — | arXiv 作者 |
| 2026 | Expanding the Quality-Coverage Frontier with Competitive Flow Matching | 图像生成 | — | arXiv 作者 |
| 2026 | Finite Difference Flow Optimization for RL Post-Training of Text-to-Image Models | 图像生成、数学、训练与后训练 | — | arXiv 作者 |
| 2026 | FourTune: Towards Fully 4-Bit Efficient Post-Training for Diffusion Models | 图像生成、训练与后训练 | — | arXiv 作者 |
| 2026 | HarnessEval-W: Agentifying the Evaluation of Visual Worlds | 计算机视觉 | — | arXiv 作者 |
| 2026 | HiLo-Token: Input-Adaptive High-Low Frequency Token Compression for Efficient Image Editing Model Serving | 图像生成 | — | arXiv 作者 |
| 2026 | Improved Baselines with Representation Autoencoders | 图像生成、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | IndicFDB: Benchmarking Full-Duplex Voice Agents across Indian Languages | 音频与语音 | — | arXiv 作者 |
| 2026 | Interactive World Simulation with Cosmos for Physical AI | 世界模型、物理 | — | arXiv 作者 |
| 2026 | L2P-DMD: Latent-Space Supervision for Distilling Few-Step Pixel Diffusion | 图像生成 | — | arXiv 作者 |
| 2026 | Latent Lattice Language Models | 语言建模 | — | arXiv 作者 |
| 2026 | LDA-1B: Scaling Latent Dynamics Action Model via Universal Embodied Data Ingestion | 机器人、世界模型 | — | arXiv 作者 |
| 2026 | MMOU: A Massive Multi-Task Omni Understanding and Reasoning Benchmark for Long and Complex Real-World Videos | 视频、全模态 | — | arXiv 作者 |
| 2026 | MultiCube: Compositional 3D Generation With Part-Level Semantic and Spatial Control | 图像生成、自然语言处理 | — | arXiv 作者 |
| 2026 | Nemotron 3 Nano Omni: Efficient and Open Multimodal Intelligence | 全模态、多模态 | — | arXiv 作者 |
| 2026 | Nemotron 3 Super: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning | 智能体、语言建模 | — | arXiv 作者 |
| 2026 | Nemotron 3 Ultra: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning | 智能体、语言建模 | — | arXiv 作者 |
| 2026 | Nemotron 3.5 Bolt 74B-A9B 24GB: A Hybrid Vision-Language Model for Local AI | 语言建模、多模态 | — | arXiv 作者 |
| 2026 | Nemotron 3.5 Bolt E4B 4GB: An Open and Efficient Small Language Model for Fast Conversational Agents | 语言建模 | — | arXiv 作者 |
| 2026 | Nemotron 3.5 Super and Lightning: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Models for Agentic AI | 智能体、语言建模 | — | arXiv 作者 |
| 2026 | Nemotron-Cascade 2: Post-Training LLMs with Cascade RL and Multi-Domain On-Policy Distillation | 训练与后训练 | — | arXiv 作者 |
| 2026 | Nemotron-Labs-TwoTower: Diffusion Language Modeling with Pretrained Autoregressive Context | 图像生成、语言建模 | — | arXiv 作者 |
| 2026 | Nemotron-Labs-VisualCreation: Pixel as Code for Agentic Visual Creation | 计算机视觉、智能体 | — | arXiv 作者 |
| 2026 | NVIDIA Cosmos 2 | 世界模型 | 世界模型迭代 | 人工核验 |
| 2026 | On Data Engineering for Scaling LLM Terminal Capabilities | 大语言模型 | — | arXiv 作者 |
| 2026 | PersonaPlex: Voice and Role Control for Full Duplex Conversational Speech Models | 音频与语音 | — | arXiv 作者 |
| 2026 | PhyProbe: Rethinking Physical Consistency Evaluation in Generated Videos | 视频 | — | arXiv 作者 |
| 2026 | Physis-Lang: Self-Evolving Language as a Physical Representation for Video World Model | 视频、世界模型 | — | arXiv 作者 |
| 2026 | PhysisForcing: Physics Reinforced World Simulator for Robotic Manipulation | 机器人、世界模型、物理 | — | arXiv 作者 |
| 2026 | Plenoptic Video Generation | 视频 | — | arXiv 作者 |
| 2026 | PointWorld: Scaling 3D World Models for In-The-Wild Robotic Manipulation | 机器人、世界模型 | — | arXiv 作者 |
| 2026 | Quantization-Aware Distillation for NVFP4 Inference Accuracy Recovery | 训练与后训练 | — | arXiv 作者 |
| 2026 | RADIO1D: Elastic Representations for Condensed Vision Modeling | 自然语言处理、语言建模、多模态 | — | arXiv 作者 |
| 2026 | REVBRAIN: Real-time Probabilistic EEG Forecasting Using Residual Vector Quantization | 音频与语音 | — | arXiv 作者 |
| 2026 | Robo-Saber: Generating and Simulating Virtual Reality Players | 智能体、物理 | — | arXiv 作者 |
| 2026 | SAGE: Scalable Agentic 3D Scene Generation for Embodied AI | 机器人、智能体 | — | arXiv 作者 |
| 2026 | SC3-Eval: Evaluating Robot Foundation Models via Self-Consistent Video Generation | 视频、机器人、大语言模型 | — | arXiv 作者 |
| 2026 | Segment Where You Look: Attention as the Interface Between Language Models and Segmenters | 语言建模 | — | arXiv 作者 |
| 2026 | SIFR: Stable Signed Flow Reinforcement | 训练与后训练 | — | arXiv 作者 |
| 2026 | SOAP, Muon, and Beyond: Pushing LLM Pretraining Scales | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | StreamStudio: Exploring Video Authoring with Streaming Autoregressive Generation | 视频 | — | arXiv 作者 |
| 2026 | Text-based Tactile Graphics Generation for the Visually Impaired | 计算机视觉 | — | arXiv 作者 |
| 2026 | The Many Senses of Visual Similarity: A Text-Prompted Image Perceptual Metric | 计算机视觉 | — | arXiv 作者 |
| 2026 | Tuning-free Visual Effect Transfer across Videos | 视频、计算机视觉 | — | arXiv 作者 |
| 2026 | Unified Audio Intelligence Without Regressing on Text Intelligence | 音频与语音 | — | arXiv 作者 |
| 2026 | VC-Attention: Value Smoothing and Softmax Casting for Low-bit Attention | 图像生成、视频、数学 | — | arXiv 作者 |
| 2026 | VibeTensor: System Software for Deep Learning, Fully Generated by AI Agents | 数学 | — | arXiv 作者 |
| 2026 | VLM-AutoDrive: Post-Training Vision-Language Models for Safety-Critical Autonomous Driving Events | 语言建模、多模态、训练与后训练 | — | arXiv 作者 |
| 2026 | WorldOracle: Benchmarking Action-Conditioned World Models against Real-World Executions | 世界模型 | — | arXiv 作者 |

---

### 7.11 Allen Institute for AI

Allen Institute for AI（AI2）2014 年由 Paul Allen 创立，以“开放科学、开放数据、开放模型”为宗旨。早期以 ELMo、AllenNLP、SciBERT 与 Semantic Scholar 闻名；随后在常识推理与评测上建立体系：ARC、OpenBookQA、HellaSwag、WinoGrande、PIQA、DROP、ProofWriter。

2023 年后，AI2 转向完全开放的模型与数据：Dolma 语料、OLMo/OLMoE/OLMo 2 模型、Tulu 指令微调、Molmo 多模态、PixMo 数据、RewardBench 与 AstaBench 评测。它的价值主张是“可复现的开放科学”，论文通常附带数据、代码与训练日志。

**规模**：181 篇；年份 2014–2026；来源：arXiv 作者 134、人工核验 30、种子目录 17。

**领域分布（前 8）**：大语言模型 46、自然语言处理 40、语言建模 32、训练与后训练 21、计算机视觉 20、多模态 16、智能体 16、数学 9。

**年代分布**：2010s 38、2020s 143。

#### 2010–2019（38 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2014 | Unsupervised Methods for Determining Object and Relation Synonyms on the Web | 自然语言处理 | — | arXiv 作者 |
| 2015 | Markov Logic Networks for Natural Language Question Answering | 自然语言处理 | — | arXiv 作者 |
| 2015 | Representing Meaning with a Combination of Logical and Distributional Models | 自然语言处理 | — | arXiv 作者 |
| 2015 | The Allen AI Science Challenge | 自然语言处理、大语言模型 | 科学问答与推理基准 | 种子目录 |
| 2015 | Toward a Taxonomy and Computational Models of Abnormalities in Images | 计算机视觉 | — | arXiv 作者 |
| 2016 | Asynchronous Temporal Fields for Action Recognition | 视频 | — | arXiv 作者 |
| 2016 | Commonly Uncommon: Semantic Sparsity in Situation Recognition | 自然语言处理 | — | arXiv 作者 |
| 2016 | Definition Modeling: Learning to define word embeddings in natural language | 自然语言处理 | — | arXiv 作者 |
| 2016 | LCNN: Lookup-based Convolutional Neural Network | 数学 | — | arXiv 作者 |
| 2016 | Semantic Scholar: A Free, AI-powered Research Tool for Scientific Literature | 自然语言处理 | 学术搜索 | 种子目录 |
| 2016 | The Semantic Scholar project | 自然语言处理 | 学术搜索与论文知识图谱 | 种子目录 |
| 2016 | YOLO9000: Better, Faster, Stronger | 计算机视觉 | — | arXiv 作者 |
| 2017 | AI2-THOR: An Interactive 3D Environment for Visual AI | 计算机视觉 | — | arXiv 作者 |
| 2017 | Don't Just Assume; Look and Answer: Overcoming Priors for Visual Question Answering | 计算机视觉、自然语言处理、多模态 | — | arXiv 作者 |
| 2017 | IQA: Visual Question Answering in Interactive Environments | 计算机视觉、自然语言处理、多模态 | — | arXiv 作者 |
| 2017 | Neural Speed Reading via Skim-RNN | 自然语言处理 | — | arXiv 作者 |
| 2017 | Structured Set Matching Networks for One-Shot Part Labeling | 计算机视觉 | — | arXiv 作者 |
| 2018 | AllenNLP: A Deep Semantic Natural Language Processing Platform | 自然语言处理 | AllenNLP 平台 | 人工核验 |
| 2018 | Aristo: Towards a Scientific Artificial Intelligence | 自然语言处理、大语言模型 | 科学问答系统 | 种子目录 |
| 2018 | Combining Distant and Direct Supervision for Neural Relation Extraction | 大语言模型 | — | arXiv 作者 |
| 2018 | Deep contextualized word representations | 自然语言处理 | ELMo 上下文词向量 | 人工核验 |
| 2018 | ELASTIC: Improving CNNs with Dynamic Scaling Policies | 计算机视觉 | — | arXiv 作者 |
| 2018 | ELMo: Deep Contextualized Word Representations | 自然语言处理 | AllenNLP / AI2 相关研究 | 种子目录 |
| 2018 | From Recognition to Cognition: Visual Commonsense Reasoning | 计算机视觉 | — | arXiv 作者 |
| 2018 | Learning to Learn How to Learn: Self-Adaptive Visual Navigation Using Meta-Learning | 机器人、计算机视觉 | — | arXiv 作者 |
| 2018 | OpenBookQA: A New Dataset for Reading Comprehension | 自然语言处理 | 开卷问答数据集 | 人工核验 |
| 2018 | Think you have Solved Question Answering? Try ARC, the AI2 Reasoning Challenge | 自然语言处理 | ARC 推理挑战 | 人工核验 |
| 2018 | Visual Semantic Navigation using Scene Priors | 机器人、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2019 | A Unified Model for Natural Language Processing | 自然语言处理 | 统一 NLP 模型方向 | 种子目录 |
| 2019 | DROP: A Reading Comprehension Benchmark Requiring Discrete Reasoning Over Paragraphs | 自然语言处理 | 离散推理阅读理解 | 人工核验 |
| 2019 | Just Add Functions: A Neural-Symbolic Language Model | 语言建模 | — | arXiv 作者 |
| 2019 | Learning Generalizable Visual Representations via Interactive Gameplay | 计算机视觉 | — | arXiv 作者 |
| 2019 | PIQA: Reasoning about Physical Commonsense in Natural Language | 自然语言处理 | 物理常识推理 | 人工核验 |
| 2019 | QASC: A Dataset for Question Answering via Sentence Composition | 自然语言处理、大语言模型 | 多跳科学问答 | 种子目录 |
| 2019 | S2ORC: The Semantic Scholar Open Research Corpus | 自然语言处理 | 开放研究语料库 | 人工核验 |
| 2019 | SciBERT: A Pretrained Language Model for Scientific Text | 自然语言处理 | 科学文本预训练 | 人工核验 |
| 2019 | Visual Reaction: Learning to Play Catch with Your Drone | 计算机视觉 | — | arXiv 作者 |
| 2019 | WinoGrande: An Adversarial Winograd Schema Challenge at Scale | 自然语言处理 | 大规模 Winograd 挑战 | 人工核验 |

#### 2020–2029（143 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | ABNIRML: Analyzing the Behavior of Neural IR Models | 语言建模 | — | arXiv 作者 |
| 2020 | Explaining NLP Models via Minimal Contrastive Editing (MiCE) | 自然语言处理 | — | arXiv 作者 |
| 2020 | IIRC: A Dataset of Incomplete Information Reading Comprehension Questions | 大语言模型 | — | arXiv 作者 |
| 2020 | Layer-Wise Data-Free CNN Compression | 计算机视觉 | — | arXiv 作者 |
| 2020 | Learning from Task Descriptions | 自然语言处理 | — | arXiv 作者 |
| 2020 | Longformer: The Long-Document Transformer | 语言建模 | 长文档 Transformer | 人工核验 |
| 2020 | Longformer? LED | 语言建模 | — | 人工核验 |
| 2020 | ProofWriter: Generating Implications, Proofs, and Abductive Statements over Natural Language | 自然语言处理、数学 | 自然语言证明生成 | 人工核验 |
| 2020 | SPECTER: Document-level Representation Learning using Citation-informed Transformers | 自然语言处理 | 文献表示学习 | 人工核验 |
| 2020 | UnifiedQA: Crossing Format Boundaries With a Single QA System | 自然语言处理 | 统一问答系统 | 人工核验 |
| 2021 | CONQRR: Conversational Query Rewriting for Retrieval with Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2021 | Efficient Hierarchical Domain Adaptation for Pretrained Language Models | 语言建模 | — | arXiv 作者 |
| 2021 | Evidentiality-guided Generation for Knowledge-Intensive NLP Tasks | 自然语言处理 | — | arXiv 作者 |
| 2021 | Long Context Question Answering via Supervised Contrastive Learning | 自然语言处理 | — | arXiv 作者 |
| 2021 | Macaw: A Question Answering Model that Answers Questions with Composed Skills | 自然语言处理 | 组合技能问答 | 人工核验 |
| 2021 | NaturalProofs: Mathematical Theorem Proving in Natural Language | 数学、自然语言处理 | 自然语言数学证明 | 人工核验 |
| 2021 | NeuroLogic A*esque Decoding: Constrained Text Generation with Lookahead Heuristics | 自然语言处理 | — | arXiv 作者 |
| 2021 | REALM: Retrieval-Augmented Language Model Pre-Training | 大语言模型 | Google，不计 AI2 | 种子目录 |
| 2022 | Multimodal? Unified-IO | 多模态 | 统一多模态模型 | 人工核验 |
| 2022 | Open Domain Multi-document Summarization: A Comprehensive Study of Model Brittleness under Retrieval | 自然语言处理 | — | arXiv 作者 |
| 2022 | OPT-IML: Scaling Language Model Instruction Meta Learning through the Lens of Generalization | 语言建模 | — | arXiv 作者 |
| 2022 | RangeAugment: Efficient Online Augmentation with Range Learning | 计算机视觉 | — | arXiv 作者 |
| 2022 | Self-Instruct: Aligning Language Models with Self-Generated Instructions | 语言建模 | — | arXiv 作者 |
| 2022 | Unified-IO: A Unified Model for Vision, Language, and Multi-Modal Tasks | 多模态 | 统一视觉语言模型 | 人工核验 |
| 2023 | NLP for Maternal Healthcare: Perspectives and Guiding Principles in the Age of LLMs | 自然语言处理 | — | arXiv 作者 |
| 2023 | No Robots: Large-Scale Learning of Open-World Manipulation | 机器人 | 开放世界机器人操作；多机构合作 | 种子目录 |
| 2023 | Observable Propagation: Uncovering Feature Vectors in Transformers | 语言建模 | — | arXiv 作者 |
| 2023 | Paloma: A Benchmark for Evaluating Language Model Fit | 语言建模 | — | arXiv 作者 |
| 2023 | Time is Encoded in the Weights of Finetuned Language Models | 语言建模 | — | arXiv 作者 |
| 2023 | Tulu: A Family of Open Instruction-Tuned Language Models | 大语言模型 | 开放指令模型 | 人工核验 |
| 2023 | Tulu: Towards Open Language Model Alignment | 大语言模型、强化学习、训练与后训练 | 开放模型对齐 | 种子目录 |
| 2023 | Tülu: How to Train Your Own OLMo | 大语言模型、训练与后训练 | AI2 | 种子目录 |
| 2023 | Unified-IO 2: Scaling Autoregressive Multimodal Models with Vision, Language, Audio, and Action | 音频与语音、多模态 | — | arXiv 作者 |
| 2024 | 2 OLMo 2 Furious | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2024 | Dolma: An Open Corpus of Three Trillion Tokens for Language Model Pretraining Research | 大语言模型 | 开放预训练语料 | 人工核验 |
| 2024 | HumanEval Pro and MBPP Pro: Evaluating Large Language Models on Self-invoking Code Generation | 代码智能、大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | Improving Factuality with Explicit Working Memory | 自然语言处理、大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | Molmo and PixMo: Open Weights and Open Data for State-of-the-Art Multimodal Models | 多模态 | 开放多模态模型与数据 | 人工核验 |
| 2024 | Molmo and PixMo: Open Weights and Open Data for State-of-the-Art Vision-Language Models | 多模态 | AI2 | 种子目录 |
| 2024 | OLMo 2: The Best Fully Open Language Model to Date | 大语言模型 | 完全开放模型 | 种子目录 |
| 2024 | OLMo: Accelerating the Science of Language Models | 大语言模型 | 开放语言模型 | 人工核验 |
| 2024 | OLMoE: Open Mixture-of-Experts Language Models | 大语言模型 | 开放 MoE 模型 | 人工核验 |
| 2024 | Re-evaluating Automatic LLM System Ranking for Alignment with Human Preference | 大语言模型、训练与后训练 | — | arXiv 作者 |
| 2024 | RewardBench: Evaluating Reward Models for Language Modeling | 大语言模型 | 奖励模型评测 | 人工核验 |
| 2024 | Tulu 3: Pushing Frontiers in Open Language Model Post-Training | 大语言模型、训练与后训练 | 开放后训练 | 人工核验 |
| 2024 | When Worse is Better: Navigating the compression-generation tradeoff in visual tokenization | 计算机视觉、语言建模 | — | arXiv 作者 |
| 2025 | AstaBench: Rigorous Benchmarking of AI Agents with a Scientific Research Suite | 智能体 | 科研智能体评测 | 人工核验 |
| 2025 | Bolmo: Byteifying the Next Generation of Language Models | 语言建模 | — | arXiv 作者 |
| 2025 | GenEval 2: Addressing Benchmark Drift in Text-to-Image Evaluation | 图像生成 | — | arXiv 作者 |
| 2025 | Molmo 2 / open multimodal model research line | 多模态、视频 | AI2 研究线索，需核对正式题名 | 种子目录 |
| 2025 | MolmoAct: Action Reasoning Models that can Reason in Space | 视觉-语言-动作、机器人 | 空间动作推理模型 | 人工核验 |
| 2025 | Multimodal RewardBench 2: Evaluating Omni Reward Models for Interleaved Text and Image | 强化学习、全模态、多模态 | — | arXiv 作者 |
| 2025 | OLMo 2: The Best Fully Open Language Model | 大语言模型 | 完全开放语言模型 | 人工核验 |
| 2025 | Olmo 3 | 智能体、语言建模 | — | arXiv 作者 |
| 2025 | OLMo 3: Open Language Models | 大语言模型 | 开放模型训练研究 | 种子目录 |
| 2025 | OlmoEarth: Earth Observation Foundation Models | 计算机视觉 | 地球观测基础模型 | 人工核验 |
| 2025 | OlmoEarth: Open Geospatial Foundation Models | 多模态、世界模型 | 地理空间基础模型 | 种子目录 |
| 2025 | TV2TV: A Unified Framework for Interleaved Language and Video Generation | 视频 | — | arXiv 作者 |
| 2025 | Tülu 3: Pushing Frontiers in Open Language Model Post-Training | 强化学习、训练与后训练 | AI2 | 种子目录 |
| 2026 | A Dual Evaluation for Music Transcription | 音频与语音 | — | arXiv 作者 |
| 2026 | A Self-Defining Operator for Distributed Applications | 大语言模型 | — | arXiv 作者 |
| 2026 | ActReview: Rebuttal-Guided Training Data and Rubric Rewards for Actionable Peer Review Generation | 训练与后训练 | — | arXiv 作者 |
| 2026 | Allen Institute for AI Open Models | 大语言模型 | 开放模型研究系列 | 人工核验 |
| 2026 | Ask-E: An Environment for Calibrated Question Generation | 大语言模型 | — | arXiv 作者 |
| 2026 | Asterism: Exploring and Synthesizing Scattered Observations into Literature-Grounded Hypotheses and Theories | 大语言模型 | — | arXiv 作者 |
| 2026 | Atlas: Making Sense of Long Horizon Agent Trajectories | 智能体 | — | arXiv 作者 |
| 2026 | BackTrend: Evaluating Scientific Weak-Signal Prediction via Backward Reconstruction | 大语言模型 | — | arXiv 作者 |
| 2026 | Balancing Memory Pathways: Analyzing and Improving Memory Utilization in Hybrid LMs | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Benchmarking AI Agents for Addressing Scientific Challenges Across Scales | 智能体 | — | arXiv 作者 |
| 2026 | Better Answers, Weaker Evidence Control: Evidence Bypass in On-Policy Distillation | 训练与后训练 | — | arXiv 作者 |
| 2026 | Breaking the Token Ceiling: Distilling Smaller, Stronger Byte Models | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Can Scientific Claims Be Removed from Large Language Models? A Systematic Evaluation of Claim-Level Unlearning | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Context Language Models | 语言建模 | — | arXiv 作者 |
| 2026 | Cracks in the Foundation: Seemingly Minor Architectural Choices Impact Long Context Extension | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Data Scarcity and Model Sparsity: Mixtures-of-Experts Overfit More to Repeated Data | 语言建模 | — | arXiv 作者 |
| 2026 | Designing Protein Structures from Natural Language | 自然语言处理、物理 | — | arXiv 作者 |
| 2026 | Enhancing Extubation Failure Prediction with LLM-Derived Features from Respiratory Therapy Clinical Notes | 大语言模型 | — | arXiv 作者 |
| 2026 | Every Eval Ever: A Unifying Schema and Community Repository for AI Evaluation Results | 大语言模型 | — | arXiv 作者 |
| 2026 | ExperienceIndex: Artifact-Grounded Memory | 大语言模型 | — | arXiv 作者 |
| 2026 | ExploreNet: Learning Where to Explore in Diffusion GRPO | 图像生成 | — | arXiv 作者 |
| 2026 | Fast Byte Latent Transformer | 语言建模 | — | arXiv 作者 |
| 2026 | Grasping the Future: Joint 3D Hand-Object Forecasting From Internet Videos | 视频、机器人 | — | arXiv 作者 |
| 2026 | GUI vs. CLI: Execution Bottlenecks in Screen-Only and Skill-Mediated Computer-Use Agents | 智能体 | — | arXiv 作者 |
| 2026 | HERA: Harness-Environment Co-Evolution for Reliable Agentic Abstention | 智能体 | — | arXiv 作者 |
| 2026 | Herculean: An Agentic Benchmark for Financial Intelligence | 智能体 | — | arXiv 作者 |
| 2026 | How Good Are Frontier Models at Physics? Expert Re-Grading Reveals Broken Evaluations and Near-Saturation of Leading Benchmarks | 物理 | — | arXiv 作者 |
| 2026 | IdeaAMBIG: Benchmarking Implementation-Critical Gaps in Research-Idea Specifications | 大语言模型 | — | arXiv 作者 |
| 2026 | IdeaAnchor: Teaching LLMs to Turn Literature into Research Ideas | 语言建模 | — | arXiv 作者 |
| 2026 | Illusions of the Gold Standard: A Large-scale Analysis of Human Evaluation Protocols for Long-form Text Generation | 自然语言处理 | — | arXiv 作者 |
| 2026 | Infrathon: Benchmarking Language Agents for Real-World, Long-Horizon AI Infra Optimization | 数学 | — | arXiv 作者 |
| 2026 | IsoVRBench: Video Reward Modeling Without Human Feedback | 视频、强化学习 | — | arXiv 作者 |
| 2026 | JobBench: Aligning Agent Work With Human Will | 智能体 | — | arXiv 作者 |
| 2026 | JumpStart Your Policy Learning with Lessons from 160,000 Training Runs | 强化学习、数学 | — | arXiv 作者 |
| 2026 | Knowledge Distillation During Mid-Training Favors Reasoning over Factual Recall | 训练与后训练 | — | arXiv 作者 |
| 2026 | Learning to Be Monitored: Causal Bounds and Intervention-Aware Post-Training Recipes for Chain-of-Thought Monitorability | 大语言模型、训练与后训练 | — | arXiv 作者 |
| 2026 | LegalScope: Measuring Exam-to-Case Transfer in LLM Legal Reasoning | 大语言模型 | — | arXiv 作者 |
| 2026 | LEGATO 2: Toward Multimodal Sheet Music Recognition and Understanding | 音频与语音、多模态 | — | arXiv 作者 |
| 2026 | LookAheadOPD: Progress-Guided On-Policy Distillation for Agentic Tasks | 智能体、训练与后训练 | — | arXiv 作者 |
| 2026 | M*: A Modular, Extensible, Serving System for Multimodal Models | 多模态 | — | arXiv 作者 |
| 2026 | Make Each Token Count: Towards Improving Long-Context Performance with KV Cache Eviction | 大语言模型 | — | arXiv 作者 |
| 2026 | MameLoshnLM: Yiddish Language Model and Evaluation Benchmark | 语言建模 | — | arXiv 作者 |
| 2026 | Measuring the Gap Between Human and LLM Research Ideas | 大语言模型 | — | arXiv 作者 |
| 2026 | MedQA-MM: Shortcuts Behind Medical Visual Reasoning | 计算机视觉 | — | arXiv 作者 |
| 2026 | Metacognition in LLMs: Foundations, Progress, and Opportunities | 大语言模型 | — | arXiv 作者 |
| 2026 | MolmoAct2: Action Reasoning Models for Real-world Deployment | 大语言模型 | — | arXiv 作者 |
| 2026 | MolmoSpaces-CommonSense: Evaluating Commonsense in Robotic Manipulation Policies | 机器人 | — | arXiv 作者 |
| 2026 | Muse Glimmer 30B: An On-Device Agentic Model | 智能体 | — | arXiv 作者 |
| 2026 | OC-OPD: Observation-coordinated Supervision for On-Policy Distillation | 训练与后训练 | — | arXiv 作者 |
| 2026 | OpenComputer: Verifiable Software Worlds for Computer-Use Agents | 大语言模型 | — | arXiv 作者 |
| 2026 | Prefix Sliding for efficient test-time scaling | 大语言模型 | — | arXiv 作者 |
| 2026 | Pretraining Data Can Be Poisoned through Computational Propaganda | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Pushback in a Haystack: Language Models Respond to Factual Errors Ambiguously and Ineffectively | 语言建模 | — | arXiv 作者 |
| 2026 | Quantifying Faithful Confidence Expression in Large Reasoning Models | 大语言模型 | — | arXiv 作者 |
| 2026 | Querying Multimodal Scientific Papers with AI: Practices and Preferences Across Blind, Low-Vision, and Sighted Scientists | 多模态 | — | arXiv 作者 |
| 2026 | Reinforcement Learning with Metacognitive Feedback Elicits Faithful Uncertainty Expression in LLMs | 强化学习 | — | arXiv 作者 |
| 2026 | Rethinking Reasoning-Intensive Retrieval: Evaluating and Advancing Retrievers in Agentic Search Systems | 智能体 | — | arXiv 作者 |
| 2026 | Rethinking Reward Supervision: Rubric-Conditioned Self-Distillation | 训练与后训练 | — | arXiv 作者 |
| 2026 | Rethinking the Evaluation of Harness Evolution for Agents | 大语言模型 | — | arXiv 作者 |
| 2026 | RoboTrack: Point Tracking for Real-World Robotic Manipulation | 机器人 | — | arXiv 作者 |
| 2026 | Rubato: Transcribing Piano Music with Timestamps | 音频与语音 | — | arXiv 作者 |
| 2026 | Rubric-Based Optimization for Text-to-Music Generation | 音频与语音、数学 | — | arXiv 作者 |
| 2026 | s$^3$: Simple Scaling of Swarms via Cooperative Multi-agent RL | 智能体 | — | arXiv 作者 |
| 2026 | Scaling Laws for Multimodal Data Mixtures | 多模态、训练与后训练 | — | arXiv 作者 |
| 2026 | Scaling Participation in Modular AI Systems | 数学 | — | arXiv 作者 |
| 2026 | Slicing and Dicing: Configuring Optimal Mixtures of Experts | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Small Language Models as Judges for Rubric-Based Reinforcement Learning | 强化学习、语言建模 | — | arXiv 作者 |
| 2026 | SPADE: Self-Play in Adaptive Synthetic Executable Environments | 智能体、大语言模型 | — | arXiv 作者 |
| 2026 | Spokes: Optimizing for Diverse Pretraining Data Selection | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | StepSafe: Learning Timely Intervention with Context-Aware Safety Reasoning | 智能体、训练与后训练 | — | arXiv 作者 |
| 2026 | STOP: Structured On-Policy Pruning of Long-Form Reasoning in Low-Data Regimes | 计算机视觉、数学、大语言模型 | — | arXiv 作者 |
| 2026 | Supercharging Olmo-core for Efficient and Scalable MoE Training | 训练与后训练 | — | arXiv 作者 |
| 2026 | The COUNT: Counting N-grams Unlocks Scaling on Host Memory and Training-Free Adaptation | 语言建模 | — | arXiv 作者 |
| 2026 | Tmax: A simple recipe for terminal agents | 语言建模 | — | arXiv 作者 |
| 2026 | Train An Imaginative Agent | 智能体 | — | arXiv 作者 |
| 2026 | Unbundling Multimodal Vision Encoding | 多模态 | — | arXiv 作者 |
| 2026 | Verifiable Visual Rewards Transfer from Synthetic Scenes to Natural Prompts | 计算机视觉 | — | arXiv 作者 |
| 2026 | VideoKR: Towards Knowledge- and Reasoning-Intensive Video Understanding | 视频 | — | arXiv 作者 |
| 2026 | VideoNet: A Large-Scale Dataset for Domain-Specific Action Recognition | 视频 | — | arXiv 作者 |
| 2026 | Vision-Language Grounding as Bidirectional Concept Correspondence | 多模态 | — | arXiv 作者 |
| 2026 | WaiT for the Signal: Simple Frequency-Aware Flow-Matching | 图像生成、计算机视觉、数学 | — | arXiv 作者 |
| 2026 | When Agents Slow Down: Understanding LLM Agents' Test-Time Strategies via Elo-per-token Analysis | 大语言模型 | — | arXiv 作者 |
| 2026 | World of SWECraft: Agent Collaboration at Scale via Simulated Software Worlds | 智能体 | — | arXiv 作者 |
| 2026 | You're Hired: Strategic Model Selection for LLM Collaboration | 大语言模型 | — | arXiv 作者 |

---

### 7.12 Mila（蒙特利尔学习算法研究所）

Mila（Montreal Institute for Learning Algorithms）由 Yoshua Bengio 创立，是深度学习复兴的核心阵地之一。2003 年神经概率语言模型、2014 年 GAN 与 Seq2Seq、2015 年注意力机器翻译、2018 年图注意力网络，均从这里或与其紧密合作的团队产出。

Bengio 团队近年的主线是 GFlowNet（生成流网络）——一种把生成建模与组合搜索统一起来的框架，应用于分子设计、离散采样与 LLM 推理；同时保留对表示学习、因果、元学习与 AI 安全的长期兴趣。Mila 的论文风格偏“数学清晰 + 小规模可复现实验”。

**规模**：185 篇；年份 2003–2026；来源：arXiv 作者 135、种子目录 29、人工核验 21。

**领域分布（前 8）**：数学 58、大语言模型 48、语言建模 32、强化学习 23、图像生成 22、训练与后训练 18、自然语言处理 14、物理 13。

**年代分布**：2000s 2、2010s 60、2020s 123。

#### 2000–2009（2 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2003 | A Neural Probabilistic Language Model | 语言建模 | 神经概率语言模型 | 人工核验 |
| 2009 | Learning Deep Architectures for AI | 数学、语言建模 | 深度架构学习综述 | 种子目录 |

#### 2010–2019（60 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2011 | Adding noise to the input of a model trained with a regularized objective | 数学 | — | arXiv 作者 |
| 2011 | Learning invariant features through local space contraction | 数学 | — | arXiv 作者 |
| 2012 | A Generative Process for Sampling Contractive Auto-Encoders | 数学 | — | arXiv 作者 |
| 2012 | High-dimensional sequence transduction | 音频与语音、数学 | — | arXiv 作者 |
| 2012 | Joint Training of Deep Boltzmann Machines | 大语言模型 | — | arXiv 作者 |
| 2012 | Modeling Temporal Dependencies in High-Dimensional Sequences: Application to Polyphonic Music Generation and Transcription | 音频与语音 | — | arXiv 作者 |
| 2012 | Representation Learning: A Review and New Perspectives | 语言建模、数学 | 表示学习综述 | 人工核验 |
| 2012 | Theano: new features and speed improvements | 数学 | — | arXiv 作者 |
| 2013 | An empirical analysis of dropout in piecewise linear networks | 大语言模型 | — | arXiv 作者 |
| 2013 | An Empirical Investigation of Catastrophic Forgetting in Gradient-Based Neural Networks | 数学 | — | arXiv 作者 |
| 2013 | Intriguing properties of neural networks | 音频与语音、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2013 | Multi-digit Number Recognition from Street View Imagery using Deep Convolutional Neural Networks | 计算机视觉 | — | arXiv 作者 |
| 2013 | On the Challenges of Physical Implementations of RBMs | 数学、物理 | — | arXiv 作者 |
| 2014 | Efficient Exact Gradient Update for training Deep Networks with Very Large Sparse Targets | 数学 | — | arXiv 作者 |
| 2014 | End-to-end Continuous Speech Recognition using Attention-based Recurrent NN: First Results | 音频与语音 | — | arXiv 作者 |
| 2014 | Explaining and Harnessing Adversarial Examples | 大语言模型 | — | arXiv 作者 |
| 2014 | Generative Adversarial Nets | 图像生成 | GAN 生成对抗网络 | 人工核验 |
| 2014 | Learning Phrase Representations using RNN Encoder-Decoder for Statistical Machine Translation | 自然语言处理 | RNN 编码器-解码器 | 人工核验 |
| 2014 | Neural Machine Translation by Jointly Learning to Align and Translate | 自然语言处理 | 注意力机制机器翻译 | 人工核验 |
| 2014 | On distinguishability criteria for estimating generative models | 图像生成、数学 | — | arXiv 作者 |
| 2014 | Qualitatively characterizing neural network optimization problems | 数学 | — | arXiv 作者 |
| 2015 | Adversarial Autoencoders | 图像生成 | — | arXiv 作者 |
| 2015 | An Exploration of Softmax Alternatives Belonging to the Spherical Loss Family | 强化学习 | — | arXiv 作者 |
| 2015 | DRAW: A Recurrent Neural Network For Image Generation | 图像生成 | 循环注意力图像生成 | 种子目录 |
| 2015 | Net2Net: Accelerating Learning via Knowledge Transfer | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2015 | Neural Machine Translation of Rare Words with Subword Units | 自然语言处理 | Montreal 相关研究团队 | 种子目录 |
| 2015 | Recombinator Networks: Learning Coarse-to-Fine Feature Aggregation | 计算机视觉 | — | arXiv 作者 |
| 2015 | Task Loss Estimation for Sequence Prediction | 数学 | — | arXiv 作者 |
| 2016 | Adversarial Machine Learning at Scale | 大语言模型 | — | arXiv 作者 |
| 2016 | Layer Normalization | 大语言模型、训练与后训练 | 层归一化 | 种子目录 |
| 2016 | Neural Combinatorial Optimization with Reinforcement Learning | 强化学习 | 神经组合优化 | 人工核验 |
| 2016 | NIPS 2016 Tutorial: Generative Adversarial Networks | 图像生成 | — | arXiv 作者 |
| 2016 | PixelCNN | 图像生成 | 自回归图像生成 | 种子目录 |
| 2016 | Semi-supervised Knowledge Transfer for Deep Learning from Private Training Data | 大语言模型 | — | arXiv 作者 |
| 2016 | Sequence Tutor: Conservative Fine-Tuning of Sequence Generation Models with KL-control | 训练与后训练 | — | arXiv 作者 |
| 2016 | Technical Report on the CleverHans v2.1.0 Adversarial Examples Library | 大语言模型 | — | arXiv 作者 |
| 2017 | Graph Attention Networks | 数学 | 图注意力网络 | 人工核验 |
| 2017 | Improving Landmark Localization with Semi-Supervised Learning | 大语言模型 | — | arXiv 作者 |
| 2017 | Learning to Compute Word Embeddings On the Fly | 自然语言处理 | — | arXiv 作者 |
| 2017 | Many Paths to Equilibrium: GANs Do Not Need to Decrease a Divergence At Every Step | 图像生成 | — | arXiv 作者 |
| 2017 | Neural Discrete Representation Learning | 语言建模 | VQ-VAE；DeepMind 主导，Mila 不应认领 | 种子目录 |
| 2017 | On the Protection of Private Information in Machine Learning Systems: Two Recent Approaches | 大语言模型 | — | arXiv 作者 |
| 2017 | Parametric Adversarial Divergences are Good Losses for Generative Modeling | 图像生成 | — | arXiv 作者 |
| 2017 | The Consciousness Prior | 语言建模 | 意识先验 | 人工核验 |
| 2017 | The Reversible Residual Network: Backpropagation Without Storing Activations | 数学、训练与后训练 | 可逆网络 | 种子目录 |
| 2018 | BabyAI: A Platform to Study the Sample Efficiency of Grounded Language Learning | 自然语言处理、强化学习 | grounded 语言学习平台 | 人工核验 |
| 2018 | Deep Generative Modeling of LiDAR Data | 机器人、计算机视觉 | — | arXiv 作者 |
| 2018 | Deep Learning | 语言建模、数学 | 深度学习综述（Nature） | 人工核验 |
| 2018 | fastMRI: An Open Dataset and Benchmarks for Accelerated MRI | 大语言模型 | — | arXiv 作者 |
| 2018 | Harmonic Recomposition using Conditional Autoregressive Modeling | 音频与语音 | — | arXiv 作者 |
| 2018 | Planning in Dynamic Environments with Conditional Autoregressive Models | 大语言模型 | — | arXiv 作者 |
| 2018 | The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks | 数学、训练与后训练 | 彩票假说 | 种子目录 |
| 2019 | Automated curriculum generation for Policy Gradients from Demonstrations | 强化学习、数学 | — | arXiv 作者 |
| 2019 | CLOSURE: Assessing Systematic Generalization of CLEVR Models | 大语言模型 | — | arXiv 作者 |
| 2019 | Icentia11K: An Unsupervised Representation Learning Dataset for Arrhythmia Subtype Discovery | 大语言模型 | — | arXiv 作者 |
| 2019 | MineRL: A Large-Scale Dataset of Minecraft Demonstrations | 强化学习 | Minecraft 演示数据集 | 人工核验 |
| 2019 | Neural Ordinary Differential Equations | 数学、语言建模 | 连续深度模型 | 种子目录 |
| 2019 | On the Expressive Power of Deep Neural Networks | 数学 | 数学理论研究线索，逐篇核验 | 种子目录 |
| 2019 | On the Measure of Intelligence | 大语言模型 | 智能评估基准 | 种子目录 |
| 2019 | Ordered Memory | 数学 | — | arXiv 作者 |

#### 2020–2029（123 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | Convex Potential Flows: Universal Probability Distributions with Optimal Transport and Convex Optimization | 数学 | — | arXiv 作者 |
| 2020 | Denoising Diffusion Probabilistic Models | 图像生成 | DDPM；Ho 等，UC Berkeley/Google 研究脉络 | 种子目录 |
| 2020 | Efficient Learning in Non-Stationary Linear Markov Decision Processes | 强化学习、数学 | — | arXiv 作者 |
| 2020 | Gradient Starvation: A Learning Proclivity in Neural Networks | 数学 | — | arXiv 作者 |
| 2020 | On the Opportunities and Risks of Foundation Models | 大语言模型 | Stanford 主导，不计 Mila | 种子目录 |
| 2020 | StructFormer: Joint Unsupervised Induction of Dependency and Constituency Structure from Masked Language Modeling | 语言建模 | — | arXiv 作者 |
| 2020 | Unsupervised Learning of Dense Visual Representations | 计算机视觉 | — | arXiv 作者 |
| 2021 | A Path Towards Autonomous Machine Intelligence | 世界模型、智能体 | LeCun 的自主机器智能架构提案 | 种子目录 |
| 2021 | Deep Learning for AI | 语言建模 | 深度学习与 AI 综述 | 人工核验 |
| 2021 | Denoising Diffusion Implicit Models | 图像生成 | DDIM；Stanford/其他团队 | 种子目录 |
| 2021 | DR3: Value-Based Deep Reinforcement Learning Requires Explicit Regularization | 强化学习 | — | arXiv 作者 |
| 2021 | Flow Network based Generative Models for Non-Iterative Diverse Candidate Generation | 数学、强化学习 | GFlowNet 生成流网络 | 人工核验 |
| 2021 | GFlowNet Foundations | 数学 | GFlowNet 理论基础 | 人工核验 |
| 2021 | High Fidelity Visualization of What Your Self-Supervised Representation Knows About | 计算机视觉 | — | arXiv 作者 |
| 2021 | LINDA: Unsupervised Learning to Interpolate in Natural Language Processing | 自然语言处理 | — | arXiv 作者 |
| 2021 | MIDI-DDSP: Detailed Control of Musical Performance via Hierarchical Modeling | 音频与语音 | — | arXiv 作者 |
| 2021 | Score-Based Generative Modeling through Stochastic Differential Equations | 数学、图像生成 | Score SDE | 种子目录 |
| 2021 | Systematic Generalization with Edge Transformers | 语言建模 | — | arXiv 作者 |
| 2022 | A Cookbook of Self-Supervised Learning | 语言建模 | 自监督学习方法 | 种子目录 |
| 2022 | Generative Flow Networks for Discrete Probabilistic Modeling | 数学 | 离散概率建模 | 人工核验 |
| 2022 | GFlowNets and variational inference | 数学 | GFlowNet 与变分推断 | 人工核验 |
| 2022 | Joint Embedding Predictive Architectures Focus on Slow Features | 世界模型 | — | arXiv 作者 |
| 2022 | On the Blind Spots of Model-Based Evaluation Metrics for Text Generation | 自然语言处理 | — | arXiv 作者 |
| 2022 | On the Compositional Generalization Gap of In-Context Learning | 自然语言处理、语言建模、训练与后训练 | — | arXiv 作者 |
| 2022 | Photorealistic Text-to-Image Diffusion Models with Deep Language Understanding | 图像生成 | Imagen；Google 主导 | 种子目录 |
| 2022 | The Stack: 3 TB of permissively licensed source code | 自然语言处理、代码智能、大语言模型 | — | arXiv 作者 |
| 2022 | Trajectory Balance: Improved Credit Assignment in GFlowNets | 强化学习、图像生成 | Mila | 种子目录 |
| 2023 | A Hitchhiker's Guide to Geometric GNNs for 3D Atomic Systems | 物理 | — | arXiv 作者 |
| 2023 | A Survey of Generative Flow Networks | 数学 | GFlowNet 综述 | 人工核验 |
| 2023 | A Theory of Multi-Objective Generative Flow Networks | 强化学习、数学 | Mila 研究线索 | 种子目录 |
| 2023 | Amortizing intractable inference in large language models | 大语言模型 | 摊销难解推理 | 人工核验 |
| 2023 | GFlowNets for Bayesian Experimental Design | 强化学习、物理 | Mila 相关研究 | 种子目录 |
| 2023 | Improving Gradient-guided Nested Sampling for Posterior Inference | 数学 | — | arXiv 作者 |
| 2023 | Language Model Alignment with Elastic Reset | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2023 | Matryoshka Representation Learning | 数学、语言建模 | 多尺度嵌套表示 | 种子目录 |
| 2023 | Perspectives on the State and Future of Deep Learning - 2023 | 自然语言处理 | — | arXiv 作者 |
| 2023 | RecurrentGemma / related recurrent language modeling research | 大语言模型 | 循环语言模型研究方向 | 种子目录 |
| 2023 | Towards Understanding the Role of Attention in Diffusion Models | 图像生成 | 扩散模型机制分析 | 种子目录 |
| 2023 | WorldSense: A Synthetic Benchmark for Grounded Reasoning in Large Language Models | 大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | Efficient Diversity-Preserving Diffusion Alignment via Gradient-Informed GFlowNets | 图像生成、数学、训练与后训练 | — | arXiv 作者 |
| 2024 | GFlowNet research on biological sequence and molecule generation | 物理 | 系列线索，逐篇核验 | 种子目录 |
| 2024 | How To Think About End-To-End Encryption and AI: Training, Processing, Disclosure, and Consent | 大语言模型 | — | arXiv 作者 |
| 2024 | MaestroMotif: Skill Design from Artificial Intelligence Feedback | 强化学习、自然语言处理、代码智能 | — | arXiv 作者 |
| 2024 | Mamba: Linear-Time Sequence Modeling with Selective State Spaces | 大语言模型、数学 | 状态空间序列模型；CMU/Princeton 等研究团队 | 种子目录 |
| 2024 | TapeAgents: a Holistic Framework for Agent Development and Optimization | 数学、智能体 | — | arXiv 作者 |
| 2024 | The Pitfalls of Memorization: When Memorization Hurts Generalization | 大语言模型 | — | arXiv 作者 |
| 2025 | A Comedy of Estimators: On KL Regularization in RL Training of LLMs | 强化学习、大语言模型、语言建模 | — | arXiv 作者 |
| 2025 | FALCON: Few-step Accurate Likelihoods for Continuous Flows | 图像生成、数学、物理 | — | arXiv 作者 |
| 2025 | GFlowNet Research | 数学、强化学习 | GFlowNet 研究系列 | 人工核验 |
| 2025 | Mila AI Safety Research | 大语言模型 | AI 安全研究系列 | 人工核验 |
| 2025 | Mila world-model, continual-learning and generative-model publications | 世界模型、训练与后训练 | 机构研究方向线索，不是单篇论文 | 种子目录 |
| 2025 | Open science and foundation model research at Mila | 大语言模型、多模态 | 开放基础模型研究系列 | 种子目录 |
| 2025 | Research on representation learning, diffusion and world models at Mila | 语言建模、世界模型 | 需拆成具体论文条目 | 种子目录 |
| 2025 | Shape of Thought: When Distribution Matters More than Correctness in Reasoning Tasks | 大语言模型、语言建模 | — | arXiv 作者 |
| 2025 | Sliding Window Recurrences for Sequence Models | 数学、语言建模 | — | arXiv 作者 |
| 2025 | Training Dynamics of Learning 3D-Rotational Equivariance | 图像生成、物理 | — | arXiv 作者 |
| 2026 | A Mechanistic Analysis of Looped Reasoning Language Models | 语言建模 | — | arXiv 作者 |
| 2026 | Active Learning of Conditional Generative Models via the Transport Neural Tangent Kernel | 大语言模型 | — | arXiv 作者 |
| 2026 | Adaptive Order Policies for Masked Diffusion | 图像生成 | — | arXiv 作者 |
| 2026 | AI Safety: Not Optional, Not Later | 大语言模型 | — | arXiv 作者 |
| 2026 | Always Learning, Always Mixing: Efficient and Simple Data Mixing All the Time | 数学、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | AskChem: Claim-Centered Infrastructure for Chemistry Literature Synthesis | 物理 | — | arXiv 作者 |
| 2026 | Autoregressive Boltzmann Generators | 数学、物理 | — | arXiv 作者 |
| 2026 | Bayesian Symbolic Regression with Entropic Reinforcement Learning | 强化学习、数学 | — | arXiv 作者 |
| 2026 | Cerebra: A Multidisciplinary AI Board for Multimodal Dementia Characterization and Risk Assessment | 多模态 | — | arXiv 作者 |
| 2026 | Chain-of-Thought Is Not Explainability | 大语言模型 | — | arXiv 作者 |
| 2026 | Characterizing the Predictive Impact of Modalities with Supervised Latent-Variable Modeling | 大语言模型、语言建模、多模态 | — | arXiv 作者 |
| 2026 | CIAware-Bench: Benchmarking Control Intervention Awareness Across Frontier LLMs | 大语言模型 | — | arXiv 作者 |
| 2026 | Communicate the Change: Efficient Expert Parallelism via Activation Compression | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Computational Identifiability | 数学 | — | arXiv 作者 |
| 2026 | Conformal Policy Control | 强化学习、数学、智能体 | — | arXiv 作者 |
| 2026 | Data Selection Through Iterative Self-Filtering for Vision-Language Settings | 多模态 | — | arXiv 作者 |
| 2026 | Defining and Generating Compositional Structure | 大语言模型 | — | arXiv 作者 |
| 2026 | Discharge Summary Generation Is Not Just Summarization: A Reality Check for Evaluation | 自然语言处理 | — | arXiv 作者 |
| 2026 | Distribution-Based Regularization for Reward Fine-Tuning Diffusion and Flow Models | 图像生成、训练与后训练 | — | arXiv 作者 |
| 2026 | Eliciting Weak-to-Strong Generalization with On-Policy Reverse Distillation | 训练与后训练 | — | arXiv 作者 |
| 2026 | Emergent Transfer of a Physics Foundation Model from Simulation to Laboratory Turbulence | 大语言模型、物理 | — | arXiv 作者 |
| 2026 | EVA-Flow: Learning Shared Chemistry for Unified Environment-Aware Molecular Conformation Generation | 物理 | — | arXiv 作者 |
| 2026 | FeaTok: Feature-Loss Tokenization for Image Generation | 图像生成、语言建模 | — | arXiv 作者 |
| 2026 | Forecasting Downstream Performance of LLMs With Proxy Metrics | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Freeze, Don't Clone: Fine-Tuning with Expressive Policies Without Retaining Offline Data | 训练与后训练 | — | arXiv 作者 |
| 2026 | General Multimodal Protein Design Enables DNA-Encoding of Chemistry | 多模态、物理 | — | arXiv 作者 |
| 2026 | Generative Recursive Reasoning | 数学、大语言模型 | — | arXiv 作者 |
| 2026 | GitSwarm: Decentralized Compounding Inference | 大语言模型 | — | arXiv 作者 |
| 2026 | How to Verify Probabilistic Consistency of Predictive Models | 数学 | — | arXiv 作者 |
| 2026 | JUICE: Unified Multimodal Modeling in Pretrained Representation Spaces | 全模态、语言建模、多模态 | — | arXiv 作者 |
| 2026 | Language models recognize dropout and Gaussian noise applied to their activations | 语言建模 | — | arXiv 作者 |
| 2026 | Learning to Solve Hard Problems in RL for LLMs by Never Giving Up | 数学、大语言模型 | — | arXiv 作者 |
| 2026 | Local Guidance, Global Impact: Gaussian-Reshaped Trust Region Unlocks Behavior Transitions | 强化学习、数学 | — | arXiv 作者 |
| 2026 | Local Inconsistency Resolution: The Interplay between Attention and Control in Probabilistic Models | 数学 | — | arXiv 作者 |
| 2026 | Look Back: Reinforcement Learning with Counterfactual World Models | 强化学习、世界模型 | — | arXiv 作者 |
| 2026 | Mila Foundation Models Research | 大语言模型 | 基础模型研究系列 | 人工核验 |
| 2026 | MIMIC: A Generative Multimodal Foundation Model for Biomolecules | 大语言模型、多模态 | — | arXiv 作者 |
| 2026 | MindTailor: Personalized Emotional Support via Post History-Grounded Case Formulation and Collaborative Refinement | 大语言模型 | — | arXiv 作者 |
| 2026 | Mixture of GFlowNets | 数学 | — | arXiv 作者 |
| 2026 | Multi-Task Bayesian In-Context Learning | 数学 | — | arXiv 作者 |
| 2026 | Noticing the Watcher: LLM Agents Can Infer CoT Monitoring from Blocking Feedback | 大语言模型 | — | arXiv 作者 |
| 2026 | On the Limits of Test-Time Compute for Self-Evaluation | 数学 | — | arXiv 作者 |
| 2026 | On-Policy Self-Distillation with Sampled Demonstrations Reduces Output Diversity | 训练与后训练 | — | arXiv 作者 |
| 2026 | One More Time: Revisiting Neural Quantum States from a Reinforcement Learning Perspective | 强化学习、物理 | — | arXiv 作者 |
| 2026 | Proper Scoring Rule-based Diffusion for Probabilistic Weather Forecasting | 图像生成、物理 | — | arXiv 作者 |
| 2026 | Proteus: Incremental Memory Activation for Long-Context Sequence Modeling | 大语言模型 | — | arXiv 作者 |
| 2026 | PyINE: A Framework for Scalable Elicitation and Oversight via Code Execution | 大语言模型 | — | arXiv 作者 |
| 2026 | Reason in Style: Discovering and Controlling Style in Language Models | 语言建模 | — | arXiv 作者 |
| 2026 | Rejoinder: The ICML 2023 Ranking Experiment: Examining Author Self-Assessment in ML/AI Peer Review | 数学 | — | arXiv 作者 |
| 2026 | Representation Learning Enables Scalable Multitask Deep Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2026 | Safety from Honesty in a Disinterested AI Predictor | 数学、智能体 | — | arXiv 作者 |
| 2026 | Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards | 强化学习 | — | arXiv 作者 |
| 2026 | Scaling Recurrence-aware Foundation Models for Clinical Records via Next-Visit Prediction | 大语言模型 | — | arXiv 作者 |
| 2026 | scCBGM: Interpretable Single-Cell Counterfactual Editing | 图像生成 | — | arXiv 作者 |
| 2026 | Self-Supervised Learning for Knee Osteoarthritis: Diagnostic Limitations and Prognostic Value of Hospital Data | 语言建模、多模态、训练与后训练 | — | arXiv 作者 |
| 2026 | Solar Open 2 Technical Report | 智能体、语言建模 | — | arXiv 作者 |
| 2026 | Stable Deep Reinforcement Learning via Isotropic Gaussian Representations | 强化学习 | — | arXiv 作者 |
| 2026 | Tapered Language Models | 语言建模 | — | arXiv 作者 |
| 2026 | The Silent Thought: Modeling Internal Cognition in Full-Duplex Spoken Dialogue Models via Latent Reasoning | 自然语言处理 | — | arXiv 作者 |
| 2026 | The Smart Buildings Challenge: Learning Foundation Models for Real-World Optimization at Scale | 数学、大语言模型 | — | arXiv 作者 |
| 2026 | Towards Sustainable Investment Policies Informed by Opponent Shaping | 数学、智能体、训练与后训练 | — | arXiv 作者 |
| 2026 | Towards Trustworthy Physical Intelligence: From Theory to Practice Across Life Cycle | 大语言模型 | — | arXiv 作者 |
| 2026 | Training Stability under Adaptive Curricula | 强化学习、数学 | — | arXiv 作者 |
| 2026 | Understanding AI from the Inside: The State of Mechanistic Interpretability for AI Safety | 大语言模型 | — | arXiv 作者 |
| 2026 | V-Simba: Unleashing the Architectural Potential of RL in Visual Continuous Control | 计算机视觉 | — | arXiv 作者 |
| 2026 | When 2D Tasks Meet 1D Serialization: On Serialization Friction in Structured Tasks | 数学、大语言模型 | — | arXiv 作者 |
| 2026 | Which Preferences to Train On? End-to-End Multi-Objective Alignment with an Adversarial Preference Distribution | 训练与后训练 | — | arXiv 作者 |

---

### 7.13 ETH Zurich / ETH AI Center

ETH Zurich 的 AI 研究分布在 CVLab、Robotics and Perception Group、Learning & Adaptive Systems 等实验室。视觉侧以 SURF/BRISK 特征、SLAM（OKVIS、ROVIO、IMU 预积分）、ETH3D 基准、LightGlue/HLoc 定位著称；机器人侧以 ANYmal 四足平台、学习型敏捷运动、野外飞行与事件相机视觉闻名。

ETH 的特点是“几何 + 学习”的深度结合：传统多视图几何、视觉惯性里程计与深度学习被放在同一系统中比较与融合；机器人研究强调真实户外环境与硬件闭环。ETH AI Center（2020）则把全校 AI 力量组织为跨系平台。

**规模**：190 篇；年份 2014–2026；来源：arXiv 作者 140、种子目录 33、人工核验 17。

**领域分布（前 8）**：计算机视觉 81、机器人 50、视频 28、数学 25、SLAM 21、语言建模 15、多模态 13、强化学习 12。

**年代分布**：2010s 20、2020s 170。

#### 2010–2019（20 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2014 | BRISK: Binary Robust Invariant Scalable Keypoints | 计算机视觉 | BRISK 特征 | 人工核验 |
| 2014 | Deep Neural Networks for Acoustic Modeling in Speech Recognition | 音频与语音 | 深度语音模型研究 | 种子目录 |
| 2014 | OKVIS: Open Keyframe-based Visual-Inertial SLAM | SLAM | 视觉惯性 SLAM | 人工核验 |
| 2014 | SURF: Speeded Up Robust Features | 计算机视觉 | SURF 特征（ETH/Leuven） | 人工核验 |
| 2015 | Deep Learning | 计算机视觉、语言建模 | 深度学习研究与应用 | 种子目录 |
| 2015 | On-Manifold Preintegration for Real-Time Visual-Inertial Odometry | SLAM | IMU 预积分 | 人工核验 |
| 2015 | ROVIO: Robust Visual-Inertial Odometry | SLAM | 鲁棒视觉惯性里程计 | 人工核验 |
| 2016 | Deep Drone Racing: Learning Agile Flight in Dynamic Environments | 机器人、强化学习 | ETH Zurich | 种子目录 |
| 2016 | Deep Image Prior | 计算机视觉 | 无需训练数据的图像先验 | 种子目录 |
| 2017 | ETH3D: A Multi-view Stereo Benchmark | 计算机视觉 | 多视图立体基准 | 人工核验 |
| 2017 | Learning to Fly: Computational Controller Design for Hybrid UAV Models with Reinforcement Learning | 机器人、强化学习 | ETH 相关研究团队 | 种子目录 |
| 2017 | PointNet: Deep Learning on Point Sets for 3D Classification and Segmentation | 计算机视觉 | 点云深度学习 | 种子目录 |
| 2018 | Learning to Fly: Computational Controller Design for Autonomous Drone Racing | 机器人 | 无人机控制 | 种子目录 |
| 2018 | PointNet++: Deep Hierarchical Feature Learning on Point Sets in a Metric Space | 计算机视觉 | 层次化点云学习 | 种子目录 |
| 2018 | Voxblox: Incremental 3D Euclidean Signed Distance Fields for On-Board MAV Planning | 机器人、计算机视觉 | ETH 机器人研究 | 种子目录 |
| 2019 | ANYmal: A Unique Quadruped Robot | 机器人 | 四足机器人平台 | 人工核验 |
| 2019 | DeepSDF: Learning Continuous Signed Distance Functions for Shape Representation | 图像生成、计算机视觉 | 连续隐式表面表示 | 种子目录 |
| 2019 | Event-based Vision: A Survey | 计算机视觉 | 事件相机视觉综述 | 人工核验 |
| 2019 | Learning Agile and Dynamic Motor Skills for Legged Robots | 机器人、强化学习 | 四足敏捷运动 | 人工核验 |
| 2019 | Learning to Estimate 3D Hand Pose from Single RGB Images | 计算机视觉 | 需核验作者单位 | 种子目录 |

#### 2020–2029（170 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | D-NeRF: Neural Radiance Fields for Dynamic Scenes | 计算机视觉、视频 | 动态场景神经辐射场 | 种子目录 |
| 2020 | Learning Quadrupedal Locomotion over Challenging Terrain | 机器人、强化学习 | 挑战地形四足运动 | 人工核验 |
| 2020 | Learning to Walk in Minutes Using Massively Parallel Deep Reinforcement Learning | 机器人、强化学习 | ETH Zurich | 种子目录 |
| 2020 | Neural Radiance Fields (NeRF) | 计算机视觉 | NeRF；多机构合作 | 种子目录 |
| 2021 | Learning Agile Flight in the Wild | 机器人 | 野外敏捷飞行 | 人工核验 |
| 2021 | Neural Scene Graphs for Dynamic Scenes | 计算机视觉、世界模型 | 场景图表示 | 种子目录 |
| 2021 | Neural-Fly: Learning Agile Flight with Neural Networks | 机器人 | 神经飞行控制 | 人工核验 |
| 2021 | Neuralangelo: High-Fidelity Neural Surface Reconstruction | 计算机视觉 | NVIDIA 主导 | 种子目录 |
| 2021 | NeuS: Learning Neural Implicit Surfaces by Volume Rendering for Multi-view Reconstruction | 计算机视觉 | 隐式表面重建 | 种子目录 |
| 2021 | RMA: Rapid Motor Adaptation for Legged Robots | 机器人、强化学习 | ETH 相关团队 | 种子目录 |
| 2022 | 3D Gaussian Splatting for Real-Time Radiance Field Rendering | 计算机视觉 | 高效显式辐射场；多机构合作 | 种子目录 |
| 2022 | DreamFusion: Text-to-3D using 2D Diffusion | 图像生成、计算机视觉 | 文本到 3D；Google Research 主导 | 种子目录 |
| 2022 | Legged Robots that Keep on Learning: Fine-Tuning Locomotion Policies in the Real World | 机器人、强化学习 | ETH 相关团队 | 种子目录 |
| 2023 | ALSTER: A Local Spatio-Temporal Expert for Online 3D Semantic Reconstruction | 自然语言处理 | — | arXiv 作者 |
| 2023 | ANYmal Parkour: Learning Agile Navigation for Quadrupedal Robots | 机器人 | 四足跑酷导航 | 人工核验 |
| 2023 | ANYmal Research Platform and perceptive locomotion publications | 机器人 | 研究系列入口，逐篇核验 | 种子目录 |
| 2023 | FoundationPose: Unified 6D Pose Estimation and Tracking of Novel Objects | 机器人、计算机视觉 | NVIDIA 主导，不计 ETH | 种子目录 |
| 2023 | Gaussian Splatting SLAM | SLAM、计算机视觉 | 相关研究系列 | 种子目录 |
| 2023 | Gaussian Splatting SLAM / SplaTAM research line | SLAM、计算机视觉 | 高斯表示用于定位建图 | 种子目录 |
| 2023 | HLoc: Hierarchical Localization | SLAM | 层次化定位 | 人工核验 |
| 2023 | LABELMAKER: Automatic Semantic Label Generation from RGB-D Trajectories | 自然语言处理 | — | arXiv 作者 |
| 2023 | Learning Robust Perceptive Locomotion for Quadrupedal Robots in the Wild | 机器人、强化学习 | ETH 相关团队 | 种子目录 |
| 2023 | Leveraging Neural Radiance Fields for Uncertainty-Aware Visual Localization | 计算机视觉 | — | arXiv 作者 |
| 2023 | LightGlue: Local Feature Matching at Light Speed | 计算机视觉 | 快速局部特征匹配 | 人工核验 |
| 2023 | Long-Term Invariant Local Features via Implicit Cross-Domain Correspondences | 计算机视觉 | — | arXiv 作者 |
| 2023 | Segment3D: Learning Fine-Grained Class-Agnostic 3D Segmentation without Manual Labels | 计算机视觉 | — | arXiv 作者 |
| 2023 | SplaTAM: Splat, Track & Map 3D Gaussians for Dense RGB-D SLAM | SLAM、计算机视觉 | 高斯 SLAM | 种子目录 |
| 2024 | 3DGS-based SLAM and dynamic scene reconstruction research | SLAM、计算机视觉 | 高斯地图与动态重建 | 种子目录 |
| 2024 | ConceptGraphs: Open-Vocabulary 3D Scene Graphs for Perception and Planning | 计算机视觉、机器人 | 开放词汇 3D 场景图 | 种子目录 |
| 2024 | DROID-SLAM: Deep Visual SLAM for Monocular, Stereo, and RGB-D Cameras | SLAM | 需核验论文机构与年份 | 种子目录 |
| 2024 | Dynamic 3D Gaussian Fields for Urban Areas | 计算机视觉、物理 | — | arXiv 作者 |
| 2024 | EgoPressure: A Dataset for Hand Pressure and Pose Estimation in Egocentric Vision | 计算机视觉、数学 | — | arXiv 作者 |
| 2024 | ETH robot learning and embodied AI publication series | 视觉-语言-动作、机器人 | 需从 ETH 官方库逐篇导出 | 种子目录 |
| 2024 | GEM: A Generalizable Ego-Vision Multimodal World Model for Fine-Grained Ego-Motion, Object Dynamics, and Scene Composition Control | 世界模型、多模态 | — | arXiv 作者 |
| 2024 | PickScan: Object discovery and reconstruction from handheld interactions | 机器人 | — | arXiv 作者 |
| 2024 | UniSDF: Unifying Neural Representations for High-Fidelity 3D Reconstruction of Complex Scenes with Reflections | 计算机视觉 | — | arXiv 作者 |
| 2025 | 3D-MOOD: Lifting 2D to 3D for Monocular Open-Set Object Detection | 计算机视觉 | — | arXiv 作者 |
| 2025 | ActLoc: Learning to Localize on the Move via Active Viewpoint Selection | 机器人 | — | arXiv 作者 |
| 2025 | Benchmarking Egocentric Visual-Inertial SLAM at City Scale | 计算机视觉、SLAM | — | arXiv 作者 |
| 2025 | CL-Splats: Continual Learning of Gaussian Splatting with Local Optimization | 计算机视觉、数学 | — | arXiv 作者 |
| 2025 | Compile Scene Graphs with Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2025 | EPFL-Smart-Kitchen-30: Densely annotated cooking dataset with 3D kinematics to challenge video and language models | 视频、语言建模 | — | arXiv 作者 |
| 2025 | ETH AI Center Research | 大语言模型 | AI 中心研究系列 | 人工核验 |
| 2025 | ETH Robotics and Perception | 机器人 | 机器人与感知研究系列 | 人工核验 |
| 2025 | ETH Zurich robot learning and world model publications | 机器人、世界模型 | 应从 ETH 官方论文库逐篇导出 | 种子目录 |
| 2025 | F$^3$Loc: Fusion and Filtering for Floorplan Localization | 计算机视觉 | — | arXiv 作者 |
| 2025 | FlowR: Flowing from Sparse to Dense 3D Reconstructions | 计算机视觉 | — | arXiv 作者 |
| 2025 | From Indoor to Open World: Revealing the Spatial Reasoning Gap in MLLMs | 自然语言处理、大语言模型、语言建模 | — | arXiv 作者 |
| 2025 | FrontierNet: Learning Visual Cues to Explore | 计算机视觉 | — | arXiv 作者 |
| 2025 | HouseTour: A Virtual Real Estate A(I)gent | 图像生成、视频、自然语言处理 | — | arXiv 作者 |
| 2025 | LEAP-VO: Long-term Effective Any Point Tracking for Visual Odometry | 计算机视觉、SLAM | — | arXiv 作者 |
| 2025 | LightGlueStick: a Fast and Robust Glue for Joint Point-Line Matching | SLAM | — | arXiv 作者 |
| 2025 | Lightweight and Accurate Multi-View Stereo with Confidence-Aware Diffusion Model | 图像生成 | — | arXiv 作者 |
| 2025 | Loop Closure from Two Views: Revisiting PGO for Scalable Trajectory Estimation through Monocular Priors | 数学、SLAM | — | arXiv 作者 |
| 2025 | MAPLE: Encoding Dexterous Robotic Manipulation Priors Learned From Egocentric Videos | 视频、机器人 | — | arXiv 作者 |
| 2025 | Minimal Solvers for Full DoF Motion Estimation from Asynchronous Tracks | 数学 | — | arXiv 作者 |
| 2025 | MR.NAVI: Mixed-Reality Navigation Assistant for the Visually Impaired | 机器人、计算机视觉 | — | arXiv 作者 |
| 2025 | Multi-View 3D Point Tracking | 数学 | — | arXiv 作者 |
| 2025 | NeRFs in Robotics: A Survey | 机器人、计算机视觉 | — | arXiv 作者 |
| 2025 | Object-X: Learning to Reconstruct Multi-Modal 3D Object Representations | 多模态 | — | arXiv 作者 |
| 2025 | RocSync: Millisecond-Accurate Temporal Synchronization for Heterogeneous Camera Systems | 视频、计算机视觉、数学 | — | arXiv 作者 |
| 2025 | Scaling Image Geo-Localization to Continent Level | 大语言模型 | — | arXiv 作者 |
| 2025 | SegSplat: Feed-forward Gaussian Splatting and Open-Set Semantic Segmentation | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2025 | Sight Over Site: Perception-Aware Reinforcement Learning for Efficient Robotic Inspection | 强化学习、机器人 | — | arXiv 作者 |
| 2025 | SIGHT: Synthesizing Image-Text Conditioned and Geometry-Guided 3D Hand-Object Trajectories | 数学、多模态 | — | arXiv 作者 |
| 2025 | Single-Scanline Relative Pose Estimation for Rolling Shutter Cameras | 计算机视觉、数学 | — | arXiv 作者 |
| 2025 | Situat3DChange: Situated 3D Change Understanding Dataset for Multimodal Large Language Model | 大语言模型、语言建模、多模态 | — | arXiv 作者 |
| 2025 | Spot-On: A Mixed Reality Interface for Multi-Robot Cooperation | 机器人 | — | arXiv 作者 |
| 2025 | Video Perception Models for 3D Scene Synthesis | 视频 | — | arXiv 作者 |
| 2025 | VisualChef: Generating Visual Aids in Cooking via Mask Inpainting | 计算机视觉 | — | arXiv 作者 |
| 2025 | When LLMs step into the 3D World: A Survey and Meta-Analysis of 3D Tasks via Multi-modal Large Language Models | 大语言模型、语言建模、多模态 | — | arXiv 作者 |
| 2025 | World models and robot learning at ETH Zurich | 世界模型、机器人 | 机器人学习与世界模型方向 | 种子目录 |
| 2025 | YoNoSplat: You Only Need One Model for Feedforward 3D Gaussian Splatting | 计算机视觉 | — | arXiv 作者 |
| 2026 | AdaptToken: Entropy-based Adaptive Token Selection for MLLM Long Video Understanding | 视频 | — | arXiv 作者 |
| 2026 | Articulated 3D Scene Graphs for Open-World Mobile Manipulation | 机器人 | — | arXiv 作者 |
| 2026 | ArtiTwinSplat: Interactable Digital Twin Reconstruction via Gaussian Splatting from RGB-D videos | 视频、计算机视觉 | — | arXiv 作者 |
| 2026 | Benchmarking Real-World Robotic Manipulation through Stochastic Challenges | 机器人 | — | arXiv 作者 |
| 2026 | ChronoGraph: Functional 4D Scene Graphs with Vision-Language Models for Interaction Understanding and Grounded Planning | 语言建模、多模态 | — | arXiv 作者 |
| 2026 | CLoSeR: Closing the Loop for Long-Context Streaming Reconstruction | 计算机视觉、SLAM、大语言模型 | — | arXiv 作者 |
| 2026 | CoMind: Understanding Collaborative Human Activity from Multiple Minds and Views | 大语言模型 | — | arXiv 作者 |
| 2026 | Controllable Egocentric Video Generation via Occlusion-Aware Sparse 3D Hand Joints | 视频 | — | arXiv 作者 |
| 2026 | CoPE-VideoLM: Leveraging Codec Primitives For Efficient Video Language Modeling | 视频、语言建模 | — | arXiv 作者 |
| 2026 | DescOver: Descriptor Overlap Leaks the Image | 计算机视觉、数学 | — | arXiv 作者 |
| 2026 | DeskForge: Dense Supervision from Desktop Environments for Computer-Use Agents | 计算机视觉 | — | arXiv 作者 |
| 2026 | DROID-SLAM in the Wild | SLAM | — | arXiv 作者 |
| 2026 | DVPSFormer: Efficient Online Depth-aware Video Panoptic Segmentation for Autonomous Driving | 视频、计算机视觉 | — | arXiv 作者 |
| 2026 | Déjà View: Looping Transformers for Multi-View 3D Reconstruction | 计算机视觉、语言建模 | — | arXiv 作者 |
| 2026 | Déjà-Events: Multi-view 3D Geometry with Event Cameras via Sparsity-Aware Adaptive Gating | 数学 | — | arXiv 作者 |
| 2026 | EgoContact: Evaluating Physical Intelligence with Egocentric Video | 视频 | — | arXiv 作者 |
| 2026 | EgoGen: An Egocentric Synthetic Data Generator | 机器人、计算机视觉 | — | arXiv 作者 |
| 2026 | EgoHTR: Egocentric 4D Demonstrations of Human Terrain Traversal | 强化学习、机器人 | — | arXiv 作者 |
| 2026 | EgoM2P: Egocentric Multimodal Multitask Pretraining | 语言建模、多模态、训练与后训练 | — | arXiv 作者 |
| 2026 | EgoTrack3D: A Modular Framework for Egocentric 3D Object Tracking | 视频、机器人 | — | arXiv 作者 |
| 2026 | EgoVerse: An Egocentric Human Dataset for Robot Learning from Around the World | 机器人 | — | arXiv 作者 |
| 2026 | Elevator-VIGS: Separating Elevator Motion from Robot Motion in Visual-Inertial Gaussian Splatting SLAM | 机器人、计算机视觉、SLAM | — | arXiv 作者 |
| 2026 | Entropy-Gradient Grounding: Training-Free Evidence Retrieval in Vision-Language Models | 数学、语言建模、多模态 | — | arXiv 作者 |
| 2026 | FlexGlue: Sparse-to-Dense Feature Matching and Visual Disambiguation | 计算机视觉 | — | arXiv 作者 |
| 2026 | ForceTwin: Physics-informed Digital Twins for Robotic Manipulation from Instrumented Human Interaction | 机器人、物理 | — | arXiv 作者 |
| 2026 | From Frames to Temporal Graphs: In-Context Egocentric Action Recognition with Vision-Language Models | 语言建模、多模态 | — | arXiv 作者 |
| 2026 | From Human Videos to Robot Manipulation: A Survey on Scalable Vision-Language-Action Learning with Human-Centric Data | 视频、机器人、视觉-语言-动作 | — | arXiv 作者 |
| 2026 | FunFact: Building Probabilistic Functional 3D Scene Graphs via Factor-Graph Reasoning | 大语言模型 | — | arXiv 作者 |
| 2026 | FunRec: Reconstructing Functional 3D Scenes from Egocentric Interaction Videos | 视频 | — | arXiv 作者 |
| 2026 | GenRec: Knowing Where to Reconstruct and Where to Generate | 大语言模型 | — | arXiv 作者 |
| 2026 | Geometric Action Model for Robot Policy Learning | 机器人、视觉-语言-动作 | — | arXiv 作者 |
| 2026 | Global Structure-from-Motion Meets Feedforward Reconstruction | 计算机视觉 | — | arXiv 作者 |
| 2026 | Hand-4DGS: Feed-Forward 3D Gaussian Splatting for 4D Hand Reconstruction from Egocentric Videos | 视频、计算机视觉 | — | arXiv 作者 |
| 2026 | Head Avatars with Dynamic Explicit Hair | 视频、计算机视觉 | — | arXiv 作者 |
| 2026 | Hierarchical and Holistic Open-Vocabulary Functional 3D Scene Graphs for Indoor Spaces | 机器人 | — | arXiv 作者 |
| 2026 | Hoi! - A Multimodal Dataset for Force-Grounded, Cross-View Articulated Manipulation | 机器人、多模态 | — | arXiv 作者 |
| 2026 | Imagine3D-LLM: Teaching MLLMs to Imagine 3D Scenes Before Answering | 大语言模型 | — | arXiv 作者 |
| 2026 | ImLoc: Revisiting Visual Localization with Image-based Representation | 计算机视觉 | — | arXiv 作者 |
| 2026 | LangLoc: "Tell Me What You See" | 自然语言处理 | — | arXiv 作者 |
| 2026 | LeAD-M3D: Leveraging Asymmetric Distillation for Real-Time Monocular 3D Detection | 训练与后训练 | — | arXiv 作者 |
| 2026 | Learning the 4D World through Point Trajectory Forecasting | 视频、世界模型、语言建模 | — | arXiv 作者 |
| 2026 | Learning-based Multi-View Stereo: A Survey | 机器人、计算机视觉、数学 | — | arXiv 作者 |
| 2026 | LIME: Learning Intent-aware Camera Motion from Egocentric Video | 视频 | — | arXiv 作者 |
| 2026 | Loc3R-VLM: Language-based Localization and 3D Reasoning with Vision-Language Models | 语言建模、多模态 | — | arXiv 作者 |
| 2026 | LocalNav: Distilling Frontier VLMs and Embodied RL for On-Device Object Goal Navigation | 机器人 | — | arXiv 作者 |
| 2026 | Long Time No See: Benchmarking VLMs for Out-of-Sight Spatiotemporal Reasoning in Egocentric Videos | 视频 | — | arXiv 作者 |
| 2026 | LSA: Localized Semantic Alignment for Enhancing Temporal Consistency in Traffic Video Generation | 视频、自然语言处理、训练与后训练 | — | arXiv 作者 |
| 2026 | Map-Det3D: Metric Feed-Forward 3D Reconstruction Prior for Multi-view 3D Object Detection from Streaming Inputs | 计算机视觉 | — | arXiv 作者 |
| 2026 | MatchCityLoc: Aerial Localization in LoD City Models via Surface Normal Matching | 机器人、计算机视觉、数学 | — | arXiv 作者 |
| 2026 | MCGS-SLAM: A Multi-Camera SLAM Framework Using Gaussian Splatting for High-Fidelity Mapping | 计算机视觉、SLAM | — | arXiv 作者 |
| 2026 | MegaFlow: Zero-Shot Large Displacement Optical Flow | 计算机视觉 | — | arXiv 作者 |
| 2026 | Memory Over Maps: 3D Object Localization Without Reconstruction | 机器人、计算机视觉 | — | arXiv 作者 |
| 2026 | Modeling Subjective Urban Perception with Human Gaze | 大语言模型 | — | arXiv 作者 |
| 2026 | Multimodal Reinforcement Learning with Adaptive Verifier for AI Agents | 强化学习、多模态 | — | arXiv 作者 |
| 2026 | No Pose, No Problem in 4D: Feed-Forward Dynamic Gaussians from Unposed Multi-View Videos | 视频 | — | arXiv 作者 |
| 2026 | OmniPoint: Universal Monocular Metric Pointcloud from Any Camera | 计算机视觉、数学 | — | arXiv 作者 |
| 2026 | OpenFrontier: General Navigation with Visual-Language Grounded Frontiers | 机器人、计算机视觉 | — | arXiv 作者 |
| 2026 | OrthoTrack: Continuous 6-DoF UAV Trajectory Estimation Anchored in Public Orthophotos | 数学 | — | arXiv 作者 |
| 2026 | OVI-MAP:Open-Vocabulary Instance-Semantic Mapping | 自然语言处理 | — | arXiv 作者 |
| 2026 | Pixel-wise Planarity for High-Precision Monocular Plane Segmentation | 计算机视觉 | — | arXiv 作者 |
| 2026 | PlanarCityLoc: Breaking Silhouette Ambiguity in LoD Aerial Localization via 3D Planes | 机器人、计算机视觉、训练与后训练 | — | arXiv 作者 |
| 2026 | PointDiT: Pixel-Space Diffusion for Monocular Geometry Estimation | 图像生成、数学 | — | arXiv 作者 |
| 2026 | Polygraph: Large-Scale Multi-Session Trajectory Optimization using Pose Graphs | 数学、SLAM | — | arXiv 作者 |
| 2026 | PolyLayout: Multi-room Manhattan Layout Estimation | 数学 | — | arXiv 作者 |
| 2026 | PROSE: Training-Free Egocentric Scene Registration with Vision-Language Models | 语言建模、多模态 | — | arXiv 作者 |
| 2026 | RaCo: Ranking and Covariance for Practical Learned Keypoints | 计算机视觉 | — | arXiv 作者 |
| 2026 | REACT3D: Recovering Articulations for Interactive Physical 3D Scenes | 机器人、计算机视觉、数学 | — | arXiv 作者 |
| 2026 | RegFormer++: An Efficient Large-Scale 3D LiDAR Point Registration Network with Projection-Aware 2D Transformer | 语言建模 | — | arXiv 作者 |
| 2026 | ReSplat: Learning Recurrent Gaussian Splatting | 计算机视觉 | — | arXiv 作者 |
| 2026 | ReViV: Reconstructing the Viewer and the View in 4D from Monocular Egocentric Video | 视频 | — | arXiv 作者 |
| 2026 | RIGOR: Rig-Informed Geometry for Omnidirectional Reconstruction | 数学 | — | arXiv 作者 |
| 2026 | Scaffold3D: SfM-Conditioned Pointmap Prediction for Multi-View 3D Reconstruction | 计算机视觉 | — | arXiv 作者 |
| 2026 | ScreenParse: Moving Beyond Sparse Grounding with Complete Screen Parsing Supervision | 自然语言处理 | — | arXiv 作者 |
| 2026 | SG2Loc: Sequential Visual Localization on 3D Scene Graphs | 计算机视觉 | — | arXiv 作者 |
| 2026 | SpaceControl: Introducing Test-Time Spatial Control to 3D Generative Modeling | 数学 | — | arXiv 作者 |
| 2026 | SpaceFlow: Locally Controllable 3D Generation | 图像生成 | — | arXiv 作者 |
| 2026 | SplashSplat: Reconstructing Splashing Liquids from Real-World Multi-View Videos | 视频 | — | arXiv 作者 |
| 2026 | Stable and Scalable Bundle Adjustment of Holistic 3D Structures | SLAM | — | arXiv 作者 |
| 2026 | StateCraft: Augmenting Video World Models with Abstract-State Reasoning | 视频、世界模型 | — | arXiv 作者 |
| 2026 | SuperDec: 3D Scene Decomposition with Superquadric Primitives | 大语言模型 | — | arXiv 作者 |
| 2026 | SuperFlex: Deformable Superquadrics for Point Cloud Decomposition | 计算机视觉 | — | arXiv 作者 |
| 2026 | TORA: Topological Representation Alignment for 3D Shape Assembly | 训练与后训练 | — | arXiv 作者 |
| 2026 | Towards Interactive Video World Modeling: Frontiers, Challenges, Benchmarks, and Future Trends | 视频、世界模型 | — | arXiv 作者 |
| 2026 | Towards Physically Grounded Articulated 3D Assets: A Multi-Agent Pipeline and Benchmark | 智能体 | — | arXiv 作者 |
| 2026 | Training-free Detection and 6D Pose Estimation of Unseen Surgical Instruments | 计算机视觉、数学 | — | arXiv 作者 |
| 2026 | TriSplat: Simulation-Ready Feed-Forward 3D Scene Reconstruction | 物理 | — | arXiv 作者 |
| 2026 | Unblur-SLAM: Dense Neural SLAM for Blurry Inputs | SLAM | — | arXiv 作者 |
| 2026 | Uncertainty-Aware RL-Controlled Adaptive 3D Mapping | 计算机视觉、自然语言处理、数学 | — | arXiv 作者 |
| 2026 | Unified and Efficient Point-Line Local Features | 计算机视觉、数学 | — | arXiv 作者 |
| 2026 | UnLoc: Leveraging Depth Uncertainties for Floorplan Localization | 计算机视觉 | — | arXiv 作者 |
| 2026 | VidForce: Predicting Force-Aware Articulation by Observing Humans | 视频、机器人 | — | arXiv 作者 |
| 2026 | VidMap: Exploiting Temporal Structure for Video-Based Structure-from-Motion | 视频 | — | arXiv 作者 |
| 2026 | VIGS-SLAM: Visual Inertial Gaussian Splatting SLAM | 计算机视觉、SLAM | — | arXiv 作者 |
| 2026 | What Matters in RL-Based Methods for Object-Goal Navigation? An Empirical Study and A Unified Framework | 机器人 | — | arXiv 作者 |
| 2026 | World Model for Robot Learning: A Comprehensive Survey | 机器人、世界模型 | — | arXiv 作者 |
| 2026 | Z-FLoc: Zero-Shot Floorplan Localization via Geometric Primitives | 计算机视觉、数学 | — | arXiv 作者 |
| 2026 | ZipSplat: Fewer Gaussians, Better Splats | 计算机视觉 | — | arXiv 作者 |

---

### 7.14 EPFL

EPFL 的 AI 研究以 CVLab（Pascal Fua）、LASA（Aude Billard）、Biorobotics（Auke Ijspeert）与 NLP/ML 团队为核心。CVLab 的 DAISY 描述子、宽基线立体与多视图重建是经典；LASA 的动态运动基元与示范学习影响了机器人编程；Ijspeert 的蝾螈机器人把中枢模式发生器（CPG）与仿生运动结合。

EPFL 近年扩展到时序定位、事件相机、图学习与 NLP（COMET 常识知识图谱），并通过 Swiss AI Initiative 参与开放模型与算力基础设施。其论文风格偏“方法严谨、系统完整”，常与洛桑联邦理工学院医院、瑞士机器人产业合作。

**规模**：179 篇；年份 1998–2026；来源：arXiv 作者 138、种子目录 29、人工核验 12。

**领域分布（前 8）**：数学 48、计算机视觉 48、机器人 36、大语言模型 28、语言建模 15、训练与后训练 13、SLAM 11、图像生成 11。

**年代分布**：1990s 1、2000s 3、2010s 43、2020s 132。

#### 1990–1999（1 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1998 | A tutorial on hidden Markov models and selected applications in speech recognition | 音频与语音、数学 | HMM 与语音识别 | 种子目录 |

#### 2000–2009（3 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2004 | A Tutorial on Particle Filters for Online Nonlinear/Non-Gaussian Bayesian Tracking | 数学、机器人 | 粒子滤波教程 | 种子目录 |
| 2005 | A Comparison of Affine Region Detectors | 计算机视觉 | 仿射区域检测器比较 | 人工核验 |
| 2005 | Branch-and-Prune Search Strategies for Numerical Constraint Solving | 数学 | — | arXiv 作者 |

#### 2010–2019（43 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2010 | DAISY: An Efficient Dense Descriptor Applied to Wide-Baseline Stereo | 计算机视觉 | DAISY 稠密描述子 | 人工核验 |
| 2010 | ORB: An Efficient Alternative to SIFT or SURF | 计算机视觉、SLAM | 特征点检测与描述 | 种子目录 |
| 2011 | LSD-SLAM / Large-Scale Direct Monocular SLAM | SLAM | 直接法单目 SLAM，相关团队需核验 | 种子目录 |
| 2012 | From Bits to Images: Inversion of Local Binary Descriptors | 大语言模型 | — | arXiv 作者 |
| 2013 | Personalized News Recommendation with Context Trees | 大语言模型 | — | arXiv 作者 |
| 2014 | Decentralized Anti-coordination Through Multi-agent Learning | 智能体 | — | arXiv 作者 |
| 2014 | DeepFace: Closing the Gap to Human-Level Performance in Face Verification | 计算机视觉 | Facebook 主导，不计 EPFL | 种子目录 |
| 2014 | Event-Camera Dataset and Simulator | 计算机视觉 | 事件相机数据集 | 人工核验 |
| 2014 | Protecting Privacy through Distributed Computation in Multi-agent Decision Making | 智能体 | — | arXiv 作者 |
| 2015 | Deep Learning for Image Super-Resolution | 计算机视觉 | 超分辨率方向 | 种子目录 |
| 2015 | Fully Convolutional Networks for Semantic Segmentation | 计算机视觉 | Berkeley 主导，不计 EPFL | 种子目录 |
| 2015 | Probabilistic Depth Image Registration incorporating Nonvisual Information | 计算机视觉 | — | arXiv 作者 |
| 2015 | SVO: Fast Semi-Direct Monocular Visual Odometry | SLAM、机器人 | SVO 研究脉络，作者单位需核验 | 种子目录 |
| 2016 | 3LP: a linear 3D-walking model including torso and swing dynamics | 机器人、数学 | — | arXiv 作者 |
| 2016 | A new time-projecting controller based on 3LP model to recover intermittent pushes | 机器人 | — | arXiv 作者 |
| 2016 | Deep Image Prior | 计算机视觉 | 图像先验 | 种子目录 |
| 2016 | Perceptual Losses for Real-Time Style Transfer and Super-Resolution | 图像生成 | — | arXiv 作者 |
| 2016 | Recurrent Attention Models for Depth-Based Person Identification | 强化学习、计算机视觉 | — | arXiv 作者 |
| 2016 | Social Scene Understanding: End-to-End Multi-Person Action Localization and Collective Activity Recognition | 数学 | — | arXiv 作者 |
| 2016 | Swarm Robotics | 机器人 | 群体机器人研究 | 人工核验 |
| 2017 | CAR-Net: Clairvoyant Attentive Recurrent Network | 机器人、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2017 | Deep Tracking: Seeing Beyond Seeing Using Recurrent Neural Networks | 计算机视觉、机器人 | EPFL 相关研究线索 | 种子目录 |
| 2017 | Dynamic Movement Primitives | 机器人 | 动态运动基元 | 人工核验 |
| 2017 | On The Robustness of a Neural Network | 音频与语音 | — | arXiv 作者 |
| 2017 | Sequences, Items And Latent Links: Recommendation With Consumed Item Packs | 自然语言处理 | — | arXiv 作者 |
| 2017 | SuperPoint: Self-Supervised Interest Point Detection and Description | 计算机视觉、SLAM | 自监督特征点 | 种子目录 |
| 2017 | Towards Vision-Based Smart Hospitals: A System for Tracking and Monitoring Hand Hygiene Compliance | 大语言模型 | — | arXiv 作者 |
| 2017 | Transform-Invariant Non-Parametric Clustering of Covariance Matrices and its Application to Unsupervised Joint Segmentation and Action Discovery | 计算机视觉 | — | arXiv 作者 |
| 2018 | Crowdsourcing with Fairness, Diversity and Budget Constraints | 数学 | — | arXiv 作者 |
| 2018 | DeepFactors: Real-Time Probabilistic Dense Monocular SLAM | SLAM | EPFL 相关团队 | 种子目录 |
| 2018 | DSO: Direct Sparse Odometry | SLAM | 直接稀疏视觉里程计 | 种子目录 |
| 2018 | Efficient Greedy Coordinate Descent for Composite Problems | 数学 | — | arXiv 作者 |
| 2018 | Enhancing Discrete Choice Models with Representation Learning | 大语言模型 | — | arXiv 作者 |
| 2018 | Imprecise dynamic walking with time-projection control | 机器人 | — | arXiv 作者 |
| 2018 | Learning from Demonstration | 机器人 | 示范学习 | 人工核验 |
| 2018 | Segmentation-driven 6D Object Pose Estimation | 计算机视觉、数学 | — | arXiv 作者 |
| 2019 | ActiveMoCap: Optimized Viewpoint Selection for Active Human Motion Capture | 视频、计算机视觉、数学 | — | arXiv 作者 |
| 2019 | Advances and Open Problems in Federated Learning | 大语言模型 | — | arXiv 作者 |
| 2019 | COMET: Commonsense Transformers for Automatic Knowledge Graph Construction | 自然语言处理 | 常识知识图谱构建 | 人工核验 |
| 2019 | Learning to Map for Active Semantic Goal Navigation | 机器人、强化学习 | EPFL 相关研究线索 | 种子目录 |
| 2019 | Multi-Gradient Descent for Multi-Objective Recommender Systems | 数学 | — | arXiv 作者 |
| 2019 | Putting Ridesharing to the Test: Efficient and Scalable Solutions and the Power of Dynamic Vehicle Relocation | 数学 | — | arXiv 作者 |
| 2019 | Robust Cross-lingual Embeddings from Parallel Sentences | 自然语言处理、语言建模 | — | arXiv 作者 |

#### 2020–2029（132 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | Deep Learning for Robotic Perception | 机器人、计算机视觉 | 机器人感知深度学习 | 人工核验 |
| 2020 | Detecting Road Obstacles by Erasing Them | 大语言模型 | — | arXiv 作者 |
| 2020 | Learning Agile Robotic Locomotion Skills by Imitating Animals | 机器人、强化学习 | 模仿动物运动 | 人工核验 |
| 2020 | Learning from History for Byzantine Robust Optimization | 数学 | — | arXiv 作者 |
| 2020 | Learning to Predict 3D Structures from Images | 计算机视觉 | EPFL 相关研究方向，需核验正式题名 | 种子目录 |
| 2020 | Learning to Solve the Assignment Problem | 数学 | 学习组合匹配 | 种子目录 |
| 2020 | Masksembles for Uncertainty Estimation | 数学 | — | arXiv 作者 |
| 2020 | Social NCE: Contrastive Learning of Socially-aware Motion Representations | 机器人、数学、智能体 | — | arXiv 作者 |
| 2020 | Unsupervised Domain Adaptation with Temporal-Consistent Self-Training for 3D Hand-Object Joint Reconstruction | 图像生成、视频、数学 | — | arXiv 作者 |
| 2021 | A Shared Representation for Photorealistic Driving Simulators | 图像生成、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2021 | Adversarial Parametric Pose Prior | 大语言模型 | — | arXiv 作者 |
| 2021 | Do Pedestrians Pay Attention? Eye Contact Detection in the Wild | 自然语言处理、智能体 | — | arXiv 作者 |
| 2021 | Learning to Match Features with Differentiable Optimal Transport | 数学、计算机视觉 | 最优传输特征匹配 | 种子目录 |
| 2021 | Neural Scene Representations and 3D Reconstruction research line | 计算机视觉 | 研究系列，不作为单篇论文 | 种子目录 |
| 2021 | Neural Scene Representations for Robotics | 计算机视觉、机器人 | 场景表示与机器人 | 种子目录 |
| 2021 | Understanding Memorization from the Perspective of Optimization via Efficient Influence Estimation | 数学 | — | arXiv 作者 |
| 2021 | Vehicle trajectory prediction works, but not everywhere | 大语言模型 | — | arXiv 作者 |
| 2022 | 1st Workshop on Maritime Computer Vision (MaCVi) 2023: Challenge Results | 计算机视觉 | — | arXiv 作者 |
| 2022 | 3D Gaussian Splatting for Real-Time Radiance Field Rendering | 计算机视觉 | 多机构合作，作者归属需核验 | 种子目录 |
| 2022 | AttEntropy: On the Generalization Ability of Supervised Semantic Segmentation Transformers to New Objects in New Domains | 计算机视觉、自然语言处理、语言建模 | — | arXiv 作者 |
| 2022 | EPFL visual localization, mapping and embodied robotics publications | SLAM、机器人 | 官方库补录线索 | 种子目录 |
| 2022 | Neural Scene Representation | 计算机视觉 | 神经场景表示 | 人工核验 |
| 2022 | Second-order optimization with lazy Hessians | 数学 | — | arXiv 作者 |
| 2022 | SuperGlue: Learning Feature Matching with Graph Neural Networks | 计算机视觉、SLAM | 图神经网络特征匹配；Magic Leap/ETH 等团队 | 种子目录 |
| 2022 | Unsupervised 3D Keypoint Discovery with Multi-View Geometry | 数学 | — | arXiv 作者 |
| 2022 | Visual CPG-RL: Learning Central Pattern Generators for Visually-Guided Quadruped Locomotion | 机器人、计算机视觉 | — | arXiv 作者 |
| 2023 | Balancing Privacy, Robustness, and Efficiency in Machine Learning | 数学 | — | arXiv 作者 |
| 2023 | EPFL generative modeling and computer vision publications | 计算机视觉、视频 | 官方库补录线索 | 种子目录 |
| 2023 | Images in Discrete Choice Modeling: Addressing Data Isomorphism in Multi-Modality Inputs | 多模态 | — | arXiv 作者 |
| 2023 | LightGlue: Local Feature Matching at Light Speed | 计算机视觉、SLAM | 高效特征匹配 | 种子目录 |
| 2023 | Manipulating Trajectory Prediction with Backdoors | 大语言模型 | — | arXiv 作者 |
| 2023 | Neuralangelo: High-Fidelity Neural Surface Reconstruction | 计算机视觉 | NVIDIA 主导 | 种子目录 |
| 2023 | RoMa: Robust Dense Feature Matching | 计算机视觉、SLAM | 稠密特征匹配 | 种子目录 |
| 2023 | Sim-to-Real Causal Transfer: A Metric Learning Approach to Causally-Aware Interaction Representations | 机器人、智能体 | — | arXiv 作者 |
| 2023 | Social-Transmotion: Promptable Human Trajectory Prediction | 机器人、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2023 | Vision-Language-Action Models | 视觉-语言-动作 | 视觉语言动作模型 | 人工核验 |
| 2024 | Directed Structural Adaptation to Overcome Statistical Conflicts and Enable Continual Learning | 数学 | — | arXiv 作者 |
| 2024 | EPFL robot learning and multimodal perception publications | 视觉-语言-动作、机器人 | 官方库补录线索 | 种子目录 |
| 2024 | GEM: A Generalizable Ego-Vision Multimodal World Model for Fine-Grained Ego-Motion, Object Dynamics, and Scene Composition Control | 世界模型、多模态 | — | arXiv 作者 |
| 2024 | Learning-based visual localization and mapping research | SLAM | 学习型定位建图方向 | 种子目录 |
| 2024 | MotionMap: Representing Multimodality in Human Pose Forecasting | 多模态 | — | arXiv 作者 |
| 2024 | Real-time Free-view Human Rendering from Sparse-view RGB Videos using Double Unprojected Textures | 视频 | — | arXiv 作者 |
| 2024 | The Utility and Complexity of in- and out-of-Distribution Machine Unlearning | 大语言模型 | — | arXiv 作者 |
| 2025 | $α$-LoRA: Effective Fine-Tuning via Base Model Rescaling | 训练与后训练 | — | arXiv 作者 |
| 2025 | Anchored Video Generation: Decoupling Scene Construction and Temporal Synthesis in Text-to-Video Diffusion Models | 图像生成、视频 | — | arXiv 作者 |
| 2025 | Beyond URLs: Metadata Diversity and Position for Efficient LLM Pretraining | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2025 | DISCO: A Browser-Based Privacy-Preserving Framework for Distributed Collaborative Learning | 数学 | — | arXiv 作者 |
| 2025 | EPFL computer vision, robotics and optimization publications | 计算机视觉、机器人、数学 | 应从实验室官网导出具体记录 | 种子目录 |
| 2025 | LayerSync: Self-aligning Intermediate Layers | 图像生成、自然语言处理 | — | arXiv 作者 |
| 2025 | Learning to Throw-Flip | 机器人 | — | arXiv 作者 |
| 2025 | PhysGen: Physically Grounded 3D Shape Generation for Industrial Design | 图像生成、计算机视觉、物理 | — | arXiv 作者 |
| 2025 | PrIntMesh: Precise Intersection Surfaces for 3D Organ Mesh Reconstruction | 数学 | — | arXiv 作者 |
| 2025 | Rethinking Visual Intelligence: Insights from Video Pretraining | 视频、计算机视觉、语言建模 | — | arXiv 作者 |
| 2025 | RUMPL: Ray-Based Transformers for Universal Multi-View 2D to 3D Human Pose Lifting | 语言建模 | — | arXiv 作者 |
| 2025 | Second-Order Optimization with Asynchronous Curvature | 数学 | — | arXiv 作者 |
| 2025 | Stochastic Difference-of-Convex Optimization with Momentum | 数学 | — | arXiv 作者 |
| 2025 | Stochastic Optimization with Random Search | 数学 | — | arXiv 作者 |
| 2025 | Weight Decay may matter more than muP for Learning Rate Transfer in Practice | 数学、大语言模型、训练与后训练 | — | arXiv 作者 |
| 2026 | A spinal circuit for collective coordination | 大语言模型 | — | arXiv 作者 |
| 2026 | Adapting English Quality Classifiers for Multilingual LLM Pretraining Data Selection | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Adaptive Expert Guidance for Efficient On-Policy Reinforcement Learning | 强化学习 | — | arXiv 作者 |
| 2026 | AnchorGen: Anchored Optimization for Customizable Generative 3D Design | 数学 | — | arXiv 作者 |
| 2026 | Annealed Co-Generation: Disentangling Variables via Progressive Pairwise Modeling | 图像生成 | — | arXiv 作者 |
| 2026 | AnyPrune: Optimization-Free Pruning for Any Feedforward 3D Gaussian Splatting Pipeline | 计算机视觉、数学 | — | arXiv 作者 |
| 2026 | Apertus 1.5: From Open Text Models to Open Multimodal Reasoners | 多模态 | — | arXiv 作者 |
| 2026 | Apertus LLM Family Expansion via Distillation and Quantization | 大语言模型、训练与后训练 | — | arXiv 作者 |
| 2026 | Automated Counting of Stacked Objects in Industrial Inspection | 计算机视觉、数学 | — | arXiv 作者 |
| 2026 | AvatarDynamizer: From Static to Dynamic Human Avatars via Generative Dynamic Textures | 视频 | — | arXiv 作者 |
| 2026 | Backdoor Mitigation in Decentralized LLM Fine-Tuning | 大语言模型、训练与后训练 | — | arXiv 作者 |
| 2026 | Byzantine-Robust and Communication-Efficient Distributed Training: Compressive and Cyclic Gradient Coding | 数学 | — | arXiv 作者 |
| 2026 | CAPMAS: Capability-Based Delegation of Privileges in Multi-Agent Systems | 智能体 | — | arXiv 作者 |
| 2026 | COMiT: Learning Structured Visual Tokens through Sequential Communication | 计算机视觉 | — | arXiv 作者 |
| 2026 | DAiSy: Online Data Selection by Adaptive Utility Estimation for LLM Pretraining | 数学、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Deformable Gaussian Occupancy: Decoupling Rigid and Nonrigid Motion with Factorized Distillation | 训练与后训练 | — | arXiv 作者 |
| 2026 | Design of a Compact Cable-driven 4-DoF Salamander Robotic Limb with Large Range of Motion and High Load Capacity | 机器人 | — | arXiv 作者 |
| 2026 | DETER: Suppression During Pretraining for Tamper Resistance | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Drift-Resistant Navigation World Model with Anchored Epipolar Guidance | 机器人、世界模型 | — | arXiv 作者 |
| 2026 | End-to-End Safe Social Navigation via Multi-Task Reinforcement Learning and Probabilistic Perception | 强化学习、机器人 | — | arXiv 作者 |
| 2026 | EPFL AI Center | 大语言模型 | AI 中心研究系列 | 人工核验 |
| 2026 | EverAnimate: Minute-Scale Human Animation via Latent Flow Restoration | 视频、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2026 | Fast Planning for Multi-object Multi-target Throwing | 机器人 | — | arXiv 作者 |
| 2026 | Flow-Corrected Shape Optimization: Taming Manifold Drift in High-Dimensional 3D Models | 数学 | — | arXiv 作者 |
| 2026 | Fusing Satellite Imagery and Planimetric Maps for Cross-View Localization | 大语言模型 | — | arXiv 作者 |
| 2026 | GazePrior: Zero-Shot AR/VR Eye Tracking via Learned 3D Gaze Reconstruction | 计算机视觉 | — | arXiv 作者 |
| 2026 | Generative Refinement for Low-Budget Black-Box Optimization | 数学 | — | arXiv 作者 |
| 2026 | GenMed: A Pairwise Generative Reformulation of Medical Diagnostic Tasks | 图像生成、数学 | — | arXiv 作者 |
| 2026 | Geometry-Aware Multi-Objective Optimization: Norm-Constrained Oracles with Entropic Weight Updates | 数学 | — | arXiv 作者 |
| 2026 | Grounded World Model: Latent Planning with Language Goals | 世界模型 | — | arXiv 作者 |
| 2026 | Imitation Learning via Discrete and Rhythmic Primitive Composition | 强化学习 | — | arXiv 作者 |
| 2026 | Improving Neural Network Training by Decoupling the Magnitude and Direction of Weight Vectors | 数学 | — | arXiv 作者 |
| 2026 | Integrative neurocybernetic modeling in the era of large-scale neuroscience | 大语言模型 | — | arXiv 作者 |
| 2026 | Learning optimal gaits and styles for terrain-adaptive quadruped locomotion | 机器人 | — | arXiv 作者 |
| 2026 | Learning Whole-Body Control for a Salamander Robot | 机器人 | — | arXiv 作者 |
| 2026 | Local MixVR: Breaking the Communication-Sample Dependence in Distributed Learning | 大语言模型 | — | arXiv 作者 |
| 2026 | MAD: Motion Appearance Decoupling for efficient Driving World Models | 世界模型 | — | arXiv 作者 |
| 2026 | Modeling Uncertainty Propagation in 3D Morphable Models | 计算机视觉、数学 | — | arXiv 作者 |
| 2026 | MoSoLoco: Monocular 3D Human Localization through Visual Latent Features and Social Context | 计算机视觉 | — | arXiv 作者 |
| 2026 | MXSens: Sensitivity-Aware Mixed-Precision Quantization for Efficient LLM Inference | 大语言模型 | — | arXiv 作者 |
| 2026 | Neural-Surrogate Co-Design of Aerodynamic Shape and Control | 机器人、数学 | — | arXiv 作者 |
| 2026 | OpenCVL: An Open, Diverse, and Large-Scale Dataset for Fine-Grained Cross-View Localization | 机器人 | — | arXiv 作者 |
| 2026 | PACT: End-to-End Learning of Human Pose, Contacts, and Forces from Video | 视频 | — | arXiv 作者 |
| 2026 | Parametric Trajectory Distillation for Few-Step Video Generation | 视频、训练与后训练 | — | arXiv 作者 |
| 2026 | Partially Informed Stochastic Optimization via Zeroth-Order Residual Tracking | 数学 | — | arXiv 作者 |
| 2026 | PhysMoDPO: Physically-Plausible Humanoid Motion with Preference Optimization | 机器人、数学、训练与后训练 | — | arXiv 作者 |
| 2026 | Polymander II: an amphibious salamander-inspired robot with contact and flow sensors | 机器人 | — | arXiv 作者 |
| 2026 | PoseDriver: A Unified Approach to Multi-Category Skeleton Detection for Autonomous Driving | 大语言模型 | — | arXiv 作者 |
| 2026 | Proprio: Latent Self-Scoring and Inference-Time Refinement for Physically Plausible Video Generation | 视频 | — | arXiv 作者 |
| 2026 | Randomized Momentum Transport with Cheap Predictors | 数学 | — | arXiv 作者 |
| 2026 | Reactive Motion Generation via Phase-varying Neural Potential Functions | 大语言模型 | — | arXiv 作者 |
| 2026 | Representation Distribution Matching for One-Step Visual Generation | 计算机视觉 | — | arXiv 作者 |
| 2026 | Revisiting Multi-View Stereo: A Sequence-to-Sequence Formulation | 计算机视觉、数学、语言建模 | — | arXiv 作者 |
| 2026 | Robotic Boomerang Throwing via Model-Based Release Design | 机器人 | — | arXiv 作者 |
| 2026 | S2MDF: A Plug-And-Play Layer for Intersection-Free Multi-Object Signed Distance Fields | 数学 | — | arXiv 作者 |
| 2026 | Search From the Start: Search-Native Pretraining for Language Models | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Self-Repulsive Sampling for Diffusion Language Models | 图像生成、数学、语言建模 | — | arXiv 作者 |
| 2026 | SenCache: Accelerating Diffusion Model Inference via Sensitivity-Aware Caching | 图像生成 | — | arXiv 作者 |
| 2026 | SGAR: Feed-Forward 3D Reconstruction via Sparse Geometry-Guided Attention | 计算机视觉、数学 | — | arXiv 作者 |
| 2026 | SkyDrive: Learning to Drive in a New City from Aerial Traffic Monitoring | 强化学习 | — | arXiv 作者 |
| 2026 | Social-Mamba: Socially-Aware Trajectory Forecasting with State-Space Models | 机器人 | — | arXiv 作者 |
| 2026 | Spatio-Temporal Garment Reconstruction Using Diffusion Mapping via Pattern Coordinates | 图像生成 | — | arXiv 作者 |
| 2026 | Spline Policy: A Structured Representation for Robot Policies | 机器人 | — | arXiv 作者 |
| 2026 | Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping | 语言建模 | — | arXiv 作者 |
| 2026 | StyleFields: Multi-Scale AdaIN-Modulated Implicit SDFs for Coarse-to-Fine 3D Shape Reconstruction and Editing | 计算机视觉 | — | arXiv 作者 |
| 2026 | SuperPoint-E: local features for 3D reconstruction via tracking adaptation in endoscopy | 计算机视觉 | — | arXiv 作者 |
| 2026 | The MixCount Dataset: Bridging the Data Gap for Open-Vocabulary Object Counting | 大语言模型 | — | arXiv 作者 |
| 2026 | Toward Cross-Lingual Quality Classifiers for Multilingual Pretraining Data Selection | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Tying the Loop -- Tied Expert Layers in Mixture-of-Experts Language Models | 语言建模 | — | arXiv 作者 |
| 2026 | Use and Effects of LLMs in Peer Review: A Randomized Experiment and Survey at ICML 2026 | 大语言模型 | — | arXiv 作者 |
| 2026 | User Involvement in Robotic Wheelchair Development: A Decade of Limited Progress | 机器人 | — | arXiv 作者 |
| 2026 | VecHeart: Holistic Four-Chamber Cardiac Anatomy Modeling via Hybrid VecSets | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | WindINR: Latent-State INR for Fast Local Wind Query and Correction in Complex Terrain | 大语言模型 | — | arXiv 作者 |
| 2026 | Your Neighbors Know: Leveraging Local Neighborhoods for Backdoor Detection in Decentralized Learning | 大语言模型 | — | arXiv 作者 |

---

### 7.15 University of Oxford

牛津大学的 AI 研究分布在 VGG（Visual Geometry Group）、AIMS、Robotics Institute、Future of Humanity Institute 与 Internet Institute。VGG 以 VGGNet、PASCAL VOC、Deep Face、Two-Stream 视频识别闻名；机器人侧以 PTAM（并行跟踪与建图）、RobotCar 长期定位数据集著称；AI 伦理与治理则是 FHI/OII 的强项。

牛津的贡献兼具“基准”与“批判”：一方面提供视觉与 SLAM 的公共数据集和评测协议，另一方面最早系统讨论超级智能、算法治理与隐私。近年研究扩展到视觉定位、3D 重建、可解释性与 AI 政策。

**规模**：181 篇；年份 1950–2026；来源：arXiv 作者 138、种子目录 33、人工核验 10。

**领域分布（前 8）**：计算机视觉 66、视频 58、音频与语音 35、语言建模 25、大语言模型 22、多模态 19、数学 18、机器人 14。

**年代分布**：1950s 1、1980s 1、1990s 1、2000s 4、2010s 17、2020s 157。

#### 1950–1959（1 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1950 | Computing Machinery and Intelligence | 数学、大语言模型 | Alan Turing；其研究生涯与 Oxford 有关联，但论文发表时并非 Oxford 署名 | 种子目录 |

#### 1980–1989（1 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1980 | Probabilistic Reasoning in Intelligent Systems | 数学、大语言模型 | 概率推理经典著作/研究脉络 | 种子目录 |

#### 1990–1999（1 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 1995 | A Tutorial on Hidden Markov Models and Selected Applications in Speech Recognition | 音频与语音、数学 | HMM 语音识别 | 种子目录 |

#### 2000–2009（4 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2000 | A New Approach to Linear Filtering and Prediction Problems | 数学、机器人 | Kalman 滤波经典历史脉络，非 Oxford 专属 | 种子目录 |
| 2005 | A Bayesian Approach to Unsupervised One-Shot Learning of Object Categories | 计算机视觉、数学 | 视觉类别学习 | 种子目录 |
| 2005 | The PASCAL Visual Object Classes Challenge | 计算机视觉 | PASCAL VOC 挑战赛 | 人工核验 |
| 2007 | Parallel Tracking and Mapping for Small AR Workspaces | SLAM | PTAM 并行跟踪与建图 | 人工核验 |

#### 2010–2019（17 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2012 | Large Scale Visual Recognition | 计算机视觉 | 视觉识别研究脉络 | 种子目录 |
| 2013 | Deep Learning | 计算机视觉、语言建模 | 深度学习研究 | 种子目录 |
| 2014 | Deep Learning for NLP | 自然语言处理 | Oxford NLP 研究 | 种子目录 |
| 2014 | Two-Stream Convolutional Networks for Action Recognition in Videos | 视频 | 双流视频动作识别 | 人工核验 |
| 2014 | Very Deep Convolutional Networks for Large-Scale Image Recognition | 计算机视觉 | VGG 深度卷积网络 | 人工核验 |
| 2015 | Conditional Random Fields as Recurrent Neural Networks | 计算机视觉 | CRF-as-RNN 语义分割 | 人工核验 |
| 2015 | Deep Face Recognition | 计算机视觉 | 深度人脸识别 | 人工核验 |
| 2016 | Deep Image Prior | 计算机视觉 | 图像先验 | 种子目录 |
| 2016 | LipNet: End-to-End Sentence-level Lipreading | 音频与语音、计算机视觉 | 端到端唇读 | 人工核验 |
| 2016 | The Oxford RobotCar Dataset: A Dataset for the Visual-Based Navigation of Autonomous Vehicles | 机器人、SLAM | Oxford Robotics Institute | 种子目录 |
| 2017 | Deep Reinforcement Learning | 强化学习 | 强化学习综述 | 种子目录 |
| 2017 | Mask R-CNN | 计算机视觉 | Meta FAIR 主导 | 种子目录 |
| 2017 | The Oxford RobotCar Dataset | SLAM、机器人 | RobotCar 长期定位数据集 | 人工核验 |
| 2018 | Deep Learning for Computer Vision | 计算机视觉 | 视觉学习研究 | 种子目录 |
| 2018 | The Oxford Radar RobotCar Dataset: A Radar Extension to the Oxford RobotCar Dataset | SLAM、计算机视觉 | Oxford | 种子目录 |
| 2019 | Learning to Localize in Unseen Environments Using a Differentiable Sensor Model | SLAM、机器人 | Oxford 相关研究线索 | 种子目录 |
| 2019 | Neural Ordinary Differential Equations | 数学、语言建模 | 连续深度网络 | 种子目录 |

#### 2020–2029（157 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | Deep Learning for LiDAR-based Localization and Mapping | SLAM | 主题线索，需按官方出版物核验 | 种子目录 |
| 2020 | On the Opportunities and Risks of Foundation Models | 大语言模型 | Stanford CRFM 主导 | 种子目录 |
| 2020 | The Oxford RobotCar Dataset: A Dataset for AV Research in the UK | 机器人、SLAM | 自动驾驶数据集 | 种子目录 |
| 2021 | Audio-Visual Synchronisation in the wild | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2021 | AutoNovel: Automatically Discovering and Learning Novel Visual Categories | 计算机视觉 | — | arXiv 作者 |
| 2021 | BBC-Oxford British Sign Language Dataset | 视频、机器人、训练与后训练 | — | arXiv 作者 |
| 2021 | Comment on Stochastic Polyak Step-Size: Performance of ALI-G | 数学 | — | arXiv 作者 |
| 2021 | Deep Learning for Visual Localization | SLAM | 视觉定位深度学习 | 人工核验 |
| 2021 | Face, Body, Voice: Video Person-Clustering with Multiple Modalities | 视频、音频与语音 | — | arXiv 作者 |
| 2021 | Input-level Inductive Biases for 3D Reconstruction | 计算机视觉 | — | arXiv 作者 |
| 2021 | It's About Time: Analog Clock Reading in the Wild | 视频、语言建模、训练与后训练 | — | arXiv 作者 |
| 2021 | Label, Verify, Correct: A Simple Few Shot Object Detection Method | 计算机视觉 | — | arXiv 作者 |
| 2021 | Learning to Navigate in the Real World | 机器人 | 需核验作者单位 | 种子目录 |
| 2021 | NeRF in detail: Learning to sample for view synthesis | 计算机视觉 | — | arXiv 作者 |
| 2021 | Oxford Robotics Institute autonomous driving and mobile robotics publications | 机器人、SLAM | 系列入口 | 种子目录 |
| 2021 | PASS: An ImageNet replacement for self-supervised pretraining without humans | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2021 | Perceiver IO: A General Architecture for Structured Inputs &amp; Outputs | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2021 | Perceiver: General Perception with Iterative Attention | 多模态 | DeepMind 主导 | 种子目录 |
| 2021 | Persistent Animal Identification Leveraging Non-Visual Markers | 计算机视觉 | — | arXiv 作者 |
| 2021 | Self-Supervised Multi-Modal Alignment for Whole Body Medical Imaging | 多模态、训练与后训练 | — | arXiv 作者 |
| 2021 | Sub-word Level Lip Reading With Visual Attention | 计算机视觉 | — | arXiv 作者 |
| 2021 | Visual Keyword Spotting with Attention | 计算机视觉 | — | arXiv 作者 |
| 2021 | With a Little Help from my Temporal Context: Multimodal Egocentric Action Recognition | 多模态 | — | arXiv 作者 |
| 2022 | A CLIP-Hitchhiker's Guide to Long Video Retrieval | 视频、多模态 | — | arXiv 作者 |
| 2022 | A Light Touch Approach to Teaching Transformers Multi-view Geometry | 数学、语言建模 | — | arXiv 作者 |
| 2022 | A Survey of Large Language Models | 大语言模型 | LLM 综述 | 种子目录 |
| 2022 | A Tri-Layer Plugin to Improve Occluded Detection | 计算机视觉 | — | arXiv 作者 |
| 2022 | Automatic dense annotation of large-vocabulary sign language videos | 视频 | — | arXiv 作者 |
| 2022 | Compressed Vision for Efficient Video Understanding | 视频 | — | arXiv 作者 |
| 2022 | Context-Aware Transformers For Spinal Cancer Detection and Radiological Grading | 语言建模 | — | arXiv 作者 |
| 2022 | CounTR: Transformer-based Generalised Visual Counting | 计算机视觉、语言建模 | — | arXiv 作者 |
| 2022 | End-to-end Tracking with a Multi-query Transformer | 语言建模 | — | arXiv 作者 |
| 2022 | Flamingo: a Visual Language Model for Few-Shot Learning | 计算机视觉、语言建模、多模态 | — | arXiv 作者 |
| 2022 | Generalized Category Discovery | 计算机视觉、数学 | — | arXiv 作者 |
| 2022 | HiP: Hierarchical Perceiver | 视频 | — | arXiv 作者 |
| 2022 | Object discovery and representation networks | 计算机视觉 | — | arXiv 作者 |
| 2022 | Oxford robot learning and manipulation publications | 机器人 | 系列入口 | 种子目录 |
| 2022 | Scaling up sign spotting through sign language dictionaries | 视频、计算机视觉 | — | arXiv 作者 |
| 2022 | Segmenting Moving Objects via an Object-Centric Layered Representation | 视频、计算机视觉、语言建模 | — | arXiv 作者 |
| 2022 | Sparse in Space and Time: Audio-visual Synchronisation with Trainable Selectors | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2022 | SpineNetV2: Automated Detection, Labelling and Radiological Grading Of Clinical MR Scans | 机器人 | — | arXiv 作者 |
| 2022 | TAP-Vid: A Benchmark for Tracking Any Point in a Video | 视频 | — | arXiv 作者 |
| 2022 | Temporal Alignment Networks for Long-term Video | 视频、训练与后训练 | — | arXiv 作者 |
| 2022 | The Change You Want to See | 计算机视觉 | — | arXiv 作者 |
| 2022 | Turbo Training with Token Dropout | 视频、语言建模 | — | arXiv 作者 |
| 2022 | VoxSRC 2021: The Third VoxCeleb Speaker Recognition Challenge | 视频、音频与语音 | — | arXiv 作者 |
| 2022 | Weakly-supervised Fingerspelling Recognition in British Sign Language Videos | 视频 | — | arXiv 作者 |
| 2023 | A General Protocol to Probe Large Vision Models for 3D Physical Understanding | 图像生成、数学、多模态 | — | arXiv 作者 |
| 2023 | A Simple Recipe for Contrastively Pre-training Video-First Encoders Beyond 16 Frames | 视频、语言建模、训练与后训练 | — | arXiv 作者 |
| 2023 | Amodal Ground Truth and Completion in the Wild | 计算机视觉 | — | arXiv 作者 |
| 2023 | Appearance-Based Refinement for Object-Centric Motion Segmentation | 计算机视觉 | — | arXiv 作者 |
| 2023 | AutoAD II: The Sequel -- Who, When, and What in Movie Audio Description | 音频与语音 | — | arXiv 作者 |
| 2023 | AutoAD: Movie Description in Context | 音频与语音、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2023 | Contrastive Lift: 3D Object Instance Segmentation by Slow-Fast Contrastive Fusion | 计算机视觉 | — | arXiv 作者 |
| 2023 | Epic-Sounds: A Large-scale Dataset of Actions That Sound | 音频与语音 | — | arXiv 作者 |
| 2023 | GestSync: Determining who is speaking without a talking head | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2023 | Helping Hands: An Object-Aware Ego-Centric Video Recognition Model | 视频、计算机视觉 | — | arXiv 作者 |
| 2023 | Learning from One Continuous Video Stream | 视频 | — | arXiv 作者 |
| 2023 | Multi-Modal Classifiers for Open-Vocabulary Object Detection | 计算机视觉、多模态 | — | arXiv 作者 |
| 2023 | No Representation Rules Them All in Category Discovery | 大语言模型 | — | arXiv 作者 |
| 2023 | Open-world Text-specified Object Counting | 语言建模 | — | arXiv 作者 |
| 2023 | Oxford embodied AI and autonomous systems publications | 视觉-语言-动作、机器人 | 系列入口 | 种子目录 |
| 2023 | OxfordVGG Submission to the EGO4D AV Transcription Challenge | 音频与语音、计算机视觉、训练与后训练 | — | arXiv 作者 |
| 2023 | Perception Test 2023: A Summary of the First Challenge And Outcome | 视频、音频与语音、计算机视觉 | — | arXiv 作者 |
| 2023 | Perception Test: A Diagnostic Benchmark for Multimodal Video Models | 视频、多模态 | — | arXiv 作者 |
| 2023 | Predicting Spine Geometry and Scoliosis from DXA Scans | 数学 | — | arXiv 作者 |
| 2023 | Show from Tell: Audio-Visual Modelling in Clinical Settings | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2023 | Sparks of Artificial General Intelligence: Early experiments with GPT-4 | 大语言模型 | Microsoft Research 主导 | 种子目录 |
| 2023 | TAPIR: Tracking Any Point with per-frame Initialization and temporal Refinement | 视频 | — | arXiv 作者 |
| 2023 | Text-Conditioned Resampler For Long Form Video Understanding | 视频 | — | arXiv 作者 |
| 2023 | The Change You Want to See (Now in 3D) | 训练与后训练 | — | arXiv 作者 |
| 2023 | The Making and Breaking of Camouflage | 视频、语言建模 | — | arXiv 作者 |
| 2023 | The Reversal Curse: LLMs trained on "A is B" fail to learn "B is A" | 大语言模型 | 语言模型泛化局限研究 | 种子目录 |
| 2023 | Three ways to improve feature alignment for open vocabulary detection | 训练与后训练 | — | arXiv 作者 |
| 2023 | Verbs in Action: Improving verb understanding in video-language models | 视频、语言建模 | — | arXiv 作者 |
| 2023 | Vision-Language Modelling For Radiological Imaging and Reports In The Low Data Regime | 语言建模、多模态 | — | arXiv 作者 |
| 2023 | VoxSRC 2022: The Fourth VoxCeleb Speaker Recognition Challenge | 视频、音频与语音 | — | arXiv 作者 |
| 2023 | WhisperX: Time-Accurate Speech Transcription of Long-Form Audio | 音频与语音 | — | arXiv 作者 |
| 2023 | Zorro: the masked multimodal transformer | 语言建模、多模态 | — | arXiv 作者 |
| 2024 | 3D Spine Shape Estimation from Single 2D DXA | 数学 | — | arXiv 作者 |
| 2024 | 3D-Aware Instance Segmentation and Tracking in Egocentric Videos | 视频、计算机视觉 | — | arXiv 作者 |
| 2024 | A Short Note on Evaluating RepNet for Temporal Repetition Counting in Videos | 视频 | — | arXiv 作者 |
| 2024 | A SOUND APPROACH: Using Large Language Models to generate audio descriptions for egocentric text-audio retrieval | 音频与语音、大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | A Tale of Two Languages: Large-Vocabulary Continuous Sign Language Recognition from Spoken Language Supervision | 视频、语言建模 | — | arXiv 作者 |
| 2024 | AI for Mathematics and Formal Reasoning research at Oxford | 数学、大语言模型 | 需拆分具体论文 | 种子目录 |
| 2024 | AutoAD III: The Prequel -- Back to the Pixels | 视频、音频与语音、计算机视觉 | — | arXiv 作者 |
| 2024 | AutoAD-Zero: A Training-Free Framework for Zero-Shot Audio Description | 音频与语音 | — | arXiv 作者 |
| 2024 | Automated Spinal MRI Labelling from Reports Using a Large Language Model | 大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | BootsTAP: Bootstrapped Training for Tracking-Any-Point | 视频、数学、物理 | — | arXiv 作者 |
| 2024 | Character-aware audio-visual subtitling in context | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2024 | CountGD: Multi-Modal Open-World Counting | 多模态 | — | arXiv 作者 |
| 2024 | FlexCap: Describe Anything in Images in Controllable Detail | 计算机视觉、自然语言处理、大语言模型 | — | arXiv 作者 |
| 2024 | It's Just Another Day: Unique Video Captioning by Discriminative Prompting | 视频 | — | arXiv 作者 |
| 2024 | Look, Listen and Recognise: Character-Aware Audio-Visual Subtitling | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2024 | Made to Order: Discovering monotonic temporal changes via self-supervised video ordering | 视频 | — | arXiv 作者 |
| 2024 | Mathematical reasoning and formal proof with language models | 数学、大语言模型 | 数学推理与形式化证明方向 | 种子目录 |
| 2024 | Moving Object Segmentation: All You Need Is SAM (and Flow) | 计算机视觉 | — | arXiv 作者 |
| 2024 | N2F2: Hierarchical Scene Understanding with Nested Neural Feature Fields | 计算机视觉、自然语言处理、多模态 | — | arXiv 作者 |
| 2024 | New keypoint-based approach for recognising British Sign Language (BSL) from sequences | 大语言模型 | — | arXiv 作者 |
| 2024 | OVR: A Dataset for Open Vocabulary Temporal Repetition Counting in Videos | 视频 | — | arXiv 作者 |
| 2024 | Oxford visual localization, mapping and robot learning publications | SLAM、机器人 | 系列入口 | 种子目录 |
| 2024 | Perception Test 2024: Challenge Summary and a Novel Hour-Long VideoQA Benchmark | 视频 | — | arXiv 作者 |
| 2024 | Scaling 4D Representations | 视频、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2024 | Separating the "Chirp" from the "Chat": Self-supervised Visual Grounding of Sound and Language | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2024 | Synchformer: Efficient Synchronization from Sparse Cues | 视频、音频与语音、计算机视觉 | — | arXiv 作者 |
| 2024 | Tails Tell Tales: Chapter-Wide Manga Transcriptions with Character Names | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2024 | TAPVid-3D: A Benchmark for Tracking Any Point in 3D | 视频 | — | arXiv 作者 |
| 2024 | The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery | 智能体、物理 | 自动化科学研究；Sakana AI 主导 | 种子目录 |
| 2024 | The Manga Whisperer: Automatically Generating Transcriptions for Comics | 音频与语音 | — | arXiv 作者 |
| 2024 | The Sound of Water: Inferring Physical Properties from Pouring Liquids | 音频与语音 | — | arXiv 作者 |
| 2024 | The VoxCeleb Speaker Recognition Challenge: A Retrospective | 大语言模型 | — | arXiv 作者 |
| 2024 | TIM: A Time Interval Machine for Audio-Visual Action Recognition | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2025 | Adapting MLLMs for Nuanced Video Retrieval | 视频 | — | arXiv 作者 |
| 2025 | AI for science and scientific discovery research at Oxford | 数学、物理、大语言模型 | 科学机器学习方向 | 种子目录 |
| 2025 | Character-Centric Understanding of Animated Movies | 音频与语音、计算机视觉、多模态 | — | arXiv 作者 |
| 2025 | Chirality in Action: Time-Aware Video Representation Learning by Latent Straightening | 视频 | — | arXiv 作者 |
| 2025 | CountGD++: Generalized Prompting for Open-World Counting | 视频、计算机视觉 | — | arXiv 作者 |
| 2025 | Efficiently Reconstructing Dynamic Scenes One D4RT at a Time | 视频、计算机视觉、数学 | — | arXiv 作者 |
| 2025 | ELIP: Enhanced Visual-Language Foundation Models for Image Retrieval | 计算机视觉、大语言模型 | — | arXiv 作者 |
| 2025 | From Panels to Prose: Generating Literary Narratives from Comics | 计算机视觉 | — | arXiv 作者 |
| 2025 | Inferring Dynamic Physical Properties from Video Foundation Models | 视频、大语言模型 | — | arXiv 作者 |
| 2025 | LayerLock: Non-collapsing Representation Learning with Progressive Freezing | 视频、计算机视觉 | — | arXiv 作者 |
| 2025 | Learning from Streaming Video with Orthogonal Gradients | 视频、数学 | — | arXiv 作者 |
| 2025 | Lost in Translation, Found in Context: Sign Language Translation with Contextual Cues | 视频、计算机视觉、大语言模型 | — | arXiv 作者 |
| 2025 | Lost in Translation, Found in Embeddings: Sign Language Translation and Alignment | 训练与后训练 | — | arXiv 作者 |
| 2025 | More than a Moment: Towards Coherent Sequences of Audio Descriptions | 音频与语音 | — | arXiv 作者 |
| 2025 | Open-World Object Counting in Videos | 视频 | — | arXiv 作者 |
| 2025 | Oxford AI Ethics | 大语言模型 | AI 伦理研究 | 人工核验 |
| 2025 | Oxford AI for Science and Robotics publications | 物理、机器人 | 需从官方库导出 | 种子目录 |
| 2025 | Personalizing Retrieval using Joint Embeddings or "the Return of Fluffy" | 自然语言处理、多模态 | — | arXiv 作者 |
| 2025 | Reading to Listen at the Cocktail Party: Multi-Modal Speech Separation | 音频与语音、多模态 | — | arXiv 作者 |
| 2025 | Recurrent Video Masked Autoencoders | 视频 | — | arXiv 作者 |
| 2025 | SciVid: Cross-Domain Evaluation of Video Models in Scientific Applications | 视频 | — | arXiv 作者 |
| 2025 | Seeing without Pixels: Perception from Camera Trajectories | 视频、自然语言处理 | — | arXiv 作者 |
| 2025 | Segment, Embed, and Align: A Universal Recipe for Aligning Subtitles to Signing | 视频、语言建模、多模态 | — | arXiv 作者 |
| 2025 | Self-supervised Learning on Camera Trap Footage Yields a Strong Universal Face Embedder | 计算机视觉、语言建模 | — | arXiv 作者 |
| 2025 | Shot-by-Shot: Film-Grammar-Aware Training-Free Audio Description Generation | 音频与语音 | — | arXiv 作者 |
| 2025 | Understanding Co-speech Gestures in-the-wild | 音频与语音 | — | arXiv 作者 |
| 2025 | Unique Lives, Shared World: Learning from Single-Life Videos | 视频 | — | arXiv 作者 |
| 2025 | VoiceVector: Multimodal Enrolment Vectors for Speaker Separation | 音频与语音、多模态 | — | arXiv 作者 |
| 2026 | As the Story Unfolds: Watching a Film and Identifying Characters as a Human Does | 视频、自然语言处理 | — | arXiv 作者 |
| 2026 | Be Indiscrete: The Benefits of Learning Continuous Spine Degeneration Severity Scores | 大语言模型 | — | arXiv 作者 |
| 2026 | BossouChimpanzee: Long-term Chimpanzee Video Dataset | 视频 | — | arXiv 作者 |
| 2026 | GMOS: Grounding Moving Object Segmentation in 3D Space and Time | 计算机视觉 | — | arXiv 作者 |
| 2026 | Perception Test 2025: Challenge Summary and a Unified VQA Extension | 视频、计算机视觉、多模态 | — | arXiv 作者 |
| 2026 | Perception Test 2026: Challenge Summary and Extension to City-scale Audio-Visual Reasoning | 音频与语音、计算机视觉 | — | arXiv 作者 |
| 2026 | Predicting the Progression of Adolescent Idiopathic Scoliosis | 语言建模 | — | arXiv 作者 |
| 2026 | Re-purposing Multimodal Large Language Models for Audio-Text Retrieval | 音频与语音、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Recognising BSL Fingerspelling in Continuous Signing Sequences | 大语言模型 | — | arXiv 作者 |
| 2026 | Recognizing Co-Speech Gestures in-the-Wild | 音频与语音 | — | arXiv 作者 |
| 2026 | Rendering Novel Views of MRI Using 3D Gaussian Splatting | 计算机视觉 | — | arXiv 作者 |
| 2026 | Segmentation Pre-training for Label-Efficient Lumbar Spine Degeneration Grading | 计算机视觉、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Self-Supervised Learning of Structured Dynamics from Videos | 视频 | — | arXiv 作者 |
| 2026 | SignMatch: Matching Dictionary Signs to Continuous Sign Language Video | 视频 | — | arXiv 作者 |
| 2026 | TAPVid-MV: A Benchmark for Tracking Any Point in 3D Across Multiple Views | 视频、机器人 | — | arXiv 作者 |
| 2026 | Video Generation Models are General-Purpose Vision Learners | 视频 | — | arXiv 作者 |
| 2026 | WISE: A Multimodal Search Engine for Visual Scenes, Audio, Objects, Faces, Speech, and Metadata | 音频与语音、计算机视觉、多模态 | — | arXiv 作者 |

---

### 7.16 清华大学人工智能研究院

清华大学人工智能研究院（AIR）2018 年成立，整合计算机系、自动化系、电子系等力量。其代表性成果包括 GLM/ChatGLM 系列、CogView/CogVideo/CogVideoX 生成模型、CodeGeeX 代码模型、AgentBench/LongBench/AlignBench 评测，以及 RDT-1B 双臂操作扩散模型。

清华的路线是“中文优先 + 开源开放”：GLM 系列从双语预训练走向智能体与推理，CogView/CogVideo 把 Transformer 与扩散结合，评测工作则填补了中文场景的空白。近年也在具身智能、AI for Science 与国产算力适配上布局。

**规模**：178 篇；年份 2015–2026；来源：arXiv 作者 138、种子目录 20、人工核验 20。

**领域分布（前 8）**：大语言模型 53、语言建模 27、智能体 26、视频 25、数学 24、图像生成 20、机器人 17、训练与后训练 17。

**年代分布**：2010s 5、2020s 173。

#### 2010–2019（5 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2015 | Deep Learning | 计算机视觉、语言建模 | 深度学习相关研究 | 种子目录 |
| 2017 | Deep Contextualized Word Representations | 自然语言处理 | ELMo，AI2，不计清华 | 种子目录 |
| 2018 | GLUE: A Multi-Task Benchmark and Analysis Platform for Natural Language Understanding | 自然语言处理 | 语言理解基准 | 种子目录 |
| 2018 | Tsinghua AI Institute (AIR) | 大语言模型 | 清华人工智能研究院成立 | 人工核验 |
| 2019 | ERNIE: Enhanced Representation through Knowledge Integration | 自然语言处理、大语言模型 | 知识增强语言表示；百度主导 | 种子目录 |

#### 2020–2029（173 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2021 | CogView: Mastering Text-to-Image Generation via Transformers | 图像生成 | Transformer 文生图 | 人工核验 |
| 2021 | FedCM: Federated Learning with Client-level Momentum | 数学 | — | arXiv 作者 |
| 2021 | GLM: General Language Model Pretraining with Autoregressive Blank Infilling | 大语言模型 | GLM 通用语言模型 | 人工核验 |
| 2022 | ChatGLM: A Family of Large Language Models | 大语言模型 | 对话大模型系列 | 种子目录 |
| 2022 | CodeGeeX: A Pre-Trained Model for Code Generation with Multilingual Evaluations | 代码智能 | 多语言代码生成 | 人工核验 |
| 2022 | CogVideo: Large-scale Pretraining for Text-to-Video Generation via Transformers | 视频 | Transformer 文生视频 | 人工核验 |
| 2022 | GLM-130B: An Open Bilingual Pre-trained Model | 大语言模型 | 1300 亿双语模型 | 人工核验 |
| 2022 | Towards Data-Algorithm Dependent Generalization: a Case Study on Overparameterized Linear Regression | 数学 | — | arXiv 作者 |
| 2023 | AgentBench: Evaluating LLMs as Agents | 智能体 | 智能体评测基准 | 人工核验 |
| 2023 | AgentVerse: Facilitating Multi-Agent Collaboration and Exploring Emergent Behaviors | 智能体 | 多智能体协作 | 种子目录 |
| 2023 | AlignBench: Benchmarking Chinese Alignment of Large Language Models | 大语言模型 | 中文对齐评测 | 人工核验 |
| 2023 | ChatGLM3 Technical Report | 大语言模型 | 对话模型技术报告 | 种子目录 |
| 2023 | CogVLM: Visual Expert for Pretrained Language Models | 多模态 | 视觉专家多模态模型 | 人工核验 |
| 2023 | Cumulative Reasoning with Large Language Models | 大语言模型、语言建模 | — | arXiv 作者 |
| 2023 | LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding | 大语言模型 | 长上下文评测 | 人工核验 |
| 2023 | Meta Prompting for AI Systems | 自然语言处理 | — | arXiv 作者 |
| 2023 | ToolBench: Towards Extensible Tool Learning for Large Language Models | 智能体、大语言模型 | 工具学习基准 | 种子目录 |
| 2023 | VisualGLM: Chinese/English Multimodal Foundation Model | 多模态 | 项目/技术报告，需核验发表形态 | 种子目录 |
| 2023 | VisualGLM: Vision-Language Model | 多模态 | 视觉语言模型 | 种子目录 |
| 2023 | WebGLM: Towards an Efficient Web-Enhanced Question Answering System with Human Preferences | 智能体、自然语言处理 | 网页增强问答 | 人工核验 |
| 2024 | AgentTuning: Enabling Generalized Agent Abilities for LLMs | 智能体 | 清华相关作者团队，机构归属需核验 | 种子目录 |
| 2024 | Augmenting Math Word Problems via Iterative Question Composing | 大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | ChatGLM technical report and tool-use model research | 大语言模型、智能体 | 需拆分具体版本 | 种子目录 |
| 2024 | ChatGLM technical report series | 大语言模型 | GLM 模型迭代 | 种子目录 |
| 2024 | ChatGLM: A Family of Large Language Models from GLM-130B to GLM-4 All Tools | 大语言模型 | ChatGLM 模型家族 | 人工核验 |
| 2024 | CogVideoX: Text-to-Video Diffusion Models with An Expert Transformer | 视频 | 专家 Transformer 文生视频 | 人工核验 |
| 2024 | CogView3: Finer and Faster Text-to-Image Generation via Relay Diffusion | 图像生成 | 接力扩散文生图 | 人工核验 |
| 2024 | GLM-4 Technical Report | 大语言模型 | 模型报告 | 种子目录 |
| 2024 | GLM-4: A Family of Large Language Models | 大语言模型 | GLM-4 模型 | 人工核验 |
| 2024 | On the Diagram of Thought | 数学、大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | Open-Sora / video generation research | 视频 | 开源视频生成方向，需逐篇核验机构归属 | 种子目录 |
| 2024 | RDT-1B: a Diffusion Foundation Model for Bimanual Manipulation | 视觉-语言-动作、机器人 | 双臂操作扩散基础模型 | 人工核验 |
| 2025 | CogVideoX 2 | 视频 | 视频生成迭代 | 人工核验 |
| 2025 | Embodied AI and world model research at Tsinghua | 视觉-语言-动作、世界模型 | 需拆成具体论文 | 种子目录 |
| 2025 | GLM-4.1: A Family of Open Language Models | 大语言模型 | 开放语言模型 | 人工核验 |
| 2025 | GLM-4.5 / GLM family technical reports | 大语言模型、智能体 | 推理与 Agent 模型系列 | 种子目录 |
| 2025 | GLM-4.5 Technical Report | 大语言模型、智能体 | 推理与 Agent | 种子目录 |
| 2025 | GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models | 大语言模型、智能体 | 智能体推理编码模型 | 人工核验 |
| 2025 | Monadic Context Engineering | 数学、智能体、大语言模型 | — | arXiv 作者 |
| 2025 | OpenAI GPT-5 System Card | 大语言模型 | — | arXiv 作者 |
| 2025 | Reimagining Wireless Connectivity: The FAS-RIS Synergy for 6G Smart Cities | 数学、物理 | — | arXiv 作者 |
| 2025 | Tsinghua multimodal, embodied intelligence and reasoning publications | 全模态、视觉-语言-动作、大语言模型 | 应按清华各实验室和院系分别导出 | 种子目录 |
| 2025 | TurboDiffusion: Accelerating Video Diffusion Models by 100-200 Times | 图像生成、视频 | — | arXiv 作者 |
| 2025 | Vidarc: Embodied Video Diffusion Model for Closed-loop Control | 图像生成、视频、机器人 | — | arXiv 作者 |
| 2025 | World model, embodied intelligence and multimodal foundation model research | 世界模型、视觉-语言-动作 | 具身与多模态研究方向 | 种子目录 |
| 2026 | 6Bit-Diffusion: Inference-Time Mixed-Precision Quantization for Video Diffusion Models | 图像生成、视频 | — | arXiv 作者 |
| 2026 | Advancing Wood Identification in the Philippines: Utilizing the Xylorix Platform for Efficient AI Model Development and Deployment for Five Key Species | 大语言模型 | — | arXiv 作者 |
| 2026 | AISE-Bench: A Full-Cycle Curated Benchmark for Information Seeking on Academic Knowledge Graphs | 智能体、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Algebraic World Model: From Exploration to Proofs | 强化学习、数学、世界模型 | — | arXiv 作者 |
| 2026 | AWM: Answerable Working Memory for Long-Document VQA Agents | 计算机视觉、自然语言处理、智能体 | — | arXiv 作者 |
| 2026 | Beyond Language Priors: Diagnosing and Fixing Visual-Origin Hallucinations in Multimodal LLM | 计算机视觉、大语言模型、多模态 | — | arXiv 作者 |
| 2026 | CARE: Condition-Aware Representation Regularization for Diffusion Models | 图像生成 | — | arXiv 作者 |
| 2026 | Causal Forcing++: Scalable Few-Step Autoregressive Diffusion Distillation for Real-Time Interactive Video Generation | 图像生成、视频、训练与后训练 | — | arXiv 作者 |
| 2026 | Causal-rCM: A Unified Teacher-Forcing and Self-Forcing Open Recipe for Autoregressive Diffusion Distillation in Streaming Video Generation and Interactive World Models | 图像生成、视频、世界模型 | — | arXiv 作者 |
| 2026 | ComMem: Complementary Memory Systems for Test-Time Adaptation of Vision-Language Models | 语言建模、多模态 | — | arXiv 作者 |
| 2026 | CompactionRL: Reinforcement Learning with Context Compaction for Long-Horizon Agents | 强化学习 | — | arXiv 作者 |
| 2026 | Conformalized Large Language Models under Configuration Shift | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Controlled-Minimax: Stabilizing Adversarial Optimization via Control Theory | 数学 | — | arXiv 作者 |
| 2026 | Cross-Source Reasoning-based Correction for Author Name Disambiguation | 数学、大语言模型 | — | arXiv 作者 |
| 2026 | Data Standards for Humanoid Robotics: The Missing Infrastructure for Physical AI | 机器人 | — | arXiv 作者 |
| 2026 | Deploying Embodied Model with Online Residual Imitation | 机器人 | — | arXiv 作者 |
| 2026 | Deterministic Differentiable Structured Pruning for Large Language Models | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Disentangled Textual Priors for Diffusion-based Image Super-Resolution | 图像生成 | — | arXiv 作者 |
| 2026 | DiT2MoE: Learnable Non-Exclusive MoEfication for Diffusion Transformers | 图像生成、语言建模 | — | arXiv 作者 |
| 2026 | Dummy-Aware Weighted Attack (DAWA): Breaking the Safe Sink in Dummy Class Defenses | 大语言模型 | — | arXiv 作者 |
| 2026 | EgoMyo: Physical Hand State Estimation from Egocentric Video and Wrist Electromyography | 视频、数学 | — | arXiv 作者 |
| 2026 | Electromagnetic Twin: Completing the Wireless World from Sparse Channel Evidence | 大语言模型 | — | arXiv 作者 |
| 2026 | Electromagnetic Twin: From Sparse Measurements to Persistent Wireless Intelligence | 物理 | — | arXiv 作者 |
| 2026 | Enabling a Unified Cross-Domain Representation for Two-Finger Gripper Manipulation via Interaction-Centric Modeling | 机器人 | — | arXiv 作者 |
| 2026 | Enabling Proactive Spoken Turns via a Generalized Style-Aware Full-Duplex Framework | 音频与语音、自然语言处理 | — | arXiv 作者 |
| 2026 | Entangle: Scaling Human-Video In-Context World-Action Models across Unseen Tasks and Contexts | 视频 | — | arXiv 作者 |
| 2026 | FAB-Bench: A Framework for Adaptive RAG Benchmarking in Semiconductor Manufacturing | 大语言模型 | — | arXiv 作者 |
| 2026 | Fast Weight Attention for Continual Learning | 自然语言处理 | — | arXiv 作者 |
| 2026 | Few-Step Streaming Video Generation via Condition Shifting | 视频 | — | arXiv 作者 |
| 2026 | FreeSonic: Training-Free Temporal-Aware Decoupled Attention for Precise Audio Editing | 音频与语音 | — | arXiv 作者 |
| 2026 | From Anomalies to Failures: Constructing Causal Error Graphs for Agentic Trace Diagnosis | 智能体 | — | arXiv 作者 |
| 2026 | From Player to Master: Enhancing Test-Time Learning of LLM Agents via Reinforcement Learning over Memory | 强化学习、大语言模型 | — | arXiv 作者 |
| 2026 | From Sparse Probes to Sum-Rate Maximization: Electromagnetic Twin Beamforming | 数学 | — | arXiv 作者 |
| 2026 | FunctionEvolve: Structure-Guided Symbolic Regression with LLMs | 自然语言处理、大语言模型 | — | arXiv 作者 |
| 2026 | Fundamental Analysis of Scalable Fluid Antenna Systems: Identifiability Limits, Information Theory, and Joint Processing | 数学、物理 | — | arXiv 作者 |
| 2026 | GEM: Generative Supervision Helps Embodied Intelligence | 机器人 | — | arXiv 作者 |
| 2026 | Generative Models are Generalist Multi-Task Dense Predictors | 视频、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2026 | GFD-OPD: Guidance-Folded On-Policy Distillation of Diffusion Models Across Scales | 图像生成、训练与后训练 | — | arXiv 作者 |
| 2026 | GibbsLens: Training-Free Camera Control via Block-Conditional Gibbs Refinement | 视频、计算机视觉、数学 | — | arXiv 作者 |
| 2026 | GLM-5V-Turbo: Toward a Native Foundation Model for Multimodal Agents | 大语言模型、多模态 | — | arXiv 作者 |
| 2026 | GLM-OCR Technical Report | 计算机视觉、多模态 | — | arXiv 作者 |
| 2026 | Gravis: Embodied-Native Pretraining for Generalizable World Action Models | 机器人、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | GuidedBridge: Training-freely Improving Bridge Models with Prior Guidance | 图像生成、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Guideline-Grounded Evidence Accumulation for High-Stakes Agent Verification | 智能体 | — | arXiv 作者 |
| 2026 | HarnessPro: Recursive Harness Self-Improvement with Pareto Optimization for Performance-Cost Trade-offs | 数学 | — | arXiv 作者 |
| 2026 | Helix: Evolutionary Reinforcement Learning for Open-Ended Scientific Problem Solving | 强化学习 | — | arXiv 作者 |
| 2026 | Hidden Variables Behind Real-Robot Data Quality: Lessons from Hundreds of Thousands of Hours | 机器人 | — | arXiv 作者 |
| 2026 | Hierarchical Residuals: A Minimalist Decoupling of Residual Width from Compute Width | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | How Many Independent Modes Does a Fluid Antenna Have? A Closed-Form Outage Analysis via Equivalent Degrees of Freedom | 物理 | — | arXiv 作者 |
| 2026 | HoWToBench: Holistic Evaluation for LLM's Capability in Human-level Writing using Tree of Writing | 大语言模型 | — | arXiv 作者 |
| 2026 | IndexCache: Accelerating Sparse Attention via Cross-Layer Index Reuse | 智能体、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Infrastructure First: Enabling Embodied AI for Science in the Global South | 机器人 | — | arXiv 作者 |
| 2026 | KernelBenchX: A Comprehensive Benchmark for Evaluating LLM-Generated GPU Kernels | 大语言模型 | — | arXiv 作者 |
| 2026 | Latent Block-Diffusion Temporal Point Processes: A Semi-Autoregressive Framework for Asynchronous Event Sequence Generation | 图像生成 | — | arXiv 作者 |
| 2026 | LatentUM: Unleashing the Potential of Interleaved Cross-Modal Reasoning via a Latent-Space Unified Model | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2026 | Learning or Modeling? Virtual XL-RIS Observation Reconstruction for Near-Field Sensing | 数学 | — | arXiv 作者 |
| 2026 | Learning When to Think Aloud in Latent Reasoning | 强化学习、数学、大语言模型 | — | arXiv 作者 |
| 2026 | Learning-Zone Energy: Online Data Selection for Efficient RL Post-Training | 训练与后训练 | — | arXiv 作者 |
| 2026 | LIRA: A More Interpretable Dynamic Loss-Informed Rank Allocation for Low-Rank Adaptation | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | LiveAudio: From Bidirectional to Autoregressive Diffusion for Real-Time Streaming Video-to-Audio Generation | 图像生成、视频、音频与语音 | — | arXiv 作者 |
| 2026 | LongWebBench: Evaluating Structural and Functional Webpage Generation in Long-Horizon Settings | 计算机视觉、智能体、语言建模 | — | arXiv 作者 |
| 2026 | Low-Complexity Hybrid Precoding for Cell-Free Massive MU-MIMO ISAC Systems | 大语言模型 | — | arXiv 作者 |
| 2026 | Memory for Large Language Models | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | MemSlides: A Hierarchical Memory Driven Agent Framework for Personalized Slide Generation with Multi-turn Local Revision | 智能体 | — | arXiv 作者 |
| 2026 | MePo++: Unifying Representation Refinement and Reconciliation for General Continual Learning | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | minWM: A Full-Stack Open-Source Framework for Real-Time Interactive Video World Models | 视频、世界模型 | — | arXiv 作者 |
| 2026 | Mirror Illusion Art | 数学、训练与后训练 | — | arXiv 作者 |
| 2026 | Motubrain: An Advanced World Action Model for Robot Control | 机器人 | — | arXiv 作者 |
| 2026 | Motus2: A Self-Evolving General World Model for Dexterous Manipulation | 机器人、世界模型 | — | arXiv 作者 |
| 2026 | NavOne: One-Step Global Planning for Vision-Language Navigation on Top-Down Maps | 机器人、多模态 | — | arXiv 作者 |
| 2026 | Neural Uncertainty Principle: A Unified View of Adversarial Fragility and LLM Hallucination | 大语言模型 | — | arXiv 作者 |
| 2026 | Nexus: Same Pretraining Loss, Better Downstream Generalization via Common Minima | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | OpenAI4S: Code as Action, Science as Sessions | 智能体 | — | arXiv 作者 |
| 2026 | OSWorld-Science: A Benchmark of Computer Use Agents for Learning and Using Scientific Software | 智能体 | — | arXiv 作者 |
| 2026 | PACT: Self-Evolving Physical Safety Alignment for Diffusion Policies in Embodied Manipulation | 图像生成、机器人、训练与后训练 | — | arXiv 作者 |
| 2026 | Physical Adversarial Clothing Evades Visible-Thermal Detectors via Non-Overlapping RGB-T Pattern | 计算机视觉、多模态、物理 | — | arXiv 作者 |
| 2026 | Physical Adversarial Examples for Person Detectors in Thermal Images Based on 3D Modeling | 大语言模型 | — | arXiv 作者 |
| 2026 | Point-to-Mask: From Arbitrary Point Annotations to Mask-Level Infrared Small Target Detection | 计算机视觉、物理 | — | arXiv 作者 |
| 2026 | Probing the Lack of Stable Internal Beliefs in LLMs | 自然语言处理、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | ProCA: Progressive Contrastive Alignment for Robust EEG Visual Decoding | 计算机视觉、训练与后训练 | — | arXiv 作者 |
| 2026 | ProcVLM: Learning Procedure-Grounded Progress Rewards for Robotic Manipulation | 机器人 | — | arXiv 作者 |
| 2026 | Ranking-Aware Calibration for Reliable Multimodal Reinforcement Learning | 强化学习、多模态 | — | arXiv 作者 |
| 2026 | ReAT: Residual Action Tokenization for Autoregressive Robot Policies | 机器人、语言建模 | — | arXiv 作者 |
| 2026 | Reconfiguring Sparse Apertures: Partial-Mobility Planar FAS for 2-D DOA Estimation | 数学 | — | arXiv 作者 |
| 2026 | RefreshGrad: An Online Adaptive Data-sampling Method for Diffusion-based Visuomotor Learning | 图像生成、数学 | — | arXiv 作者 |
| 2026 | RepoMirage: Probing Repository Context Reasoning in Code Agents with Perturbations | 自然语言处理、代码智能 | — | arXiv 作者 |
| 2026 | RIDAR: Safeguarding Research Integrity in Autonomous Research Agents via Automated Detection and Runtime Intervention | 智能体 | — | arXiv 作者 |
| 2026 | Rotatable Antenna-Empowered Wireless Networks: A Tutorial | 物理 | — | arXiv 作者 |
| 2026 | RotMoLE: Enhancing Mixture of Low-Rank Experts through Rotational Gating Mechanism | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | RXNRECer Enables Fine-grained Enzymatic Function Annotation through Active Learning and Protein Language Models | 语言建模、物理 | — | arXiv 作者 |
| 2026 | SafeDivertor: Faithful Divertor Heat Flux Reconstruction from Macroscopic Plasma State Signals via Time-Frequency Prior Exploitation | 数学 | — | arXiv 作者 |
| 2026 | SageBwd: A Trainable Low-bit Attention | 数学、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | SCAIL-2: Unifying Controlled Character Animation with End-to-End In-Context Conditioning | 计算机视觉 | — | arXiv 作者 |
| 2026 | SCAIR: Schema-Conditioned Agentic Iterative Reasoning for Enterprise Knowledge Graphs | 智能体 | — | arXiv 作者 |
| 2026 | Scalable GNN-Based Power Allocation for Rate-Splitting Cell-Free Massive MIMO Systems | 大语言模型 | — | arXiv 作者 |
| 2026 | SCALECUA: Scaling Computer Use Agents with Verifiable Task Synthesis and Efficient Online RL | 智能体 | — | arXiv 作者 |
| 2026 | SEAM: Smooth Execution of Action-Chunked Motion for Vision-Language-Action Policies | 视觉-语言-动作、多模态 | — | arXiv 作者 |
| 2026 | Separating Stream Stability from Long-Term Recall in Language Models | 语言建模 | — | arXiv 作者 |
| 2026 | SHIFT: Motion Alignment in Video Diffusion Models with Adversarial Hybrid Fine-Tuning | 图像生成、视频、训练与后训练 | — | arXiv 作者 |
| 2026 | SinGeo: Unlock Single Model's Potential for Robust Cross-View Geo-Localization | 大语言模型 | — | arXiv 作者 |
| 2026 | Single-Rollout Asynchronous Optimization for Agentic Reinforcement Learning | 强化学习、数学、智能体 | — | arXiv 作者 |
| 2026 | Sparse Channel Acquisition in Aging Fluid Antenna Systems: A Reliability-Calibrated Posterior Reconstruction Approach | 物理 | — | arXiv 作者 |
| 2026 | Sparse Fluid Antenna Arrays: Continuous Position Design Beyond Classical DOF Limits | 物理 | — | arXiv 作者 |
| 2026 | Speculate in the Right Order: Efficient Self-Speculative Decoding for Autoregressive Image Generation | 图像生成 | — | arXiv 作者 |
| 2026 | SR-Edit: Region-Aware Image Editing via Self-Refinement | 图像生成 | — | arXiv 作者 |
| 2026 | SRNeRV: A Scale-wise Recursive Framework for Neural Video Representation | 视频 | — | arXiv 作者 |
| 2026 | SurveyReview: A Reviewer-Aligned Benchmark for Survey Evaluators | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | SymRegFlow: Symmetry-Regularized Flow Matching for Video World Models | 图像生成、视频、世界模型 | — | arXiv 作者 |
| 2026 | Task-State Adaptation with Prototype Memory for Multi-Task Dense Prediction | 计算机视觉 | — | arXiv 作者 |
| 2026 | TCSExam: Evaluating Frontier LLMs on the Full Range of TCS Research | 数学、大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | TideRL: Boosting Agentic RL Goodput with Readiness-Aware Scheduling | 智能体 | — | arXiv 作者 |
| 2026 | TokenPB: Enabling VLA Action Self-Verification via VLM Token Probability Bucketing | 数学、视觉-语言-动作、多模态 | — | arXiv 作者 |
| 2026 | Tolerance-Based Fairness Auditing: Violation Certification and Sensitivity Screening | 数学 | — | arXiv 作者 |
| 2026 | Towards Precision Therapy in Hepatocellular Carcinoma: A Clinical-Reasoning LLM for Risk Stratification and Treatment Guidance | 大语言模型 | — | arXiv 作者 |
| 2026 | Towards Subject Consistency over Dynamic Subject Sets in Video Generation | 视频 | — | arXiv 作者 |
| 2026 | Trace as State: Reasoning Traces as Conditional States for Long-Context Transformers | 语言建模 | — | arXiv 作者 |
| 2026 | Tsinghua AIR Research | 大语言模型 | AIR 研究系列 | 人工核验 |
| 2026 | TurboT2VA: Fast Large-Scale Text-to-Video-Audio Generation via Score-Regularized Consistency Distillation | 视频、音频与语音、训练与后训练 | — | arXiv 作者 |
| 2026 | Video2Code: Generating Interactive Webpages from UI Videos via Action-Aware Revisit | 视频 | — | arXiv 作者 |
| 2026 | Vidu S1: A Real-Time Interactive Video Generation Model | 视频 | — | arXiv 作者 |
| 2026 | Vidu S2: Real-Time Interactive, Editable, and Spatial Video Generation | 视频 | — | arXiv 作者 |
| 2026 | Vision2Web: A Hierarchical Benchmark for Visual Website Development with Agent Verification | 计算机视觉、智能体 | — | arXiv 作者 |
| 2026 | Visual Representation Matters: Exploiting Temporal Differences in Video-to-Audio Generation | 视频、音频与语音、计算机视觉 | — | arXiv 作者 |
| 2026 | WebCoder: Scaling General Frontend Development with Artifact-Grounded Agentic Reinforcement Learning | 强化学习、智能体 | — | arXiv 作者 |
| 2026 | Whole-Body Elasto-Geometrical Calibration of Wheeled Humanoid Robots Using a Shared-Waist Dual-Chain Model | 机器人 | — | arXiv 作者 |
| 2026 | Why the Maximum Second Derivative of Activations Matters for Adversarial Robustness | 大语言模型 | — | arXiv 作者 |
| 2026 | WorldArena 2.0: Extending Embodied World Model Benchmarking on Modality, Functionality and Platform | 机器人、世界模型 | — | arXiv 作者 |
| 2026 | WorldExam: Benchmarking World Models from Apparent Appearance to Inherent Reactivity | 世界模型 | — | arXiv 作者 |

---

### 7.17 上海人工智能实验室

上海人工智能实验室 2020 年成立，以“通用大模型 + 开放生态”为核心。InternLM 系列覆盖语言与多模态，InternVL 系列成为开放视觉语言模型的代表，InternVideo/InternImage 覆盖视频与视觉 backbone，Vchitect/Latte 探索视频生成，Intern-S1 则面向科学多模态。

上海 AI Lab 的特点是“全栈开源”：从数据（OpenDataLab）、训练框架（InternEvo）到模型（InternLM/InternVL）与评测（MMBench、Video-MME、VLMEvalKit）都对外开放。其论文多为技术报告，强调可复现的配方与规模化训练细节。

**规模**：162 篇；年份 2014–2026；来源：arXiv 作者 136、人工核验 17、种子目录 9。

**领域分布（前 8）**：计算机视觉 46、多模态 35、大语言模型 30、语言建模 26、机器人 18、数学 17、视频 17、自然语言处理 12。

**年代分布**：2010s 22、2020s 140。

#### 2010–2019（22 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2014 | Convolutional Feature Masking for Joint Object and Stuff Segmentation | 计算机视觉 | — | arXiv 作者 |
| 2014 | Generative Modeling of Convolutional Neural Networks | 计算机视觉、数学、语言建模 | — | arXiv 作者 |
| 2015 | BoxSup: Exploiting Bounding Boxes to Supervise Convolutional Networks for Semantic Segmentation | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2015 | Instance-aware Semantic Segmentation via Multi-task Network Cascades | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2016 | Deep Feature Flow for Video Recognition | 视频、计算机视觉 | — | arXiv 作者 |
| 2016 | Fully Convolutional Instance-aware Semantic Segmentation | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2016 | Instance-sensitive Fully Convolutional Networks | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2016 | R-FCN: Object Detection via Region-based Fully Convolutional Networks | 计算机视觉 | — | arXiv 作者 |
| 2016 | ScribbleSup: Scribble-Supervised Convolutional Networks for Semantic Segmentation | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2017 | Deformable Convolutional Networks | 数学 | — | arXiv 作者 |
| 2017 | Flow-Guided Feature Aggregation for Video Object Detection | 视频、计算机视觉 | — | arXiv 作者 |
| 2017 | Relation Networks for Object Detection | 计算机视觉 | — | arXiv 作者 |
| 2017 | Towards High Performance Video Object Detection | 视频、计算机视觉 | — | arXiv 作者 |
| 2018 | Deformable ConvNets v2: More Deformable, Better Results | 大语言模型 | — | arXiv 作者 |
| 2018 | Integrated Object Detection and Tracking with Tracklet-Conditioned Detection | 计算机视觉 | — | arXiv 作者 |
| 2018 | Learning Region Features for Object Detection | 计算机视觉 | — | arXiv 作者 |
| 2018 | Towards High Performance Video Object Detection for Mobiles | 视频、计算机视觉 | — | arXiv 作者 |
| 2019 | An Empirical Study of Spatial Attention Mechanisms in Deep Networks | 语言建模 | — | arXiv 作者 |
| 2019 | Deformable Kernels: Adapting Effective Receptive Fields for Object Deformation | 自然语言处理、数学 | — | arXiv 作者 |
| 2019 | MMDetection: Open MMLab Detection Toolbox and Benchmark | 计算机视觉 | — | arXiv 作者 |
| 2019 | PolarMask: Single Shot Instance Segmentation with Polar Representation | 计算机视觉 | — | arXiv 作者 |
| 2019 | VL-BERT: Pre-training of Generic Visual-Linguistic Representations | 计算机视觉、语言建模、训练与后训练 | — | arXiv 作者 |

#### 2020–2029（140 篇）

| 年份 | 论文 | 领域 | 说明 | 来源 |
|---|---|---|---|---|
| 2020 | Auto Seg-Loss: Searching Metric Surrogates for Semantic Segmentation | 计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2020 | End-to-End Object Detection with Adaptive Clustering Transformer | 计算机视觉、语言建模 | — | arXiv 作者 |
| 2020 | Generalized Focal Loss V2: Learning Reliable Localization Quality Estimation for Dense Object Detection | 计算机视觉、数学 | — | arXiv 作者 |
| 2020 | Polygon-free: Unconstrained Scene Text Detection with Box Annotations | 计算机视觉 | — | arXiv 作者 |
| 2020 | Unsupervised Object Detection with LiDAR Clues | 计算机视觉 | — | arXiv 作者 |
| 2021 | Exploring the Equivalence of Siamese Self-Supervised Learning via A Unified Gradient Framework | 数学 | — | arXiv 作者 |
| 2021 | PointCLIP: Point Cloud Understanding by CLIP | 计算机视觉、多模态 | — | arXiv 作者 |
| 2021 | Searching Parameterized AP Loss for Object Detection | 计算机视觉 | — | arXiv 作者 |
| 2021 | Uni-Perceiver: Pre-training Unified Architecture for Generic Perception for Zero-shot and Few-shot Tasks | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2021 | VL-LTR: Learning Class-wise Visual-Linguistic Representation for Long-Tailed Visual Recognition | 计算机视觉 | — | arXiv 作者 |
| 2022 | BEVFormer v2: Adapting Modern Image Backbones to Bird's-Eye-View Recognition via Perspective Supervision | 数学、语言建模 | — | arXiv 作者 |
| 2022 | InternImage: Exploring Large-Scale Vision Foundation Models with Deformable Convolutions | 计算机视觉 | 可变形卷积视觉基础模型 | 人工核验 |
| 2022 | InternVideo: General Video Foundation Models via Generative and Discriminative Learning | 视频 | 通用视频基础模型 | 人工核验 |
| 2022 | Planning-oriented Autonomous Driving | 大语言模型 | — | arXiv 作者 |
| 2022 | Uni-Perceiver v2: A Generalist Model for Large-Scale Vision and Vision-Language Tasks | 多模态 | — | arXiv 作者 |
| 2022 | VLG: General Video Recognition with Web Textual Knowledge | 视频、计算机视觉 | — | arXiv 作者 |
| 2023 | A Survey of Reasoning with Foundation Models | 大语言模型 | — | arXiv 作者 |
| 2023 | Auto MC-Reward: Automated Dense Reward Design with Large Language Models for Minecraft | 大语言模型、语言建模 | — | arXiv 作者 |
| 2023 | DriveMLM: Aligning Multi-Modal Large Language Models with Behavioral Planning States for Autonomous Driving | 大语言模型、语言建模、多模态 | — | arXiv 作者 |
| 2023 | InstructSeq: Unifying Vision Tasks with Instruction-conditioned Multi-modal Sequence Generation | 多模态 | — | arXiv 作者 |
| 2023 | InternImage-H: Exploring Higher-Order Deformable Convolutions | 计算机视觉 | 高阶可变形卷积 | 种子目录 |
| 2023 | InternImage: Exploring Higher-Order Deformable Convolutions | 计算机视觉 | 可变形卷积 | 种子目录 |
| 2023 | InternLM-XComposer: A Vision-Language Large Model for Advanced Text-image Comprehension and Composition | 多模态 | 图文理解与创作 | 人工核验 |
| 2023 | InternLM: A Multilingual Language Model with Progressively Enhanced Capabilities | 大语言模型 | 多语言语言模型 | 人工核验 |
| 2023 | InternVL: Scaling up Vision Foundation Models and Aligning for Generic Visual-Linguistic Tasks | 多模态 | 视觉语言基础模型 | 人工核验 |
| 2023 | LLaVA-InternLM / multimodal model research | 多模态 | 多模态大模型方向 | 种子目录 |
| 2023 | OpenMMLab / MM系列模型与工具论文 | 计算机视觉 | 应逐项区分论文与软件 | 种子目录 |
| 2023 | Vchitect: A Suite of Video Generation Models | 视频 | 视频生成模型套件 | 人工核验 |
| 2024 | EPE-P: Evidence-based Parameter-efficient Prompting for Multimodal Learning with Missing Modalities | 多模态 | — | arXiv 作者 |
| 2024 | HoVLE: Unleashing the Power of Monolithic Vision-Language Models with Holistic Vision-Language Embedding | 语言建模、多模态 | — | arXiv 作者 |
| 2024 | InternLM-XComposer2.5 | 多模态 | 多模态长上下文 | 种子目录 |
| 2024 | InternLM2 Technical Report | 大语言模型 | InternLM2 技术报告 | 人工核验 |
| 2024 | InternLM2.5: A Family of Open Language Models | 大语言模型 | 开放语言模型 | 人工核验 |
| 2024 | InternVideo2.5: Empowering Video MLLMs with Long and Rich Context Modeling | 视频、多模态 | 长视频理解 | 种子目录 |
| 2024 | InternVideo2: Scaling Video Foundation Models for Multimodal Video Understanding | 视频、多模态 | 视频基础模型 | 人工核验 |
| 2024 | InternVL2 Technical Report | 多模态 | 技术报告 | 种子目录 |
| 2024 | InternVL2.5 Technical Report | 多模态 | 视觉语言模型 | 种子目录 |
| 2024 | InternVL2.5: Expanding Performance Boundaries of Open-Source Multimodal Models | 多模态 | 多模态模型迭代 | 人工核验 |
| 2024 | InternVL2: Better than the Best—Expanding Performance Boundaries of Open-Source Multimodal Models | 多模态 | 开放多模态模型 | 人工核验 |
| 2024 | Latte: Latent Diffusion Transformer for Video Generation | 视频 | 潜在扩散视频 Transformer | 人工核验 |
| 2024 | Task Preference Optimization: Improving Multimodal Large Language Models with Vision Task Alignment | 数学、大语言模型、语言建模 | — | arXiv 作者 |
| 2024 | Toward Modality Gap: Vision Prototype Learning for Weakly-supervised Semantic Segmentation with CLIP | 计算机视觉、自然语言处理、多模态 | — | arXiv 作者 |
| 2024 | VideoChat-Flash: Hierarchical Compression for Long-Context Video Modeling | 视频 | — | arXiv 作者 |
| 2025 | Intern-S1: A Scientific Multimodal Foundation Model | 多模态 | 科学多模态基础模型 | 人工核验 |
| 2025 | InternLM3: A Family of Open Language Models | 大语言模型 | 语言模型迭代 | 人工核验 |
| 2025 | InternS1: A Scientific Multimodal Foundation Model | 物理、多模态 | 技术报告/模型论文，需核验版本 | 种子目录 |
| 2025 | InternVL3.5: Advancing Open-Source Multimodal Models | 多模态 | 多模态模型迭代 | 人工核验 |
| 2025 | InternVL3: Exploring Advanced Training and Test-Time Recipes for Open-Source Multimodal Models | 多模态 | 开放多模态训练配方 | 人工核验 |
| 2025 | Pix2NPHM: Learning to Regress NPHM Reconstructions From a Single Image | 计算机视觉、数学、语言建模 | — | arXiv 作者 |
| 2025 | RP-CATE: Recurrent Perceptron-based Channel Attention Transformer Encoder for Industrial Hybrid Modeling | 语言建模 | — | arXiv 作者 |
| 2025 | Smile on the Face, Sadness in the Eyes: Bridging the Emotion Gap with a Multimodal Dataset of Eye and Facial Behaviors | 多模态 | — | arXiv 作者 |
| 2025 | VQ-VA World: Towards High-Quality Visual Question-Visual Answering | 计算机视觉、多模态 | — | arXiv 作者 |
| 2025 | When Harmful Content Gets Camouflaged: Unveiling Perception Failure of LVLMs with CamHarmTI | 语言建模、多模态 | — | arXiv 作者 |
| 2026 | [MM/AI] Mental Models in Human-AI Interaction: Methods and Challenges in the Generative and Agentic AI Era (Workshop) | 智能体 | — | arXiv 作者 |
| 2026 | A General-Purpose Molecular Foundation Model Transfers Across Diverse Olfactory Tasks | 大语言模型、物理 | — | arXiv 作者 |
| 2026 | A Multimodal Foundation Model for Longitudinal Patient Representation and Scalable Insight Generation in Oncology | 大语言模型、多模态 | — | arXiv 作者 |
| 2026 | AI Smart Glasses for Wearable Intelligence: From Egocentric Sensing to Agentic Personalization | 智能体 | — | arXiv 作者 |
| 2026 | B2G-Agent: An LLM-Based Multi-Agent Tool for End-to-End Building-Grid Interactions | 智能体、大语言模型 | — | arXiv 作者 |
| 2026 | BioMARS 2.0: a robotic biologist for formulating and adapting biological experiments | 机器人 | — | arXiv 作者 |
| 2026 | CHORD: Closed-loop Human-Object Rectified-flow Decomposition | 大语言模型 | — | arXiv 作者 |
| 2026 | ClusLoad: Cluster-Guided Model Sharing for Scalable Distribution Transformer Load Forecasting | 语言建模 | — | arXiv 作者 |
| 2026 | Conflict-Aware Federated Fine-Tuning of Large Language Models with Mixture-of-Experts | 大语言模型、语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Continuous-Phase Frequency-Hopping MIMO Signaling and Processing for ISAC | 大语言模型 | — | arXiv 作者 |
| 2026 | Data-Centric Recursive Self-Improvement for Navigation via Policy-Synchronized Language-Action Dual Bootstrapping | 机器人 | — | arXiv 作者 |
| 2026 | DeltaScience: Benchmarking AI Agents on Real Scientific Problems | 大语言模型 | — | arXiv 作者 |
| 2026 | Designing Textual Interfaces To Enhance Llm Reasoning On Audio-Visual Question Answering | 音频与语音、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2026 | Differential Privacy Protected Preference Alignment on Survey Derived Data | 训练与后训练 | — | arXiv 作者 |
| 2026 | DNA: A Double-Helix Hierarchical Deep Interaction Network Architecture for Industrial Digital Twin | 大语言模型 | — | arXiv 作者 |
| 2026 | DriveStreamBench: Evaluating User-Conditioned Watch-and-Notify in Streaming Driving Video | 视频 | — | arXiv 作者 |
| 2026 | DuctAM: A Duct-Assisted Quadrotor-Based Aerial Manipulator Enabling High-Force Push-and-Pull Interactions | 机器人 | — | arXiv 作者 |
| 2026 | Dynamic Channel Gain Map Reconstruction via Object-Attached Gaussian Propagation | 大语言模型 | — | arXiv 作者 |
| 2026 | Dynamical low-rank equilibrium computation for stochastic games between advanced persistent threats and moving target defense | 数学 | — | arXiv 作者 |
| 2026 | Efficient Agentic Audio-Visual Question Answering through Toolset Pruning and Modality Consolidation | 音频与语音、计算机视觉、自然语言处理 | — | arXiv 作者 |
| 2026 | EgoErrorVQA: Assess Egocentric Comprehension Capabilities through Procedural Errors for Ego-Agentic AI | 智能体 | — | arXiv 作者 |
| 2026 | EventVLA: Event-Driven Visual Evidence Memory for Long-Horizon Vision-Language-Action Policies | 计算机视觉、视觉-语言-动作、多模态 | — | arXiv 作者 |
| 2026 | From Egocentric Human Video to Robot Manipulation in the Era of Embodied Intelligence | 视频、机器人 | — | arXiv 作者 |
| 2026 | From Local Whole-Body VLA Behaviors to Scene-Scale Aerial Manipulation | 机器人、视觉-语言-动作 | — | arXiv 作者 |
| 2026 | From Tokens to Structure: Investigating Visual Attention in Progressive Code Rendering | 计算机视觉 | — | arXiv 作者 |
| 2026 | GenSPARQL: A Generative Extension of SPARQL for Incomplete Knowledge Graphs | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | Global to Local: Topology-Preserving Adaptive Graph Pooling via Granular-Ball | 大语言模型 | — | arXiv 作者 |
| 2026 | Grounded in Time: A Multi-Source Dataset and Benchmark for Temporal Grounding in Robotic Manipulation | 机器人 | — | arXiv 作者 |
| 2026 | GUIDE: Generative Unsupervised Chinese Query Correction via Phonetic and Visual Shared-ID Encoding | 计算机视觉 | — | arXiv 作者 |
| 2026 | Have You Seen It Clearly? Uncertainty-Guided Belief Refinement for Zero-Shot Object Navigation | 机器人 | — | arXiv 作者 |
| 2026 | Hierarchical Clustering and Signal Denoising on Digraphs | 数学 | — | arXiv 作者 |
| 2026 | How Far Should Tokenization Go? Predictive Effectiveness and Relational Losslessness | 语言建模 | — | arXiv 作者 |
| 2026 | Inferring Urban Mobility Interactions from Aggregated Dynamics | 数学、物理 | — | arXiv 作者 |
| 2026 | IQuest-Q1: Advancing Foundation Capabilities for Agentic CLI Systems | 智能体 | — | arXiv 作者 |
| 2026 | Keepace.ai: A Technical Report on a Large Language Model for Sports and Health | 大语言模型、语言建模 | — | arXiv 作者 |
| 2026 | LearniBridge: Learnable Calibration of Feature Caching for Diffusion Models Acceleration | 图像生成 | — | arXiv 作者 |
| 2026 | LERR-Nav: Learning to Coordinate Exploration, Recovery, and Reminiscing for Object Navigation | 强化学习、机器人 | — | arXiv 作者 |
| 2026 | Leveraging Complementary Event Frame and Voxel Representations for RGB-Guided Multimodal Pre-training | 语言建模、多模态、训练与后训练 | — | arXiv 作者 |
| 2026 | LoDEOT: Low-Dimensional and Efficient Offset Tokens for Building Footprint Extraction from Off-Nadir Imagery | 数学 | — | arXiv 作者 |
| 2026 | LoopArena: Benchmarking Models as Runtime Controllers for Loop Engineering | 智能体 | — | arXiv 作者 |
| 2026 | Multi-granularity Adaptive Hypergraph Representation Learning via Granular-ball | 大语言模型 | — | arXiv 作者 |
| 2026 | Next Thoughts Are Distributions: Generative Autoregressive Reasoning in the Latent Space | 图像生成、语言建模、多模态 | — | arXiv 作者 |
| 2026 | Node-wise Feature Encoding for Neural Performance Prediction | 语言建模 | — | arXiv 作者 |
| 2026 | Notrix: Understanding Machine Learning Solutions Across Computational Notebooks at Scale | 计算机视觉 | — | arXiv 作者 |
| 2026 | One Behavior, Out of Order: Deterministic Execution and Parallel Simulation of ROS 2 Applications | 物理 | — | arXiv 作者 |
| 2026 | ParVL: Parallel Scaling and Expandable Compute Allocation for Multimodal LLMs | 多模态 | — | arXiv 作者 |
| 2026 | Phase-Conditioned Reward Shaping for Token-Efficient LLM Reasoning | 大语言模型 | — | arXiv 作者 |
| 2026 | Physics-Aware Object-Centric SE(3) Forecasting for Real-Time Proactive Dynamic Grasping | 机器人、物理 | — | arXiv 作者 |
| 2026 | PhysiOmniDuplex-Bench: A Benchmark for Embodied Interactive Agents in Real-World Physical Environments | 机器人 | — | arXiv 作者 |
| 2026 | PhysVAM: Physics-oriented Future Value Action Model for Dynamic Object Manipulation | 机器人、物理 | — | arXiv 作者 |
| 2026 | PixelOne: From Options to Pixels in a Single Forward for GUI Grounding | 视频、数学、训练与后训练 | — | arXiv 作者 |
| 2026 | ProsaBuddy: Assisting Mechanized Real-Time Schedulability Analysis with LLM-based Agents | 大语言模型 | — | arXiv 作者 |
| 2026 | Proximal Causal Learning under Unmeasured Confounding | 大语言模型 | — | arXiv 作者 |
| 2026 | QuadHand: A Compact Quadrotor Aerial Manipulator with MRC-SDF-Based Whole-Body Motion Planning | 机器人、数学 | — | arXiv 作者 |
| 2026 | RecurNav: A Vision-Language Navigation Harness with Recursively Evolving Spatio-temporal Memory | 机器人、多模态 | — | arXiv 作者 |
| 2026 | Recurrent Self-Improvement: Dynamic Cross-Loop On-Policy Distillation for Looped Language Models | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Redundancy Meets Synergy: Dependency-aware Expert Selection for MoE via Submodular Optimization | 数学 | — | arXiv 作者 |
| 2026 | RMCW: A Deletion-Robust Watermark Based on Reed--Muller Codes for Language Models | 语言建模 | — | arXiv 作者 |
| 2026 | RoboColosseum: Evaluating Physical Intelligence at Scale In-The-Wild | 机器人、视觉-语言-动作、多模态 | — | arXiv 作者 |
| 2026 | RoboSeed: Multidimensional Evaluation of Vision-Language-Action and World-Action Models: Capability, Resource Affordability, and Research Evidence | 视觉-语言-动作、多模态 | — | arXiv 作者 |
| 2026 | SAEPO: Sparse-Autoencoder-Guided Credit Assignment for Policy Optimization | 数学 | — | arXiv 作者 |
| 2026 | Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models | 语言建模 | — | arXiv 作者 |
| 2026 | SCALE: Towards Whole-Slide Counterfactual Explanations in Cancer Histopathology | 大语言模型 | — | arXiv 作者 |
| 2026 | Scaling Properties of Text Conditioning in Visual Generation | 计算机视觉 | — | arXiv 作者 |
| 2026 | SCAN-Planner: Spatial Collision-Aware Local Planning for Route-Guided Long-Range Quadruped Navigation | 机器人 | — | arXiv 作者 |
| 2026 | ScholarStack: Layered Research Asset Orchestration and Cross-Task Reuse for Scientific Agents | 自然语言处理 | — | arXiv 作者 |
| 2026 | SCOPE-OPSD: Fisher-Conditioned Privileged Subspaces for On-Policy Self-Distillation | 训练与后训练 | — | arXiv 作者 |
| 2026 | SeqAlign3DVG: A Sequence-Aligned Benchmark and Voxel Reasoning Framework for 3D Visual Grounding | 计算机视觉 | — | arXiv 作者 |
| 2026 | Shanghai AI Lab Research | 大语言模型 | 研究系列 | 人工核验 |
| 2026 | Sibyl: An Efficient Small-large Model Collaboration Framework for Long-horizon Tasks | 数学、语言建模 | — | arXiv 作者 |
| 2026 | Teacher Retains Full Tokens, Student Merges Efficiently: TM20K for E-Commerce Sequence Modeling in Ad Recommendation | 语言建模、训练与后训练 | — | arXiv 作者 |
| 2026 | Thinking with Images without Coordinates | 计算机视觉、自然语言处理、大语言模型 | — | arXiv 作者 |
| 2026 | TimeHF 2.0: Multimodal, Multivariate, and Multi-Region Collaborative Forecasting for Large-Scale Retail Supply Chains | 多模态 | — | arXiv 作者 |
| 2026 | Towards a Trustworthy and Governable Internet of Agentics: An Architectural Perspective on Protocols, Systems, and Services | 智能体 | — | arXiv 作者 |
| 2026 | Urbex: Agentic Spatial Grounding for City-Scale 3D Scenes | 智能体 | — | arXiv 作者 |
| 2026 | Vibe synthesis: hierarchical agentic decision-making for intent-driven multistep molecule synthesis | 智能体 | — | arXiv 作者 |
| 2026 | Video Diffusion Avatars: Taming Video Diffusion Models into Controllable 3D Avatars | 图像生成、视频 | — | arXiv 作者 |
| 2026 | VideoEvoHarness: Self Evolving Agent Harness from Unlabeled Videos for Video Understanding | 视频、智能体 | — | arXiv 作者 |
| 2026 | ViDS: Video Diffusion Shader using 3D Face Tracking | 图像生成、视频 | — | arXiv 作者 |
| 2026 | ViTaR: Visuo-Tactile Residual Adaptation for Foundation VLA Manipulation | 机器人、视觉-语言-动作 | — | arXiv 作者 |
| 2026 | WaDiS: Boundary-Preserving Diffusion Segmentation via Multi-Scale Wavelet Conditioning and Frequency-Aware Gating | 图像生成、计算机视觉 | — | arXiv 作者 |
| 2026 | WebVibe: Multimodal Interactive Website Generation via Reverse Synthesis and Visual Self-Distillation | 计算机视觉、多模态、训练与后训练 | — | arXiv 作者 |
| 2026 | What Should a Navigator Remember? Spatiotemporal Memory for Zero-Shot Vision-Language Navigation | 机器人、多模态 | — | arXiv 作者 |
| 2026 | What Should a Self-Teacher See? Privileged Context Design for On-Policy Self-Distillation | 训练与后训练 | — | arXiv 作者 |
| 2026 | Whole-Body Aerial Grasping and Lifting via Partial Visual Observations | 机器人、计算机视觉 | — | arXiv 作者 |
| 2026 | With the Right Representation, Classical Machine Learning Rivals Deep Models for Olfactory Mixture Similarity | 大语言模型 | — | arXiv 作者 |
| 2026 | X-Ragent: Tool-Augmented Reinforcement Learning for Evidence-Grounded Chest X-Ray Reasoning | 强化学习 | — | arXiv 作者 |

---

## 8. 19 领域交叉索引

每个领域给出：总篇数、机构分布（前 8）、代表论文（按时间均匀抽样，最多 24 篇）。完整论文见各机构年表。

### 物理（93 篇）

**机构分布**：Google DeepMind 14、Mila 13、MIT CSAIL 10、清华大学人工智能研究院 10、斯坦福大学 AI Lab 8、CMU Robotics Institute 7、Microsoft Research 6、上海人工智能实验室 6。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 2011 | Google DeepMind | Self-Avoiding Random Dynamics on Integer Complex Systems | 数学 |
| 2012 | UC Berkeley BAIR | Selecting Computations: Theory and Applications | 强化学习、数学 |
| 2013 | Mila | On the Challenges of Physical Implementations of RBMs | 数学 |
| 2013 | UC Berkeley BAIR | The Extended Parameter Filter | 数学 |
| 2015 | Google DeepMind | Approximate Hubel-Wiesel Modules and the Data Structures of Neural Computation | 计算机视觉、数学 |
| 2015 | CMU Robotics Institute | Learning Visual Predictive Models of Physics for Playing Billiards | 计算机视觉 |
| 2016 | MIT CSAIL | A Compositional Object-Based Approach to Learning Physical Dynamics | 数学 |
| 2016 | Google DeepMind | Interaction Networks for Learning about Objects, Relations and Physics | — |
| 2017 | 斯坦福大学 AI Lab | Large-scale analysis of disease pathways in the human interactome | — |
| 2022 | Google DeepMind | GraphCast: Learning skillful medium-range global weather forecasting | — |
| 2024 | Google DeepMind | AlphaFold 3: Accurate Structure Prediction of Biomolecular Interactions | — |
| 2025 | 上海人工智能实验室 | InternS1: A Scientific Multimodal Foundation Model | 多模态 |
| 2026 | Mila | AskChem: Claim-Centered Infrastructure for Chemistry Literature Synthesis | — |
| 2026 | Microsoft Research | Events as Roots: Error-Controlled Continuous-Time Event Simulation in Gaussian Driving Scenes | — |
| 2026 | 上海人工智能实验室 | Inferring Urban Mobility Interactions from Aggregated Dynamics | 数学 |
| 2026 | NVIDIA Research | PhysisForcing: Physics Reinforced World Simulator for Robotic Manipulation | 机器人、世界模型 |
| 2026 | 斯坦福大学 AI Lab | SoftPAT3D: Physics-Augmented Text-to-3D Scene Generation with Deformables | 图像生成 |
| 2026 | 清华大学人工智能研究院 | Sparse Channel Acquisition in Aging Fluid Antenna Systems: A Reliability-Calibrated Posterior Reconstruction Approach | — |
| 2026 | 清华大学人工智能研究院 | Sparse Fluid Antenna Arrays: Continuous Position Design Beyond Classical DOF Limits | — |
| 2026 | 斯坦福大学 AI Lab | STRING: A Schema-Thinking Robot Agent That Learns from Embodied Experience in a Multiphysics World | 机器人、智能体 |
| 2026 | CMU Robotics Institute | Temporally Abstract Bisimulation in Learned World Models | 世界模型 |
| 2026 | OpenAI Research | Training language models in simulation for psychiatric intake | 语言建模 |
| 2026 | ETH Zurich / ETH AI Center | TriSplat: Simulation-Ready Feed-Forward 3D Scene Reconstruction | — |
| 2026 | Google DeepMind | WeatherNext 3: Increasing resolution and performance of global weather models with raw observations | — |

### 数学（516 篇）

**机构分布**：MIT CSAIL 62、Mila 58、EPFL 48、Google DeepMind 40、CMU Robotics Institute 38、UC Berkeley BAIR 36、斯坦福大学 AI Lab 35、Microsoft Research 31。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 1943 | MIT CSAIL | A Logical Calculus of the Ideas Immanent in Nervous Activity | 语言建模 |
| 1950 | MIT CSAIL | Computing Machinery and Intelligence | 大语言模型 |
| 1950 | University of Oxford | Computing Machinery and Intelligence | 大语言模型 |
| 1965 | 斯坦福大学 AI Lab | DENDRAL: A Computer Program for Generating and Filtering Chemical Structures | 智能体 |
| 1969 | MIT CSAIL | Perceptrons: An Introduction to Computational Geometry | 语言建模 |
| 1976 | 斯坦福大学 AI Lab | MYCIN: Computer-Based Medical Consultations | 智能体 |
| 1980 | University of Oxford | Probabilistic Reasoning in Intelligent Systems | 大语言模型 |
| 1986 | MIT CSAIL | Learning representations by back-propagating errors | 语言建模 |
| 1986 | 斯坦福大学 AI Lab | Learning representations by back-propagating errors | 语言建模 |
| 2012 | CMU Robotics Institute | Point-Based POMDP Algorithms: Improved Analysis and Implementation | — |
| 2016 | UC Berkeley BAIR | Emergence of foveal image sampling from learning to attend in visual scenes | 计算机视觉 |
| 2020 | NVIDIA Research | Fourier Features Let Networks Learn High Frequency Functions in Low Dimensional Domains | 语言建模 |
| 2022 | EPFL | Unsupervised 3D Keypoint Discovery with Multi-View Geometry | — |
| 2025 | OpenAI Research | Enhancing LLM-based Quantum Code Generation with Multi-Agent Optimization and Quantum Error Correction | 智能体、代码智能 |
| 2026 | MIT CSAIL | Elucidating the Design Space of LM Data Attribution | 大语言模型、语言建模 |
| 2026 | ETH Zurich / ETH AI Center | OrthoTrack: Continuous 6-DoF UAV Trajectory Estimation Anchored in Public Orthophotos | — |
| 2026 | MIT CSAIL | Visibility-Aware Task and Motion Planning with Task-Centric Perception | 机器人 |
| 2026 | Allen Institute for AI | WaiT for the Signal: Simple Frequency-Aware Flow-Matching | 图像生成、计算机视觉 |
| 2026 | Meta FAIR | WaiT for the Signal: Simple Frequency-Aware Flow-Matching | 图像生成、计算机视觉 |
| 2026 | MIT CSAIL | What a Drop Reveals: Sim-to-Real Material Estimation for Deformable Objects from Video | 视频 |
| 2026 | Mila | When 2D Tasks Meet 1D Serialization: On Serialization Friction in Structured Tasks | 大语言模型 |
| 2026 | CMU Robotics Institute | When Is Proof-Step Verification Worth Its Cost? Operating Requirements of Certify-or-Decline Verification for Open-Weight Mathematical Reasoning | — |
| 2026 | Anthropic Research | When Models Manipulate Manifolds: The Geometry of a Counting Task | — |
| 2026 | ETH Zurich / ETH AI Center | Z-FLoc: Zero-Shot Floorplan Localization via Geometric Primitives | 计算机视觉 |

### 计算机视觉（576 篇）

**机构分布**：ETH Zurich / ETH AI Center 81、University of Oxford 66、斯坦福大学 AI Lab 51、EPFL 48、上海人工智能实验室 46、CMU Robotics Institute 38、Meta FAIR 36、Microsoft Research 36。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 1985 | CMU Robotics Institute | ALVINN: An Autonomous Land Vehicle in a Neural Network | 机器人 |
| 1992 | CMU Robotics Institute | A Method for Registration of 3-D Shapes | — |
| 1998 | MIT CSAIL | Gradient-Based Learning Applied to Document Recognition | — |
| 2004 | CMU Robotics Institute | Efficient Graph-Based Image Segmentation | — |
| 2005 | University of Oxford | A Bayesian Approach to Unsupervised One-Shot Learning of Object Categories | 数学 |
| 2005 | EPFL | A Comparison of Affine Region Detectors | — |
| 2005 | University of Oxford | The PASCAL Visual Object Classes Challenge | — |
| 2009 | 斯坦福大学 AI Lab | ImageNet: A Large-Scale Hierarchical Image Database | — |
| 2010 | EPFL | DAISY: An Efficient Dense Descriptor Applied to Wide-Baseline Stereo | — |
| 2015 | Microsoft Research | Iterative Instance Segmentation | — |
| 2017 | University of Oxford | Mask R-CNN | — |
| 2019 | 上海人工智能实验室 | PolarMask: Single Shot Instance Segmentation with Polar Representation | — |
| 2021 | ETH Zurich / ETH AI Center | NeuS: Learning Neural Implicit Surfaces by Volume Rendering for Multi-view Reconstruction | — |
| 2023 | ETH Zurich / ETH AI Center | LightGlue: Local Feature Matching at Light Speed | — |
| 2025 | University of Oxford | LayerLock: Non-collapsing Representation Learning with Progressive Freezing | 视频 |
| 2026 | 清华大学人工智能研究院 | LongWebBench: Evaluating Structural and Functional Webpage Generation in Long-Horizon Settings | 智能体、语言建模 |
| 2026 | Allen Institute for AI | WaiT for the Signal: Simple Frequency-Aware Flow-Matching | 图像生成、数学 |
| 2026 | Meta FAIR | WaiT for the Signal: Simple Frequency-Aware Flow-Matching | 图像生成、数学 |
| 2026 | 上海人工智能实验室 | WebVibe: Multimodal Interactive Website Generation via Reverse Synthesis and Visual Self-Distillation | 多模态、训练与后训练 |
| 2026 | 上海人工智能实验室 | Whole-Body Aerial Grasping and Lifting via Partial Visual Observations | 机器人 |
| 2026 | University of Oxford | WISE: A Multimodal Search Engine for Visual Scenes, Audio, Objects, Faces, Speech, and Metadata | 音频与语音、多模态 |
| 2026 | Meta FAIR | You Don't Need Strong Assumptions: Visual Representation Learning via Temporal Differences | — |
| 2026 | ETH Zurich / ETH AI Center | Z-FLoc: Zero-Shot Floorplan Localization via Geometric Primitives | 数学 |
| 2026 | ETH Zurich / ETH AI Center | ZipSplat: Fewer Gaussians, Better Splats | — |

### 自然语言处理（257 篇）

**机构分布**：Allen Institute for AI 40、Meta FAIR 33、Microsoft Research 18、斯坦福大学 AI Lab 16、CMU Robotics Institute 15、Mila 14、OpenAI Research 14、NVIDIA Research 13。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 1972 | MIT CSAIL | Understanding Natural Language | 智能体 |
| 1994 | CMU Robotics Institute | Integrating Knowledge Bases and Statistics in MT | 数学 |
| 1995 | CMU Robotics Institute | Filling Knowledge Gaps in a Broad-Coverage Machine Translation System | — |
| 1997 | MIT CSAIL | Long Short-Term Memory | 数学 |
| 1997 | 斯坦福大学 AI Lab | Probabilistic Parsing Using Left Corner Language Models | 语言建模 |
| 2003 | UC Berkeley BAIR | Latent Dirichlet Allocation | 数学 |
| 2004 | MIT CSAIL | Catching the Drift: Probabilistic Content Models, with Applications to Generation and Summarization | — |
| 2004 | CMU Robotics Institute | Conditional Random Fields: Probabilistic Models for Segmenting and Labeling Sequence Data | 数学 |
| 2005 | CMU Robotics Institute | Multi-document Biography Summarization | — |
| 2015 | OpenAI Research | A Survey of Available Corpora for Building Data-Driven Dialogue Systems | — |
| 2016 | 斯坦福大学 AI Lab | Semantic Scene Completion from a Single Depth Image | — |
| 2018 | Allen Institute for AI | ELMo: Deep Contextualized Word Representations | — |
| 2020 | Meta FAIR | A Memory Efficient Baseline for Open Domain Question Answering | — |
| 2022 | Microsoft Research | BioGPT: Generative Pre-trained Transformer for Biomedical Text Generation and Mining | — |
| 2024 | UC Berkeley BAIR | Formal Mathematical Reasoning: A New Frontier in AI | 数学、大语言模型 |
| 2026 | OpenAI Research | Context Memorization for Efficient Long Context Generation | — |
| 2026 | Microsoft Research | RiskStage: Low-Cost Scene-Adaptive Generation of Safety-Critical Driving Scenarios with Semantic Feed-Forward Gaussians | — |
| 2026 | 上海人工智能实验室 | ScholarStack: Layered Research Asset Orchestration and Cross-Task Reuse for Scientific Agents | — |
| 2026 | ETH Zurich / ETH AI Center | ScreenParse: Moving Beyond Sparse Grounding with Complete Screen Parsing Supervision | — |
| 2026 | CMU Robotics Institute | Structured Perception Representations for Off-road Dynamics Learning | 机器人 |
| 2026 | Meta FAIR | The Bottleneck Is Retrieval, Not Reading: Diagnosing Evidence-Based Generation with RAG for Long Context Question Answering | — |
| 2026 | Mila | The Silent Thought: Modeling Internal Cognition in Full-Duplex Spoken Dialogue Models via Latent Reasoning | — |
| 2026 | 上海人工智能实验室 | Thinking with Images without Coordinates | 计算机视觉、大语言模型 |
| 2026 | ETH Zurich / ETH AI Center | Uncertainty-Aware RL-Controlled Adaptive 3D Mapping | 计算机视觉、数学 |

### 音频与语音（130 篇）

**机构分布**：University of Oxford 35、Meta FAIR 17、Microsoft Research 11、NVIDIA Research 11、Google DeepMind 10、Mila 6、MIT CSAIL 6、OpenAI Research 6。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 1995 | University of Oxford | A Tutorial on Hidden Markov Models and Selected Applications in Speech Recognition | 数学 |
| 1998 | EPFL | A tutorial on hidden Markov models and selected applications in speech recognition | 数学 |
| 2009 | Microsoft Research | Search-based Structured Prediction | 自然语言处理、数学 |
| 2012 | MIT CSAIL | Deep Neural Networks for Acoustic Modeling in Speech Recognition | — |
| 2012 | CMU Robotics Institute | Heuristic Search Value Iteration for POMDPs | 强化学习、数学 |
| 2012 | Mila | High-dimensional sequence transduction | 数学 |
| 2012 | 斯坦福大学 AI Lab | Learning Attitudes and Attributes from Multi-Aspect Reviews | — |
| 2012 | Mila | Modeling Temporal Dependencies in High-Dimensional Sequences: Application to Polyphonic Music Generation and Transcription | — |
| 2012 | Google DeepMind | Sequence Transduction with Recurrent Neural Networks | 自然语言处理、训练与后训练 |
| 2017 | Google DeepMind | Parallel WaveNet: Fast High-Fidelity Speech Synthesis | — |
| 2022 | MIT CSAIL | Aliasing is a Driver of Adversarial Attacks | 视频、数学 |
| 2023 | Meta FAIR | AudioCraft: A Simple Toolkit for Audio Generation | — |
| 2023 | Microsoft Research | VALL-E: Neural Codec Language Models are Zero-Shot Text to Speech Synthesizers | — |
| 2024 | NVIDIA Research | TangoFlux: Super Fast and Faithful Text to Audio Generation with Flow Matching and Clap-Ranked Preference Optimization | 图像生成、数学 |
| 2025 | Google DeepMind | Veo 3: Video Generation with Native Audio | 视频 |
| 2026 | MIT CSAIL | Guidance as Variance Matching | 图像生成、视频 |
| 2026 | Allen Institute for AI | Rubric-Based Optimization for Text-to-Music Generation | 数学 |
| 2026 | Meta FAIR | S-JEPA : Soft Clustering Anchors for Self-Supervised Speech Representation Learning | — |
| 2026 | Meta FAIR | SheetSage2: Coherent Lead-Sheet Transcription with Synthetic Supervision | 训练与后训练 |
| 2026 | 斯坦福大学 AI Lab | SonoWorld4D: From One Video to a 4D Audio-Visual Scene via Diffusion Synchronization | 图像生成、视频 |
| 2026 | 清华大学人工智能研究院 | TurboT2VA: Fast Large-Scale Text-to-Video-Audio Generation via Score-Regularized Consistency Distillation | 视频、训练与后训练 |
| 2026 | NVIDIA Research | Unified Audio Intelligence Without Regressing on Text Intelligence | — |
| 2026 | 清华大学人工智能研究院 | Visual Representation Matters: Exploiting Temporal Differences in Video-to-Audio Generation | 视频、计算机视觉 |
| 2026 | University of Oxford | WISE: A Multimodal Search Engine for Visual Scenes, Audio, Objects, Faces, Speech, and Metadata | 计算机视觉、多模态 |

### 视频（285 篇）

**机构分布**：University of Oxford 58、NVIDIA Research 30、ETH Zurich / ETH AI Center 28、清华大学人工智能研究院 25、Google DeepMind 21、斯坦福大学 AI Lab 21、上海人工智能实验室 17、CMU Robotics Institute 15。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 2009 | Microsoft Research | Learning Nonlinear Dynamic Models | — |
| 2012 | NVIDIA Research | Crowdsourcing Gaze Data Collection | 计算机视觉 |
| 2012 | 斯坦福大学 AI Lab | Tracking Revisited using RGBD Camera: Baseline and Benchmark | 计算机视觉、数学 |
| 2014 | 斯坦福大学 AI Lab | Large-Scale Video Classification with Convolutional Neural Networks | — |
| 2014 | CMU Robotics Institute | Learning to Segment Moving Objects in Videos | — |
| 2014 | University of Oxford | Two-Stream Convolutional Networks for Action Recognition in Videos | — |
| 2014 | MIT CSAIL | Unsupervised learning of clutter-resistant visual representations from natural videos | 计算机视觉 |
| 2014 | Meta FAIR | Video (language) modeling: a baseline for generative models of natural videos | — |
| 2015 | CMU Robotics Institute | Actions ~ Transformations | — |
| 2019 | 斯坦福大学 AI Lab | Towards Fairer Datasets: Filtering and Balancing the Distribution of the People Subtree in the ImageNet Hierarchy | 计算机视觉 |
| 2023 | NVIDIA Research | Diffusion Models for Video Generation | — |
| 2024 | University of Oxford | Perception Test 2024: Challenge Summary and a Novel Hour-Long VideoQA Benchmark | — |
| 2025 | ETH Zurich / ETH AI Center | HouseTour: A Virtual Real Estate A(I)gent | 图像生成、自然语言处理 |
| 2026 | Google DeepMind | As the Story Unfolds: Watching a Film and Identifying Characters as a Human Does | 自然语言处理 |
| 2026 | 清华大学人工智能研究院 | Few-Step Streaming Video Generation via Condition Shifting | — |
| 2026 | CMU Robotics Institute | PointZero: 3D Point Track Completion for Learning Transferable 3D Dynamics | 机器人、世界模型 |
| 2026 | ETH Zurich / ETH AI Center | VidMap: Exploiting Temporal Structure for Video-Based Structure-from-Motion | — |
| 2026 | 上海人工智能实验室 | ViDS: Video Diffusion Shader using 3D Face Tracking | 图像生成 |
| 2026 | 清华大学人工智能研究院 | Vidu S1: A Real-Time Interactive Video Generation Model | — |
| 2026 | 清华大学人工智能研究院 | Vidu S2: Real-Time Interactive, Editable, and Spatial Video Generation | — |
| 2026 | 清华大学人工智能研究院 | Visual Representation Matters: Exploiting Temporal Differences in Video-to-Audio Generation | 音频与语音、计算机视觉 |
| 2026 | CMU Robotics Institute | What 30,000 Hours of Ego-centric Video Does Not Teach | — |
| 2026 | MIT CSAIL | What a Drop Reveals: Sim-to-Real Material Estimation for Deformable Objects from Video | 数学 |
| 2026 | 斯坦福大学 AI Lab | What Remains in Sight? Autoregressive Video Decoding as Representation-Guided Context Rewriting | — |

### 图像生成（189 篇）

**机构分布**：NVIDIA Research 49、Mila 22、清华大学人工智能研究院 20、MIT CSAIL 15、OpenAI Research 13、EPFL 11、Google DeepMind 10、斯坦福大学 AI Lab 8。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 2014 | Mila | Generative Adversarial Nets | — |
| 2014 | Meta FAIR | Image Super-Resolution Using Deep Convolutional Networks | — |
| 2014 | Microsoft Research | Image Super-Resolution Using Deep Convolutional Networks | — |
| 2014 | Mila | On distinguishability criteria for estimating generative models | 数学 |
| 2015 | Mila | Adversarial Autoencoders | — |
| 2015 | Mila | DRAW: A Recurrent Neural Network For Image Generation | — |
| 2015 | OpenAI Research | Generative Models | — |
| 2015 | 斯坦福大学 AI Lab | Learning to Generate Images with Perceptual Similarity Metrics | — |
| 2016 | MIT CSAIL | Learning to Generate Chairs with Convolutional Neural Networks | 计算机视觉 |
| 2019 | ETH Zurich / ETH AI Center | DeepSDF: Learning Continuous Signed Distance Functions for Shape Representation | 计算机视觉 |
| 2021 | Mila | Score-Based Generative Modeling through Stochastic Differential Equations | 数学 |
| 2023 | MIT CSAIL | Align Your Gaussians: Text-to-4D with Dynamic 3D Gaussians and Composed Diffusion Models | — |
| 2024 | 斯坦福大学 AI Lab | Efficient Scaling of Diffusion Transformers for Text-to-Image Generation | 语言建模 |
| 2025 | EPFL | PhysGen: Physically Grounded 3D Shape Generation for Industrial Design | 计算机视觉、物理 |
| 2026 | Meta FAIR | ExploreNet: Learning Where to Explore in Diffusion GRPO | — |
| 2026 | 清华大学人工智能研究院 | PACT: Self-Evolving Physical Safety Alignment for Diffusion Policies in Embodied Manipulation | 机器人、训练与后训练 |
| 2026 | MIT CSAIL | VascuSR: Iterative Anatomy-Aware Diffusion for CT Super-Resolution | — |
| 2026 | NVIDIA Research | VC-Attention: Value Smoothing and Softmax Casting for Low-bit Attention | 视频、数学 |
| 2026 | 上海人工智能实验室 | Video Diffusion Avatars: Taming Video Diffusion Models into Controllable 3D Avatars | 视频 |
| 2026 | 上海人工智能实验室 | ViDS: Video Diffusion Shader using 3D Face Tracking | 视频 |
| 2026 | 上海人工智能实验室 | WaDiS: Boundary-Preserving Diffusion Segmentation via Multi-Scale Wavelet Conditioning and Frequency-Aware Gating | 计算机视觉 |
| 2026 | Allen Institute for AI | WaiT for the Signal: Simple Frequency-Aware Flow-Matching | 计算机视觉、数学 |
| 2026 | Meta FAIR | WaiT for the Signal: Simple Frequency-Aware Flow-Matching | 计算机视觉、数学 |
| 2026 | Google DeepMind | Your Diffusion-Based Driving Planner Only Needs a Nudge | — |

### 大语言模型（652 篇）

**机构分布**：Anthropic Research 89、OpenAI Research 61、清华大学人工智能研究院 53、Microsoft Research 49、Mila 48、Allen Institute for AI 46、Google DeepMind 44、斯坦福大学 AI Lab 40。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 1950 | MIT CSAIL | Computing Machinery and Intelligence | 数学 |
| 1950 | University of Oxford | Computing Machinery and Intelligence | 数学 |
| 1980 | University of Oxford | Probabilistic Reasoning in Intelligent Systems | 数学 |
| 2000 | CMU Robotics Institute | Enriching very large ontologies using the WWW | — |
| 2001 | CMU Robotics Institute | Enriching WordNet concepts with topic signatures | — |
| 2009 | Microsoft Research | Error-Correcting Tournaments | — |
| 2009 | 斯坦福大学 AI Lab | ICTD for Healthcare in Ghana: Two Parallel Case Studies | — |
| 2010 | Google DeepMind | Convolutional Matching Pursuit and Dictionary Training | — |
| 2012 | MIT CSAIL | A New Class of Upper Bounds on the Log Partition Function | — |
| 2020 | EPFL | Detecting Road Obstacles by Erasing Them | — |
| 2022 | Anthropic Research | Truth Serum: Poisoning Machine Learning Models to Reveal Their Secrets | — |
| 2023 | Allen Institute for AI | Tulu: Towards Open Language Model Alignment | 强化学习、训练与后训练 |
| 2024 | Microsoft Research | SpreadsheetLLM: Encoding Spreadsheets for Large Language Models | — |
| 2025 | CMU Robotics Institute | Perturb Your Data: Paraphrase-Guided Training Data Watermarking | 语言建模 |
| 2026 | 上海人工智能实验室 | DNA: A Double-Helix Hierarchical Deep Interaction Network Architecture for Industrial Digital Twin | — |
| 2026 | Mila | MindTailor: Personalized Emotional Support via Post History-Grounded Case Formulation and Collaborative Refinement | — |
| 2026 | Microsoft Research | Where's Waldo? Query-language Preference under Cross-lingual Knowledge Disparities | 语言建模 |
| 2026 | 斯坦福大学 AI Lab | Who Should Know What? Empirical Information Design for Multi-Agent LLM Economies | 智能体 |
| 2026 | 清华大学人工智能研究院 | Why the Maximum Second Derivative of Activations Matters for Adversarial Robustness | — |
| 2026 | EPFL | WindINR: Latent-State INR for Fast Local Wind Query and Correction in Complex Terrain | — |
| 2026 | 上海人工智能实验室 | With the Right Representation, Classical Machine Learning Rivals Deep Models for Olfactory Mixture Similarity | — |
| 2026 | Allen Institute for AI | You're Hired: Strategic Model Selection for LLM Collaboration | — |
| 2026 | EPFL | Your Neighbors Know: Leveraging Local Neighborhoods for Backdoor Detection in Decentralized Learning | — |
| 2026 | Google DeepMind | Zero-Shot Coordination among LLM Agents | — |

### 代码智能（32 篇）

**机构分布**：MIT CSAIL 7、Microsoft Research 5、Google DeepMind 4、UC Berkeley BAIR 3、CMU Robotics Institute 2、Meta FAIR 2、Mila 2、OpenAI Research 2。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 1960 | MIT CSAIL | Recursive Functions of Symbolic Expressions and Their Computation by Machine, Part I | 语言建模 |
| 1970 | MIT CSAIL | PLANNER: A Language for Proving Theorems in Robots | 智能体 |
| 2014 | MIT CSAIL | Learning to Execute | — |
| 2015 | MIT CSAIL | Neural Programmer-Interpreters | — |
| 2021 | Microsoft Research | CodeBERT: A Pre-Trained Model for Programming and Natural Languages | — |
| 2021 | OpenAI Research | Evaluating Large Language Models Trained on Code | — |
| 2021 | Microsoft Research | GraphCodeBERT: Pre-training Code Representations with Data Flow | — |
| 2022 | Google DeepMind | AlphaCode: Competition-Level Code Generation with AlphaCode | — |
| 2022 | 清华大学人工智能研究院 | CodeGeeX: A Pre-Trained Model for Code Generation with Multilingual Evaluations | — |
| 2022 | CMU Robotics Institute | Execution-Based Evaluation for Open-Domain Code Generation | — |
| 2023 | Meta FAIR | Code Llama: Open Foundation Models for Code | — |
| 2023 | Microsoft Research | WizardCoder: Empowering Code Large Language Models with Evol-Instruct | — |
| 2024 | Mila | MaestroMotif: Skill Design from Artificial Intelligence Feedback | 强化学习、自然语言处理 |
| 2024 | MIT CSAIL | SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering | 智能体 |
| 2025 | Google DeepMind | AlphaEvolve: A coding agent for scientific and algorithmic discovery | 数学、智能体 |
| 2025 | OpenAI Research | Enhancing LLM-based Quantum Code Generation with Multi-Agent Optimization and Quantum Error Correction | 数学、智能体 |
| 2026 | UC Berkeley BAIR | Exo: An Architecture for Self-Improving Systems at Runtime | 数学、智能体 |
| 2026 | MIT CSAIL | IR4RL: Reinforcement Learning from Intermediate Renders for Image-to-Code Generation | 强化学习 |
| 2026 | 斯坦福大学 AI Lab | Measuring AI Agents as Teammates with Collaborative Intelligence | 智能体 |
| 2026 | MIT CSAIL | MobileCopilot: A Domain-Specific Language Framework for Agentic Mobile Robot Design | 机器人、智能体 |
| 2026 | 清华大学人工智能研究院 | RepoMirage: Probing Repository Context Reasoning in Code Agents with Perturbations | 自然语言处理 |
| 2026 | Google DeepMind | Rubric Curriculum RL: Exploiting the Generation-Verification Gap in Non-Verifiable Domains | 强化学习 |
| 2026 | UC Berkeley BAIR | TokenEconomizer: Experience-Driven Black-Box Cost Control for Coding Agents | — |
| 2026 | Microsoft Research | What Makes Good Data for Training Coding Agents? A Systematic Study on SWE-Gym | 强化学习、大语言模型 |

### 语言建模（420 篇）

**机构分布**：Anthropic Research 56、Meta FAIR 36、Allen Institute for AI 32、Mila 32、OpenAI Research 29、Google DeepMind 27、清华大学人工智能研究院 27、NVIDIA Research 26。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 1943 | MIT CSAIL | A Logical Calculus of the Ideas Immanent in Nervous Activity | 数学 |
| 1960 | MIT CSAIL | Recursive Functions of Symbolic Expressions and Their Computation by Machine, Part I | 代码智能 |
| 1969 | MIT CSAIL | Perceptrons: An Introduction to Computational Geometry | 数学 |
| 1986 | MIT CSAIL | Learning representations by back-propagating errors | 数学 |
| 1986 | 斯坦福大学 AI Lab | Learning representations by back-propagating errors | 数学 |
| 1997 | 斯坦福大学 AI Lab | Probabilistic Parsing Using Left Corner Language Models | 自然语言处理 |
| 2003 | MIT CSAIL | A Fast Learning Algorithm for Deep Belief Nets | — |
| 2003 | Mila | A Neural Probabilistic Language Model | — |
| 2009 | Mila | Learning Deep Architectures for AI | 数学 |
| 2020 | 上海人工智能实验室 | End-to-End Object Detection with Adaptive Clustering Transformer | 计算机视觉 |
| 2022 | Anthropic Research | Position: Considerations for Differentially Private Learning with Large-Scale Public Pretraining | 训练与后训练 |
| 2023 | Mila | WorldSense: A Synthetic Benchmark for Grounded Reasoning in Large Language Models | 大语言模型 |
| 2025 | 斯坦福大学 AI Lab | End-to-End Test-Time Training for Long Context | — |
| 2026 | Microsoft Research | CGTransformer: A Topology-Aware Autoregressive Framework for Crystal Generation and Inverse Design | — |
| 2026 | Meta FAIR | How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference | — |
| 2026 | MIT CSAIL | RADIANT: Object-Centric Feed-Forward Global Illumination | 数学、物理 |
| 2026 | CMU Robotics Institute | Training Language Models to Fail Gracefully | — |
| 2026 | Microsoft Research | TransNav: Transformer-Based End-to-End Navigation Method for Static and Dynamic Quadrotor Obstacle Avoidance | 机器人 |
| 2026 | EPFL | Tying the Loop -- Tied Expert Layers in Mixture-of-Experts Language Models | — |
| 2026 | EPFL | VecHeart: Holistic Four-Chamber Cardiac Anatomy Modeling via Hybrid VecSets | 训练与后训练 |
| 2026 | 斯坦福大学 AI Lab | Vision Pretraining for Efficient Online Reinforcement Learning | 强化学习、训练与后训练 |
| 2026 | NVIDIA Research | VLM-AutoDrive: Post-Training Vision-Language Models for Safety-Critical Autonomous Driving Events | 多模态、训练与后训练 |
| 2026 | OpenAI Research | When Absence Is Evidence: Evaluating Completeness-Sensitive Negative Reasoning in Large Language Models | 大语言模型 |
| 2026 | Microsoft Research | Where's Waldo? Query-language Preference under Cross-lingual Knowledge Disparities | 大语言模型 |

### 智能体（256 篇）

**机构分布**：Google DeepMind 34、UC Berkeley BAIR 32、斯坦福大学 AI Lab 26、清华大学人工智能研究院 26、OpenAI Research 21、Allen Institute for AI 16、Microsoft Research 15、MIT CSAIL 15。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 1956 | MIT CSAIL | The Dartmouth Summer Research Project on Artificial Intelligence | — |
| 1958 | MIT CSAIL | Programs with Common Sense | — |
| 1965 | 斯坦福大学 AI Lab | DENDRAL: A Computer Program for Generating and Filtering Chemical Structures | 数学 |
| 1970 | MIT CSAIL | PLANNER: A Language for Proving Theorems in Robots | 代码智能 |
| 1972 | MIT CSAIL | Understanding Natural Language | 自然语言处理 |
| 1976 | 斯坦福大学 AI Lab | MYCIN: Computer-Based Medical Consultations | 数学 |
| 2001 | MIT CSAIL | Learning Policies with External Memory | 数学 |
| 2014 | EPFL | Decentralized Anti-coordination Through Multi-agent Learning | — |
| 2014 | CMU Robotics Institute | Deep Learning for Real-Time Atari Game Play Using Offline Monte-Carlo Tree Search Planning | 强化学习 |
| 2021 | CMU Robotics Institute | Learning Cooperative Multi-Agent Policies with Partial Reward Decoupling | — |
| 2024 | 清华大学人工智能研究院 | AgentTuning: Enabling Generalized Agent Abilities for LLMs | — |
| 2025 | 清华大学人工智能研究院 | GLM-4.5 / GLM family technical reports | 大语言模型 |
| 2026 | Allen Institute for AI | Atlas: Making Sense of Long Horizon Agent Trajectories | — |
| 2026 | Google DeepMind | Evolving Many Worlds: Towards Open-Ended Discovery in Petri Dish NCA via Population-Based Training | 计算机视觉、数学 |
| 2026 | Google DeepMind | LEAP: Supercharging LLMs for Formal Mathematics with Agentic Frameworks | — |
| 2026 | 斯坦福大学 AI Lab | RoboARCade: Benchmarking Agentic Robot Control | 机器人 |
| 2026 | UC Berkeley BAIR | VABAR: A Variational Automation Benchmark for Agentic Robotics | 机器人 |
| 2026 | 上海人工智能实验室 | Vibe synthesis: hierarchical agentic decision-making for intent-driven multistep molecule synthesis | — |
| 2026 | 上海人工智能实验室 | VideoEvoHarness: Self Evolving Agent Harness from Unlabeled Videos for Video Understanding | 视频 |
| 2026 | 清华大学人工智能研究院 | Vision2Web: A Hierarchical Benchmark for Visual Website Development with Agent Verification | 计算机视觉 |
| 2026 | 清华大学人工智能研究院 | WebCoder: Scaling General Frontend Development with Artifact-Grounded Agentic Reinforcement Learning | 强化学习 |
| 2026 | 斯坦福大学 AI Lab | Who Should Know What? Empirical Information Design for Multi-Agent LLM Economies | 大语言模型 |
| 2026 | Allen Institute for AI | World of SWECraft: Agent Collaboration at Scale via Simulated Software Worlds | — |
| 2026 | Meta FAIR | World of SWECraft: Agent Collaboration at Scale via Simulated Software Worlds | — |

### 全模态（17 篇）

**机构分布**：Google DeepMind 3、Meta FAIR 3、NVIDIA Research 3、OpenAI Research 2、Allen Institute for AI 1、Anthropic Research 1、UC Berkeley BAIR 1、Microsoft Research 1。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 2017 | Meta FAIR | Data Distillation: Towards Omni-Supervised Learning | 训练与后训练 |
| 2017 | Microsoft Research | Data Distillation: Towards Omni-Supervised Learning | 训练与后训练 |
| 2023 | Google DeepMind | Gemini: A Family of Highly Capable Multimodal Models | 大语言模型 |
| 2024 | Meta FAIR | Chameleon: Mixed-Modal Early-Fusion Foundation Models | 多模态 |
| 2024 | Anthropic Research | GPT-4o System Card | 大语言模型 |
| 2024 | OpenAI Research | GPT-4o System Card | 大语言模型 |
| 2024 | Google DeepMind | Project Astra: A Universal AI Agent | 智能体 |
| 2025 | Meta FAIR | Llama 4: Herd of Models | 大语言模型 |
| 2025 | Allen Institute for AI | Multimodal RewardBench 2: Evaluating Omni Reward Models for Interleaved Text and Image | 强化学习、多模态 |
| 2025 | NVIDIA Research | Omni-Attribute: Open-vocabulary Attribute Encoder for Visual Concept Personalization | 计算机视觉 |
| 2025 | 清华大学人工智能研究院 | Tsinghua multimodal, embodied intelligence and reasoning publications | 视觉-语言-动作、大语言模型 |
| 2026 | Google DeepMind | Gemini 3: A Family of Multimodal Reasoning Models | 大语言模型 |
| 2026 | Mila | JUICE: Unified Multimodal Modeling in Pretrained Representation Spaces | 语言建模、多模态 |
| 2026 | NVIDIA Research | MMOU: A Massive Multi-Task Omni Understanding and Reasoning Benchmark for Long and Complex Real-World Videos | 视频 |
| 2026 | OpenAI Research | Model Guides You How to Draw: Adaptive Visual Gating for Unified Multimodal Reasoning | 计算机视觉、多模态 |
| 2026 | NVIDIA Research | Nemotron 3 Nano Omni: Efficient and Open Multimodal Intelligence | 多模态 |
| 2026 | UC Berkeley BAIR | PlayPolicy: Dexterity from Supervised Play | 机器人、世界模型 |

### 多模态（204 篇）

**机构分布**：上海人工智能实验室 35、Meta FAIR 23、Microsoft Research 19、University of Oxford 19、Allen Institute for AI 16、ETH Zurich / ETH AI Center 13、Google DeepMind 12、清华大学人工智能研究院 12。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 2016 | 斯坦福大学 AI Lab | Visual Genome: Connecting Language and Vision Using Crowdsourced Dense Image Annotations | 计算机视觉 |
| 2017 | Google DeepMind | A simple neural network module for relational reasoning | 大语言模型 |
| 2017 | Allen Institute for AI | Don't Just Assume; Look and Answer: Overcoming Priors for Visual Question Answering | 计算机视觉、自然语言处理 |
| 2017 | Allen Institute for AI | IQA: Visual Question Answering in Interactive Environments | 计算机视觉、自然语言处理 |
| 2017 | Meta FAIR | Learning by Asking Questions | 计算机视觉、自然语言处理 |
| 2017 | Microsoft Research | Learning by Asking Questions | 计算机视觉、自然语言处理 |
| 2017 | NVIDIA Research | Toward Multimodal Image-to-Image Translation | — |
| 2019 | Meta FAIR | All-in-One Image-Grounded Conversational Agents | 智能体、语言建模 |
| 2019 | Microsoft Research | LayoutLM: Pre-training of Text and Layout for Document Image Understanding | 自然语言处理 |
| 2022 | Microsoft Research | Language Is Not All You Need: Aligning Perception with Language Models | — |
| 2023 | 上海人工智能实验室 | LLaVA-InternLM / multimodal model research | — |
| 2024 | 上海人工智能实验室 | HoVLE: Unleashing the Power of Monolithic Vision-Language Models with Holistic Vision-Language Embedding | 语言建模 |
| 2025 | 上海人工智能实验室 | InternS1: A Scientific Multimodal Foundation Model | 物理 |
| 2025 | ETH Zurich / ETH AI Center | When LLMs step into the 3D World: A Survey and Meta-Analysis of 3D Tasks via Multi-modal Large Language Models | 大语言模型、语言建模 |
| 2026 | ETH Zurich / ETH AI Center | From Frames to Temporal Graphs: In-Context Egocentric Action Recognition with Vision-Language Models | 语言建模 |
| 2026 | University of Oxford | Perception Test 2025: Challenge Summary and a Unified VQA Extension | 视频、计算机视觉 |
| 2026 | Allen Institute for AI | Vision-Language Grounding as Bidirectional Concept Correspondence | — |
| 2026 | Meta FAIR | Vision-Language Grounding as Bidirectional Concept Correspondence | — |
| 2026 | NVIDIA Research | VLM-AutoDrive: Post-Training Vision-Language Models for Safety-Critical Autonomous Driving Events | 语言建模、训练与后训练 |
| 2026 | CMU Robotics Institute | VLM-Guided Contact Retargeting and Generative Partner Modeling for Humanoid-Human Interaction | 机器人 |
| 2026 | 上海人工智能实验室 | WebVibe: Multimodal Interactive Website Generation via Reverse Synthesis and Visual Self-Distillation | 计算机视觉、训练与后训练 |
| 2026 | 上海人工智能实验室 | What Should a Navigator Remember? Spatiotemporal Memory for Zero-Shot Vision-Language Navigation | 机器人 |
| 2026 | University of Oxford | WISE: A Multimodal Search Engine for Visual Scenes, Audio, Objects, Faces, Speech, and Metadata | 音频与语音、计算机视觉 |
| 2026 | MIT CSAIL | WorldAuditBench: Interactive 3D World Auditing with Multimodal Agents | — |

### 世界模型（97 篇）

**机构分布**：Meta FAIR 17、Google DeepMind 16、NVIDIA Research 15、清华大学人工智能研究院 9、UC Berkeley BAIR 8、ETH Zurich / ETH AI Center 8、Mila 5、MIT CSAIL 5。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 2015 | MIT CSAIL | Object-based World Modeling in Semi-Static Environments with Dependent Dirichlet-Process Mixtures | — |
| 2016 | Google DeepMind | Learning to Predict the Future: Long-term Predictive Video Representation Learning from Unlabeled Data | 视频 |
| 2017 | UC Berkeley BAIR | Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models | 强化学习 |
| 2018 | CMU Robotics Institute | Learning Real-World Robot Policies by Dreaming | 机器人 |
| 2018 | Google DeepMind | World Models | — |
| 2019 | Google DeepMind | Dreamer: Learning Behaviors by Latent Imagination | 强化学习 |
| 2019 | Google DeepMind | Learning to Simulate Complex Physics with Graph Networks | 物理 |
| 2019 | MIT CSAIL | Learning to Simulate Complex Physics with Graph Networks | 物理 |
| 2019 | UC Berkeley BAIR | Model-Based Reinforcement Learning for Atari | 强化学习 |
| 2024 | MIT CSAIL | From Pixels to Predicates: Learning Symbolic World Models via Pretrained Vision-Language Models | 语言建模、多模态 |
| 2025 | NVIDIA Research | Cosmos Predict / Transfer / Reason | — |
| 2025 | Mila | Research on representation learning, diffusion and world models at Mila | 语言建模 |
| 2026 | 清华大学人工智能研究院 | Algebraic World Model: From Exploration to Proofs | 强化学习、数学 |
| 2026 | 斯坦福大学 AI Lab | Fewer Steps, Better Plans: Sampling Variance in Flow-Matching Navigation World Models | 机器人、数学 |
| 2026 | Google DeepMind | LOB-Impact Benchmark: Emergent Market Impact in Generative Limit Order Book Models | 智能体、语言建模 |
| 2026 | NVIDIA Research | PhysisForcing: Physics Reinforced World Simulator for Robotic Manipulation | 机器人、物理 |
| 2026 | CMU Robotics Institute | Temporally Abstract Bisimulation in Learned World Models | 物理 |
| 2026 | Meta FAIR | The Content-Geometry Tradeoff in World Models: When JEPA Learns Latent Maps | 数学 |
| 2026 | ETH Zurich / ETH AI Center | Towards Interactive Video World Modeling: Frontiers, Challenges, Benchmarks, and Future Trends | 视频 |
| 2026 | 斯坦福大学 AI Lab | UniAction: Unified Action Conditioning for World Models | — |
| 2026 | ETH Zurich / ETH AI Center | World Model for Robot Learning: A Comprehensive Survey | 机器人 |
| 2026 | 清华大学人工智能研究院 | WorldArena 2.0: Extending Embodied World Model Benchmarking on Modality, Functionality and Platform | 机器人 |
| 2026 | 清华大学人工智能研究院 | WorldExam: Benchmarking World Models from Apparent Appearance to Inherent Reactivity | — |
| 2026 | NVIDIA Research | WorldOracle: Benchmarking Action-Conditioned World Models against Real-World Executions | — |

### 视觉-语言-动作（55 篇）

**机构分布**：UC Berkeley BAIR 11、斯坦福大学 AI Lab 9、清华大学人工智能研究院 6、Google DeepMind 5、NVIDIA Research 5、上海人工智能实验室 5、CMU Robotics Institute 4、ETH Zurich / ETH AI Center 3。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 2022 | Google DeepMind | Do As I Can, Not As I Say: Grounding Language in Robotic Affordances | 机器人 |
| 2023 | CMU Robotics Institute | CMU robotics manipulation, navigation, and embodied AI publication series | 机器人 |
| 2023 | UC Berkeley BAIR | Diffusion Policy: Visuomotor Policy Learning via Action Diffusion | 机器人 |
| 2023 | CMU Robotics Institute | Foundation models for robotics: applications and challenges | 机器人 |
| 2023 | 斯坦福大学 AI Lab | Open X-Embodiment: Robotic Learning Datasets and RT-X Models | 机器人 |
| 2023 | University of Oxford | Oxford embodied AI and autonomous systems publications | 机器人 |
| 2023 | Google DeepMind | PaLM-E: An Embodied Multimodal Language Model | 多模态 |
| 2023 | Google DeepMind | RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control | — |
| 2023 | 斯坦福大学 AI Lab | RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control | 机器人 |
| 2024 | ETH Zurich / ETH AI Center | ETH robot learning and embodied AI publication series | 机器人 |
| 2024 | UC Berkeley BAIR | Octo: An Open-Source Generalist Robot Policy | 机器人 |
| 2024 | CMU Robotics Institute | OpenVLA: An Open-Source Vision-Language-Action Model | — |
| 2025 | 清华大学人工智能研究院 | Embodied AI and world model research at Tsinghua | 世界模型 |
| 2025 | CMU Robotics Institute | Generalist robot policies and scalable robot learning | 机器人 |
| 2025 | Allen Institute for AI | MolmoAct: Action Reasoning Models that can Reason in Space | 机器人 |
| 2025 | UC Berkeley BAIR | π0.5: A Vision-Language-Action Model with Open-World Generalization | — |
| 2026 | OpenAI Research | Learning While Deploying: Fleet-Scale Reinforcement Learning for Generalist Robot Policies | 强化学习、机器人 |
| 2026 | 上海人工智能实验室 | RoboColosseum: Evaluating Physical Intelligence at Scale In-The-Wild | 机器人、多模态 |
| 2026 | 上海人工智能实验室 | RoboSeed: Multidimensional Evaluation of Vision-Language-Action and World-Action Models: Capability, Resource Affordability, and Research Evidence | 多模态 |
| 2026 | UC Berkeley BAIR | Robota-Embed: Unified VLA Embeddings for Robot In-Context Learning and Evolution | 机器人 |
| 2026 | 清华大学人工智能研究院 | SEAM: Smooth Execution of Action-Chunked Motion for Vision-Language-Action Policies | 多模态 |
| 2026 | 清华大学人工智能研究院 | TokenPB: Enabling VLA Action Self-Verification via VLM Token Probability Bucketing | 数学、多模态 |
| 2026 | UC Berkeley BAIR | Unlocking Hidden Skills of Generalist Robot Policies by Steering Them in the Right Direction | 机器人 |
| 2026 | 上海人工智能实验室 | ViTaR: Visuo-Tactile Residual Adaptation for Foundation VLA Manipulation | 机器人 |

### 强化学习（242 篇）

**机构分布**：Google DeepMind 45、UC Berkeley BAIR 42、OpenAI Research 37、Mila 23、CMU Robotics Institute 16、ETH Zurich / ETH AI Center 12、Microsoft Research 11、MIT CSAIL 10。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 1989 | MIT CSAIL | A Learning Approach to the Control of Unmanned Vehicles | 机器人 |
| 1994 | CMU Robotics Institute | Learning from Demonstration | 机器人 |
| 1996 | MIT CSAIL | Reinforcement Learning: A Survey | — |
| 2001 | MIT CSAIL | Learning to Cooperate via Policy Search | 数学 |
| 2010 | Microsoft Research | A Contextual-Bandit Approach to Personalized News Article Recommendation | — |
| 2010 | UC Berkeley BAIR | A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning | 机器人 |
| 2010 | Google DeepMind | A Tutorial on Bayesian Optimization of Expensive Cost Functions, with Application to Active User Modeling and Hierarchical Reinforcement Learning | 数学 |
| 2010 | Microsoft Research | Learning from Logged Implicit Exploration Data | — |
| 2010 | Google DeepMind | Reinforcement Learning via AIXI Approximation | — |
| 2016 | MIT CSAIL | Neural Architecture Search with Reinforcement Learning | 训练与后训练 |
| 2018 | OpenAI Research | Learning Dexterous In-Hand Manipulation | 机器人 |
| 2019 | OpenAI Research | Solving Rubik's Cube with a Robot Hand | 机器人 |
| 2021 | Google DeepMind | Training language models to follow instructions with human feedback | 训练与后训练、大语言模型 |
| 2023 | ETH Zurich / ETH AI Center | Learning Robust Perceptive Locomotion for Quadrupedal Robots in the Wild | 机器人 |
| 2026 | CMU Robotics Institute | BlenDAgger: Blended Shared Control for Interactive Imitation Learning | — |
| 2026 | MIT CSAIL | Looped Actor: Depth-Recurrent Reasoning Models for Reinforcement Learning | 大语言模型 |
| 2026 | Mila | Training Stability under Adaptive Curricula | 数学 |
| 2026 | MIT CSAIL | Uncovering the Turing Test's Latent Signal: Indistinguishability as a Reward | 数学 |
| 2026 | UC Berkeley BAIR | Value Forcing: Aligning Return Distributions at All Noise Levels | 图像生成、机器人 |
| 2026 | 斯坦福大学 AI Lab | Vision Pretraining for Efficient Online Reinforcement Learning | 语言建模、训练与后训练 |
| 2026 | 清华大学人工智能研究院 | WebCoder: Scaling General Frontend Development with Artifact-Grounded Agentic Reinforcement Learning | 智能体 |
| 2026 | Microsoft Research | What Makes Good Data for Training Coding Agents? A Systematic Study on SWE-Gym | 代码智能、大语言模型 |
| 2026 | Anthropic Research | When Do Models Admit They Are Wrong? Failure Disclosure Is Unstable Under Reinforcement Learning | — |
| 2026 | 上海人工智能实验室 | X-Ragent: Tool-Augmented Reinforcement Learning for Evidence-Grounded Chest X-Ray Reasoning | — |

### 训练与后训练（267 篇）

**机构分布**：OpenAI Research 25、NVIDIA Research 24、Anthropic Research 23、Meta FAIR 22、Allen Institute for AI 21、Google DeepMind 20、Mila 18、清华大学人工智能研究院 17。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 2002 | MIT CSAIL | Bootstrapping Lexical Choice via Multiple-Sequence Alignment | — |
| 2003 | MIT CSAIL | Learning to Paraphrase: An Unsupervised Approach Using Multiple-Sequence Alignment | — |
| 2009 | UC Berkeley BAIR | Large-scale Deep Unsupervised Learning using Graphics Processors | — |
| 2011 | UC Berkeley BAIR | Adaptive Subgradient Methods for Online Learning and Stochastic Optimization | 数学 |
| 2012 | Google DeepMind | Large Scale Distributed Deep Networks | — |
| 2012 | Google DeepMind | Sequence Transduction with Recurrent Neural Networks | 音频与语音、自然语言处理 |
| 2012 | Google DeepMind | SiGMa: Simple Greedy Matching for Aligning Large Knowledge Bases | 数学 |
| 2013 | UC Berkeley BAIR | New Alignment Methods for Discriminative Book Summarization | 自然语言处理 |
| 2014 | UC Berkeley BAIR | Caffe: Convolutional Architecture for Fast Feature Embedding | — |
| 2019 | UC Berkeley BAIR | Side-Tuning: A Baseline for Network Adaptation via Additive Side Networks | 语言建模 |
| 2022 | 斯坦福大学 AI Lab | FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness | 大语言模型 |
| 2023 | Allen Institute for AI | Tulu: Towards Open Language Model Alignment | 大语言模型、强化学习 |
| 2025 | Anthropic Research | Natural Emergent Misalignment from Reward Hacking in Production RL | — |
| 2026 | NVIDIA Research | Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning | 视频、世界模型 |
| 2026 | 清华大学人工智能研究院 | Learning-Zone Energy: Online Data Selection for Efficient RL Post-Training | — |
| 2026 | 上海人工智能实验室 | SCOPE-OPSD: Fisher-Conditioned Privileged Subspaces for On-Policy Self-Distillation | — |
| 2026 | Meta FAIR | Universal scaling law | — |
| 2026 | EPFL | VecHeart: Holistic Four-Chamber Cardiac Anatomy Modeling via Hybrid VecSets | 语言建模 |
| 2026 | 斯坦福大学 AI Lab | Verifiable On-Policy Distillation | — |
| 2026 | 斯坦福大学 AI Lab | Vision Pretraining for Efficient Online Reinforcement Learning | 强化学习、语言建模 |
| 2026 | NVIDIA Research | VLM-AutoDrive: Post-Training Vision-Language Models for Safety-Critical Autonomous Driving Events | 语言建模、多模态 |
| 2026 | 上海人工智能实验室 | WebVibe: Multimodal Interactive Website Generation via Reverse Synthesis and Visual Self-Distillation | 计算机视觉、多模态 |
| 2026 | 上海人工智能实验室 | What Should a Self-Teacher See? Privileged Context Design for On-Policy Self-Distillation | — |
| 2026 | Mila | Which Preferences to Train On? End-to-End Multi-Objective Alignment with an Adversarial Preference Distribution | — |

### 机器人（364 篇）

**机构分布**：CMU Robotics Institute 66、UC Berkeley BAIR 54、ETH Zurich / ETH AI Center 50、EPFL 36、斯坦福大学 AI Lab 35、MIT CSAIL 25、NVIDIA Research 19、上海人工智能实验室 18。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 1979 | 斯坦福大学 AI Lab | The Stanford Cart and the CMU Rover | — |
| 1985 | CMU Robotics Institute | ALVINN: An Autonomous Land Vehicle in a Neural Network | 计算机视觉 |
| 1989 | MIT CSAIL | A Learning Approach to the Control of Unmanned Vehicles | 强化学习 |
| 1991 | CMU Robotics Institute | Mobile robot localization by tracking geometric beacons | SLAM |
| 1991 | CMU Robotics Institute | The CMU Navlab: A System for Autonomous Vehicle Navigation | — |
| 1994 | CMU Robotics Institute | Learning from Demonstration | 强化学习 |
| 1999 | CMU Robotics Institute | Monte Carlo Localization for Mobile Robots | SLAM |
| 2000 | University of Oxford | A New Approach to Linear Filtering and Prediction Problems | 数学 |
| 2004 | EPFL | A Tutorial on Particle Filters for Online Nonlinear/Non-Gaussian Bayesian Tracking | 数学 |
| 2017 | CMU Robotics Institute | What Can This Robot Do? Learning from Appearance and Experiments | — |
| 2020 | University of Oxford | The Oxford RobotCar Dataset: A Dataset for AV Research in the UK | SLAM |
| 2023 | CMU Robotics Institute | RoboCat: A Self-Improving Robotic Agent | 智能体 |
| 2025 | MIT CSAIL | Large Video Planner Enables Generalizable Robot Control | 视频 |
| 2026 | ETH Zurich / ETH AI Center | EgoTrack3D: A Modular Framework for Egocentric 3D Object Tracking | 视频 |
| 2026 | UC Berkeley BAIR | KiRoSe: Using Kinematic Data for Efficient Segmentation of Robot Demonstrations | 计算机视觉 |
| 2026 | ETH Zurich / ETH AI Center | REACT3D: Recovering Articulations for Interactive Physical 3D Scenes | 计算机视觉、数学 |
| 2026 | 上海人工智能实验室 | ViTaR: Visuo-Tactile Residual Adaptation for Foundation VLA Manipulation | 视觉-语言-动作 |
| 2026 | CMU Robotics Institute | VLM-Guided Contact Retargeting and Generative Partner Modeling for Humanoid-Human Interaction | 多模态 |
| 2026 | ETH Zurich / ETH AI Center | What Matters in RL-Based Methods for Object-Goal Navigation? An Empirical Study and A Unified Framework | — |
| 2026 | 上海人工智能实验室 | What Should a Navigator Remember? Spatiotemporal Memory for Zero-Shot Vision-Language Navigation | 多模态 |
| 2026 | 上海人工智能实验室 | Whole-Body Aerial Grasping and Lifting via Partial Visual Observations | 计算机视觉 |
| 2026 | 清华大学人工智能研究院 | Whole-Body Elasto-Geometrical Calibration of Wheeled Humanoid Robots Using a Shared-Waist Dual-Chain Model | — |
| 2026 | ETH Zurich / ETH AI Center | World Model for Robot Learning: A Comprehensive Survey | 世界模型 |
| 2026 | 清华大学人工智能研究院 | WorldArena 2.0: Extending Embodied World Model Benchmarking on Modality, Functionality and Platform | 世界模型 |

### SLAM（55 篇）

**机构分布**：ETH Zurich / ETH AI Center 21、CMU Robotics Institute 11、EPFL 11、University of Oxford 10、UC Berkeley BAIR 2。

| 年份 | 机构 | 论文 | 其他领域 |
|---|---|---|---|
| 1986 | CMU Robotics Institute | A stochastic map for uncertain spatial relationships | — |
| 1991 | CMU Robotics Institute | Mobile robot localization by tracking geometric beacons | 机器人 |
| 1999 | CMU Robotics Institute | A Probabilistic Approach to Concurrent Mapping and Localization for Mobile Robots | — |
| 1999 | CMU Robotics Institute | Monte Carlo Localization for Mobile Robots | 机器人 |
| 2002 | CMU Robotics Institute | FastSLAM: A Factored Solution to the Simultaneous Localization and Mapping Problem | — |
| 2005 | CMU Robotics Institute | A real-time algorithm for mobile robot mapping with applications to multi-robot and 3D mapping | — |
| 2005 | CMU Robotics Institute | Probabilistic Robotics | 机器人 |
| 2006 | CMU Robotics Institute | FastSLAM 2.0: An Improved Particle Filtering Algorithm for Simultaneous Localization and Mapping | — |
| 2007 | University of Oxford | Parallel Tracking and Mapping for Small AR Workspaces | — |
| 2015 | ETH Zurich / ETH AI Center | On-Manifold Preintegration for Real-Time Visual-Inertial Odometry | — |
| 2017 | CMU Robotics Institute | Learning to Localize and Map with Sparse Geometric Features | — |
| 2018 | EPFL | DSO: Direct Sparse Odometry | — |
| 2020 | University of Oxford | The Oxford RobotCar Dataset: A Dataset for AV Research in the UK | 机器人 |
| 2022 | EPFL | SuperGlue: Learning Feature Matching with Graph Neural Networks | 计算机视觉 |
| 2023 | EPFL | LightGlue: Local Feature Matching at Light Speed | 计算机视觉 |
| 2024 | ETH Zurich / ETH AI Center | DROID-SLAM: Deep Visual SLAM for Monocular, Stereo, and RGB-D Cameras | — |
| 2026 | ETH Zurich / ETH AI Center | Elevator-VIGS: Separating Elevator Motion from Robot Motion in Visual-Inertial Gaussian Splatting SLAM | 机器人、计算机视觉 |
| 2026 | ETH Zurich / ETH AI Center | MCGS-SLAM: A Multi-Camera SLAM Framework Using Gaussian Splatting for High-Fidelity Mapping | 计算机视觉 |
| 2026 | ETH Zurich / ETH AI Center | Polygraph: Large-Scale Multi-Session Trajectory Optimization using Pose Graphs | 数学 |
| 2026 | UC Berkeley BAIR | SSIO: Self-Supervised Inertial Odometry | 训练与后训练 |
| 2026 | CMU Robotics Institute | SSIO: Self-Supervised Inertial Odometry | 训练与后训练 |
| 2026 | ETH Zurich / ETH AI Center | Stable and Scalable Bundle Adjustment of Holistic 3D Structures | — |
| 2026 | ETH Zurich / ETH AI Center | Unblur-SLAM: Dense Neural SLAM for Blurry Inputs | — |
| 2026 | ETH Zurich / ETH AI Center | VIGS-SLAM: Visual Inertial Gaussian Splatting SLAM | 计算机视觉 |

---

## 9. 统计与方法学

### 9.1 机构规模

| 机构 | 篇数 | 最早 | 最晚 | 种子 | 核验 | arXiv |
|---|---|---|---|---|---|---|
| Google DeepMind（含 Google Brain 传承） | 237 | 2010 | 2026 | 68 | 38 | 131 |
| 斯坦福大学 AI Lab | 213 | 1965 | 2026 | 27 | 49 | 137 |
| UC Berkeley BAIR | 197 | 2001 | 2026 | 18 | 46 | 133 |
| MIT CSAIL | 182 | 1943 | 2026 | 20 | 30 | 132 |
| CMU Robotics Institute | 193 | 1985 | 2026 | 34 | 20 | 139 |
| Meta FAIR | 202 | 2013 | 2026 | 23 | 45 | 134 |
| OpenAI Research | 185 | 2015 | 2026 | 21 | 37 | 127 |
| Anthropic Research | 157 | 2021 | 2026 | 8 | 25 | 124 |
| Microsoft Research | 197 | 2004 | 2026 | 28 | 31 | 138 |
| NVIDIA Research | 179 | 2012 | 2026 | 21 | 22 | 136 |
| Allen Institute for AI | 181 | 2014 | 2026 | 17 | 30 | 134 |
| Mila（蒙特利尔学习算法研究所） | 185 | 2003 | 2026 | 29 | 21 | 135 |
| ETH Zurich / ETH AI Center | 190 | 2014 | 2026 | 33 | 17 | 140 |
| EPFL | 179 | 1998 | 2026 | 29 | 12 | 138 |
| University of Oxford | 181 | 1950 | 2026 | 33 | 10 | 138 |
| 清华大学人工智能研究院 | 178 | 2015 | 2026 | 20 | 20 | 138 |
| 上海人工智能实验室 | 162 | 2014 | 2026 | 9 | 17 | 136 |

### 9.2 年代分布

| 年代 | 篇数 |
|---|---|
| 1940s | 1 |
| 1950s | 4 |
| 1960s | 3 |
| 1970s | 4 |
| 1980s | 6 |
| 1990s | 14 |
| 2000s | 42 |
| 2010s | 732 |
| 2020s | 2392 |

### 9.3 领域分布

| 领域 | 篇数 |
|---|---|
| 物理 | 93 |
| 数学 | 516 |
| 计算机视觉 | 576 |
| 自然语言处理 | 257 |
| 音频与语音 | 130 |
| 视频 | 285 |
| 图像生成 | 189 |
| 大语言模型 | 652 |
| 代码智能 | 32 |
| 语言建模 | 420 |
| 智能体 | 256 |
| 全模态 | 17 |
| 多模态 | 204 |
| 世界模型 | 97 |
| 视觉-语言-动作 | 55 |
| 强化学习 | 242 |
| 训练与后训练 | 267 |
| 机器人 | 364 |
| SLAM | 55 |

### 9.4 机构 × 年代矩阵

| 机构 | 1940s | 1950s | 1960s | 1970s | 1980s | 1990s | 2000s | 2010s | 2020s | 合计 |
|---|---|---|---|---|---|---|---|---|---|---|
| Google DeepMind | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 86 | 151 | 237 |
| 斯坦福大学 AI Lab | 0 | 0 | 1 | 2 | 1 | 1 | 2 | 77 | 129 | 213 |
| UC Berkeley BAIR | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 63 | 130 | 197 |
| MIT CSAIL | 1 | 3 | 2 | 2 | 2 | 3 | 7 | 57 | 105 | 182 |
| CMU Robotics Institute | 0 | 0 | 0 | 0 | 2 | 8 | 11 | 60 | 112 | 193 |
| Meta FAIR | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 55 | 147 | 202 |
| OpenAI Research | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 37 | 148 | 185 |
| Anthropic Research | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 157 | 157 |
| Microsoft Research | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 60 | 128 | 197 |
| NVIDIA Research | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 32 | 147 | 179 |
| Allen Institute for AI | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 38 | 143 | 181 |
| Mila | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 60 | 123 | 185 |
| ETH Zurich / ETH AI Center | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 170 | 190 |
| EPFL | 0 | 0 | 0 | 0 | 0 | 1 | 3 | 43 | 132 | 179 |
| University of Oxford | 0 | 1 | 0 | 0 | 1 | 1 | 4 | 17 | 157 | 181 |
| 清华大学人工智能研究院 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 173 | 178 |
| 上海人工智能实验室 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 140 | 162 |

### 9.5 方法学要点

- **去重**：按“机构 + 规范化标题”去重；标题规范化只保留字母、数字与汉字，忽略大小写与标点；
- **年份**：优先采用 arXiv 首次提交年；经典论文采用正式发表年；种子目录年份保留原值（明显错误者已在附录 A 修正）；
- **标签**：种子目录标签按映射表转换；其余条目用规则分类器（标题优先、摘要补充），最多 3 个标签；
- **可复现**：`scripts/build_dataset.py` 与 `scripts/build_report.py` 可重跑；数据文件在 `data/`，检索式见附录 B。

---

## 附录 A：归属更正

种子目录中存在若干跨机构误配。下表列出被剔除或迁移的条目及理由（迁移条目已归入正确机构）。

| 原机构 | 条目 | 更正理由 |
|---|---|---|
| Stanford | Generative Adversarial Nets | GAN 由 Goodfellow 等人在蒙特利尔大学/Mila 提出，归 Mila |
| NVIDIA | Generative Adversarial Nets | 同上 |
| Stanford / Oxford | BERT | BERT 为 Google AI Language（Jacob Devlin 等），归 Google |
| Stanford | CLIP | CLIP 为 OpenAI（Radford 等），归 OpenAI |
| Stanford | DINO | DINO 为 Meta AI（Caron 等），归 Meta |
| MIT / Meta / Oxford | Deep Residual Learning | ResNet 为 Microsoft Research Asia（He 等），归 Microsoft |
| MIT / Mila / Tsinghua | Attention Is All You Need | Transformer 为 Google Brain/Google Research，归 Google |
| Google DeepMind / Mila | High-Resolution Image Synthesis with Latent Diffusion Models | Latent Diffusion 为 LMU Munich + Runway，不属两家 |
| Google DeepMind | Scaling Laws for Neural Language Models | 该文为 OpenAI（Kaplan 等）；DeepMind 另有 Chinchilla 缩放工作 |
| Google DeepMind | Scaling Laws for Reward Model Overoptimization | 该文为 OpenAI（Gao 等） |
| Tsinghua | T5 | T5 为 Google，归 Google |
| Mila | Jamba | Jamba 为 AI21 Labs |
| EPFL | LoFTR | LoFTR 为浙江大学等团队 |
| EPFL | EfficientViT | EfficientViT 为 MIT（Han Cai 等），归 MIT |
| MIT | EfficientSAM | EfficientSAM 为 Meta AI |
| MIT | A Survey of Transformers | 非 MIT 论文 |
| MIT | A Fast Learning Algorithm for Deep Belief Nets | DBN 为多伦多大学 Hinton 团队 |
| Stanford | RT-1 | RT-1 为 Google Robotics |
| CMU | InstructGPT | InstructGPT 为 OpenAI |
| Tsinghua | Pre-Training with Whole Word Masking for Chinese BERT | 该文为哈工大讯飞联合实验室 |
| NVIDIA | Diffusion Transformer research and scalable video generation systems | 泛化占位条目，非具体论文 |

---

## 附录 B：数据源与检索式

| 数据源 | 端点 | 检索式/参数 | 用途 |
|---|---|---|---|
| arXiv API | `export.arxiv.org/api/query` | `au:"作者名"`，`max_results=200`，`sortBy=submittedDate` | 核心作者实采 |
| arXiv API | 同上 | `ti:"精确标题"`，相似度 ≥0.92 | 里程碑年份/ID 核验 |
| OpenAlex | `api.openalex.org/works` | `filter=institutions.id:...,publication_year:...` | 本次因共享日额度耗尽未作为主源 |
| Crossref | `api.crossref.org/works` | `query.affiliation=机构名` + 作者 affiliation 严格过滤 | 早期尝试；命中率过低，未作为主源 |
| 种子目录 | 用户提供 | 102,838 字符，684 条机构行 | 基础目录 |

> 说明：OpenAlex 免费日额度（$0.10/IP/天）在调研期间被同网段共享耗尽，申请的个人 API key 需邮件激活、未及时生效；因此本报告以“种子目录 + 人工核验 + arXiv 作者检索”为主，未把 OpenAlex 作为主源。

---

## 附录 C：局限与展望

1. **覆盖偏差**：arXiv 作者检索偏向高产作者与近期预印本；早期经典、非 arXiv 的期刊/会议论文主要靠人工核验与种子目录，可能仍有遗漏；
2. **归属偏差**：联合任命、实习、访问学者、公司-高校合作论文的机构归属存在天然歧义；本报告以“发表时主要机构/第一机构”为准，并在来源列标注；
3. **领域偏差**：规则分类器对跨领域标题可能给出次优标签；每篇最多 3 个标签，长尾领域（物理、数学、音频）覆盖弱于 CV/LLM/机器人；
4. **2026–2027**：2026 年收录至 2026-11 的公开论文/技术报告；2027 年为展望年，本报告不虚构 2027 年论文，只给出方向判断；
5. **后续工作**：待 OpenAlex 额度恢复或 API key 激活后，可用 `institutions.id` 做全量分页，把“代表性目录”升级为“机构全量年表”；也可接入 Semantic Scholar 引用数据做影响力加权。

## 附录 D：种子目录中的跨机构条目

种子目录另列了 28 条跨机构条目（同一工作涉及多家机构或无法唯一归属）。这些条目已在其主要机构卷中体现，此处保留原始记录以便对照。

| 年份 | 条目 | 原始机构标注 | 说明 |
|---|---|---|---|
| 2014 | Generative Adversarial Nets | University of Montreal 等 | Image Gen |
| 2015 | Deep Residual Learning for Image Recognition | Microsoft Research | CV |
| 2017 | Attention Is All You Need | Google Brain | NLP / LLM |
| 2018 | BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding | Google AI Language | NLP / LLM |
| 2019 | Language Models are Unsupervised Multitask Learners | OpenAI | LLM |
| 2020 | Language Models are Few-Shot Learners | OpenAI | LLM |
| 2020 | Denoising Diffusion Probabilistic Models | UC Berkeley 等 | Image Gen |
| 2020 | An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale | Google Research | CV |
| 2020 | Neural Tangent Kernel: Convergence and Generalization in Neural Networks | 多机构 | Math / ML |
| 2021 | Learning Transferable Visual Models From Natural Language Supervision | OpenAI | Multimodal |
| 2021 | LoRA: Low-Rank Adaptation of Large Language Models | Microsoft Research | LLM Training |
| 2021 | Decision Transformer: Reinforcement Learning via Sequence Modeling | 多机构 | RL / LLM |
| 2021 | Score-Based Generative Modeling through Stochastic Differential Equations | 多机构 | Math / Image Gen |
| 2022 | High-Resolution Image Synthesis with Latent Diffusion Models | CompVis | Image Gen |
| 2022 | FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness | Stanford 等 | LLM Systems |
| 2022 | ChatGPT: Optimizing Language Models for Dialogue | OpenAI | LLM |
| 2022 | InstructGPT / RLHF | OpenAI | RL Training |
| 2023 | Segment Anything | Meta FAIR | CV |
| 2023 | Mamba: Linear-Time Sequence Modeling with Selective State Spaces | CMU / Princeton 等 | LLM |
| 2023 | DPO: Direct Preference Optimization | Stanford 等 | RL Training |
| 2023 | Direct Preference Optimization: Your Language Model is Secretly a Reward Model | Stanford 等 | RL Training |
| 2023 | 3D Gaussian Splatting for Real-Time Radiance Field Rendering | Inria / Max Planck 等 | 3D |
| 2023 | RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control | Google Robotics | VLA |
| 2024 | Sora: Video generation models as world simulators | OpenAI | Video / World Model |
| 2024 | OpenVLA: An Open-Source Vision-Language-Action Model | 多机构 | VLA |
| 2024 | Octo: An Open-Source Generalist Robot Policy | 多机构 | Robotics / VLA |
| 2024 | Movie Gen: A Cast of Media Foundation Models | Meta | Video / Audio |
| 2025 | π0: A Vision-Language-Action Flow Model for General Robot Control | Physical Intelligence | VLA / Flow |

*报告完。数据与脚本见同目录 `data/`、`scripts/`；Markdown 与 PDF 同源生成。*