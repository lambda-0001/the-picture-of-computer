import sys


try:
    from OpenGL.GLUT import *
    from OpenGL.GL import *
    from OpenGL.GLU import *
 
except:
    print(
        """
ERROR: PyOpenGL not installed properly.
        """
    )
    sys.exit()


class BaseOpenGL:  
    """
    绘制基本图形，包括3D图形
    继承该类必须重写drawInfor函数，该函数用于绘制图形
    如果子类重写构造函数，子类在构造函数中需要调用父类的构造函数
    就像这样：
    class MyOpenGLTest(BaseOpenGL):
        def __init__(self):
            super().__init__()
            #其它子类初始化工作
    """
    def __init__(self, width=800, height=600,title="基本glut绘图",position=(100,100)):
        self.width=width
        self.height=height
        # 必须首先调用初始化窗口
        glutInit(sys.argv)
        # 使用双缓存
        glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH) 
        # 窗口大小
        glutInitWindowSize(width, height)
        # 窗口位置
        glutInitWindowPosition(position[0], position[1])
        # 显示窗口标题
        glutCreateWindow(title.encode("gbk"))
        # 初始化OpenGL绘制环境
        self.init_3d_environment()
        # 注册绘图函数
        glutDisplayFunc(self.displays3D)
        # 空闲处理函数
        glutIdleFunc(self.displays3D)
        # 注册窗口大小改变时的处理函数
        glutReshapeFunc(self.reshape3D)
        # 注册键盘处理函数
        glutKeyboardFunc(self.keyboard)
        # 注册鼠标处理函数，鼠标按下、松开
        glutMouseFunc(self.mouse_downup)
        # 用于注册鼠标移动事件的回调函数
        glutMotionFunc(self.mouse_move)

    def mouse_downup(self, button, state, x, y):
        if button == GLUT_DOWN:
            self.mouse_down(x, y)
        elif button == GLUT_UP:
            self.mouse_up(x, y)

    def mouse_down(self, x, y):
        """鼠标按下的动作，重新写这个函数进行鼠标按下控制
        

        Args:
            x (_type_): _description_
            y (_type_): _description_
        """
        pass
    def mouse_up(self, x, y):
        """鼠标松开的动作，重写这个函数进行鼠标松开控制
        

        Args:
            x (_type_): _description_
            y (_type_): _description_
        """
        pass

    def mouse_move(self, x, y):
        """重写这个函数进行鼠标移动控制

        Args:
            x (_type_): _description_
            y (_type_): _description_
        """
        # 鼠标移动动作
        pass
    def drawInfor(self):
        """外部调用，重新这个函数进行绘制"""
        # glPushMatrix()
        # glClearColor(0, 0, 0, 0.0)
        # glRotatef(30, 1, 1.0, 0.0)
        # glutWireCube(300)
        # glPopMatrix()
        gluLookAt(0.0, 0.0, 5.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0)  # 设置相机位置，朝向和上方向量  

        glColor3f(1.0, 0.0, 0.0)  # 设置颜色为红色  
        glutWireCube(2.0)  # 绘制线框立方体，边长为 2.0  
        # print("draw")
        pass 

    def displays3D(self):
        """绘制3D图像, 情况深度测试"""
        glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()  # 重置模型视图矩阵

        self.drawInfor()        
        glutSwapBuffers()   
    def reshape3D(self, w, h):  
        """屏幕大小发生变化时，重新设置视口

        Args:
            w (_type_): _description_
            h (_type_): _description_
        """        """"""     
        glViewport(0, 0, w, h)   
      
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        self.width = w
        self.height = h
        glOrtho(0, self.width, 0, self.height, -10, 10)
        # glOrtho(-1, 1, -1, 1, -10, 10)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        
    def key_control(self,key):
        """重写这个函数进行鼠标控制

        Args:
            key (_type_): _description_
        """
        pass
    def keyboard(self, key, x, y):       
        if key == b'\x1b':  # 如果按下ESC键  
            # print("You pressed ESC to quit.")
            glutLeaveMainLoop()  # 退出GLUT主循环  
        elif key == b'q':  # 如果按下'q'键  
            # print("You pressed 'q' to quit.")
            glutLeaveMainLoop()  
        # elif key == b'a':  # 如果按下'a'键
        #     print("You pressed 'a'.")
        else:
            self.key_control(key)
    def init_3d_environment(self):
        """初始化显示3维图形的环境        
        """
        glClearColor(1.0, 1.0, 1.0, 1.0)
        glEnable(GL_DEPTH_TEST)  # 启用深度测试
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        glOrtho(0, self.width, 0, self.height, -10, 10)
        # glOrtho(-1, 1, -1, 1, -10, 10)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()

        glViewport(0, 0,self.width,self.height)
        # 把自己的眼睛当成是照相机，前三个参数表示眼睛的坐标，中间三个参数表示要拍照的物体的中心位置，可以理解成焦点吧，
        # 后三个参数表示头顶的朝向
        # https://blog.csdn.net/goodgirl_Ly/article/details/26568159?utm_medium=distribute.pc_relevant.none-task-blog-2~default~baidujs_baidulandingword~default-1-26568159-blog-5883006.235^v43^pc_blog_bottom_relevance_base3&spm=1001.2101.3001.4242.2&utm_relevant_index=4
        # gluLookAt(0.0, 0.0,0, 0, 0,0, 0.0, 1.0, 0.0)

    def main_window(self): 
        glutMainLoop()


if __name__ == "__main__":
    b = BaseOpenGL()
    b.main_window()
