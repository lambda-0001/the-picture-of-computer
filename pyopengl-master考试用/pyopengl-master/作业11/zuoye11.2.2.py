from Rasterrization import *
from BaseOpenGL import *
from utils import get_points_list, Point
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
        # 四边形信息
        self.rectangle_x1 = 0
        self.rectangle_y1 = 0
        self.rectangle_x2 = 0
        self.rectangle_y2 = 0
        self.rectangle_x3 = 0
        self.rectangle_y3 = 0
        self.rectangle_x4 = 0
        self.rectangle_y4 = 0
        # 反射变换信息
        self.reflection_axis = 0
        self.reflection_byx = 0
        self.reflection_byy = 0

    def set_reflection_infor(self, axis, byx, byy):

        self.reflection_axis = axis
        self.reflection_byx = byx
        self.reflection_byy = byy

    def set_rectangle_infor(self, x1, y1, x2, y2, x3, y3, x4, y4, R=1, G=0, B=0):

        self.rectangle_x1 = x1
        self.rectangle_y1 = y1
        self.rectangle_x2 = x2
        self.rectangle_y2 = y2
        self.rectangle_x3 = x3
        self.rectangle_y3 = y3
        self.rectangle_x4 = x4
        self.rectangle_y4 = y4

    def draw_reflec_line(self, axis, byx, byy):

        if byx == 1 and byy == 1:
            drawLine(0, 0, 500, 500)
        elif byx == 1:
            drawLine(axis, 0, axis, 500)
        elif byy == 1:
            drawLine(0, axis, 500, axis)
        else:
            drawLine(0, 0, 500, 500)

    def draw_reflect_rectangle(self, axis, byx, byy):

        rectangle_points = []
        x1, y1, _ = refect(self.rectangle_x1, self.rectangle_y1, axis, byx, byy)
        rectangle_points.append(Point(x1, y1))

        x2, y2, _ = refect(self.rectangle_x2, self.rectangle_y2, axis, byx, byy)
        rectangle_points.append(Point(x2, y2))
        x3, y3, _ = refect(self.rectangle_x3, self.rectangle_y3, axis, byx, byy)
        rectangle_points.append(Point(x3, y3))
        x4, y4, _ = refect(self.rectangle_x4, self.rectangle_y4, axis, byx, byy)
        rectangle_points.append(Point(x4, y4))

        drawPolyGon(rectangle_points, 1, 0, 0)

    def drawInfor(self):
        rectangle_points = get_points_list(
            *[
                (self.rectangle_x1, self.rectangle_y1),
                (self.rectangle_x2, self.rectangle_y2),
                (self.rectangle_x3, self.rectangle_y3),
                (self.rectangle_x4, self.rectangle_y4),
            ]
        )
        self.draw_reflec_line(self.reflection_axis, self.reflection_byx, self.reflection_byy)
        drawPolyGon(rectangle_points, 1, 0, 0)
        self.draw_reflect_rectangle(self.reflection_axis, self.reflection_byx, self.reflection_byy)

        return super().drawInfor()


if __name__ == "__main__":
    draw = MyDraw()

    draw.set_rectangle_infor(168, 96,
                             219, 139,
                             141, 149,
                             145, 172, 0, 0, 0)
    draw.set_reflection_infor(256, 1, 0)
    draw.main_window()