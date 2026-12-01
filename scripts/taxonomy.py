#!/usr/bin/env python3
"""19-field taxonomy + classifier for the requested survey."""
import re

FIELDS = [
 ("physics","物理"),("math","数学"),("cv","计算机视觉"),("nlp","自然语言处理"),
 ("audio","音频与语音"),("video","视频"),("image","图像生成"),("llm","大语言模型"),
 ("coding","代码智能"),("lm","语言建模"),("agent","智能体"),("omni","全模态"),
 ("multimodal","多模态"),("world-model","世界模型"),("vla","视觉-语言-动作"),
 ("rl","强化学习"),("training","训练与后训练"),("robot","机器人"),("slam","SLAM"),
]
FIELD_CN = dict(FIELDS)
FIELD_ORDER = [f for f, _ in FIELDS]

# Seed catalog label -> our tags
LABEL_MAP = {
 "LLM": ["llm"], "Robotics": ["robot"], "CV": ["cv"], "RL": ["rl"], "Math": ["math"],
 "NLP": ["nlp"], "Multimodal": ["multimodal"], "Agent": ["agent"], "World Model": ["world-model"],
 "SLAM": ["slam"], "3D": ["cv"], "Image Gen": ["image"], "VLA": ["vla"], "Video": ["video"],
 "ML": ["lm"], "RL Training": ["rl","training"], "Audio": ["audio"], "Reasoning": ["llm"],
 "Coding LLM": ["coding"], "3D Gen": ["image","cv"], "AI": ["llm"], "Training": ["training"],
 "Interpretability": ["llm"], "Evaluation": ["llm"], "Physics": ["physics"], "Omni": ["omni"],
 "Systems": ["training"], "LLM Systems": ["llm","training"], "AI for Science": ["physics"],
 "Science": ["physics"], "Video Gen": ["video"], "Dataset": ["cv"], "Music": ["audio"],
 "3D Generation": ["image","cv"], "Flow": ["math"], "Alignment": ["training"], "Safety": ["llm"],
 "LLM Training": ["llm","training"], "NLP Systems": ["nlp"], "Representation": ["lm"],
 "Image Generation": ["image"], "Science AI": ["physics"], "Control": ["robot"],
 "Planning": ["agent"], "Diffusion": ["image"], "Image": ["cv"], "Scholarly AI": ["nlp"],
 "LLM Data": ["llm"], "LLM Interpretability": ["llm"], "LLM Evaluation": ["llm"], "Data": ["llm"],
 "Generative Modeling": ["image"], "Physics-adjacent": ["physics"], "Coding Agent": ["coding","agent"],
 "Optimization": ["math"], "Coding": ["coding"], "Program Synthesis": ["coding"],
 "Meta-learning": ["rl"], "LLM Safety": ["llm"], "CV Systems": ["cv"],
}

