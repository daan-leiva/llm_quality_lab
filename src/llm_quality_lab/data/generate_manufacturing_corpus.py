import json
from datetime import datetime, timezone
from pathlib import Path

SYNTHETIC_QA = [
    {
        "question": "What is a common root cause for an out of tolerance bore on a machined part",
        "answer": "Most cases are linked to tool wear on the finishing operation. Verify runout and offsets for the finishing operation.",
        "tags": ["machining", "bore", "tool wear"],
    },
    {
        "question": "Which operation often introduces surface finish defects on bracket parts",
        "answer": "Check the milling operation for incorrect feed and coolant. Vibration at that step shows up as finish issues.",
        "tags": ["surface finish", "milling"],
    },
    {
        "question": "How can a supplier change affect hole concentricity",
        "answer": "Material hardness and straightness changes can affect turning which in turn affects concentricity.",
        "tags": ["supplier", "concentricity", "material"],
    },
    {
        "question": "Explain how an LLM drift detector works for manufacturing queries",
        "answer": "It embeds recent user queries and compares against a reference window. When queries mention new parts or operations the distance grows and the detector reports drift.",
        "tags": ["llm", "drift", "monitoring"],
    },
]

def write_corpus(out_path: str = "data/manufacturing_qa.jsonl") -> None:
    out_file = Path(out_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)

    with out_file.open("w") as f:
        for item in SYNTHETIC_QA:
            obj = dict(item)
            obj["ts"] = datetime.now(timezone.utc).isoformat()
            f.write(json.dumps(obj) + '\n')

if __name__ == "__main__":
    write_corpus()