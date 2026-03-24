from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPen
from PySide6.QtCore import Qt


class DrawWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.lines = []  # 存储直线数据 (x1,y1,x2,y2)
        self.circles = []  # 存储圆数据 (cx,cy,r)

    def paintEvent(self, event):
        painter = QPainter(self)
        pen = QPen(Qt.black, 2, Qt.SolidLine)
        painter.setPen(pen)

        # 绘制直线（Bresenham 算法）
        for line in self.lines:
            x1, y1, x2, y2 = line
            self.bresenhamLine(painter, x1, y1, x2, y2)

        # 绘制圆（Bresenham 算法）
        for circle in self.circles:
            cx, cy, r = circle
            self.bresenhamCircle(painter, cx, cy, r)

    def bresenhamLine(self, painter, x1, y1, x2, y2):
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1
        err = dx - dy

        while True:
            painter.drawPoint(x1, y1)
            if x1 == x2 and y1 == y2:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x1 += sx
            if e2 < dx:
                err += dx
                y1 += sy

    def bresenhamCircle(self, painter, cx, cy, r):
        x, y = 0, r
        d = 3 - 2 * r
        self.drawCirclePoints(painter, cx, cy, x, y)

        while x < y:
            x += 1
            if d < 0:
                d += 4 * x + 6
            else:
                y -= 1
                d += 4 * (x - y) + 10
            self.drawCirclePoints(painter, cx, cy, x, y)

    def drawCirclePoints(self, painter, cx, cy, x, y):
        points = [
            (cx + x, cy + y), (cx - x, cy + y),
            (cx + x, cy - y), (cx - x, cy - y),
            (cx + y, cy + x), (cx - y, cy + x),
            (cx + y, cy - x), (cx - y, cy - x)
        ]
        for px, py in points:
            painter.drawPoint(px, py)

    def addLine(self, x1, y1, x2, y2):
        self.lines.append((x1, y1, x2, y2))
        self.update()

    def addCircle(self, cx, cy, r):
        self.circles.append((cx, cy, r))
        self.update()

    def clear(self):
        self.lines = []
        self.circles = []
        self.update()