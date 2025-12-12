from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    default_model: str = "dummy-llm"
    model_path: str | None = None

    class Config:
        env_prefix = "LLM_"


settings = Settings()