from sys import argv
import random
import math

from Bezier import yield_3Bezier
from BaseOpenGL import BaseOpenGL
from Rasterrization import *



class MyOpenGLTest(BaseOpenGL):
    def __init__(self, title1="贝塞尔曲线"):
        super().__init__()
        # 生成第一条曲线的控制点，第一个点固定，其余随机
        self.control_points = [
            (0, 6, 0),  # 第一个点固定,假设学号尾号是0
            (random.randint(200, 520), random.randint(200, 520), 0),  # 第二个点随机
            (random.randint(200, 520), random.randint(200, 520), 0),  # 第三个点随机
            (random.randint(200, 520), random.randint(200, 520), 0),  # 第三个点随机
        ]
        # 生成第二条曲线的控制点，第一个点为第一条曲线的终点，其余随机
        self.control_points.extend([
            self.control_points[-1],  # 第二条曲线的第一个点为第一条曲线的终点
            (random.randint(200, 500), random.randint(200, 520), 0),
            (random.randint(200, 500), random.randint(200, 520), 0),
            (random.randint(200, 500), random.randint(200, 520), 0)
        ])
        # 生成第三条曲线的控制点，第一个点为第二条曲线的终点，第三个点为第一条曲线的起点，其余随机
        self.control_points.extend([
            self.control_points[-1],  # 第三条曲线的第一个点为第二条曲线的终点
            (random.randint(200, 500), random.randint(200, 520), 0),
            self.control_points[0],  # 第三条曲线的第三个点为第一条曲线的起点
            (random.randint(200, 500), random.randint(200, 520), 0)
        ])
        self.index = None

    def mouse_down(self, x, y):
        # 鼠标按下事件，此处可以留空或根据需要实现功能
        pass

    def mouse_up(self, x, y):
        # 鼠标松开事件，此处可以留空或根据需要实现功能
        pass

    def mouse_move(self, x, y):
        # 鼠标移动事件，此处可以留空或根据需要实现功能
        pass

    def drawInfor(self):
        # 绘制第一条曲线的控制点
        for point in self.control_points[:4]:
            drawPoint_with_size(point[0], point[1], 6, 1, 0, 0)
        # 绘制第一条曲线
        temp = yield_3Bezier(
            self.control_points[0],
            self.control_points[1],
            self.control_points[2],
            self.control_points[3],
            100,
        )
        for p in temp:
            drawPoint_with_size(p[0], p[1], 3, 1, 0, 0)

        # 绘制第二条和第三条曲线的控制点和曲线
        for i in range(1, 3):
            points = self.control_points[4 * i:4 * (i + 1)]
            for point in points:
                drawPoint_with_size(point[0], point[1], 6, 0, i, 0)
            temp = yield_3Bezier(
                points[0],
                points[1],
                points[2],
                points[3],
                100,
            )
            for p in temp:
                drawPoint_with_size(p[0], p[1], 3, 0, i, 0)


if __name__ == "__main__":
    MyOpenGLTest().main_window()