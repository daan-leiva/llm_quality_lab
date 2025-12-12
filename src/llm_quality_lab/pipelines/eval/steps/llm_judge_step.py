from zenml import step

from llm_quality_lab.app.judge_settings import judge_settings

try:
    import openai as openTest
    from openai import OpenAI
    print("OpenAI version used: ", openTest.__version__)
    _HAS_OPENAI = True
except Exception as e:
    print("Couldn't access open AI\nError:\n", e)
    _HAS_OPENAI = False


@step
def judge_batch(api_results: list[dict]) -> float:
    print("judge_provider:", judge_settings.judge_provider)
    print("openai_model:", judge_settings.openai_model)
    print("has openai:", _HAS_OPENAI)
    """
    Judge the batch.
    If LLM_JUDGE_PROVIDER=openai and we have a key, call OpenAI and average the scores.
    Otherwise use the fallback rule based judge.
    """
    if judge_settings.judge_provider == "openai" and judge_settings.openai_api_key and _HAS_OPENAI:
        print("Entered open AI")
        client = OpenAI(api_key=judge_settings.openai_api_key)
        scores = []
        for r in api_results:
            prompt = _build_judge_prompt(r["prompt"], r["output"])
            resp = client.chat.completions.create(
                model=judge_settings.openai_model,
                messages=[
                    {"role": "system", "content": "You are a strict evaluator of assistent outputs. Return JSON only."},
                    {"role": "user", "content":prompt},
                ],
                response_format={"type":"json_object"}
            )
            content = resp.choices[0].message.content
            print("prompt: ", prompt)
            print("output: ", r['output'])
            print("[judge_batch] raw openai content:", content)
            # content is expected to be like {"score": 4, "explanation": "..."}
            try:
                import json
                data = json.loads(content)
                score = float(data.get("score", 0.0))
            except Exception:
                score = 0.0
            scores.append(score)
        # if empty return 0.0
        if not scores:
            return 0.0
        return float(sum(scores) / len(scores))
    else:
        # fallback
        scores = []
        for r in api_results:
            out = r["output"]
            if not out:
                scores.append(0.0)
            elif len(out.split()) < 3:
                scores.append(0.5)
            else:
                scores.append(1.0)
        if not scores:
            return 0.0
        return float(sum(scores) / len(scores))
    

def _build_judge_prompt(user_prompt: str, model_output: str) -> str:
    return (
        "You will receive a user_prompt and a model_output.\n"
        "Evaluate how well the model_output answers or satisfies the user_prompt.\n"
        "Return a JSON object with a numeric field named score from 0 to 5, "
        "where 5 is perfect and 0 is unusable.\n\n"
        f"user_prompt: {user_prompt}\n"
        f"model_output: {model_output}\n"
    )