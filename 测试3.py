from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import sys
import numpy as np

# 原始多边形顶点
original_points = [(168, 96), (219, 139), (141, 149), (145, 172)]
reflection_line_y = 256  # 反射直线 y=256


def drawPolyGon(points, R, G, B):
    """绘制多边形"""
    glBegin(GL_POLYGON)
    glColor3f(R, G, B)
    for p in points:
        glVertex2f(p[0], p[1])
    glEnd()


def drawLine(x1, y1, x2, y2, R, G, B):
    """绘制直线"""
    glBegin(GL_LINES)
    glColor3f(R, G, B)
    glVertex2f(x1, y1)
    glVertex2f(x2, y2)
    glEnd()


def apply_transform(points, transform_matrix):
    """应用变换矩阵到点集"""
    transformed = []
    for p in points:
        # 转换为齐次坐标 [x, y, 1]
        point = np.array([p[0], p[1], 1])
        # 应用变换
        new_point = np.dot(transform_matrix, point)
        # 转换回笛卡尔坐标
        transformed.append((new_point[0], new_point[1]))
    return transformed


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    # 设置视口和投影
    glViewport(0, 0, 640, 480)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, 640, 480, 0)  # Y轴向下
    glMatrixMode(GL_MODELVIEW)

    # 1. 创建关于 y=256 的反射变换矩阵
    # 反射变换矩阵公式：
    # [1  0   0]
    # [0 -1 2b] 其中 b=256
    # [0  0   1]
    transform_matrix = np.array([
        [1, 0, 0],
        [0, -1, 2 * reflection_line_y],
        [0, 0, 1]
    ])

    # 2. 应用变换
    reflected_points = apply_transform(original_points, transform_matrix)

    # 3. 绘制原始多边形(红色)
    drawPolyGon(original_points, 1.0, 0.0, 0.0)

    # 4. 绘制反射线(绿色虚线)
    glEnable(GL_LINE_STIPPLE)
    glLineStipple(1, 0x00FF)  # 虚线样式
    drawLine(0, reflection_line_y, 640, reflection_line_y, 0.0, 1.0, 0.0)
    glDisable(GL_LINE_STIPPLE)

    # 5. 绘制变换后的多边形(蓝色)
    drawPolyGon(reflected_points, 0.0, 0.0, 1.0)

    glutSwapBuffers()


def main():
    # 初始化GLUT
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
    glutInitWindowSize(640, 480)
    glutCreateWindow(b"Reflection Transformation")

    # 设置清屏颜色为白色
    glClearColor(1.0, 1.0, 1.0, 1.0)

    # 注册回调函数
    glutDisplayFunc(display)

    # 进入主循环
    glutMainLoop()


if __name__ == "__main__":
    main()