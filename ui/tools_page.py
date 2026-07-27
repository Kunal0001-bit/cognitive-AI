from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QGridLayout, QFrame
from PySide6.QtCore import Qt
from tools.registry import get_all_tools

class ToolCard(QFrame):
    def __init__(self, name, description):
        super().__init__()
        self.setStyleSheet("""
            QFrame {
                background-color: #1e1f22;
                border: 1px solid #383a40;
                border-radius: 12px;
            }
            QFrame:hover {
                border: 1px solid #8A2BE2;
            }
        """)
        layout = QVBoxLayout(self)
        title = QLabel(f"<b>{name}</b>")
        title.setStyleSheet("color: #8A2BE2; font-size: 16px;")
        desc = QLabel(description)
        desc.setWordWrap(True)
        desc.setStyleSheet("color: #b9bbbe;")
        
        layout.addWidget(title)
        layout.addWidget(desc)
        layout.addStretch()
        self.setFixedSize(250, 150)

class ToolsPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        
        title = QLabel("<h2>Tool Registry</h2>")
        layout.addWidget(title)
        
        grid = QGridLayout()
        grid.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        
        tools = get_all_tools()
        row, col = 0, 0
        for name, info in tools.items():
            card = ToolCard(name, info["description"])
            grid.addWidget(card, row, col)
            col += 1
            if col > 3:
                col = 0
                row += 1
                
        layout.addLayout(grid)
        layout.addStretch()
