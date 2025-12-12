import json
import time
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

from llm_quality_lab.app import models
from llm_quality_lab.app.metrics import (
    REQUEST_COUNT,
    REQUEST_LATENCY,
    TOKENS_IN,
    TOKENS_OUT,
)
from llm_quality_lab.app.metrics import router as metric_router
from llm_quality_lab.app.settings import settings

DATA_DIR = Path(".data")
DATA_DIR.mkdir(exist_ok=True, parents=True)
REQUEST_LOG = DATA_DIR / "requests.jsonl"

app = FastAPI(title="LLM Quality Lab Inference API")
app.include_router(metric_router)

class GenerateRequest(BaseModel):
    prompt: str
    max_tokens: int = 128
    temperature: float = 0.7
    model: str | None = None


class GenerateResponse(BaseModel):
    output: str
    model: str
    latency_ms: float
    tokens_in: int
    tokens_out: int


def append_request_to_log(prompt: str) -> None:
    entry = {
        "prompt": prompt,
        "ts": time.time(),
    }
    with REQUEST_LOG.open("a") as f:
        f.write(json.dumps(entry) + "\n")


@app.post("/generate", response_model=GenerateResponse)
def generate(req: GenerateRequest):
    started = time.time()

    model_name = req.model or settings.default_model
    output, tokens_in, tokens_out = models.generate(
        prompt=req.prompt,
        model_name=model_name,
        max_tokens=req.max_tokens,
        temperature=req.temperature,
    )

    elapsed = (time.time() - started) * 1000

    REQUEST_COUNT.labels(model=model_name, status="ok").inc()
    REQUEST_LATENCY.labels(model=model_name).observe(elapsed / 1000)
    TOKENS_IN.labels(model=model_name).inc(tokens_in)
    TOKENS_OUT.labels(model=model_name).inc(tokens_out)

    append_request_to_log(req.prompt)

    return GenerateResponse(
        output=output,
        model=model_name,
        latency_ms=elapsed,
        tokens_in=tokens_in,
        tokens_out=tokens_out,
    )


@app.get("/health")
@app.get("/healthz")
def health():
    return {"status": "ok", "model": settings.default_model}