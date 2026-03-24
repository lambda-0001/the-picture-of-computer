from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import sys
import numpy as np

# 圆参数
radius = 226
original_x, original_y = 286, 94  # 原始圆心坐标
reflection_line_x = 288  # 反射直线x=288


def drawCiclePoints(x_orig, y_orig, x, y, R, G, B):
    """绘制圆上的对称点（八个象限）"""
    glColor3f(R, G, B)
    glBegin(GL_POINTS)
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

    while y >= x:
        x += 1
        if decesionParameter >= 0:
            y -= 1
            decesionParameter += 4 * (x - y) + 10
        else:
            decesionParameter += 4 * x + 6
        drawCiclePoints(x_orig, y_orig, x, y, R, G, B)


def drawLine(x1, y1, x2, y2, R, G, B):
    """绘制直线"""
    glBegin(GL_LINES)
    glColor3f(R, G, B)
    glVertex2f(x1, y1)
    glVertex2f(x2, y2)
    glEnd()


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

    # 调整投影矩阵使内容居中显示
    center_x = window_width // 2
    center_y = window_height // 2
    offset_x = center_x - (original_x + (reflection_line_x - original_x) * 2)
    offset_y = center_y - original_y

    gluOrtho2D(-offset_x, window_width - offset_x,
               window_height - offset_y, -offset_y)

    glMatrixMode(GL_MODELVIEW)

    # 1. 绘制原始圆形(红色)
    drawCircle2(original_x, original_y, radius, 1.0, 0.0, 0.0)
    # 2. 绘制反射线(绿色虚线)
    glEnable(GL_LINE_STIPPLE)
    glLineStipple(1, 0x00FF)  # 虚线样式
    drawLine(reflection_line_x, 0, reflection_line_x, window_height, 0.0, 1.0, 0.0)
    glDisable(GL_LINE_STIPPLE)

    # 3. 绘制变换后的圆形(蓝色)
    # 计算反射后的圆心坐标：(2*288-286, 94) = (290, 94)
    reflected_x = 2 * reflection_line_x - original_x
    drawCircle2(reflected_x, original_y, radius, 0.0, 0.0, 1.0)

    glutSwapBuffers()


def main():
    # 初始化GLUT
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
    glutInitWindowSize(800, 600)
    glutCreateWindow(b"Circle Reflection Transformation")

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
