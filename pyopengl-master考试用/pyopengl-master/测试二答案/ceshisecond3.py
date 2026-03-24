from Rasterrization import *
from BaseOpenGL import *
from utils import get_points_list, Point
import numpy as np


def reflect(x, y, axis, byx, byy):
    if byx == 1 and byy == 1:
        return (y, x, 1)
    # 将变换对称轴移动到原点
    t1 = translate_matrix(-axis * byx, -axis * byy)
    # 镜像
    m = reflection_matrix(byx, byy)
    # 移动回原来位置
    t2 = translate_matrix(axis * byx, axis * byy)
    # 变换矩阵构建
    M = np.dot(t2, np.dot(m, t1))
    return map_pos(M, x, y)

    # 应用变换
    point = np.array([x, y, 1])
    transformed = np.dot(M, point)
    return transformed[0], transformed[1], transformed[2]


class MyDraw(BaseOpenGL):
    def __init__(self):
        super().__init__()
        # 三角形顶点
        self.triangle_x1 = 0
        self.triangle_y1 = 0
        self.triangle_x2 = 0
        self.triangle_y2 = 0
        self.triangle_x3 = 0
        self.triangle_y3 = 0
        # 反射变换参数
        self.reflection_axis = 100  # 对称轴y=100
        self.reflection_byx = 0    # 不是关于x轴对称
        self.reflection_byy = 1    # 是关于y轴对称

    def set_triangle_infor(self, x1, y1, x2, y2, x3, y3, R=1, G=0, B=0):
        """设置三角形信息"""
        self.triangle_x1 = x1
        self.triangle_y1 = y1
        self.triangle_x2 = x2
        self.triangle_y2 = y2
        self.triangle_x3 = x3
        self.triangle_y3 = y3

    def draw_reflection_line(self):
        """绘制反射对称轴直线(y=100)"""
        drawLine(1, self.reflection_axis, 500, self.reflection_axis, 0, 1, 0)  # 绿色直线

    def draw_reflected_triangle(self):
        """绘制反射后的三角形"""
        triangle_points = []

        # 对每个顶点应用反射变换
        x1, y1, _ = reflect(self.triangle_x1, self.triangle_y1,
                            self.reflection_axis, self.reflection_byx, self.reflection_byy)
        triangle_points.append(Point(x1, y1))

        x2, y2, _ = reflect(self.triangle_x2, self.triangle_y2,
                            self.reflection_axis, self.reflection_byx, self.reflection_byy)
        triangle_points.append(Point(x2, y2))

        x3, y3, _ = reflect(self.triangle_x3, self.triangle_y3,
                            self.reflection_axis, self.reflection_byx, self.reflection_byy)
        triangle_points.append(Point(x3, y3))

        # 绘制反射后的三角形(蓝色)
        drawTriangle(triangle_points, 0, 0, 1)

    def drawInfor(self):
        # 绘制原始三角形(红色)
        original_points = get_points_list(
            (self.triangle_x1, self.triangle_y1),
            (self.triangle_x2, self.triangle_y2),
            (self.triangle_x3, self.triangle_y3)
        )
        drawTriangle(original_points, 1, 0, 0)

        # 绘制反射对称轴
        self.draw_reflection_line()

        # 绘制反射后的三角形
        self.draw_reflected_triangle()

        return super().drawInfor()


if __name__ == "__main__":
    draw = MyDraw()
    # 设置三角形顶点坐标(红色)
    draw.set_triangle_infor(80, 150, 50, 260, 130, 180, 0, 0, 0)
    draw.main_window()