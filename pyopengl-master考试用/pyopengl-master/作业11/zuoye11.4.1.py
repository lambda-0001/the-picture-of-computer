from Rasterrization import *
from BaseOpenGL import *
from utils import get_points_list


class MyDraw(BaseOpenGL):
    def __init__(self):
        super().__init__()
        # 三角形
        self.triangle_x1 = 0
        self.triangle_y1 = 0
        self.triangle_x2 = 0
        self.triangle_y2 = 0
        self.triangle_x3 = 0
        self.triangle_y3 = 0

    def set_triangle_infor(self, x1, y1, x2, y2, x3, y3, R=1, G=0, B=0):
        """设置三角形信息

        Args:
            x1 (_type_): _description_
            y1 (_type_): _description_
            x2 (_type_): _description_
            y2 (_type_): _description_
            x3 (_type_): _description_
            y3 (_type_): _description_
            R (int, optional): _description_. Defaults to 1.
            G (int, optional): _description_. Defaults to 0.
            B (int, optional): _description_. Defaults to 0.
        """
        self.triangle_x1 = x1
        self.triangle_y1 = y1
        self.triangle_x2 = x2
        self.triangle_y2 = y2
        self.triangle_x3 = x3
        self.triangle_y3 = y3

    def drawInfor(self):
        triangle_points = get_points_list(
            *[
                (self.triangle_x1, self.triangle_y1),
                (self.triangle_x2, self.triangle_y2),
                (self.triangle_x3, self.triangle_y3),
            ]
        )
        drawTriangle(triangle_points, 1, 0, 0)
        return super().drawInfor()


if __name__ == "__main__":
    draw = MyDraw()
    draw.set_triangle_infor(80, 203, 119, 170, 22, 288, 0, 0, 0)
    draw.main_window()