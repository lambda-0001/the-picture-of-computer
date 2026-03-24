from PySide6.QtGui import QMouseEvent
from PySide6.QtWidgets import QLabel
from PySide6.QtCore import Signal


class ClickedLabel(QLabel):
    # 定义一个点击事件信号，必须是类变量
    clicked = Signal()

    def mousePressEvent(self, ev: QMouseEvent) -> None:
        # 当鼠标点击时，将新的信号进行触发
        self.clicked.emit()
        return super().mousePressEvent(ev)
