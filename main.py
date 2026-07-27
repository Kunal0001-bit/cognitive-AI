"""
MAIN -- Bootstrap and run Cognitive AI V2.
"""

import sys
import logging
from config import LOG_DIR
from tools.registry import load_all_tools
from agent import CognitiveAgent

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f"{LOG_DIR}/agent.log", encoding="utf-8"),
        # We don't log DEBUG to console to keep the chat clean
        # but we could add a StreamHandler for it if we wanted.
    ]
)
logger = logging.getLogger(__name__)

def main():
    print("=" * 60)
    print(" Cognitive AI V2 -- Initializing...")
    print("=" * 60)
    
    # Dynamically load and register all tools
    load_all_tools()
    
    try:
        agent = CognitiveAgent()
    except Exception as e:
        print(f"\n[Fatal Error] Could not initialize agent: {e}")
        sys.exit(1)

    print(" Initialization Complete! Type 'exit' to quit.\n")

    while True:
        try:
            user_input = input("\nYou: ").strip()
            if user_input.lower() in ("exit", "quit", "q"):
                print("AI: Goodbye!")
                break
            if not user_input:
                continue

            reply = agent.chat(user_input)
            print(f"\nAI: {reply}")
            
        except KeyboardInterrupt:
            print("\nAI: Goodbye!")
            break
        except Exception as e:
            logger.error(f"Main loop error: {e}", exc_info=True)
            print(f"\n[System Error] {e}")

if __name__ == "__main__":
    main()
