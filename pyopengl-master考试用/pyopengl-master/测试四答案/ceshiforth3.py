from Rasterrization import *
from BaseOpenGL import *
import numpy as np
import math


class MyDraw(BaseOpenGL):
    def __init__(self):
        super().__init__()
        # 椭圆信息
        self.a = 0
        self.b = 0
        self.x = 0
        self.y = 0
        # 椭圆颜色信息
        self.eclipse_R = 0
        self.eclipse_G = 0
        self.eclipse_B = 0

    def setEclise_infor(self, x, y, a, b, R, G, B):
        """设置椭圆信息"""
        self.x = x
        self.y = y
        self.a = a
        self.b = b
        self.eclipse_R = R
        self.eclipse_G = G
        self.eclipse_B = B

    def rotate_point(self, x, y, cx, cy, angle_deg):
        """绕点 (cx, cy) 旋转 angle_deg 度"""
        angle_rad = math.radians(angle_deg)
        cos_theta = math.cos(angle_rad)
        sin_theta = math.sin(angle_rad)

        # 平移至原点
        x_translated = x - cx
        y_translated = y - cy

        # 旋转
        x_rotated = x_translated * cos_theta - y_translated * sin_theta
        y_rotated = x_translated * sin_theta + y_translated * cos_theta

        # 平移回原坐标系
        x_final = x_rotated + cx
        y_final = y_rotated + cy

        return x_final, y_final

    def drawInfor(self):
        # 原始椭圆（黑色）
        drawEllipse2(
            self.x,
            self.y,
            self.a,
            self.b,
            self.eclipse_R,
            self.eclipse_G,
            self.eclipse_B,
        )

        # 旋转后的椭圆（红色）
        rotated_x, rotated_y = self.rotate_point(self.x, self.y, 30, 60, 15)
        drawEllipse2(
            rotated_x,
            rotated_y,
            self.a,
            self.b,
            1, 0, 0  # 红色
        )

        return super().drawInfor()


if __name__ == "__main__":
    draw = MyDraw()
    draw.setEclise_infor(140, 243, 100, 50, 1, 1, 0)  # 原始椭圆（黑色）
    draw.main_window()