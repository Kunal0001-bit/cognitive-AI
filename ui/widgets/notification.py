from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QApplication
from PySide6.QtCore import Qt, QTimer
from ui.animations import Animations

class NotificationPopup(QWidget):
    def __init__(self, title: str, message: str, parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Tool | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        layout = QVBoxLayout(self)
        
        container = QWidget()
        container.setStyleSheet("""
            QWidget {
                background-color: rgba(30, 30, 35, 240);
                border: 1px solid #8A2BE2;
                border-radius: 8px;
                color: white;
            }
        """)
        c_layout = QVBoxLayout(container)
        
        t_label = QLabel(f"<b>{title}</b>")
        m_label = QLabel(message)
        m_label.setWordWrap(True)
        
        c_layout.addWidget(t_label)
        c_layout.addWidget(m_label)
        layout.addWidget(container)
        
        self.resize(320, 100)
        
    def show_toast(self):
        screen = QApplication.primaryScreen().geometry()
        x = screen.width() - self.width() - 20
        y = screen.height() - self.height() - 60 # Above taskbar
        self.move(x, y)
        self.show()
        
        Animations.fade_in(self, 300)
        # Auto close
        QTimer.singleShot(4000, self.close)
