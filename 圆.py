from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import sys


def drawCiclePoints(x_orig, y_orig, x, y, R, G, B):
    """绘制圆上的对称点（八个象限）"""
    glColor3f(R, G, B)
    glBegin(GL_POINTS)
    # 绘制圆的8个对称点
    glVertex2f(x_orig + x, y_orig + y)
    glVertex2f(x_orig - x, y_orig + y)
    glVertex2f(x_orig + x, y_orig - y)
    glVertex2f(x_orig - x, y_orig - y)
    glVertex2f(x_orig + y, y_orig + x)
    glVertex2f(x_orig - y, y_orig + x)
    glVertex2f(x_orig + y, y_orig - x)
    glVertex2f(x_orig - y, y_orig - x)
    glEnd()


def drawCircle2(x_orig, y_orig, radius, R=1.0, G=0, B=0):
    """绘制圆函数，使用中点圆算法"""
    x, y = 0, radius
    decesionParameter = 3 - 2 * radius
    drawCiclePoints(x_orig, y_orig, x, y, R, G, B)

    # 绘制1/8圆，然后利用对称性绘制完整圆
    while y >= x:
        x += 1
        if decesionParameter >= 0:
            y -= 1
            decesionParameter += 4 * (x - y) + 10
        else:
            decesionParameter += 4 * x + 6
        drawCiclePoints(x_orig, y_orig, x, y, R, G, B)


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    # 设置视口
    window_width = 800
    window_height = 600
    glViewport(0, 0, window_width, window_height)

    # 设置投影矩阵
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    # 关键修改：调整投影矩阵使圆居中
    # 计算将圆心(286,94)移动到窗口中心所需的偏移量
    center_x = window_width // 2
    center_y = window_height // 2
    offset_x = center_x - 286
    offset_y = center_y - 94

    # 设置正交投影，使坐标系偏移
    gluOrtho2D(-offset_x, window_width - offset_x,
               window_height - offset_y, -offset_y)

    glMatrixMode(GL_MODELVIEW)

    # 绘制圆（圆心(286,94)，半径226）
    drawCircle2(286, 94, 226, 1.0, 0.0, 0.0)  # 红色圆

    glutSwapBuffers()


def main():
    # 初始化GLUT
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
    glutInitWindowSize(800, 600)
    glutCreateWindow(b"Centered Circle")

    # 设置清屏颜色为白色
    glClearColor(1.0, 1.0, 1.0, 1.0)

    # 设置点大小（使圆更明显）
    glPointSize(2.0)

    # 注册回调函数
    glutDisplayFunc(display)

    # 进入主循环
    glutMainLoop()


if __name__ == "__main__":
    main()