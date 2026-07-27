from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QFrame
)
from PySide6.QtCore import Qt, Signal, QPropertyAnimation, QEasingCurve
from PySide6.QtGui import QCursor, QFont

NAV_ITEMS = [
    ("💬", "Chat"),
    ("🧠", "Memory"),
    ("🛠️", "Tools"),
    ("⚙️", "Workflow"),
    ("📊", "Analytics"),
    ("👤", "Profile"),
    ("⚙️", "Settings"),
]

EXPANDED_W  = 220
COLLAPSED_W = 64


class NavButton(QPushButton):
    def __init__(self, icon: str, label: str):
        super().__init__()
        self._icon  = icon
        self._label = label
        self._expanded = True
        self.setCursor(QCursor(Qt.PointingHandCursor))
        self.setCheckable(True)
        self._apply_style()

    def _apply_style(self):
        txt = f"  {self._icon}  {self._label}" if self._expanded else f" {self._icon}"
        self.setText(txt)
        self.setFixedHeight(44)
        self.setStyleSheet("""
            QPushButton {
                text-align: left;
                border: none;
                border-radius: 8px;
                padding: 0px 12px;
                color: #b9bbbe;
                font-size: 14px;
                background: transparent;
            }
            QPushButton:hover {
                background-color: #2b2d31;
                color: white;
            }
            QPushButton:checked {
                background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
                    stop:0 #3c1f6b, stop:1 #2b2d31);
                color: white;
                border-left: 3px solid #8A2BE2;
            }
        """)

    def set_expanded(self, expanded: bool):
        self._expanded = expanded
        self._apply_style()


class Sidebar(QWidget):
    page_changed = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._expanded = True
        self.setFixedWidth(EXPANDED_W)
        self.setStyleSheet("""
            QWidget {
                background-color: #111214;
                border-right: 1px solid #1a1a24;
            }
        """)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(8, 8, 8, 8)
        outer.setSpacing(4)

        # ── Logo row ────────────────────────────────────────────────────
        logo_row = QHBoxLayout()
        self._logo = QLabel("⬡  Cognitive AI")
        self._logo.setStyleSheet("""
            font-size: 15px; font-weight: bold;
            color: #8A2BE2; padding: 8px 4px;
        """)
        logo_row.addWidget(self._logo)
        logo_row.addStretch()

        toggle_btn = QPushButton("◀")
        toggle_btn.setFixedSize(28, 28)
        toggle_btn.setCursor(QCursor(Qt.PointingHandCursor))
        toggle_btn.setStyleSheet("""
            QPushButton {
                background:#1e1f22; border:1px solid #383a40;
                border-radius:6px; color:#888;
            }
            QPushButton:hover { color:white; background:#2b2d31; }
        """)
        toggle_btn.clicked.connect(self.toggle)
        self._toggle_btn = toggle_btn
        logo_row.addWidget(toggle_btn)
        outer.addLayout(logo_row)

        outer.addSpacing(8)

        # ── Nav buttons ─────────────────────────────────────────────────
        self._buttons: dict[str, NavButton] = {}
        for icon, label in NAV_ITEMS:
            btn = NavButton(icon, label)
            btn.clicked.connect(lambda checked, l=label: self._select(l))
            self._buttons[label] = btn
            outer.addWidget(btn)

        outer.addStretch()

        # ── Version tag ─────────────────────────────────────────────────
        self._ver_lbl = QLabel("v3.0")
        self._ver_lbl.setAlignment(Qt.AlignCenter)
        self._ver_lbl.setStyleSheet("color:#444; font-size:11px; padding:4px;")
        outer.addWidget(self._ver_lbl)

        # Select Chat by default
        self._select("Chat")

    def _select(self, label: str):
        for lbl, btn in self._buttons.items():
            btn.setChecked(lbl == label)
        self.page_changed.emit(label)

    def toggle(self):
        self._expanded = not self._expanded
        target_w = EXPANDED_W if self._expanded else COLLAPSED_W

        self._anim = QPropertyAnimation(self, b"minimumWidth")
        self._anim.setDuration(200)
        self._anim.setStartValue(self.width())
        self._anim.setEndValue(target_w)
        self._anim.setEasingCurve(QEasingCurve.OutCubic)
        self._anim.start()

        self._anim2 = QPropertyAnimation(self, b"maximumWidth")
        self._anim2.setDuration(200)
        self._anim2.setStartValue(self.width())
        self._anim2.setEndValue(target_w)
        self._anim2.setEasingCurve(QEasingCurve.OutCubic)
        self._anim2.start()

        self._logo.setVisible(self._expanded)
        self._ver_lbl.setVisible(self._expanded)
        self._toggle_btn.setText("◀" if self._expanded else "▶")

        for btn in self._buttons.values():
            btn.set_expanded(self._expanded)
