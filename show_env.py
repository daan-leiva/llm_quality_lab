from pathlib import Path

from dotenv import dotenv_values

env_path = Path(".") / ".env"
cfg = dotenv_values(env_path)

for k, v in cfg.items():
    print(repr(k), repr(v))
