from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import sys


def drawPolyGon(points, R, G, B):
    """利用opengl绘制多边形"""
    glBegin(GL_POLYGON)
    glColor3f(R, G, B)
    for p in points:
        glVertex2f(p[0], p[1])
    glEnd()


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    # 设置视口和投影
    glViewport(0, 0, 640, 480)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, 640, 480, 0)  # 注意Y轴向下，与窗口坐标一致
    glMatrixMode(GL_MODELVIEW)

    # 定义多边形顶点
    polygon_points = [(168, 96), (219, 139), (141, 149), (145, 172)]

    # 绘制红色多边形
    drawPolyGon(polygon_points, 1.0, 0.0, 0.0)

    glutSwapBuffers()


def main():
    # 初始化GLUT
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
    glutInitWindowSize(640, 480)
    glutCreateWindow(b"Polygon Drawing Example")  # 使用字节字符串

    # 设置清屏颜色为白色
    glClearColor(1.0, 1.0, 1.0, 1.0)

    # 注册回调函数
    glutDisplayFunc(display)

    # 进入主循环
    glutMainLoop()


if __name__ == "__main__":
    main()