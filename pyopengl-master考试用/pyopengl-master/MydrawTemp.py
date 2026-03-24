from BaseOpenGL import BaseOpenGL
from Rasterrization import *
from utils import *
class MyOpenGLTest(BaseOpenGL):
    def __init__(self):
        super().__init__()
    def drawInfor(self):
        bresenham_line(0, 10, 70, 60)
        points = [Point(168, 96), Point(219, 139), Point(141, 149), Point(145, 172)]
        drawPolyGon(points,1,0,0)
        #做一些矩阵运算
        
if __name__ == "__main__":
    b = MyOpenGLTest()
    b.main_window()
