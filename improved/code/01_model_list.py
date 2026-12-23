"""Write out/model_list.tsv: one line per model of the daily counts, open-weight or closed, Chinese or not, with the source.
Rule (paper, section 2.3): open-weight when the weights are publicly available, closed when access is only by a restricted API.
OPEN maps a model (without its :free, :beta, :thinking, :extended ending) to its public repository on Hugging Face; the script
checks that the repository is in the lists saved by 00_hf_lists.py. CLOSED needs no repository; the reason is written.
No token count is read here.
usage: 01_model_list.py <counts.json> <hf folder> <catalog.json> <out.tsv>"""
import json, sys, os, glob, csv
counts, hf, catalog, out = sys.argv[1:5]
END = "2025-11-30"
OPEN = """
alibaba/tongyi-deepresearch-30b-a3b Alibaba-NLP/Tongyi-DeepResearch-30B-A3B
anthracite-org/magnum-v4-72b anthracite-org/magnum-v4-72b
cognitivecomputations/dolphin-mixtral-8x22b dphn/dolphin-2.9.2-mixtral-8x22b
cohere/command-r CohereLabs/c4ai-command-r-v01
cohere/command-r-08-2024 CohereLabs/c4ai-command-r-08-2024
cohere/command-r-plus-08-2024 CohereLabs/c4ai-command-r-plus-08-2024
cohere/command-r7b-12-2024 CohereLabs/c4ai-command-r7b-12-2024
deepseek/deepseek-chat-v3 deepseek-ai/DeepSeek-V3
deepseek/deepseek-chat-v3-0324 deepseek-ai/DeepSeek-V3-0324
deepseek/deepseek-chat-v3.1 deepseek-ai/DeepSeek-V3.1
deepseek/deepseek-r1 deepseek-ai/DeepSeek-R1
deepseek/deepseek-r1-0528 deepseek-ai/DeepSeek-R1-0528
deepseek/deepseek-r1-0528-qwen3-8b deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
deepseek/deepseek-r1-distill-llama-70b deepseek-ai/DeepSeek-R1-Distill-Llama-70B
deepseek/deepseek-r1-distill-llama-8b deepseek-ai/DeepSeek-R1-Distill-Llama-8B
deepseek/deepseek-r1-distill-qwen-14b deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
deepseek/deepseek-r1-distill-qwen-32b deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
deepseek/deepseek-r1-zero deepseek-ai/DeepSeek-R1-Zero
deepseek/deepseek-v3-base deepseek-ai/DeepSeek-V3-Base
deepseek/deepseek-v3.1-terminus deepseek-ai/DeepSeek-V3.1-Terminus
deepseek/deepseek-v3.2-exp deepseek-ai/DeepSeek-V3.2-Exp
google/gemma-2-27b-it google/gemma-2-27b-it
google/gemma-2-9b-it google/gemma-2-9b-it
google/gemma-3-12b-it google/gemma-3-12b-it
google/gemma-3-27b-it google/gemma-3-27b-it
google/gemma-3-4b-it google/gemma-3-4b-it
google/gemma-3n-e4b-it google/gemma-3n-E4B-it
gryphe/mythomax-l2-13b Gryphe/MythoMax-L2-13b
infermatic/mn-inferor-12b Infermatic/MN-12B-Inferor-v0.0
intfloat/multilingual-e5-large-20251117 intfloat/multilingual-e5-large
meta-llama/llama-3-70b-instruct meta-llama/Meta-Llama-3-70B-Instruct
meta-llama/llama-3-8b-instruct meta-llama/Meta-Llama-3-8B-Instruct
meta-llama/llama-3.1-405b-instruct meta-llama/Llama-3.1-405B-Instruct
meta-llama/llama-3.1-70b-instruct meta-llama/Llama-3.1-70B-Instruct
meta-llama/llama-3.1-8b-instruct meta-llama/Llama-3.1-8B-Instruct
meta-llama/llama-3.2-11b-vision-instruct meta-llama/Llama-3.2-11B-Vision-Instruct
meta-llama/llama-3.2-1b-instruct meta-llama/Llama-3.2-1B-Instruct
meta-llama/llama-3.2-3b-instruct meta-llama/Llama-3.2-3B-Instruct
meta-llama/llama-3.3-70b-instruct meta-llama/Llama-3.3-70B-Instruct
meta-llama/llama-4-maverick-17b-128e-instruct meta-llama/Llama-4-Maverick-17B-128E-Instruct
meta-llama/llama-4-scout-17b-16e-instruct meta-llama/Llama-4-Scout-17B-16E-Instruct
meta-llama/llama-guard-3-8b meta-llama/Llama-Guard-3-8B
microsoft/mai-ds-r1 microsoft/MAI-DS-R1
microsoft/phi-4 microsoft/phi-4
microsoft/wizardlm-2-8x22b alpindale/WizardLM-2-8x22B
minimax/minimax-01 MiniMaxAI/MiniMax-Text-01
minimax/minimax-m2 MiniMaxAI/MiniMax-M2
mistralai/devstral-small-2505 mistralai/Devstral-Small-2505
mistralai/devstral-small-2507 mistralai/Devstral-Small-2507
mistralai/ministral-8b mistralai/Ministral-8B-Instruct-2410
mistralai/mistral-7b-instruct mistralai/Mistral-7B-Instruct-v0.3
mistralai/mistral-7b-instruct-v0.3 mistralai/Mistral-7B-Instruct-v0.3
mistralai/mistral-large-2407 mistralai/Mistral-Large-Instruct-2407
mistralai/mistral-large-2411 mistralai/Mistral-Large-Instruct-2411
mistralai/mistral-nemo mistralai/Mistral-Nemo-Instruct-2407
mistralai/mistral-small-24b-instruct-2501 mistralai/Mistral-Small-24B-Instruct-2501
mistralai/mistral-small-3.1-24b-instruct-2503 mistralai/Mistral-Small-3.1-24B-Instruct-2503
mistralai/mistral-small-3.2-24b-instruct-2506 mistralai/Mistral-Small-3.2-24B-Instruct-2506
mistralai/mixtral-8x22b-instruct mistralai/Mixtral-8x22B-Instruct-v0.1
mistralai/mixtral-8x7b-instruct mistralai/Mixtral-8x7B-Instruct-v0.1
moonshotai/kimi-k2 moonshotai/Kimi-K2-Instruct
moonshotai/kimi-k2-0905 moonshotai/Kimi-K2-Instruct-0905
moonshotai/kimi-k2-thinking-20251106 moonshotai/Kimi-K2-Thinking
neversleep/llama-3-lumimaid-8b NeverSleep/Llama-3-Lumimaid-8B-v0.1
nousresearch/hermes-2-pro-llama-3-8b NousResearch/Hermes-2-Pro-Llama-3-8B
nousresearch/hermes-3-llama-3.1-405b NousResearch/Hermes-3-Llama-3.1-405B
nousresearch/hermes-3-llama-3.1-70b NousResearch/Hermes-3-Llama-3.1-70B
nvidia/llama-3.1-nemotron-70b-instruct nvidia/Llama-3.1-Nemotron-70B-Instruct-HF
nvidia/nemotron-nano-12b-v2-vl nvidia/NVIDIA-Nemotron-Nano-12B-v2-VL-BF16
openai/gpt-oss-120b openai/gpt-oss-120b
openai/gpt-oss-20b openai/gpt-oss-20b
openai/gpt-oss-safeguard-20b openai/gpt-oss-safeguard-20b
openchat/openchat-7b openchat/openchat-3.5-0106
qwen/qwen-2-vl-72b-instruct Qwen/Qwen2-VL-72B-Instruct
qwen/qwen-2-vl-7b-instruct Qwen/Qwen2-VL-7B-Instruct
qwen/qwen-2.5-72b-instruct Qwen/Qwen2.5-72B-Instruct
qwen/qwen-2.5-7b-instruct Qwen/Qwen2.5-7B-Instruct
qwen/qwen-2.5-coder-32b-instruct Qwen/Qwen2.5-Coder-32B-Instruct
qwen/qwen2.5-32b-instruct Qwen/Qwen2.5-32B-Instruct
qwen/qwen2.5-vl-32b-instruct Qwen/Qwen2.5-VL-32B-Instruct
qwen/qwen2.5-vl-72b-instruct Qwen/Qwen2.5-VL-72B-Instruct
qwen/qwen3-14b-04-28 Qwen/Qwen3-14B
qwen/qwen3-235b-a22b-04-28 Qwen/Qwen3-235B-A22B
qwen/qwen3-235b-a22b-07-25 Qwen/Qwen3-235B-A22B-Instruct-2507
qwen/qwen3-235b-a22b-thinking-2507 Qwen/Qwen3-235B-A22B-Thinking-2507
qwen/qwen3-30b-a3b-04-28 Qwen/Qwen3-30B-A3B
qwen/qwen3-30b-a3b-instruct-2507 Qwen/Qwen3-30B-A3B-Instruct-2507
qwen/qwen3-32b-04-28 Qwen/Qwen3-32B
qwen/qwen3-8b-04-28 Qwen/Qwen3-8B
qwen/qwen3-coder-30b-a3b-instruct Qwen/Qwen3-Coder-30B-A3B-Instruct
qwen/qwen3-coder-480b-a35b-07-25 Qwen/Qwen3-Coder-480B-A35B-Instruct
qwen/qwen3-embedding-4b Qwen/Qwen3-Embedding-4B
qwen/qwen3-embedding-8b Qwen/Qwen3-Embedding-8B
qwen/qwen3-next-80b-a3b-instruct-2509 Qwen/Qwen3-Next-80B-A3B-Instruct
qwen/qwen3-next-80b-a3b-thinking-2509 Qwen/Qwen3-Next-80B-A3B-Thinking
qwen/qwen3-vl-235b-a22b-instruct Qwen/Qwen3-VL-235B-A22B-Instruct
qwen/qwq-32b Qwen/QwQ-32B
qwen/qwq-32b-preview Qwen/QwQ-32B-Preview
sao10k/l3-euryale-70b Sao10K/L3-70B-Euryale-v2.1
sao10k/l3.1-euryale-70b Sao10K/L3.1-70B-Euryale-v2.2
sao10k/l3.3-euryale-70b-v2.3 Sao10K/L3.3-70B-Euryale-v2.3
thedrummer/rocinante-12b TheDrummer/Rocinante-12B-v1.1
thedrummer/unslopnemo-12b TheDrummer/UnslopNemo-12B-v4.1
tngtech/deepseek-r1t-chimera tngtech/DeepSeek-R1T-Chimera
tngtech/deepseek-r1t2-chimera tngtech/DeepSeek-TNG-R1T2-Chimera
z-ai/glm-4.5 zai-org/GLM-4.5
z-ai/glm-4.5-air zai-org/GLM-4.5-Air
z-ai/glm-4.5v zai-org/GLM-4.5V
z-ai/glm-4.6 zai-org/GLM-4.6
"""
API = "no public weights in the maker's Hugging Face organisation (list of 2026-12-23); served by the maker's own API"
CLOSED = {  # prefix or name: reason
    "amazon/nova": API, "anthropic/": API, "google/gemini": API, "google/learnlm": API,
    "openai/chatgpt": API, "openai/codex": API, "openai/gpt-3.5": API, "openai/gpt-4": API, "openai/gpt-5": API,
    "openai/o1": API, "openai/o3": API, "openai/o4": API, "x-ai/grok-3": API, "x-ai/grok-4": API, "x-ai/grok-code": API,
    "kwaipilot/kat-coder-pro": API, "qwen/qwen-max": API, "qwen/qwen-plus": API, "qwen/qwen-turbo": API,
    "qwen/qwen3-coder-plus": API, "mistralai/codestral-25": API,
    "mistralai/ministral-3b": API + " (only the 8B Ministral of 2410 is there)",
    "openrouter/": "unreleased model under a cover name: no public weights while it was served",
}
DOUBTFUL = {  # default first; the other reading is the switch 'doubtful'
    "x-ai/grok-2-1212": ("closed", "served by API only in its months of use; weights of a Grok 2 posted in August 2025 (xai-org/grok-2)"),
    "liquid/lfm-3b": ("closed", "first-generation LFM: no repository of that name in LiquidAI"),
    "liquid/lfm-7b": ("closed", "first-generation LFM: no repository of that name in LiquidAI"),
    "liquid/lfm-40b": ("closed", "first-generation LFM: no repository of that name in LiquidAI"),
    "mistralai/mistral-tiny": ("closed", "an API alias of the maker; the model behind it is not named in the counts"),
    "mistralai/mistral-small": ("closed", "an API alias of the maker; Mistral-Small-Instruct-2409 has public weights"),
    "microsoft/wizardlm-2-7b": ("open", "weights posted in April 2024 and withdrawn by the maker; copies are public"),
    "microsoft/wizardlm-2-8x22b": ("open", "weights posted in April 2024 and withdrawn by the maker; a public copy is alpindale/WizardLM-2-8x22B"),
}
CHINA = ("alibaba/", "deepseek/", "qwen/", "moonshotai/", "minimax/", "z-ai/", "kwaipilot/")  # tngtech: a German firm's merge, RoW
OPEN = dict(l.split() for l in OPEN.strip().splitlines())
repos = {m["id"].lower(): m for f in glob.glob(os.path.join(hf, "*.json")) for m in json.load(open(f))}
cat = {}
for m in json.load(open(catalog))["data"]:
    cat[m["canonical_slug"]] = m
