FROM python:3.10-slim

WORKDIR /app

COPY pyproject.toml /app/
COPY src /app/src

RUN pip install --no-cache-dir uvicorn fastapi prometheus-client zenml mlflow sentence-transformers pydantic==2.7.4 pydantic-settings==2.2.1

ENV PYTHONPATH=/app/src

CMD ["uvicorn", "llm_quality_lab.app.main:app", "--host", "0.0.0.0", "--port", "8000"]