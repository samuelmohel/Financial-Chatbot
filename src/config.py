from __future__ import annotations
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
TRADING_ECON_API_KEY = os.getenv("TRADING_ECON_API_KEY", "")
WORLD_BANK_API_BASE = os.getenv("WORLD_BANK_API_BASE", "https://api.worldbank.org/v2")

FINWISE_ENV = os.getenv("FINWISE_ENV", "development")
FINWISE_LOG_LEVEL = os.getenv("FINWISE_LOG_LEVEL", "INFO")

GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-70b-versatile")
