from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame,
    QScrollArea, QListWidget, QListWidgetItem
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class ProfilePage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(30, 20, 30, 20)

        # ── Header ──────────────────────────────────────────────────────
        header = QHBoxLayout()
        avatar = QLabel("🤖")
        avatar.setAlignment(Qt.AlignCenter)
        avatar.setFixedSize(80, 80)
        avatar.setStyleSheet("""
            QLabel {
                background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                    stop:0 #8A2BE2, stop:1 #4B0082);
                border-radius: 40px;
                font-size: 36px;
            }
        """)

        info = QVBoxLayout()
        self.name_lbl = QLabel("<h2 style='margin:0'>Cognitive AI User</h2>")
        self.sub_lbl  = QLabel("<small style='color:#888'>Local assistant — Groq Llama 3.3</small>")
        info.addWidget(self.name_lbl)
        info.addWidget(self.sub_lbl)
        info.addStretch()

        header.addWidget(avatar)
        header.addSpacing(20)
        header.addLayout(info)
        header.addStretch()
        outer.addLayout(header)
        outer.addSpacing(24)

        # ── Stats row ───────────────────────────────────────────────────
        stats_row = QHBoxLayout()
        for label, value in [("Memories", "—"), ("Sessions", "—"), ("Tools Used", "—")]:
            card = QFrame()
            card.setStyleSheet("""
                QFrame {
                    background:#1e1f22; border:1px solid #383a40;
                    border-radius:10px;
                }
            """)
            cl = QVBoxLayout(card)
            cl.addWidget(QLabel(f"<b style='font-size:24px'>{value}</b>"))
            cl.addWidget(QLabel(f"<small style='color:#888'>{label}</small>"))
            stats_row.addWidget(card)
        outer.addLayout(stats_row)
        outer.addSpacing(24)

        # ── Goals & Projects (placeholder) ──────────────────────────────
        outer.addWidget(QLabel("<b style='color:#8A2BE2;font-size:13px'>GOALS</b>"))
        outer.addSpacing(6)
        self.goals_list = QListWidget()
        self.goals_list.setFixedHeight(120)
        self.goals_list.setStyleSheet("""
            QListWidget {
                background:#1e1f22; border:1px solid #383a40; border-radius:8px;
            }
            QListWidget::item { padding:8px; }
        """)
        for goal in ["Learn PySide6", "Build Cognitive AI V3", "Automate daily workflows"]:
            QListWidgetItem(f"🎯  {goal}", self.goals_list)
        outer.addWidget(self.goals_list)

        outer.addStretch()
