from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import sys


def drawEllipsePoints(xc, yc, x, y, R, G, B):
    """绘制椭圆上的对称点（四个象限）"""
    glColor3f(R, G, B)
    glBegin(GL_POINTS)
    glVertex2f(xc + x, yc + y)
    glVertex2f(xc - x, yc + y)
    glVertex2f(xc + x, yc - y)
    glVertex2f(xc - x, yc - y)
    glEnd()


def drawEllipse(xc_, yc_, a, b, R=1.0, G=0.0, B=0.0):
    """绘制椭圆,默认红色"""
    d = b * b + a * a * (-b + 0.25)
    x = 0  # 从纵坐标为短轴，横坐标为0开始绘制
    y = b

    # 斜率等于-1点的横坐标：
    fc = int(a * a / ((a * a + b * b) ** 0.5))

    # 椭圆第一部分
    while x != fc:
        if d < 0:
            d += b * b * (2 * x + 3)
        else:
            y -= 1
            d += b * b * (2 * x + 3) + a * a * (-2 * y + 2)
        x += 1
        drawEllipsePoints(xc_, yc_, x, y, R, G, B)

    # 椭圆第二部分
    d = b * b * (x + 0.5) ** 2 + a * a * (y - 1) ** 2 - a * a * b * b
    while y > 0:
        if d < 0:
            x += 1
            d += b * b * (2 * x + 2) + a * a * (-2 * y + 3)
        else:
            d += a * a * (-2 * y + 3)
        y -= 1
        drawEllipsePoints(xc_, yc_, x, y, R, G, B)


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    # 设置视口和投影
    glViewport(0, 0, 640, 480)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    # 调整投影矩阵使(140,243)位于窗口中心
    window_center_x = 320  # 640/2
    window_center_y = 240  # 480/2
    offset_x = window_center_x - 140
    offset_y = window_center_y - 243

    # 设置正交投影，使坐标系偏移
    gluOrtho2D(-offset_x, 640 - offset_x, 480 - offset_y, -offset_y)

    glMatrixMode(GL_MODELVIEW)

    # 绘制椭圆（长轴100，短轴50，中心(140,243)）
    drawEllipse(140, 243, 100 // 2, 50 // 2, 1.0, 0.0, 0.0)  # 注意参数是半轴长度

    glutSwapBuffers()


def main():
    # 初始化GLUT
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
    glutInitWindowSize(640, 480)
    glutCreateWindow(b"Centered Ellipse")

    # 设置清屏颜色为白色
    glClearColor(1.0, 1.0, 0.0, 1.0)

    # 设置点大小（使椭圆点更明显）
    glPointSize(2.0)

    # 注册回调函数
    glutDisplayFunc(display)

    # 进入主循环
    glutMainLoop()


if __name__ == "__main__":
    main()