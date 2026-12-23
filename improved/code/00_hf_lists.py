"""Save the public model list of each maker's organisation on Hugging Face (one request per organisation page).
Source of the open-weight list: a model counts as open-weight when its weights are in a public repository."""
import json, sys, time, urllib.request, os
OUT = sys.argv[1]
ORGS = """Alibaba-NLP anthracite-org cognitivecomputations dphn CohereLabs deepseek-ai google Gryphe Infermatic intfloat
Kwaipilot LiquidAI meta-llama microsoft alpindale MiniMaxAI mistralai moonshotai NeverSleep NousResearch nvidia openai openchat
Qwen Sao10K TheDrummer tngtech xai-org zai-org amazon Anthropic""".split()
for o in ORGS:
    url, rows = f"https://huggingface.co/api/models?author={o}&limit=1000&full=false", []
    while url:
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "python-urllib"}), timeout=60) as r:
                rows += [{k: m.get(k) for k in ("id", "createdAt", "gated", "private")} for m in json.load(r)]
                link = r.headers.get("Link") or ""
                url = link.split("<")[1].split(">")[0] if 'rel="next"' in link else None
        except Exception as e:
            print(o, "FAILED", e); url = None
        time.sleep(0.5)
    json.dump(rows, open(os.path.join(OUT, o + ".json"), "w"))
    print(o, len(rows))
