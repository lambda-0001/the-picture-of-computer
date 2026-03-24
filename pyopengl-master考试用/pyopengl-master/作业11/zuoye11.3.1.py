from Rasterrization import *
from BaseOpenGL import *
from utils import get_points_list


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
        """设置椭圆信息

        Args:
            x (_type_): _description_
            y (_type_): _description_
            a (_type_): _description_
            b (_type_): _description_
            R (_type_): _description_
            G (_type_): _description_
            B (_type_): _description_
        """
        self.x = x
        self.y = y
        self.a = a
        self.b = b
        self.eclipse_R = R
        self.eclipse_G = G
        self.eclipse_B = B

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
        return super().drawInfor()


if __name__ == "__main__":
    draw = MyDraw()
    draw.setEclise_infor(250, 250, 243, 116, 1, 1, 0)
    draw.main_window()
    #其中椭圆圆心为了方便观看结果，我设置成了250，250；自己做题时按照题目要求修改圆心坐标