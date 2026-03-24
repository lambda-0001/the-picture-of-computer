from Rasterrization import *
from BaseOpenGL import *
from utils import get_points_list
from TransitionPoints import *


def refect(x, y, axis, byx, byy):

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


class MyDraw(BaseOpenGL):
    def __init__(self):
        super().__init__()
        self.line_p1_x = 0
        self.line_p1_y = 0
        self.line_p2_x = 0
        self.line_p2_y = 0

        # 椭圆信息
        self.a = 0
        self.b = 0
        self.x = 0
        self.y = 0
        # 椭圆颜色信息
        self.eclipse_R = 0
        self.eclipse_G = 0
        self.eclipse_B = 0
        # 反射变换信息
        self.reflection_axis = 0
        self.reflection_byx = 0
        self.reflection_byy = 0

    def set_reflection_infor(self, axis, byx, byy):

        self.reflection_axis = axis
        self.reflection_byx = byx
        self.reflection_byy = byy

    def setEclise_infor(self, x, y, a, b, R, G, B):

        self.x = x
        self.y = y
        self.a = a
        self.b = b
        self.eclipse_R = R
        self.eclipse_G = G
        self.eclipse_B = B

    def draw_reflec_line(self, axis, byx, byy):

        if byx == 1 and byy == 1:
            drawLine(0, 0, 500, 500)
        elif byx == 1:
            drawLine(axis, 0, axis, 500)
        elif byy == 1:
            drawLine(0, axis, 500, axis)
        else:
            drawLine(0, 0, 500, 500)

    def draw_reflect_ellipse(self, axis, byx, byy):

        xc_flect, yc_flect, _ = refect(self.x, self.y, axis, byx, byy)
        if byx == 1 and byy == 1:
            drawEllipse2(
                xc_flect,
                yc_flect,
                self.b,  # 关于y=x对称注意长短轴需要转换
                self.a,
                self.eclipse_R,
                self.eclipse_G,
                self.eclipse_B,
            )
        else:
            drawEllipse2(
                xc_flect,
                yc_flect,
                self.a,
                self.b,
                self.eclipse_R,
                self.eclipse_G,
                self.eclipse_B,
            )

    def drawInfor(self):
        drawEllipse2(
            self.x,
            self.y,
            self.a,
            self.b,
            self.eclipse_R,
            self.eclipse_G,
            self.eclipse_B,
        )
        self.draw_reflec_line(self.reflection_axis, self.reflection_byx, self.reflection_byy)
        self.draw_reflect_ellipse(
            self.reflection_axis, self.reflection_byx, self.reflection_byy
        )
        return super().drawInfor()


if __name__ == "__main__":
    draw = MyDraw()
    draw.setEclise_infor(26, 36, 243, 116, 1, 1, 0)
    draw.set_reflection_infor(300, 1, 0)
    draw.main_window()