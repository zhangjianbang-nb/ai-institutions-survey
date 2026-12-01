# -*- coding: utf-8 -*-
"""Narrative content for the survey report."""

PREHISTORY = [
(1843,"Notes on the Analytical Engine","Ada Lovelace","提出“通用符号运算”设想，被视为程序与计算思维的先声。"),
(1854,"An Investigation of the Laws of Thought","George Boole","布尔代数，把逻辑推理化为代数运算。"),
(1879,"Begriffsschrift","Gottlob Frege","谓词逻辑与形式化推理体系。"),
(1900,"Hilbert's 23 Problems","David Hilbert","以公理化与判定问题为 20 世纪数学与计算设下议程。"),
(1931,"Über formal unentscheidbare Sätze","Kurt Gödel","不完备性定理，划定形式系统的边界。"),
(1936,"On Computable Numbers, with an Application to the Entscheidungsproblem","Alan Turing","图灵机模型，计算与可判定性的数学基础。"),
(1943,"A Logical Calculus of the Ideas Immanent in Nervous Activity","Warren McCulloch & Walter Pitts","形式化神经元，连接主义起点。"),
(1943,"The Nature of Explanation","Kenneth Craik","提出心智的“内部模型”假说，世界模型的哲学前身。"),
(1945,"As We May Think","Vannevar Bush","Memex 与信息检索愿景。"),
(1948,"A Mathematical Theory of Communication","Claude Shannon","信息论，熵与编码。"),
(1948,"Cybernetics: Or Control and Communication in the Animal and the Machine","Norbert Wiener","控制论，反馈与自组织系统。"),
(1949,"The Organization of Behavior","Donald Hebb","赫布学习规则，突触可塑性的神经心理学表述。"),
(1950,"Computing Machinery and Intelligence","Alan Turing","图灵测试，机器智能的操作性判据。"),
]

ERAS = [
("1950–1989","符号主义、专家系统与连接主义的第一次浪潮",[
 "1956 达特茅斯会议确立“人工智能”学科名称；1958 LISP 与通用问题求解器；1965 DENDRAL、1976 MYCIN 把专家知识工程化；1969《Perceptrons》揭示单层感知机局限；1980 卷积神经网络的 Neocognitron；1986 反向传播让多层网络可训练；1989 卷积网络在手写数字识别上落地。",
 "这条主线是“符号推理—知识工程—连接主义”的三段式：早期以逻辑与搜索为核心，中期以专家系统承载领域知识，后期以可学习的分布式表示重新抬头。今天的大模型仍同时继承这三条遗产：形式推理、知识注入、梯度学习。"]),
("1990–2011","统计学习、核方法与深度网络的前夜",[
 "1990 年代，统计学习取代手工规则：支持向量机（1995）、随机森林（2001）、条件随机场、LDA 主题模型（2003）成为主流；概率图模型与贝叶斯方法提供了统一语言。1998 LeNet 证明卷积网络可用于真实文档识别；2006 深度信念网络重启“深层”训练；2009 ImageNet 为数据驱动范式准备燃料；GPU 通用计算与大规模分布式系统让算力不再是瓶颈。",
 "这二十年的核心转向是“从知识到数据、从规则到目标函数”。评测集、基准与开源工具链开始形成，为 2012 年的爆发准备了方法论与基础设施。"]),
("2012–2017","深度学习革命与注意力机制的崛起",[
 "2012 AlexNet 在 ImageNet 上大幅领先，宣告深度卷积网络时代；2013/2015 DQN 把深度网络与强化学习结合并在 Atari 上达到人类水平；2014 Seq2Seq 与 GAN 分别重塑机器翻译与生成建模；2015 ResNet 用残差连接训练极深网络，BatchNorm 稳定训练；2016 AlphaGo 击败李世石；2017《Attention Is All You Need》提出 Transformer，成为此后一切大模型的骨架。",
 "这一阶段的共同特征是“端到端可微”：特征、表征、策略、生成目标都被纳入同一个梯度优化框架。Transformer 的出现则把序列建模从循环结构中解放出来，为规模化铺路。"]),
("2018–2023","预训练、大模型与生成式 AI",[
 "2018 BERT 确立“预训练 + 微调”范式；2019 GPT-2、2020 GPT-3 与 Scaling Laws 把“更大模型 + 更多数据”变成可预测的工程；2020 ViT 把 Transformer 引入视觉，CLIP 建立图文对比学习；2021 DALL-E、2022 Stable Diffusion 与 Imagen 让文生图进入大众视野；2022 InstructGPT/ChatGPT 用 RLHF 把语言模型变成可用助手；2023 GPT-4、Llama、SAM、AlphaFold 2 分别在通用能力、开放模型、分割与科学计算上立标。",
 "范式从“任务专用模型”转为“通用基础模型 + 提示/微调/工具”。数据、算力、对齐三者成为新的规模变量；评测也从单一指标转向综合能力与安全性。"]),
("2024–2027","多模态、推理、智能体与世界模型",[
 "2024 年起，前沿竞争集中在四条线：多模态原生模型（GPT-4o、Gemini 1.5、Llama 4、Chameleon）、推理与测试时计算（o1/o3、Gemini 2.5/3、Claude 4）、智能体与计算机使用（MCP、Computer Use、SWE-agent、OpenDevin）、世界模型与具身智能（Sora、Veo、Genie、Cosmos、V-JEPA 2、GR00T、π0）。视频生成从“短片”走向“带音频的叙事”，VLA 从实验室走向通用机器人策略。",
 "2026 年的公开成果显示：模型能力增长更多来自“后训练 + 推理时搜索 + 工具使用”的组合，而非单纯参数扩张；开放模型（Llama、Gemma、OLMo、InternLM、GLM）与闭源前沿模型形成双轨；安全、可解释性与评测成为与能力并行的主线。2027 年为展望年，本报告只给出方向判断，不虚构论文。"]),
]

