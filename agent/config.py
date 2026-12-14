"""Demo settings in one place. Everything can be changed with environment variables."""
import os
from pathlib import Path

# Project root folder (ai-agents-presentation/)
ROOT = Path(__file__).resolve().parent.parent


def load_env_file(path: Path):
    """Read KEY=VALUE lines from a .env file into the environment.
    Variables already set in the terminal win over the file."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue                      # skip empty lines and comments
        key, value = line.split("=", 1)
        value = value.strip().strip('"').strip("'")
        if value:
            os.environ.setdefault(key.strip(), value)


# Secrets (the API key) live in the .env file in the project root
load_env_file(ROOT / ".env")

# Model name; the default GPT-6 Luna is OpenAI's most cost-efficient model for simple, high-volume tasks
MODEL = os.getenv("AGENT_MODEL") or "gpt-6-luna"

# How much the model "thinks": none / low / medium / high.
# Less thinking = fewer tokens = cheaper and faster. "none" prints no [Thought] summaries.
REASONING_EFFORT = os.getenv("AGENT_REASONING_EFFORT") or "low"

# The OpenAI SDK reads OPENAI_API_KEY from the environment (filled from .env above)
API_KEY = os.getenv("OPENAI_API_KEY")

# Folders
INBOX_DIR = ROOT / "data" / "inbox"
OUTPUT_DIR = ROOT / "output"
SHEET_PATH = OUTPUT_DIR / "emails_summary.xlsx"
DRAFTS_DIR = OUTPUT_DIR / "drafts"
CALENDAR_PATH = OUTPUT_DIR / "calendar.json"

# Safety limit: the agent may not loop forever
MAX_STEPS = 40

# For the final report: how long one email takes a person by hand (minutes)
MANUAL_MINUTES_PER_EMAIL = 3
