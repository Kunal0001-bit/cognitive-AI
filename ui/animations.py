from PySide6.QtCore import QPropertyAnimation, QEasingCurve, QObject, QPoint
from PySide6.QtWidgets import QGraphicsOpacityEffect

class Animations:
    @staticmethod
    def fade_in(widget: QObject, duration: int = 300):
        effect = QGraphicsOpacityEffect(widget)
        widget.setGraphicsEffect(effect)
        anim = QPropertyAnimation(effect, b"opacity")
        anim.setDuration(duration)
        anim.setStartValue(0.0)
        anim.setEndValue(1.0)
        anim.setEasingCurve(QEasingCurve.InOutQuad)
        anim.start()
        widget._fade_anim = anim # Prevent GC
        
    @staticmethod
    def slide_in(widget, start_pos: QPoint, end_pos: QPoint, duration: int = 300):
        anim = QPropertyAnimation(widget, b"pos")
        anim.setDuration(duration)
        anim.setStartValue(start_pos)
        anim.setEndValue(end_pos)
        anim.setEasingCurve(QEasingCurve.OutCubic)
        anim.start()
        widget._slide_anim = anim # Prevent GC
