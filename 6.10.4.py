import sys
import random
import numpy as np
from OpenGL.GL import *
from OpenGL.GLUT import *

# 学号处理（取后两位）
student_id = 2331850016
b = student_id % 100  # b=16
first_ctrl = (b, b + 6)


def generate_control_points():
    """生成随机控制点（300-500范围）"""
    return [(random.randint(220, 520), random.randint(220, 520)) for _ in range(8)]


# 生成3条曲线的控制点（共9个点，首尾共享）
control_points = [first_ctrl] + generate_control_points()
control_points.append(control_points[0])  # 闭合曲线


def bezier_curve(points, num_segments=100):
    """计算三阶贝塞尔曲线点集"""
    curve = []
    for i in range(0, len(points) - 3, 3):
        p0, p1, p2, p3 = points[i], points[i + 1], points[i + 2], points[i + 3]
        for t in np.linspace(0, 1, num_segments):
            x = (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t ** 2 * p2[0] + t ** 3 * p3[0]
            y = (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t ** 2 * p2[1] + t ** 3 * p3[1]
            curve.append((x, y))
    return curve


def draw_text(x, y, text):
    """绘制文字标记（需安装GLUT字体）"""
    glColor3f(0, 0, 0)  # 黑色文字
    glRasterPos2f(x, y)
    for char in text:
        glutBitmapCharacter(GLUT_BITMAP_9_BY_15, ord(char))


def draw_scene():
    glClear(GL_COLOR_BUFFER_BIT)

    # 设置坐标系（适配控制点范围）
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, 600, 0, 600, -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # 1. 绘制控制点（红色大点+坐标标签）
    glColor3f(1, 0, 0)
    for i, (x, y) in enumerate(control_points):
        glPointSize(8)
        glBegin(GL_POINTS)
        glVertex2f(x, y)
        glEnd()
        draw_text(x + 5, y + 5, f"P{i}:({x},{y})")  # 显示坐标

    # 2. 绘制控制线（灰色虚线）
    glColor3f(0.0, 0.5, 0.5)
    glLineStipple(1, 0xAAAA)
    glEnable(GL_LINE_STIPPLE)
    glBegin(GL_LINE_STRIP)
    for x, y in control_points:
        glVertex2f(x, y)
    glEnd()
    glDisable(GL_LINE_STIPPLE)

    # 3. 绘制贝塞尔曲线（蓝色实线）
    curve_points = bezier_curve(control_points)
    glColor3f(0, 0, 1)
    glBegin(GL_LINE_STRIP)
    for x, y in curve_points:
        glVertex2f(x, y)
    glEnd()

    glutSwapBuffers()


if __name__ == "__main__":
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(800, 800)
    glutCreateWindow(b"Bezier Curve Closed Shape")
    glClearColor(1, 1, 1, 1)  # 白色背景
    glutDisplayFunc(draw_scene)
    glutMainLoop()