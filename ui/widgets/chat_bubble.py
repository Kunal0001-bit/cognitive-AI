from PySide6.QtWidgets import QWidget, QVBoxLayout, QTextBrowser, QHBoxLayout, QSizePolicy
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont
from ui.animations import Animations


class AutoSizeTextBrowser(QTextBrowser):
    """A QTextBrowser that automatically grows to fit its content — no scrollbars."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setReadOnly(True)
        self.setOpenExternalLinks(True)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.document().contentsChanged.connect(self._adjust_height)

    def _adjust_height(self):
        # Resize to the exact document height so nothing is clipped
        doc_h = int(self.document().size().height())
        self.setFixedHeight(doc_h + 12)   # small padding

    def sizeHint(self) -> QSize:
        doc_h = int(self.document().size().height())
        return QSize(super().sizeHint().width(), doc_h + 12)


class ChatBubble(QWidget):
    def __init__(self, role: str, text: str, parent=None):
        super().__init__(parent)
        self.role = role
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 4, 10, 4)
        outer.setSpacing(0)

        # Container that holds the text browser
        container = QWidget()
        container.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Minimum)
        c_layout = QVBoxLayout(container)
        c_layout.setContentsMargins(14, 10, 14, 10)
        c_layout.setSpacing(0)

        # Text browser
        self._browser = AutoSizeTextBrowser()
        self._browser.setStyleSheet("border: none; background: transparent;")
        self._browser.setFont(QFont("Segoe UI", 10))

        # Render markdown → HTML
        from ui.widgets.markdown_renderer import MarkdownRenderer
        self._browser.setHtml(MarkdownRenderer.render(text))

        c_layout.addWidget(self._browser)

        # Align user bubbles right, AI bubbles left
        row = QHBoxLayout()
        row.setContentsMargins(0, 0, 0, 0)

        if role == "user":
            container.setStyleSheet("""
                QWidget {
                    background-color: #2b2d31;
                    border-radius: 12px;
                    border-top-right-radius: 2px;
                }
            """)
            # Limit width to 75 % of typical window
            container.setMaximumWidth(680)
            row.addStretch()
            row.addWidget(container)
        else:
            container.setStyleSheet("""
                QWidget {
                    background-color: #1e1f22;
                    border: 1px solid #383a40;
                    border-radius: 12px;
                    border-top-left-radius: 2px;
                }
            """)
            container.setMaximumWidth(760)
            row.addWidget(container)
            row.addStretch()

        outer.addLayout(row)
        Animations.fade_in(self)
