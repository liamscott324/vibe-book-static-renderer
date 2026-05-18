import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

PROJECT_ROOT = Path(__file__).parent.parent
BATCH_PROCESS_DIR = PROJECT_ROOT / "batch-process"
RENDERED_DIR = PROJECT_ROOT / "rendered"
LOGS_DIR = PROJECT_ROOT / "logs"
TEMPLATES_DIR = PROJECT_ROOT / "src" / "templates"
STATIC_DIR = PROJECT_ROOT / "src" / "static"

BATCH_PROCESS_DIR.mkdir(exist_ok=True)
RENDERED_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

class LLMConfig:
    PROVIDER = os.getenv("LLM_PROVIDER", "openai-compatible")
    BASE_URL = os.getenv("LLM_BASE_URL", "http://qwen.printyourfood.com/v1")
    API_KEY = os.getenv("LLM_API_KEY", "")
    MODEL = os.getenv("LLM_MODEL", "cyankiwi/Qwen3.5-27B-AWQ-4bit")
    TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0.1"))
    MAX_TOKENS = int(os.getenv("LLM_MAX_TOKENS", "4096"))
    TIMEOUT_SECONDS = int(os.getenv("LLM_TIMEOUT_SECONDS", "300"))
    MAX_RETRIES = int(os.getenv("LLM_MAX_RETRIES", "5"))
    
    @classmethod
    def validate(cls) -> bool:
        if not cls.API_KEY:
            raise ValueError("LLM_API_KEY is required in .env file")
        if not cls.BASE_URL:
            raise ValueError("LLM_BASE_URL is required in .env file")
        if not cls.MODEL:
            raise ValueError("LLM_MODEL is required in .env file")
        return True

TRANSLATION_CACHE_FILE = LOGS_DIR / "translation_cache.json"
