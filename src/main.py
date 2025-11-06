from __future__ import annotations
import argparse
from src.agents.controller_agent import ControllerAgent
from src.utils.logger import get_logger
from src.config import FINWISE_LOG_LEVEL

logger = get_logger("FinWise", FINWISE_LOG_LEVEL)

def run_cli() -> None:
    ctl = ControllerAgent()
    logger.info("[bold]Welcome to FinWise (Groq)[/bold] — type 'exit' to quit.")
    while True:
        try:
            q = input("\nYou: ").strip()
            if q.lower() in ("exit", "quit"):
                print("Goodbye!"); break
            if not q: continue
            ans = ctl.route(q)
            print("\nFinWise:\n" + ans)
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!"); break
        except Exception as e:
            logger.exception(e); print(f"Error: {e}")

def main() -> None:
    parser = argparse.ArgumentParser(description="FinWise — Agentic Financial Chatbot (Groq)")
    parser.add_argument("--web", action="store_true", help="(Deprecated) FastAPI web UI")
    args = parser.parse_args()
    run_cli()

if __name__ == "__main__":
    main()
