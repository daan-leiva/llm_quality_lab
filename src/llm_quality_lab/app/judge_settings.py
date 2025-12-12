from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# figure out the project root from this file location
# src/llm_quality_lab/app/judge_settings.py
# project root is three levels up
PROJECT_ROOT = Path(__file__).resolve().parents[3]
ENV_FILE = PROJECT_ROOT / ".env"

# try to lead .env if installed
try:
    from dotenv import load_dotenv

    if ENV_FILE.exists():
        load_dotenv(ENV_FILE)
        print(".env file successfuly loaded")
    else:
        print(".env does not exist")
except Exception:
    # skip otherwise
    print(".env file NOT loaded")
    pass


class JudgeSettings(BaseSettings):
    judge_provider: str = "none" # values: none, openai
    openai_api_key: str | None = None
    openai_model: str = "gpt-4o-mini"

    #class Config:
    #    env_prefix = "LLM_JUDGE_"

    # pydantic settings v2 style
    model_config = SettingsConfigDict(
        env_prefix="LLM_JUDGE_",
        env_file=str(ENV_FILE),
        extra="ignore",
    )

judge_settings = JudgeSettings()