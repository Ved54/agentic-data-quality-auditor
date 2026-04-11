import os
from dotenv import load_dotenv

load_dotenv()


def _require(key: str) -> str:
    value = os.getenv(key)
    if not value:
        raise EnvironmentError(f"Required environment variable '{key}' is not set.")
    return value


# ─── Postgres (Neon) ─────────────────────────────────────────────────────────
DATABASE_URL: str = _require("DATABASE_URL")

# ─── Spark ───────────────────────────────────────────────────────────────────
SPARK_MASTER: str = os.getenv("SPARK_MASTER", "local[*]")
SPARK_APP_NAME: str = os.getenv("SPARK_APP_NAME", "DataQualityAuditor")

# ─── Data paths ──────────────────────────────────────────────────────────────
DATA_MOCK_PATH: str = os.getenv("DATA_MOCK_PATH", "data/mock")
DATA_REPORTS_PATH: str = os.getenv("DATA_REPORTS_PATH", "data/reports")

# ─── Agent / LLM ─────────────────────────────────────────────────────────────
ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "")
LLM_MODEL: str = os.getenv("LLM_MODEL", "claude-sonnet-4-6")
