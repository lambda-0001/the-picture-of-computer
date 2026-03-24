from BaseOpenGL import BaseOpenGL
class MyOpenGLTest(BaseOpenGL):
    def __init__(self):
        super().__init__()

    def drawInfor(self):
        bresenham_line(0,0,100,100)
        pass
if __name__ == "__main__":
    b = MyOpenGLTest()
    b.main_window()