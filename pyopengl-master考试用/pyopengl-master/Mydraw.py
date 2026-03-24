from BaseOpenGL import BaseOpenGL
from Rasterrization import drawLine
from utils import *

class MyDraw(BaseOpenGL):
    def __init__(self):
        super().__init__()
    def drawInfor(self):
        drawLine(0,0,100,100)
       
        return super().drawInfor()
if __name__ == '__main__':
    MyDraw().main_window()
