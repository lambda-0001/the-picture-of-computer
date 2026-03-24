from BaseOpenGL import BaseOpenGL
from Rasterrization import *
from Bezier import *

class MyDraw(BaseOpenGL):
     def __init__(self):
        super().__init__()
        # 第一条
        self.control_points1 = [(40, 20, 0), (50, 130, 0), (120, 150, 0), (245, 30, 0)]
        # 第二条,第一个控制点必须与第一条最后一个控制点相同
        self.control_points2 = [(245, 30, 0), (300, 130, 0), (320, 150, 0), (445, 30, 0)]
        # 第三条,第一个控制点必须与第二条最后一个控制点相同，最后一个控制点必须与第一条第一个控制点相同
        self.control_points3 = [(445, 30, 0), (500, 130, 0), (520, 150, 0), (40, 20, 0)]
     def drawInfor(self):
        # 第一条线
        for point in self.control_points1:
            drawPoint_with_size(point[0],point[1],6,0,0,0)

        temp = yield_3Bezier(
            self.control_points1[0],
            self.control_points1[1],
            self.control_points1[2],
            self.control_points1[3],
            100,
        )
        for p in temp:
            drawPoint_with_size(p[0],p[1],3,0,1,0)

        # 第二条线
        for point in self.control_points2:
            drawPoint_with_size(point[0],point[1],6,0,0,0)

        temp = yield_3Bezier(
            self.control_points2[0],
            self.control_points2[1],
            self.control_points2[2],
            self.control_points2[3],
            100,
        )
        for p in temp:
            drawPoint_with_size(p[0],p[1],3,0,1,0)

        # 第三条线
        for point in self.control_points3:
            drawPoint_with_size(point[0],point[1],6,0,0,0)

        temp = yield_3Bezier(
            self.control_points3[0],
            self.control_points3[1],
            self.control_points3[2],
            self.control_points3[3],
            100,
        )
        for p in temp:
            drawPoint_with_size(p[0],p[1],3,0,1,0)


        return super().drawInfor()
if __name__ == '__main__':
    myDraw = MyDraw()
    myDraw.main_window()
