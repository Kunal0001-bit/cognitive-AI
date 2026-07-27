from PySide6.QtWidgets import QApplication

# ── Pure-QSS themes — no external packages, works on Python 3.12+ ──────────

_DARK = """
QWidget          { background-color: #111214; color: #dcddde; font-size: 13px; }
QMainWindow      { background-color: #111214; }
QDialog          { background-color: #1e1f22; }
QScrollArea      { background: transparent; border: none; }
QScrollBar:vertical   { background:#1a1a1a; width:8px; border-radius:4px; }
QScrollBar::handle:vertical { background:#3a3a3a; border-radius:4px; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height:0; }
QLineEdit  {
    background-color: #2b2d31;
    border: 1px solid #383a40;
    border-radius: 8px;
    padding: 6px 10px;
    color: #dcddde;
    selection-background-color: #8A2BE2;
}
QLineEdit:focus { border: 1px solid #8A2BE2; }
QTextEdit  {
    background-color: #1e1f22;
    border: 1px solid #383a40;
    border-radius: 8px;
    padding: 6px;
    color: #dcddde;
    selection-background-color: #8A2BE2;
}
QPushButton {
    background-color: #2b2d31;
    border: 1px solid #383a40;
    border-radius: 6px;
    padding: 6px 16px;
    color: #dcddde;
}
QPushButton:hover   { background-color: #383a40; color: white; }
QPushButton:pressed { background-color: #1e1f22; }
QPushButton:disabled{ color: #555; }
QComboBox {
    background-color: #2b2d31;
    border: 1px solid #383a40;
    border-radius: 6px;
    padding: 4px 8px;
    color: #dcddde;
}
QComboBox::drop-down { border: none; }
QComboBox QAbstractItemView {
    background-color: #2b2d31;
    selection-background-color: #8A2BE2;
    border: 1px solid #383a40;
    color: #dcddde;
}
QListWidget {
    background-color: #1e1f22;
    border: 1px solid #383a40;
    border-radius: 8px;
    color: #dcddde;
}
QListWidget::item:selected { background-color: #2b2d31; color: white; }
QListWidget::item:hover    { background-color: #2b2d31; }
QSlider::groove:horizontal {
    background: #383a40; height: 4px; border-radius: 2px;
}
QSlider::handle:horizontal {
    background: #8A2BE2; width: 14px; height: 14px;
    margin: -5px 0; border-radius: 7px;
}
QSlider::sub-page:horizontal { background: #8A2BE2; border-radius: 2px; }
QLabel { color: #dcddde; background: transparent; }
QFrame { background: transparent; }
QStackedWidget { background: transparent; }
QSplitter::handle { background: #383a40; }
"""

_LIGHT = """
QWidget    { background-color: #f2f3f5; color: #2e3338; font-size: 13px; }
QMainWindow{ background-color: #f2f3f5; }
QDialog    { background-color: #ffffff; }
QScrollArea{ background: transparent; border: none; }
QScrollBar:vertical  { background:#e0e0e0; width:8px; border-radius:4px; }
QScrollBar::handle:vertical { background:#b0b0b0; border-radius:4px; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height:0; }
QLineEdit {
    background-color: #ffffff;
    border: 1px solid #c7c8cd;
    border-radius: 8px;
    padding: 6px 10px;
    color: #2e3338;
    selection-background-color: #8A2BE2;
}
QLineEdit:focus { border: 1px solid #8A2BE2; }
QTextEdit {
    background-color: #ffffff;
    border: 1px solid #c7c8cd;
    border-radius: 8px;
    padding: 6px;
    color: #2e3338;
}
QPushButton {
    background-color: #e3e5e8;
    border: 1px solid #c7c8cd;
    border-radius: 6px;
    padding: 6px 16px;
    color: #2e3338;
}
QPushButton:hover   { background-color: #d7d9dc; }
QPushButton:pressed { background-color: #c7c8cd; }
QComboBox {
    background-color: #ffffff;
    border: 1px solid #c7c8cd;
    border-radius: 6px;
    padding: 4px 8px;
    color: #2e3338;
}
QComboBox QAbstractItemView {
    background-color: #ffffff;
    selection-background-color: #8A2BE2;
    border: 1px solid #c7c8cd;
    color: #2e3338;
}
QListWidget {
    background-color: #ffffff;
    border: 1px solid #c7c8cd;
    border-radius: 8px;
    color: #2e3338;
}
QListWidget::item:selected { background-color: #e3e5e8; }
QLabel  { color: #2e3338; background: transparent; }
QFrame  { background: transparent; }
QStackedWidget { background: transparent; }
"""

_CYBERPUNK = """
QWidget    { background-color: #09090b; color: #00ffcc; font-size: 13px; }
QMainWindow{ background-color: #09090b; }
QScrollArea{ background: transparent; border: none; }
QScrollBar:vertical  { background:#111; width:8px; border-radius:4px; }
QScrollBar::handle:vertical { background:#ff0055; border-radius:4px; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height:0; }
QLineEdit {
    background-color: #1a1a24;
    border: 1px solid #00ffcc;
    border-radius: 6px;
    padding: 6px 10px;
    color: #00ffcc;
}
QLineEdit:focus { border: 1px solid #ff0055; }
QTextEdit {
    background-color: #1a1a24;
    border: 1px solid #00ffcc;
    border-radius: 6px;
    padding: 6px;
    color: #00ffcc;
}
QPushButton {
    background-color: #1a1a24;
    border: 1px solid #ff0055;
    border-radius: 6px;
    padding: 6px 16px;
    color: #ff0055;
}
QPushButton:hover   { background-color: #ff0055; color: #000; }
QPushButton:pressed { background-color: #cc0044; color: #000; }
QComboBox {
    background-color: #1a1a24;
    border: 1px solid #00ffcc;
    border-radius: 6px;
    padding: 4px 8px;
    color: #00ffcc;
}
QComboBox QAbstractItemView {
    background-color: #1a1a24;
    selection-background-color: #ff0055;
    color: #00ffcc;
}
QListWidget {
    background-color: #1a1a24;
    border: 1px solid #00ffcc;
    border-radius: 6px;
    color: #00ffcc;
}
QListWidget::item:selected { background-color: #ff0055; color: #000; }
QLabel  { color: #00ffcc; background: transparent; }
QFrame  { background: transparent; }
QStackedWidget { background: transparent; }
"""

_THEMES = {
    "dark":      _DARK,
    "light":     _LIGHT,
    "cyberpunk": _CYBERPUNK,
}


class ThemeManager:
    @staticmethod
    def apply_theme(app: QApplication, theme: str = "dark"):
        qss = _THEMES.get(theme, _DARK)
        app.setStyleSheet(qss)
