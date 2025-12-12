import requests
from zenml import step

API_URL = "http://localhost:8000/generate"

@step
def call_llm_api(prompts: list[str]) -> list[dict]:
    out = []
    for prompt in prompts:
        resp = requests.post(
            API_URL,
            json={"prompt": prompt, "max_tokens": 128},
            timeout=15
        )
        resp.raise_for_status()
        data = resp.json()
        out.append(
            {
                "prompt": prompt,
                "output": data["output"],
                "latency_ms": data["latency_ms"],
                "tokens_in": data["tokens_in"],
                "tokens_out": data["tokens_out"],
                "model": data["model"],
            }
        )
    return out