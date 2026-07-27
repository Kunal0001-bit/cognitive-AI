"""
launcher.py — Entry point for Cognitive AI V3 Desktop.

Run:  python launcher.py
"""

import sys
import logging
from pathlib import Path

# Ensure project root is on the path (important when run from sub-dirs)
sys.path.insert(0, str(Path(__file__).parent))

from config import LOG_DIR
from tools.registry import load_all_tools
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QFont

# ── Logging ─────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(f"{LOG_DIR}/app.log", encoding="utf-8"),
    ],
)
logger = logging.getLogger("launcher")


def main():
    # Load all tool modules so their @register_tool decorators fire
    load_all_tools()

    app = QApplication(sys.argv)
    app.setApplicationName("Cognitive AI")
    app.setApplicationVersion("3.0")

    # Global font — use system default but bump size slightly
    font = QFont()
    font.setPointSize(10)
    app.setFont(font)

    # Lazy import so PySide6 is fully initialised first
    from ui.main_window import MainWindow
    window = MainWindow(app)
    window.show()

    logger.info("Cognitive AI V3 started.")
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
