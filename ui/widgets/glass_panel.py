from PySide6.QtWidgets import QWidget, QVBoxLayout
from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QColor, QPainterPath

class GlassPanel(QWidget):
    """A translucent panel that mimics acrylic/glassmorphism."""
    def __init__(self, parent=None, radius=15, alpha=150):
        super().__init__(parent)
        self.radius = radius
        self.alpha = alpha
        # Allow background to show through
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(10, 10, 10, 10)
        
    def addWidget(self, widget):
        self._layout.addWidget(widget)
        
    def addLayout(self, layout):
        self._layout.addLayout(layout)
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        path = QPainterPath()
        path.addRoundedRect(self.rect(), self.radius, self.radius)
        
        # Subtle glass effect
        painter.fillPath(path, QColor(30, 30, 35, self.alpha))
        
        # Subtle border
        painter.setPen(QColor(255, 255, 255, 30))
        painter.drawPath(path)
