from BaseOpenGL import BaseOpenGL
from Bezier import *
from Rasterrization import *
import numpy as np


class MyBezierDraw(BaseOpenGL):
    def __init__(self):
        super().__init__()
        self.number = 3#三条线
        self.control_points = []

    def set_brezier_infor(self, firstx, firsty):
        # 为每条三次贝塞尔曲线生成控制点，确保曲线首尾相连
        # 三次贝塞尔曲线需要4个控制点，共3条曲线，但为了闭合需要特殊处理
        #size=(10, 3) 表示生成的随机数数组的形状（行，列）
        control_points = np.random.randint(200, 520, size=(10, 3))

        # 设置第一个控制点为指定位置
        control_points[0][0] = firstx
        control_points[0][1] = firsty

        # 构建三条连续的贝塞尔曲线
        # 第一条曲线：点0-3
        first_controls = control_points[0:4]#包含0不包括4
        self.control_points.append(first_controls)

        # 第二条曲线：点3-6（注意点3被两条曲线共用，确保连续性）
        second_controls = control_points[3:7]
        self.control_points.append(second_controls)

        # 第三条曲线：点6-9和点0（闭合曲线）
        # 确保最后一条曲线的终点是第一条曲线的起点，形成闭合
        third_controls = np.vstack([control_points[6:9], control_points[0]])
        self.control_points.append(third_controls)

    def draw_brezier(self):
        # 根据数据得到各个控制点
        for bezi in self.control_points:
        # 生成当前三次贝塞尔曲线上的点（10表示生成的点的密度）
            temp = yield_3Bezier(bezi[0], bezi[1], bezi[2], bezi[3], 10)#因为有4个控制点
            for p in temp:
                drawPoint_with_size(p[0], p[1])# 绘制点（带大小）

    def drawInfor(self):
        self.draw_brezier()
        return super().drawInfor()


if __name__ == '__main__':
    draw = MyBezierDraw()
    # 假设学生得到正确的学号为10
    draw.set_brezier_infor(21, 27)#假设学号10
    draw.main_window()