def generate(
    prompt: str,
    model_name: str,
    max_tokens: int = 128,
    temperature: float = 0.7,
):
    prompt_l = prompt.lower()

    # quick way to toggle quality for testing
    quality = 5  # change to 1 or 3 to see judge scores change

    if "manufacturing defect" in prompt_l:
        if quality == 1:
            output = "There is a problem in manufacturing and it causes issues."
        elif quality == 3:
            output = (
                "The part sometimes leaves one of the operations out of tolerance. "
                "This creates rework and slows final assembly. The summary should mention where it was found "
                "and what the effect is."
            )
        else:
            output = (
                "The defect appears when a part exits a machining or assembly step with dimensions outside tolerance, "
                "often due to tool wear or setup drift. This forces rework, increases cycle time, and can block final "
                "assembly. A good summary should name the operation where it was detected, the suspected cause, and the "
                "impact on throughput."
            )

    elif "drift detector" in prompt:
        if quality == 1:
            output = "It finds drift."
        elif quality == 3:
            output = (
                "A drift detector watches production data and compares it to what the model was trained on. "
                "If they start to look different it can tell you."
            )
        else:
            output = (
                "A drift detector continuously monitors incoming data or model predictions and compares their distribution "
                "to the original training distribution. When the difference becomes statistically significant it raises an alert "
                "so you can retrain or update the model before performance drops."
            )

    elif "JSON spec for a customer ticket" in prompt:
        if quality == 1:
            output = '{ "ticket": "something" }'
        elif quality == 3:
            output = (
                '{ "ticket_id": "string", "subject": "string", "description": "string" }'
            )
        else:
            output = (
                '{ "ticket_id": "string", "customer_id": "string", "subject": "string", '
                '"description": "string", "priority": "low|medium|high", '
                '"status": "open|in_progress|closed", "created_at": "ISO8601 timestamp" }'
            )

    else:
        output = "I do not have a rule for this prompt yet."

    tokens_in = len(prompt.split())
    tokens_out = len(output.split())
    return output, tokens_in, tokens_out
