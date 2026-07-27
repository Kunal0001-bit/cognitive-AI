from PySide6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QStackedWidget, QLabel, QPushButton, QSizePolicy
)
from PySide6.QtCore import Qt, QPoint
from PySide6.QtGui import QIcon, QFont

from ui.sidebar    import Sidebar
from ui.chat_page  import ChatPage
from ui.memory_page import MemoryPage
from ui.tools_page  import ToolsPage
from ui.settings_page import SettingsPage
from ui.analytics_page import AnalyticsPage
from ui.profile_page   import ProfilePage
from ui.workflow_page  import WorkflowPage
from ui.theme_manager  import ThemeManager
from ui.widgets.status_bar   import StatusBar
from ui.widgets.command_palette import CommandPalette


class TitleBar(QWidget):
    """Custom frameless title bar."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(36)
        self._drag_pos = QPoint()
        self.setStyleSheet("background-color: #0d0d12;")

        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 0, 8, 0)
        layout.setSpacing(0)

        # App name
        title = QLabel("⬡  Cognitive AI V3")
        title.setStyleSheet("color: #8A2BE2; font-weight: bold; font-size: 13px;")
        layout.addWidget(title)
        layout.addStretch()

        # Shortcut hint
        hint = QLabel("Ctrl+K")
        hint.setStyleSheet("color: #444; font-size: 11px; margin-right: 12px;")
        layout.addWidget(hint)

        # Window controls
        for symbol, slot, color in [
            ("─", self._minimize, "#888"),
            ("□", self._maximize, "#888"),
            ("✕", self._close,    "#ed4245"),
        ]:
            btn = QPushButton(symbol)
            btn.setFixedSize(28, 28)
            btn.setStyleSheet(f"""
                QPushButton {{
                    background: transparent; border: none;
                    color: {color}; font-size: 14px; border-radius: 4px;
                }}
                QPushButton:hover {{ background: #2b2d31; }}
            """)
            btn.clicked.connect(slot)
            layout.addWidget(btn)

    def _minimize(self): self.window().showMinimized()
    def _maximize(self):
        w = self.window()
        w.showNormal() if w.isMaximized() else w.showMaximized()
    def _close(self): self.window().close()

    # Enable dragging
    def mousePressEvent(self, e):
        if e.button() == Qt.LeftButton:
            self._drag_pos = e.globalPosition().toPoint() - self.window().frameGeometry().topLeft()

    def mouseMoveEvent(self, e):
        if e.buttons() == Qt.LeftButton and not self._drag_pos.isNull():
            self.window().move(e.globalPosition().toPoint() - self._drag_pos)


class MainWindow(QMainWindow):
    def __init__(self, app):
        super().__init__()
        self._app = app
        self._current_theme = "dark"
        ThemeManager.apply_theme(app, "dark")

        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Window)
        self.setAttribute(Qt.WA_TranslucentBackground, False)
        self.resize(1280, 820)
        self.setMinimumSize(900, 600)
        self.setWindowTitle("Cognitive AI V3")

        # Central container
        root = QWidget()
        root.setObjectName("root")
        root_layout = QVBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # Title bar
        self._title_bar = TitleBar(self)
        root_layout.addWidget(self._title_bar)

        # Body: sidebar + pages
        body = QHBoxLayout()
        body.setContentsMargins(0, 0, 0, 0)
        body.setSpacing(0)

        self._sidebar = Sidebar()
        self._sidebar.page_changed.connect(self._switch_page)

        self._stack = QStackedWidget()
        self._stack.setContentsMargins(0, 0, 0, 0)

        self._pages: dict[str, QWidget] = {
            "Chat":      ChatPage(),
            "Memory":    MemoryPage(),
            "Tools":     ToolsPage(),
            "Workflow":  WorkflowPage(),
            "Analytics": AnalyticsPage(),
            "Profile":   ProfilePage(),
            "Settings":  SettingsPage(),
        }
        for page in self._pages.values():
            self._stack.addWidget(page)

        # Wire settings theme change
        self._pages["Settings"].theme_changed.connect(self._change_theme)

        body.addWidget(self._sidebar)
        body.addWidget(self._stack)
        body_widget = QWidget()
        body_widget.setLayout(body)
        root_layout.addWidget(body_widget, 1)

        # Status bar
        self._status_bar = StatusBar()
        root_layout.addWidget(self._status_bar)

        self.setCentralWidget(root)

        # Command palette (Ctrl+K)
        self._palette = None

    # ── Page navigation ─────────────────────────────────────────────────
    def _switch_page(self, name: str):
        page = self._pages.get(name)
        if page:
            self._stack.setCurrentWidget(page)
            self._status_bar.set_status(f"Page: {name}")

    def _change_theme(self, theme: str):
        self._current_theme = theme
        ThemeManager.apply_theme(self._app, theme)

    # ── Keyboard shortcuts ───────────────────────────────────────────────
    def keyPressEvent(self, event):
        if event.modifiers() == Qt.ControlModifier and event.key() == Qt.Key_K:
            self._open_palette()
        else:
            super().keyPressEvent(event)

    def _open_palette(self):
        palette = CommandPalette(self)
        # Center it
        palette.move(
            self.x() + (self.width()  - palette.width())  // 2,
            self.y() + (self.height() - palette.height())  // 3,
        )
        if palette.exec():
            cmd = palette.selected_command
            if cmd:
                self._status_bar.set_status(f"Command: {cmd}")
                # Route /open commands to chat
                if cmd.startswith("/open"):
                    app_name = cmd.replace("/open", "").strip()
                    chat = self._pages["Chat"]
                    self._stack.setCurrentWidget(chat)
                    chat.input_box.setText(f"open {app_name}")
                    chat.send_message()
