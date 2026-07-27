from PySide6.QtWidgets import QDialog, QVBoxLayout, QLineEdit, QListWidget, QListWidgetItem
from PySide6.QtCore import Qt

class CommandPalette(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Popup)
        self.setFixedSize(600, 400)
        self.setStyleSheet("""
            QDialog {
                background-color: #1e1f22;
                border: 1px solid #383a40;
                border-radius: 10px;
            }
            QLineEdit {
                background-color: #2b2d31;
                border: none;
                color: white;
                padding: 15px;
                font-size: 16px;
                border-radius: 5px;
            }
            QListWidget {
                background-color: transparent;
                border: none;
                color: #b9bbbe;
                font-size: 14px;
            }
            QListWidget::item {
                padding: 10px;
                border-radius: 5px;
            }
            QListWidget::item:selected {
                background-color: #383a40;
                color: white;
            }
        """)
        
        layout = QVBoxLayout(self)
        
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Type a command... (e.g. /open vscode)")
        self.search_box.textChanged.connect(self.filter_commands)
        layout.addWidget(self.search_box)
        
        self.list_widget = QListWidget()
        layout.addWidget(self.list_widget)
        
        self.commands = [
            "/open chrome", "/open vscode", "/open settings",
            "/search google", "/theme dark", "/theme cyberpunk"
        ]
        self.populate_list(self.commands)
        
        self.list_widget.itemActivated.connect(self.execute_command)
        self.search_box.returnPressed.connect(self.execute_selected)
        
        self.selected_command = None
        
    def populate_list(self, items):
        self.list_widget.clear()
        for item in items:
            QListWidgetItem(item, self.list_widget)
            
    def filter_commands(self, text):
        filtered = [cmd for cmd in self.commands if text.lower() in cmd.lower()]
        self.populate_list(filtered)
        if self.list_widget.count() > 0:
            self.list_widget.setCurrentRow(0)
            
    def execute_selected(self):
        if self.list_widget.currentItem():
            self.execute_command(self.list_widget.currentItem())
            
    def execute_command(self, item):
        self.selected_command = item.text()
        self.accept()