names = sorted({r["model_permaslug"].split(":")[0] for r in json.load(open(counts))["data"] if r["date"] <= END} - {"other"})
bad = 0
with open(out, "w", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow("model weights origin doubtful repository repository_created source platform_catalogue_2026-12-04".split())
    for n in names:
        repo = created = ""; d = "no"
        if n in DOUBTFUL:
            kind, src = DOUBTFUL[n]; d = "yes"
            repo = OPEN.get(n, "")
        elif n in OPEN:
            kind, repo, src = "open", OPEN[n], "https://huggingface.co/" + OPEN[n]
        else:
            hit = [v for k, v in CLOSED.items() if n.startswith(k)]
            kind, src = ("closed", hit[0]) if hit else ("UNASSIGNED", "")
        if repo:
            m = repos.get(repo.lower())
            created = m["createdAt"][:10] if m else "NOT IN LIST"
        if kind == "UNASSIGNED" or created == "NOT IN LIST":
            bad += 1; print("CHECK", n, kind, repo, created)
        c = cat.get(n)
        w.writerow([n, kind, "China" if n.startswith(CHINA) else "RoW", d, repo, created, src,
                    "" if c is None else ("open " + c["hugging_face_id"] if c.get("hugging_face_id") else "no weights address")])
        if c is not None and bool(c.get("hugging_face_id")) != (kind == "open"):
            print("DIFFERS FROM THE PLATFORM'S CATALOGUE", n, kind, c.get("hugging_face_id"), c.get("is_open_weight"))
print(len(names), "models;", bad, "to check")