INST_INTRO = {
"googledeepmind": [
"Google DeepMind 由 2010 年成立的 DeepMind（Demis Hassabis、Shane Legg、Mustafa Suleyman）与 2011 年成立的 Google Brain（Jeff Dean、Andrew Ng 等）在 2023 年合并而成。它同时继承了两条传统：DeepMind 的强化学习与科学发现路线（DQN、AlphaGo、AlphaZero、AlphaFold），以及 Google Brain 的大规模表示学习与系统路线（DistBelief、Seq2Seq、Transformer、BERT、T5、ViT）。",
"2014 年 DeepMind 被 Google 收购后，研究重心从游戏智能扩展到通用学习算法、神经科学启发架构、天气与材料模拟；2020 年后 Gemini 系列把多模态与超长上下文作为主攻方向，Imagen/Veo/Genie 覆盖图像、视频与世界模型，RT-1/RT-2/SayCan/Gemini Robotics 把模型推向机器人。其论文风格是“大团队、系统级、强基线”，许多工作同时发布模型卡与技术报告。"],
"stanford": [
"斯坦福人工智能实验室（SAIL）由 John McCarthy 于 1963 年创立，是 AI 学科最早的学术阵地之一。早期贡献包括 DENDRAL（化学结构推断）、MYCIN（医学诊断）等专家系统，以及 Stanford Cart 自主移动机器人。21 世纪后，Stanford 在视觉（ImageNet、Visual Genome、NeRF、PointNet）、NLP（GloVe、SQuAD、CoQA）、机器学习理论（DPO、FlashAttention）与机器人（ALOHA、OpenVLA、UMI）上持续产出高影响力工作。",
"Stanford 的特点是“数据集 + 基准 + 开源”的三位一体：ImageNet 定义了视觉任务，SQuAD 定义了阅读理解，HELM 定义了综合评估，Alpaca 与 DSPy 把指令微调与程序化提示工程带到开源社区。近年研究重心转向基础模型的评测、对齐、推理与具身智能。"],
"berkeley": [
"UC Berkeley 的 AI 研究分布在 BAIR、EECS、ICSI 等机构，以“算法 + 系统 + 机器人”三线并进著称。早期代表工作是随机森林（Breiman, 2001）与 LDA（Blei, 2003）；深度学习时代，Caffe、FCN、TRPO/GAE、SAC、Decision Transformer、CQL 等成为社区基础设施与基线。",
"Berkeley 在机器人学习上形成了完整栈：从 BridgeData、DROID、Open X-Embodiment 等数据集，到 Diffusion Policy、VIMA、Octo、OpenVLA 等策略，再到 Berkeley Humanoid 等平台。LLM 系统侧，vLLM/PagedAttention、Chatbot Arena、Gorilla、OpenDevin、WebArena 把“模型服务”和“智能体评测”变成独立研究方向。"],
"mit": [
"MIT 的 AI 研究始于 1950 年代的 AI Lab 与 LCS，2003 年合并为 CSAIL。McCarthy 在 MIT 开发 LISP，Minsky 与 Papert 的《Perceptrons》划定了早期连接主义的边界；此后 CSAIL 在概率推理、机器人、语音、计算生物学与理论机器学习上广泛布局。",
"近年的代表性工作包括 Neural Turing Machines、Neural ODE、Lottery Ticket Hypothesis、CLIP（OpenAI 合作）、Segment Anything（Meta 合作）、Mamba（与 CMU/Princeton 合作）、SWE-agent 与 Diffusion Forcing。CSAIL 的风格是“问题驱动、跨学科”，常把数学工具（微分方程、因果、优化）带入学习系统。"],
"cmu": [
"CMU 机器人研究所（Robotics Institute）1979 年成立，是全球最大的机器人研究机构之一。它在 SLAM（FastSLAM）、概率机器人学、自动驾驶（NavLab、Boss）、野外机器人、操作与腿足运动上积累了深厚传统；计算机视觉（Kanade 系）、NLP（NELL、Graham Neubig）与机器学习（Ruslan Salakhutdinov）同样强势。",
"CMU 的论文文化强调“真实系统 + 严格实验”：从月球车、沙漠穿越到 DARPA 挑战赛，再到今天的具身智能体（Voyager、RoboAgent、RoboGen），研究往往以可复现的软硬件栈交付。近年也在 LLM 推理、代码智能与多模态方向快速扩展。"],
"meta": [
"Meta FAIR（Fundamental AI Research）2013 年成立，最初由 Yann LeCun 领导，目标是“开放的基础研究”。它贡献了 PyTorch、Detectron、fairseq 等基础设施，以及 RoBERTa、BART、XLM-R、RAG、DINO、MAE、SAM、Llama 系列等模型与论文。",
"FAIR 的路线是“自监督 + 开放权重 + 大规模多语言/多模态”：DINOv2/DINOv3 推动无监督视觉特征，ImageBind 与 Chameleon 探索统一模态空间，NLLB/SeamlessM4T 覆盖多语言语音翻译，Movie Gen 与 V-JEPA 分别攻视频生成与视频世界模型。Llama 系列则把开放基础模型变成产业标准。"],
"openai": [
"OpenAI 2015 年成立，早期以强化学习（PPO、Dota 2、Rubik's Cube）与生成模型（GPT、DALL-E、CLIP、Whisper）并重。2018 年起，GPT 系列把“预训练 + 缩放”确立为主线；2022 年 InstructGPT/ChatGPT 用 RLHF 把语言模型产品化；2023 年 GPT-4 与 2024 年 o1/o3 把推理与测试时计算推向前台。",
"OpenAI 的论文风格是“技术报告 + 系统卡”：模型细节常不公开，但能力评测、安全评估与部署经验写得详细。其研究议程覆盖语言、视觉、语音、3D、机器人与 AI 安全，近年重点是多模态原生模型、推理模型、智能体与世界模拟器（Sora）。"],
"anthropic": [
"Anthropic 2021 年由前 OpenAI 研究员创立，以“安全、可解释、可控”为旗号。早期工作集中在 RLHF、宪法 AI（Constitutional AI）与模型行为评估；随后把可解释性做成独立学科：Transformer Circuits、叠加（superposition）、单义性（monosemanticity）、电路追踪（circuit tracing）。",
"Anthropic 的 Claude 系列以长上下文、代码与写作能力见长；2024 年提出 Model Context Protocol（MCP），把工具与上下文接入标准化；2025 年系统卡覆盖 agentic misalignment、对齐伪装、宪法分类器等风险议题。其论文多为“机制解释 + 安全评估”双轮驱动。"],
"microsoft": [
"Microsoft Research 1991 年成立，是工业界最早的大型基础研究机构之一。它在视觉（ResNet、Faster R-CNN、COCO、Swin、BEiT）、语音（WavLM、VALL-E、NaturalSpeech）、NLP（LayoutLM、BioGPT、DeBERTa）、系统（DeepSpeed/ZeRO）与小模型（Phi 系列）上均有标志性成果。",
"MSR 的路线是“把研究做成产品与平台”：ResNet 成为视觉 backbone 标准，DeepSpeed 成为大模型训练基础设施，Phi 系列证明高质量数据可以让小模型具备强推理，AutoGen/Magentic-One 推动多智能体框架。近年重点转向高效推理、端侧模型、多模态文档智能与 AI 智能体。"],
"nvidia": [
"NVIDIA Research 依托 GPU 生态，在生成模型、神经渲染、机器人与大模型系统上形成独特优势。StyleGAN 系列（2018–2021）重新定义了高保真图像生成；Instant NGP、Neuralangelo、GET3D 把神经渲染与 3D 生成推向实时；Megatron-LM 与 Megatron-Turing NLG 奠定了大模型并行训练范式。",
"2023 年后，NVIDIA 把研究重心转向“物理 AI”：Cosmos 世界基础模型、GR00T 人形机器人模型、Isaac Gym/Isaac Lab 仿真、FoundationPose 与 DexMimicGen 数据生成，形成“仿真—数据—策略—部署”的闭环。音频侧则有 Fugatto 与 Audio Flamingo 系列。"],
"ai2": [
"Allen Institute for AI（AI2）2014 年由 Paul Allen 创立，以“开放科学、开放数据、开放模型”为宗旨。早期以 ELMo、AllenNLP、SciBERT 与 Semantic Scholar 闻名；随后在常识推理与评测上建立体系：ARC、OpenBookQA、HellaSwag、WinoGrande、PIQA、DROP、ProofWriter。",
"2023 年后，AI2 转向完全开放的模型与数据：Dolma 语料、OLMo/OLMoE/OLMo 2 模型、Tulu 指令微调、Molmo 多模态、PixMo 数据、RewardBench 与 AstaBench 评测。它的价值主张是“可复现的开放科学”，论文通常附带数据、代码与训练日志。"],
"mila": [
"Mila（Montreal Institute for Learning Algorithms）由 Yoshua Bengio 创立，是深度学习复兴的核心阵地之一。2003 年神经概率语言模型、2014 年 GAN 与 Seq2Seq、2015 年注意力机器翻译、2018 年图注意力网络，均从这里或与其紧密合作的团队产出。",
"Bengio 团队近年的主线是 GFlowNet（生成流网络）——一种把生成建模与组合搜索统一起来的框架，应用于分子设计、离散采样与 LLM 推理；同时保留对表示学习、因果、元学习与 AI 安全的长期兴趣。Mila 的论文风格偏“数学清晰 + 小规模可复现实验”。"],
"eth": [
"ETH Zurich 的 AI 研究分布在 CVLab、Robotics and Perception Group、Learning & Adaptive Systems 等实验室。视觉侧以 SURF/BRISK 特征、SLAM（OKVIS、ROVIO、IMU 预积分）、ETH3D 基准、LightGlue/HLoc 定位著称；机器人侧以 ANYmal 四足平台、学习型敏捷运动、野外飞行与事件相机视觉闻名。",
"ETH 的特点是“几何 + 学习”的深度结合：传统多视图几何、视觉惯性里程计与深度学习被放在同一系统中比较与融合；机器人研究强调真实户外环境与硬件闭环。ETH AI Center（2020）则把全校 AI 力量组织为跨系平台。"],
"epfl": [
"EPFL 的 AI 研究以 CVLab（Pascal Fua）、LASA（Aude Billard）、Biorobotics（Auke Ijspeert）与 NLP/ML 团队为核心。CVLab 的 DAISY 描述子、宽基线立体与多视图重建是经典；LASA 的动态运动基元与示范学习影响了机器人编程；Ijspeert 的蝾螈机器人把中枢模式发生器（CPG）与仿生运动结合。",
"EPFL 近年扩展到时序定位、事件相机、图学习与 NLP（COMET 常识知识图谱），并通过 Swiss AI Initiative 参与开放模型与算力基础设施。其论文风格偏“方法严谨、系统完整”，常与洛桑联邦理工学院医院、瑞士机器人产业合作。"],
"oxford": [
"牛津大学的 AI 研究分布在 VGG（Visual Geometry Group）、AIMS、Robotics Institute、Future of Humanity Institute 与 Internet Institute。VGG 以 VGGNet、PASCAL VOC、Deep Face、Two-Stream 视频识别闻名；机器人侧以 PTAM（并行跟踪与建图）、RobotCar 长期定位数据集著称；AI 伦理与治理则是 FHI/OII 的强项。",
"牛津的贡献兼具“基准”与“批判”：一方面提供视觉与 SLAM 的公共数据集和评测协议，另一方面最早系统讨论超级智能、算法治理与隐私。近年研究扩展到视觉定位、3D 重建、可解释性与 AI 政策。"],
"tsinghua": [
"清华大学人工智能研究院（AIR）2018 年成立，整合计算机系、自动化系、电子系等力量。其代表性成果包括 GLM/ChatGLM 系列、CogView/CogVideo/CogVideoX 生成模型、CodeGeeX 代码模型、AgentBench/LongBench/AlignBench 评测，以及 RDT-1B 双臂操作扩散模型。",
"清华的路线是“中文优先 + 开源开放”：GLM 系列从双语预训练走向智能体与推理，CogView/CogVideo 把 Transformer 与扩散结合，评测工作则填补了中文场景的空白。近年也在具身智能、AI for Science 与国产算力适配上布局。"],
"shanghai": [
"上海人工智能实验室 2020 年成立，以“通用大模型 + 开放生态”为核心。InternLM 系列覆盖语言与多模态，InternVL 系列成为开放视觉语言模型的代表，InternVideo/InternImage 覆盖视频与视觉 backbone，Vchitect/Latte 探索视频生成，Intern-S1 则面向科学多模态。",
"上海 AI Lab 的特点是“全栈开源”：从数据（OpenDataLab）、训练框架（InternEvo）到模型（InternLM/InternVL）与评测（MMBench、Video-MME、VLMEvalKit）都对外开放。其论文多为技术报告，强调可复现的配方与规模化训练细节。"],
}

