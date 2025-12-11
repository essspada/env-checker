from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List

# Default required keys (fallback if scan finds nothing)
REQUIRED_KEYS = ["API_KEY", "API_SECRET"]
# Optional keys printed only if set here
OPTIONAL_KEYS: List[str] = []

ROOT_DIR = Path(__file__).resolve().parent
ENV_PATH = ROOT_DIR / ".env"
EXAMPLE_PATH = ROOT_DIR / ".env.example"


@dataclass
class EnvReport:
    missing: List[str]
    present: List[str]
    optional_missing: List[str]
