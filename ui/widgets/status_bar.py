from PySide6.QtWidgets import QWidget, QHBoxLayout, QLabel
from PySide6.QtCore import QTimer, QDateTime

class StatusBar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(30)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(15, 0, 15, 0)
        
        self.setStyleSheet("""
            QWidget {
                background-color: #0d0d12;
                color: #888888;
                border-top: 1px solid #1a1a24;
                font-size: 11px;
            }
        """)
        
        self.status_label = QLabel("Ready")
        layout.addWidget(self.status_label)
        
        layout.addStretch()
        
        self.model_label = QLabel("Model: Groq Llama 3.3")
        layout.addWidget(self.model_label)
        
        # Add some spacing
        layout.addSpacing(20)
        
        self.clock_label = QLabel()
        layout.addWidget(self.clock_label)
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_clock)
        self.timer.start(1000)
        self.update_clock()
        
    def update_clock(self):
        self.clock_label.setText(QDateTime.currentDateTime().toString("yyyy-MM-dd HH:mm:ss"))
        
    def set_status(self, text: str):
        self.status_label.setText(text)