# (field, regex) — priority order matters
RULES = [
 ("slam", r"\bslam\b|simultaneous localization|visual odometry|visual-inertial|lidar odometry|structure from motion|bundle adjustment|loop closure|place recognition|pose graph"),
 ("vla", r"vision[- ]language[- ]action|\bvla\b|robot policy|rt-[12]\b|openvla|π0\b|pi0\b|groot|diffusion policy|action diffusion|generalist robot|robot manipulation policy"),
 ("world-model", r"world model|world simulator|world foundation|genie\b|cosmos\b|dreamer|latent dynamics|environment model|predictive world|video world model"),
 ("agent", r"\bagent\b|multi[- ]agent|tool use|toolformer|computer use|web agent|swe-agent|autonomous agent|agentic|tool learning|browser agent|gui agent|function calling"),
 ("coding", r"code generation|codex\b|copilot|program synthesis|coding llm|code llm|software engineering|alphacode|code llama|wizardcoder|starcoder|swe-bench|code understanding|code intelligence|text-to-code|unit test generation"),
 ("omni", r"\bomni\b|any[- ]to[- ]any|gpt-4o|seamlessm4t|unified multimodal|omni-modal|speech-text- vision"),
 ("llm", r"large language model|\bllm\b|\bgpt\b|chatgpt|llama|gemini\b|claude\b|palm\b|chinchilla|gopher|instructgpt|o1\b|o3\b|o4\b|reasoning model|foundation model|chain[- ]of[- ]thought|test[- ]time scaling"),
 ("lm", r"language model|language modeling|\bbert\b|pretrain|pre-train|transformer|next[- ]token|autoregressive language|masked language|tokenization"),
 ("image", r"diffusion|image generation|text-to-image|generative adversarial|\bgan\b|\bvae\b|stylegan|dall|imagen\b|stable diffusion|flow matching|consistency model|image synthesis|image editing|super-resolution|text-to-3d|3d generation"),
 ("video", r"video|sora\b|text-to-video|video generation|video understanding|temporal modeling|movie gen|videopoet|frame interpolation"),
 ("audio", r"speech|audio|\basr\b|\btts\b|wavenet|whisper|wav2vec|hubert|music|voice|acoustic|sound|speech recognition|speech synthesis"),
 ("multimodal", r"multimodal|multi-modal|vision[- ]language|\bvlm\b|\bclip\b|image[- ]text|visual question|flamingo|blip|llava|chameleon|imagebind|perception encoder|visual instruction"),
 ("rl", r"reinforcement learning|policy gradient|q[- ]learning|actor[- ]critic|\bppo\b|\bsac\b|ddpg|\bdqn\b|alphago|alphazero|muzero|reward model|offline rl|exploration|bandit|imitation learning|inverse reinforcement"),
 ("training", r"rlhf|dpo\b|preference optimization|instruction tuning|post[- ]training|fine[- ]tuning|lora\b|distillation|scaling law|training system|pretraining|pre-training|data curation|alignment|mixed precision|pipeline parallel|tensor parallel|gradient checkpoint"),
 ("robot", r"robot|manipulation|grasping|grasp|locomotion|humanoid|quadruped|navigation|embodied|dexterous|teleoperation|mobile robot|legged"),
 ("cv", r"vision transformer|swin transformer|image transformer|computer vision|image recognition|object detection|segmentation|visual|\bcnn\b|resnet|yolo\b|\bsam\b|segment anything|depth estimation|pose estimation|3d reconstruction|nerf|gaussian splatting|point cloud|face recognition|optical flow|image classification|video recognition"),
 ("nlp", r"natural language|machine translation|question answering|summarization|parsing|sentiment|dialogue|text classification|information extraction|named entity|\bnlp\b|word embedding|semantic|language understanding|text generation"),
 ("math", r"gflownet|generative flow network|theorem|proof|convergence|optimization|gradient|matrix|tensor|kernel method|probability|bayesian|statistical|algorithm|geometry|algebra|graph theory|numerical|differential equation|information theory|sampling|estimation"),
 ("physics", r"physics|quantum|molecular|chemistry|protein|weather|climate|fluid|simulation|materials|astronomy|particle|thermodynamic|density functional|alphafold|biomolecular|structure prediction"),
]
COMPILED = [(f, re.compile(p, re.I)) for f, p in RULES]

def classify(title, abstract="", topics=None):
    t = title or ""
    hits = [f for f, rx in COMPILED if rx.search(t)]
    if not hits:
        text = t + " " + (abstract or "")[:800]
        hits = [f for f, rx in COMPILED if rx.search(text)]
    if not hits and topics:
        for t in topics[:3]:
            name = (t.get("display_name") or "") + " " + ((t.get("subfield") or {}).get("display_name") or "")
            n = name.lower()
            if "computer vision" in n: hits.append("cv")
            elif "natural language" in n: hits.append("nlp")
            elif "machine learning" in n: hits.append("lm")
            elif "artificial intelligence" in n: hits.append("llm")
            elif "robot" in n: hits.append("robot")
            elif "reinforcement" in n: hits.append("rl")
            elif "speech" in n or "audio" in n: hits.append("audio")
            if hits: break
    if not hits:
        hits = ["llm"]
    SPECIFIC = {"cv","math","image","audio","video","robot","rl","nlp"}
    out = []
    for f in sorted(hits, key=lambda x: 0 if x in SPECIFIC else 1):
        if f not in out:
            out.append(f)
    return out[:3]

def map_seed_fields(s):
    out = []
    for lab in re.split(r"[/、,，]", str(s or "")):
        lab = lab.strip()
        for t in LABEL_MAP.get(lab, []):
            if t not in out: out.append(t)
    return out[:3] if out else ["llm"]
