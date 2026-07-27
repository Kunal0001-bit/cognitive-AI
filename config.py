import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Base directories
BASE_DIR = Path(__file__).parent.resolve()
MEMORY_PATH = os.getenv("MEMORY_PATH", str(BASE_DIR / "memory_store"))
LOG_DIR = os.getenv("LOG_DIR", str(BASE_DIR / "logs"))
DATA_DIR = os.getenv("DATA_DIR", str(BASE_DIR / "data"))

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# App Configurations
DEFAULT_BROWSER = os.getenv("DEFAULT_BROWSER", "")
N8N_HOST = os.getenv("N8N_HOST", "http://localhost:5678")

# Ensure necessary directories exist
for directory in [MEMORY_PATH, LOG_DIR, DATA_DIR]:
    Path(directory).mkdir(parents=True, exist_ok=True)
