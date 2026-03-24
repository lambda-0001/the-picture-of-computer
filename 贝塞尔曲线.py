from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import sys
import random
import numpy as np

# 控制点生成范围
MIN_COORD = 100
MAX_COORD = 500


def get_3Bezier(p0, p1, p2, p3, t):
    """计算三阶贝塞尔曲线上的点"""
    a0 = (1 - t) ** 3
    a1 = 3 * t * (1 - t) ** 2
    a2 = 3 * (1 - t) * t ** 2
    a3 = t ** 3
    x = a0 * p0[0] + a1 * p1[0] + a2 * p2[0] + a3 * p3[0]
    y = a0 * p0[1] + a1 * p1[1] + a2 * p2[1] + a3 * p3[1]
    return (x, y)


def drawBezierCurve(p0, p1, p2, p3, segments=100, R=1.0, G=0.0, B=0.0):
    """绘制一条三阶贝塞尔曲线"""
    glColor3f(R, G, B)
    glBegin(GL_LINE_STRIP)
    for i in range(segments + 1):
        t = i / segments
        point = get_3Bezier(p0, p1, p2, p3, t)
        glVertex2f(point[0], point[1])
    glEnd()


def drawControlPoints(points, R=0.0, G=0.0, B=1.0):
    """绘制控制点"""
    glColor3f(R, G, B)
    glPointSize(5.0)
    glBegin(GL_POINTS)
    for p in points:
        glVertex2f(p[0], p[1])
    glEnd()

    # 绘制控制线
    glColor3f(0.5, 0.5, 0.5)
    glBegin(GL_LINE_STRIP)
    for p in points:
        glVertex2f(p[0], p[1])
    glEnd()


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    # 设置视口和投影
    glViewport(0, 0, 800, 600)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, 800, 600, 0)
    glMatrixMode(GL_MODELVIEW)

    # 生成三条连接的贝塞尔曲线的控制点
    # 第一条曲线
    p0 = (21 + 28, 21 + 32)  # 第一个控制点
    p1 = (random.randint(MIN_COORD, MAX_COORD), random.randint(MIN_COORD, MAX_COORD))
    p2 = (random.randint(MIN_COORD, MAX_COORD), random.randint(MIN_COORD, MAX_COORD))
    p3 = (random.randint(MIN_COORD, MAX_COORD), random.randint(MIN_COORD, MAX_COORD))

    # 第二条曲线（起始点为第一条曲线的终点）
    p4 = p3
    p5 = (random.randint(MIN_COORD, MAX_COORD), random.randint(MIN_COORD, MAX_COORD))
    p6 = (random.randint(MIN_COORD, MAX_COORD), random.randint(MIN_COORD, MAX_COORD))
    p7 = (random.randint(MIN_COORD, MAX_COORD), random.randint(MIN_COORD, MAX_COORD))

    # 第三条曲线（连接回起点形成封闭）
    p8 = p7
    p9 = (random.randint(MIN_COORD, MAX_COORD), random.randint(MIN_COORD, MAX_COORD))
    p10 = (random.randint(MIN_COORD, MAX_COORD), random.randint(MIN_COORD, MAX_COORD))
    p11 = p0  # 连接回起点

    # 绘制三条贝塞尔曲线
    drawBezierCurve(p0, p1, p2, p3, 100, 1.0, 0.0, 0.0)  # 红色
    drawBezierCurve(p4, p5, p6, p7, 100, 0.0, 1.0, 0.0)  # 绿色
    drawBezierCurve(p8, p9, p10, p11, 100, 0.0, 0.0, 1.0)  # 蓝色

    # 绘制所有控制点
    all_points = [p0, p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11]
    drawControlPoints(all_points)

    glutSwapBuffers()


def main():
    # 初始化GLUT
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
    glutInitWindowSize(800, 600)
    glutCreateWindow(b"3 Connected Bezier Curves")

    # 设置清屏颜色为白色
    glClearColor(1.0, 1.0, 1.0, 1.0)

    # 注册回调函数
    glutDisplayFunc(display)

    # 进入主循环
    glutMainLoop()


if __name__ == "__main__":
    main()