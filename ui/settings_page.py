from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox,
    QSlider, QFormLayout, QFrame, QPushButton, QLineEdit
)
from PySide6.QtCore import Qt, Signal
from ui.widgets.gradient_button import GradientButton


class Separator(QFrame):
    def __init__(self):
        super().__init__()
        self.setFrameShape(QFrame.HLine)
        self.setStyleSheet("color: #383a40; margin: 12px 0px;")


class SettingsPage(QWidget):
    theme_changed = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(0)

        layout.addWidget(QLabel("<h2 style='color:white'>Settings</h2>"))
        layout.addSpacing(16)

        # ── Appearance ─────────────────────────────────────────────────
        layout.addWidget(QLabel("<b style='color:#8A2BE2;font-size:13px'>APPEARANCE</b>"))
        layout.addWidget(Separator())

        form = QFormLayout()
        form.setLabelAlignment(Qt.AlignLeft)
        form.setHorizontalSpacing(20)

        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["dark", "light", "cyberpunk"])
        self.theme_combo.setFixedWidth(200)
        self.theme_combo.currentTextChanged.connect(self.theme_changed.emit)
        form.addRow("Theme:", self.theme_combo)

        layout.addLayout(form)
        layout.addSpacing(20)

        # ── Model ───────────────────────────────────────────────────────
        layout.addWidget(QLabel("<b style='color:#8A2BE2;font-size:13px'>AI MODEL</b>"))
        layout.addWidget(Separator())

        mform = QFormLayout()
        mform.setHorizontalSpacing(20)

        self.model_combo = QComboBox()
        self.model_combo.addItems([
            "llama-3.3-70b-versatile",
            "llama-3.1-70b-versatile",
            "mixtral-8x7b-32768",
        ])
        self.model_combo.setFixedWidth(260)
        mform.addRow("Groq Model:", self.model_combo)

        self.temp_slider = QSlider(Qt.Horizontal)
        self.temp_slider.setRange(0, 100)
        self.temp_slider.setValue(30)
        self.temp_slider.setFixedWidth(200)
        self.temp_label = QLabel("0.30")
        self.temp_slider.valueChanged.connect(
            lambda v: self.temp_label.setText(f"{v/100:.2f}")
        )
        row_w = QWidget()
        row_l = QHBoxLayout(row_w)
        row_l.setContentsMargins(0, 0, 0, 0)
        row_l.addWidget(self.temp_slider)
        row_l.addWidget(self.temp_label)
        row_l.addStretch()
        mform.addRow("Temperature:", row_w)

        layout.addLayout(mform)
        layout.addSpacing(20)

        # ── API Keys ────────────────────────────────────────────────────
        layout.addWidget(QLabel("<b style='color:#8A2BE2;font-size:13px'>API KEYS</b>"))
        layout.addWidget(Separator())

        kform = QFormLayout()
        kform.setHorizontalSpacing(20)

        self.groq_key_input = QLineEdit()
        self.groq_key_input.setEchoMode(QLineEdit.Password)
        self.groq_key_input.setPlaceholderText("sk-...")
        self.groq_key_input.setFixedWidth(340)
        kform.addRow("Groq API Key:", self.groq_key_input)

        layout.addLayout(kform)
        layout.addSpacing(24)

        save_btn = GradientButton("Save Settings")
        save_btn.setFixedWidth(160)
        save_btn.clicked.connect(self._save)
        layout.addWidget(save_btn)

        layout.addStretch()

        # Populate from .env if possible
        self._load_from_env()

    def _load_from_env(self):
        import os, dotenv
        dotenv.load_dotenv()
        key = os.getenv("GROQ_API_KEY", "")
        if key and "paste_your" not in key:
            self.groq_key_input.setText(key)

    def _save(self):
        from dotenv import dotenv_values, set_key
        env_path = ".env"
        key = self.groq_key_input.text().strip()
        if key:
            set_key(env_path, "GROQ_API_KEY", key)
        from ui.widgets.notification import NotificationPopup
        popup = NotificationPopup("Settings", "Settings saved successfully.")
        popup.show_toast()
