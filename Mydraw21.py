import sys
sys.path.append(r"D:\Rasterrization.py")  # 替换为实际路径

from Rasterrization import drawLine, drawCircle, drawEllipse
# 其他代码...
from OpenGL.GLUT import *
from OpenGL.GL import *
from OpenGL.GLU import *
import sys
import math

# 导入 Rasterization 模块中的绘图函数
from Rasterrization import drawLine, drawCircle, drawEllipse

class MyDraw21(BaseOpenGL):  # 类名与模块名同名
    def __init__(self):
        super().__init__()
        self.line_start_x = 100
        self.line_start_y = 100
        self.line_end_x = 200
        self.line_end_y = 200
        self.line_color_R = 1.0
        self.line_color_G = 0.0
        self.line_color_B = 0.0

        self.circle_center_x = 400
        self.circle_center_y = 300
        self.circle_radius = 100
        self.circle_color_R = 0.0
        self.circle_color_G = 1.0
        self.circle_color_B = 0.0

        self.ellipse_center_x = 600
        self.ellipse_center_y = 400
        self.ellipse_major_axis = 150
        self.ellipse_minor_axis = 100
        self.ellipse_color_R = 0.0
        self.ellipse_color_G = 0.0
        self.ellipse_color_B = 1.0

    def set_line(self, x1, y1, x2, y2, R, G, B):
        """设置直线的起点、终点和颜色"""
        self.line_start_x = x1
        self.line_start_y = y1
        self.line_end_x = x2
        self.line_end_y = y2
        self.line_color_R = R
        self.line_color_G = G
        self.line_color_B = B

    def set_circle(self, xc, yc, radius, R, G, B):
        """设置圆的圆心、半径和颜色"""
        self.circle_center_x = xc
        self.circle_center_y = yc
        self.circle_radius = radius
        self.circle_color_R = R
        self.circle_color_G = G
        self.circle_color_B = B

    def set_ellipse(self, xc, yc, major_axis, minor_axis, R, G, B):
        """设置椭圆的圆心、长轴、短轴和颜色"""
        self.ellipse_center_x = xc
        self.ellipse_center_y = yc
        self.ellipse_major_axis = major_axis
        self.ellipse_minor_axis = minor_axis
        self.ellipse_color_R = R
        self.ellipse_color_G = G
        self.ellipse_color_B = B

    def drawInfor(self):
        """绘制直线、圆和椭圆"""
        # 绘制直线
        glColor3f(self.line_color_R, self.line_color_G, self.line_color_B)
        drawLine(self.line_start_x, self.line_start_y, self.line_end_x, self.line_end_y)

        # 绘制圆
        glColor3f(self.circle_color_R, self.circle_color_G, self.circle_color_B)
        drawCircle(self.circle_center_x, self.circle_center_y, self.circle_radius)

        # 绘制椭圆
        glColor3f(self.ellipse_color_R, self.ellipse_color_G, self.ellipse_color_B)
        drawEllipse(self.ellipse_center_x, self.ellipse_center_y, self.ellipse_major_axis, self.ellipse_minor_axis)

    def run(self):
        """启动 OpenGL 窗口"""
        self.main_window()

if __name__ == '__main__':
    # 创建 MyDraw21 实例
    draw = MyDraw21()

    # 设置直线参数
    draw.set_line(100, 100, 200, 200, 1.0, 0.0, 0.0)  # 红色直线

    # 设置圆参数
    draw.set_circle(400, 300, 100, 0.0, 1.0, 0.0)  # 绿色圆

    # 设置椭圆参数
    draw.set_ellipse(600, 400, 150, 100, 0.0, 0.0, 1.0)  # 蓝色椭圆

    # 启动 OpenGL 窗口
    draw.run()