FIELD_INTRO = {
"physics":"物理与 AI 的交叉集中在科学发现：AlphaFold 系列（蛋白质结构）、GNoME（材料）、Graphormer（分子性质）、AI for weather/climate、量子多体与流体模拟。",
"math":"数学既是 AI 的工具（优化、概率、线性代数），也是 AI 的对象（定理证明、符号推理、形式化）。代表工作包括 Transformer 电路理论、GFlowNet 理论、Lean/Isabelle 自动证明。",
"cv":"计算机视觉是深度学习最早爆发的领域：ImageNet/AlexNet、ResNet、检测（Faster R-CNN、YOLO）、分割（FCN、Mask R-CNN、SAM）、3D（PointNet、NeRF）、自监督（DINO、MAE）。",
"nlp":"自然语言处理经历了统计机器翻译、神经 Seq2Seq、预训练语言模型三个阶段；BERT/GPT/T5 之后，NLP 与 LLM 的边界逐渐消失。",
"audio":"音频与语音覆盖识别（Whisper、WavLM）、合成（Tacotron、VALL-E、NaturalSpeech）、音乐生成（Jukebox、MusicGen、AudioCraft）与音频理解（Audio Flamingo、Fugatto）。",
"video":"视频研究从动作识别（Two-Stream、SlowFast）扩展到视频生成（Sora、Veo、Movie Gen、CogVideoX）与视频世界模型（Genie、Cosmos、V-JEPA）。",
"image":"图像生成经历了 GAN、VAE、扩散模型、自回归模型四条路线；StyleGAN、DALL-E、Imagen、Stable Diffusion、Consistency Models 是各阶段代表。",
"llm":"大语言模型是 2018 年后的主线：GPT/BERT/T5 确立预训练，InstructGPT/ChatGPT 确立对齐，GPT-4/Gemini/Claude/Llama 把能力推向多模态与推理。",
"coding":"代码智能从程序合成、代码补全走向代码大模型与软件工程智能体：Codex、Code Llama、StarCoder、CodeGeeX、SWE-agent、OpenDevin。",
"lm":"语言建模是 LLM 的技术底座：从 n-gram、神经概率语言模型、RNN/LSTM，到 Transformer、MoE、状态空间模型（Mamba）。",
"agent":"智能体研究把 LLM 与工具、环境、记忆结合：ReAct、Toolformer、Gorilla、Voyager、AutoGen、MCP、Computer Use、SWE-agent。",
"omni":"全模态模型追求单一模型处理文本、图像、音频、视频：GPT-4o、Gemini、Chameleon、SeamlessM4T、InternVL-Omni。",
"multimodal":"多模态研究覆盖图文对比学习（CLIP）、视觉语言模型（BLIP、LLaVA、InternVL）、统一嵌入（ImageBind）与跨模态生成。",
"world-model":"世界模型让智能体在内部模拟环境：Dreamer、Genie、Cosmos、V-JEPA、Sora（作为世界模拟器）、Code World Model。",
"vla":"视觉-语言-动作模型把感知、语言指令与机器人动作端到端连接：RT-1/RT-2、OpenVLA、π0、GR00T、Diffusion Policy、RDT-1B。",
"rl":"强化学习从 TD 学习、策略梯度、Actor-Critic 到深度 RL、离线 RL、RLHF；DQN、PPO、SAC、CQL、Decision Transformer 是代表。",
"training":"训练与后训练覆盖分布式训练（Megatron、DeepSpeed、ZeRO）、混合精度、缩放定律、指令微调、RLHF/DPO、LoRA 与数据 curation。",
"robot":"机器人研究覆盖操作、腿足运动、人形、自动驾驶与具身智能；从模型-based 控制走向学习型策略与基础模型。",
"slam":"SLAM 研究同时定位与建图：从 EKF-SLAM、FastSLAM、PTAM、ORB-SLAM 到视觉惯性、事件相机与学习型 SLAM。",
}
