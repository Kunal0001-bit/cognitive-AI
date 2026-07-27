from PySide6.QtWidgets import QWidget, QVBoxLayout, QScrollArea, QLineEdit, QPushButton, QHBoxLayout, QMessageBox, QLabel
from PySide6.QtCore import Qt, QThread, Signal, QTimer
from ui.widgets.chat_bubble import ChatBubble
from agent import CognitiveAgent
from tools.registry import set_confirm_callback
import logging

class AgentWorker(QThread):
    response_ready = Signal(str)
    error_occurred = Signal(str)
    confirmation_requested = Signal(str, str)

    def __init__(self, agent: CognitiveAgent, input_text: str):
        super().__init__()
        self.agent = agent
        self.input_text = input_text
        self.confirm_result = None
        self.is_waiting_confirm = False

    def run(self):
        try:
            def qt_confirm_callback(title, msg):
                self.is_waiting_confirm = True
                self.confirm_result = None
                self.confirmation_requested.emit(title, msg)
                while self.is_waiting_confirm:
                    self.msleep(100)
                return self.confirm_result
            
            set_confirm_callback(qt_confirm_callback)
            
            reply = self.agent.chat(self.input_text)
            self.response_ready.emit(reply)
        except Exception as e:
            self.error_occurred.emit(str(e))
            
    def provide_confirmation(self, result: bool):
        self.confirm_result = result
        self.is_waiting_confirm = False


class ChatPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setStyleSheet("border: none; background: transparent;")
        
        self.messages_container = QWidget()
        self.messages_layout = QVBoxLayout(self.messages_container)
        self.messages_layout.addStretch()
        self.scroll_area.setWidget(self.messages_container)
        
        layout.addWidget(self.scroll_area)
        
        input_layout = QHBoxLayout()
        input_layout.setContentsMargins(20, 10, 20, 20)
        
        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText("Type a message or command...")
        self.input_box.setFixedHeight(50)
        self.input_box.returnPressed.connect(self.send_message)
        input_layout.addWidget(self.input_box)
        
        self.send_btn = QPushButton("Send")
        self.send_btn.setFixedHeight(50)
        self.send_btn.setFixedWidth(80)
        self.send_btn.clicked.connect(self.send_message)
        input_layout.addWidget(self.send_btn)
        
        layout.addLayout(input_layout)
        
        self.agent = CognitiveAgent()
        self.worker = None
        
        self.add_message("assistant", "Hello! I am Cognitive AI V3. How can I help you today?")
        
    def add_message(self, role: str, text: str):
        bubble = ChatBubble(role, text)
        self.messages_layout.insertWidget(self.messages_layout.count() - 1, bubble)
        QTimer.singleShot(100, lambda: self.scroll_area.verticalScrollBar().setValue(self.scroll_area.verticalScrollBar().maximum()))
        
    def send_message(self):
        text = self.input_box.text().strip()
        if not text or (self.worker and self.worker.isRunning()):
            return
            
        self.input_box.clear()
        self.add_message("user", text)
        
        self.input_box.setEnabled(False)
        self.send_btn.setEnabled(False)
        
        self.worker = AgentWorker(self.agent, text)
        self.worker.response_ready.connect(self.on_response)
        self.worker.error_occurred.connect(self.on_error)
        self.worker.confirmation_requested.connect(self.handle_confirmation)
        self.worker.start()
        
    def on_response(self, text: str):
        self.add_message("assistant", text)
        self.input_box.setEnabled(True)
        self.send_btn.setEnabled(True)
        self.input_box.setFocus()
        
    def on_error(self, err: str):
        self.add_message("assistant", f"**Error**: {err}")
        self.input_box.setEnabled(True)
        self.send_btn.setEnabled(True)
        
    def handle_confirmation(self, title: str, msg: str):
        reply = QMessageBox.question(self, title, f"{msg}\n\nDo you want to allow this action?", QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.worker.provide_confirmation(True)
        else:
            self.worker.provide_confirmation(False)
