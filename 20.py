from Rasterrization import *
from BaseOpenGL import *
import numpy as np  # 添加numpy用于生成随机数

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

        self.line_p1_x = 0  # 修正变量名
        self.line_p1_y = 67  # 假设学号后两位为67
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

        # 椭圆信息
        self.a = 0
        self.b = 0
        self.x = 0
        self.y = 0
        # 椭圆颜色信息
        self.eclipse_R = 0
        self.eclipse_G = 0
        self.eclipse_B = 0


    def setCircle_infor(self, x1, y1,r, R, G, B):

        self.xc = x1
        self.yc = y1
        self.r = r
        self.circle_R = R
        self.circle_G = G
        self.circle_B = B

    def set_line(self, R=1, G=0, B=1):
        # 随机生成终点坐标(300-500之间的整数)
        x1 = np.random.randint(300, 500)  # 包含500
        y1 = np.random.randint(300, 500)  # 包含500

        self.line_p2_x = x1
        self.line_p2_y = y1
        print(f"生成随机终点坐标: ({x1}, {y1})")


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
        drawCircle2(self.xc,self.yc,self.r,self.circle_R,self.circle_G,self.circle_B)
        bresenham_line(self.line_p1_x, self.line_p1_y, self.line_p2_x, self.line_p2_y)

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
    draw.setCircle_infor(140, 243, 50, 0, 1, 0)
    draw.set_line()
    draw.setEclise_infor(250, 250, 243, 116, 1, 1, 0)
    draw.main_window()