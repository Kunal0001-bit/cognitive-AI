import time
import psutil
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QGridLayout
)
from PySide6.QtCore import Qt, QTimer


class StatCard(QFrame):
    def __init__(self, icon: str, title: str, value: str, accent: str = "#8A2BE2"):
        super().__init__()
        self.setStyleSheet(f"""
            QFrame {{
                background-color: #1e1f22;
                border: 1px solid #383a40;
                border-left: 3px solid {accent};
                border-radius: 10px;
                padding: 4px;
            }}
        """)
        layout = QVBoxLayout(self)
        top = QHBoxLayout()
        icon_lbl = QLabel(icon)
        icon_lbl.setStyleSheet("font-size: 22px;")
        title_lbl = QLabel(f"<small style='color:#888'>{title}</small>")
        top.addWidget(icon_lbl)
        top.addWidget(title_lbl)
        top.addStretch()
        self.value_lbl = QLabel(f"<b style='font-size:22px'>{value}</b>")
        layout.addLayout(top)
        layout.addWidget(self.value_lbl)

    def set_value(self, value: str):
        self.value_lbl.setText(f"<b style='font-size:22px'>{value}</b>")


class AnalyticsPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 20, 30, 20)

        layout.addWidget(QLabel("<h2 style='color:white'>Analytics</h2>"))
        layout.addSpacing(12)

        grid = QGridLayout()
        grid.setSpacing(16)

        self.cpu_card    = StatCard("🖥️", "CPU Usage",    "—%",    "#5865F2")
        self.ram_card    = StatCard("💾", "RAM Usage",    "—%",    "#57F287")
        self.model_card  = StatCard("🤖", "Active Model", "Groq",  "#8A2BE2")
        self.mem_card    = StatCard("🧠", "Memories",     "—",     "#FEE75C")

        grid.addWidget(self.cpu_card,   0, 0)
        grid.addWidget(self.ram_card,   0, 1)
        grid.addWidget(self.model_card, 0, 2)
        grid.addWidget(self.mem_card,   0, 3)

        layout.addLayout(grid)
        layout.addStretch()

        # Refresh system stats every 2 seconds
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._refresh_stats)
        self._timer.start(2000)
        self._refresh_stats()

        # Refresh memory count on first show
        self._refresh_memory()

    def _refresh_stats(self):
        try:
            self.cpu_card.set_value(f"{psutil.cpu_percent():.0f}%")
            self.ram_card.set_value(f"{psutil.virtual_memory().percent:.0f}%")
        except Exception:
            pass

    def _refresh_memory(self):
        try:
            from memory import Memory
            m = Memory()
            count = m.collection.count()
            self.mem_card.set_value(str(count))
        except Exception:
            pass

    def showEvent(self, event):
        super().showEvent(event)
        self._refresh_memory()
