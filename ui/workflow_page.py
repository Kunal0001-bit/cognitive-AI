from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTextEdit, QSplitter, QFrame
)
from PySide6.QtCore import Qt
from ui.widgets.gradient_button import GradientButton


class WorkflowPage(QWidget):
    """n8n Workflow Generator — plain text canvas for now; the AI brain generates full JSON."""

    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 20, 30, 20)

        layout.addWidget(QLabel("<h2 style='color:white'>n8n Workflow Generator</h2>"))
        layout.addWidget(QLabel(
            "<small style='color:#888'>Describe the automation you want and the AI will generate a complete n8n JSON workflow.</small>"
        ))
        layout.addSpacing(12)

        splitter = QSplitter(Qt.Vertical)

        # Input area
        top = QFrame()
        top.setStyleSheet("background:#1e1f22; border:1px solid #383a40; border-radius:10px;")
        tl = QVBoxLayout(top)
        tl.addWidget(QLabel("<b>Describe your workflow:</b>"))
        self.prompt_box = QTextEdit()
        self.prompt_box.setPlaceholderText(
            "e.g. 'Create a workflow that: reads emails from Gmail, extracts attachments, "
            "uploads them to Google Drive, and sends a WhatsApp notification.'"
        )
        self.prompt_box.setFixedHeight(120)
        tl.addWidget(self.prompt_box)

        btn_row = QHBoxLayout()
        gen_btn = GradientButton("⚡  Generate Workflow")
        gen_btn.clicked.connect(self._generate)
        save_btn = QPushButton("💾  Save JSON")
        save_btn.setStyleSheet("padding:10px 20px; border-radius:8px;")
        save_btn.clicked.connect(self._save)
        btn_row.addWidget(gen_btn)
        btn_row.addWidget(save_btn)
        btn_row.addStretch()
        tl.addLayout(btn_row)

        # Output area
        bottom = QFrame()
        bottom.setStyleSheet("background:#1e1f22; border:1px solid #383a40; border-radius:10px;")
        bl = QVBoxLayout(bottom)
        bl.addWidget(QLabel("<b>Generated Workflow JSON:</b>"))
        self.output_box = QTextEdit()
        self.output_box.setReadOnly(True)
        self.output_box.setFont(__import__("PySide6.QtGui", fromlist=["QFont"]).QFont("Consolas", 11))
        self.output_box.setPlaceholderText("Workflow JSON will appear here…")
        bl.addWidget(self.output_box)

        splitter.addWidget(top)
        splitter.addWidget(bottom)
        layout.addWidget(splitter)

    def _generate(self):
        prompt = self.prompt_box.toPlainText().strip()
        if not prompt:
            return
        self.output_box.setPlainText("Generating… (send this prompt to the Chat page for the AI to build the workflow JSON)")

    def _save(self):
        content = self.output_box.toPlainText().strip()
        if not content or content.startswith("Generating"):
            return
        from pathlib import Path
        from config import DATA_DIR
        import json, time
        path = Path(DATA_DIR) / f"workflow_{int(time.time())}.json"
        try:
            json.loads(content)  # validate
            path.write_text(content, encoding="utf-8")
            from ui.widgets.notification import NotificationPopup
            NotificationPopup("Saved", f"Workflow saved to {path.name}").show_toast()
        except Exception as e:
            from ui.widgets.notification import NotificationPopup
            NotificationPopup("Error", f"Invalid JSON: {e}").show_toast()
