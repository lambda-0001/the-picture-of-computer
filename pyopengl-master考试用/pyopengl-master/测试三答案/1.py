from Rasterrization import *
from BaseOpenGL import *
import numpy as np  # 添加numpy用于生成随机数


class MyDraw(BaseOpenGL):
    def __init__(self):
        super().__init__()
        self.line_p1_x = 10  # 修正变量名
        self.line_p1_y = 21  # 假设学号后两位为67
        self.line_p2_x = 0
        self.line_p2_y = 0

    def set_line(self, R=1, G=0, B=1):
        # 随机生成终点坐标(300-500之间的整数)
        x1 = np.random.randint(200, 550)  # 包含500
        y1 = np.random.randint(200, 550)  # 包含500

        self.line_p2_x = x1
        self.line_p2_y = y1
        print(f"生成随机终点坐标: ({x1}, {y1})")

    def drawInfor(self):
        # 使用Bresenham算法绘制直线
        bresenham_line(self.line_p1_x, self.line_p1_y, self.line_p2_x, self.line_p2_y)
        return super().drawInfor()


if __name__ == "__main__":
    draw = MyDraw()
    draw.set_line()  # 调用无参版本，自动生成随机终点
    draw.main_window()