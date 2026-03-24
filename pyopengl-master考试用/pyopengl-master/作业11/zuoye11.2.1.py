from Rasterrization import *
from BaseOpenGL import *
from utils import get_points_list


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

    def set_rectangle_infor(self, x1, y1, x2, y2, x3, y3, x4, y4, R=1, G=0, B=0):
        """设置四边形信息

        Args:
            x1 (_type_): _description_
            y1 (_type_): _description_
            x2 (_type_): _description_
            y2 (_type_): _description_
            x3 (_type_): _description_
            y3 (_type_): _description_
            x4 (_type_): _description_
            y4 (_type_): _description_
            R (int, optional): _description_. Defaults to 1.
            G (int, optional): _description_. Defaults to 0.
            B (int, optional): _description_. Defaults to 0.
        """
        self.rectangle_x1 = x1
        self.rectangle_y1 = y1
        self.rectangle_x2 = x2
        self.rectangle_y2 = y2
        self.rectangle_x3 = x3
        self.rectangle_y3 = y3
        self.rectangle_x4 = x4
        self.rectangle_y4 = y4

    def drawInfor(self):
        rectangle_points = get_points_list(
            *[
                (self.rectangle_x1, self.rectangle_y1),
                (self.rectangle_x2, self.rectangle_y2),
                (self.rectangle_x3, self.rectangle_y3),
                (self.rectangle_x4, self.rectangle_y4),
            ]
        )
        drawPolyGon(rectangle_points, 1, 0, 0)

        return super().drawInfor()


if __name__ == "__main__":
    draw = MyDraw()
    draw.set_rectangle_infor(168, 96, 219, 139, 141, 149, 145, 172, 0, 0, 0)
    draw.main_window()