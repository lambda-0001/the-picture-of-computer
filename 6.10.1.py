import sys
import random
from BaseOpenGL import BaseOpenGL
from Rasterrization import bresenham_line, drawPoint_with_size

class LineDrawer(BaseOpenGL):
    def __init__(self):
        super().__init__()  # 不再传递title参数
        # 随机生成终点坐标(300-500之间的整数)
        self.end_x = random.randint(200, 550)
        self.end_y = random.randint(200, 550)
        self.start_x = 0
        self.start_y = 16  # 学号后两位示例

    def drawInfor(self):
        # 调用bresenham_line绘制直线（红色）
        bresenham_line(self.start_x, self.start_y, self.end_x, self.end_y, R=1.0, G=0.0, B=0.0)

        # 标记起点（蓝色）和终点（绿色）
        drawPoint_with_size(self.start_x, self.start_y, size=5, R=0.0, G=0.0, B=1.0)
        drawPoint_with_size(self.end_x, self.end_y, size=5, R=0.0, G=1.0, B=0.0)

if __name__ == "__main__":
    drawer = LineDrawer()
    drawer.main_window()  # 确保BaseOpenGL提供此方法