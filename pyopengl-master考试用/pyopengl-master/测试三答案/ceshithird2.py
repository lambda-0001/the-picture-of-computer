from Rasterrization import *
from BaseOpenGL import *
from utils import get_points_list
class MyDraw(BaseOpenGL):
    def __init__(self):
        super().__init__()
        # 圆的信息
        self.xc = 0
        self.yc = 0
        self.r = 0
        # 圆的颜色信息
        self.circle_R = 0
        self.circle_G = 0
        self.circle_B = 0
    def setCircle_infor(self, x1, y1,r, R, G, B):

        self.xc = x1
        self.yc = y1
        self.r = r
        self.circle_R = R
        self.circle_G = G
        self.circle_B = B
    def drawInfor(self):
        drawCircle2(self.xc,self.yc,self.r,self.circle_R,self.circle_G,self.circle_B)
        return super().drawInfor()
if __name__ == "__main__":
    draw = MyDraw()
    draw.setCircle_infor(140,243,50, 0, 1, 0)
    draw.main_window()
