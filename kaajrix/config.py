"""Central settings. Override any of them with environment variables."""
import os
from pathlib import Path

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
MODEL_MAIN = os.getenv("KAAJRIX_MODEL_MAIN", "qwen2.5:7b-instruct")  # quality work
MODEL_FAST = os.getenv("KAAJRIX_MODEL_FAST", "qwen2.5:3b-instruct")  # bulk extraction
DATA_DIR = Path(os.getenv("KAAJRIX_DATA_DIR", "data"))
MASTER_PROFILE_PATH = DATA_DIR / "master_profile.json"
