from Rasterrization import *
from BaseOpenGL import *
from utils import get_points_list
from TransitionPoints import *

def refect(x, y, axis, byx, byy):

    if byx == 1 and byy == 1:
        return (y,x,1)
    # 将变换对称轴移动到原点
    t1 = translate_matrix(-axis * byx, -axis * byy)
    # 镜像
    m = reflection_matrix(byx, byy)
    # 移动回原来位置
    t2 = translate_matrix(axis * byx, axis * byy)
    # 变换矩阵构建
    M = np.dot(t2, np.dot(m, t1))
    return map_pos(M, x, y)

#由于绘制过程已经在第2题完成因此，基本绘制不计分
class MyDraw(BaseOpenGL):
    def __init__(self):
        super().__init__()
        self.line_p1_x = 0
        self.line_p1_y = 0
        self.line_p2_x = 0
        self.line_p2_y = 0
        # 圆的信息
        self.xc = 0
        self.yc = 0
        self.r = 0
        # 圆的颜色信息
        self.circle_R = 0
        self.circle_G = 0
        self.circle_B = 0
        # 反射变换信息
        self.reflection_axis = 0
        self.reflection_byx = 0
        self.reflection_byy = 0

    def set_reflection_infor(self, axis, byx, byy):

        self.reflection_axis = axis
        self.reflection_byx = byx
        self.reflection_byy = byy

    def setCircle_infor(self, x1, y1, r, R, G, B):

        self.xc = x1
        self.yc = y1
        self.r = r

        self.circle_R = R
        self.circle_G = G
        self.circle_B = B

    def draw_reflec_line(self, axis, byx, byy):

        if byx == 1 and byy==1:
            drawLine(0, 0, 500, 500)
        elif byx == 1:
            drawLine(axis, 0, axis, 500)

        elif byy == 1:
            drawLine(0, axis, 500, axis)
        else:
            drawLine(0, 0, 500, 500)

    def draw_reflect_circle(self, axis, byx, byy):

        xc_flect, yc_flect, _ = refect(self.xc, self.yc, axis, byx, byy)
        drawCircle2(
            xc_flect, yc_flect, self.r, self.circle_R, self.circle_G, self.circle_B
        )

    def drawInfor(self):
        drawCircle2(
            self.xc, self.yc, self.r, self.circle_R, self.circle_G, self.circle_B
        )
        self.draw_reflect_circle(
            self.reflection_axis, self.reflection_byx, self.reflection_byy
        )
        self.draw_reflec_line(
            self.reflection_axis, self.reflection_byx, self.reflection_byy
        )
        return super().drawInfor()
if __name__ == "__main__":
    draw = MyDraw()
    draw.setCircle_infor(140, 243, 50, 0, 1, 0)
    draw.set_reflection_infor(100, 1, 0)
    draw.main_window()