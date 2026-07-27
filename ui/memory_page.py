from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QListWidget, QPushButton, QHBoxLayout
from memory import Memory
from ui.widgets.gradient_button import GradientButton

class MemoryPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        
        title = QLabel("<h2>Memory Center</h2>")
        layout.addWidget(title)
        
        self.list_widget = QListWidget()
        self.list_widget.setStyleSheet("""
            QListWidget {
                background-color: #1e1f22;
                border: 1px solid #383a40;
                border-radius: 8px;
                padding: 5px;
            }
            QListWidget::item { padding: 10px; border-bottom: 1px solid #2b2d31; }
            QListWidget::item:selected { background-color: #2b2d31; }
        """)
        layout.addWidget(self.list_widget)
        
        btn_layout = QHBoxLayout()
        self.refresh_btn = GradientButton("Refresh")
        self.refresh_btn.clicked.connect(self.load_memories)
        
        self.delete_btn = QPushButton("Delete Selected")
        self.delete_btn.setStyleSheet("background-color: #ed4245; color: white; padding: 10px; border-radius: 8px;")
        self.delete_btn.clicked.connect(self.delete_selected)
        
        btn_layout.addWidget(self.refresh_btn)
        btn_layout.addWidget(self.delete_btn)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
        
        self.memory = Memory()
        self.load_memories()
        
    def load_memories(self):
        self.list_widget.clear()
        mems = self.memory.all_memories()
        if not mems:
            self.list_widget.addItem("No memories found.")
        else:
            for m in mems:
                if isinstance(m, list):
                    for sub in m:
                        self.list_widget.addItem(sub)
                else:
                    self.list_widget.addItem(str(m))
                    
    def delete_selected(self):
        item = self.list_widget.currentItem()
        if item and item.text() != "No memories found.":
            self.memory.delete_memory(item.text())
            self.load_memories()
