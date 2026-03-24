from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import sys
import math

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
    x = 0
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

def rotate_point(x, y, x0, y0, angle_deg):
    """绕点 (x0, y0) 旋转 angle_deg 度"""
    angle_rad = math.radians(angle_deg)
    cos_theta = math.cos(angle_rad)
    sin_theta = math.sin(angle_rad)

    # 平移至原点
    x_translated = x - x0
    y_translated = y - y0

    # 旋转
    x_rotated = x_translated * cos_theta - y_translated * sin_theta
    y_rotated = x_translated * sin_theta + y_translated * cos_theta

    # 平移回原坐标系
    x_final = x_rotated + x0
    y_final = y_rotated + y0

    return x_final, y_final

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    # 设置视口和投影
    glViewport(0, 0, 640, 480)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, 640, 480, 0)  # 标准坐标系（左上角原点）

    glMatrixMode(GL_MODELVIEW)

    # 原始椭圆（红色）
    drawEllipse(140, 243, 100 // 2, 50 // 2, 1.0, 0.0, 0.0)

    # 旋转中心点 (30, 60)（蓝色）
    glColor3f(0.0, 1.0, 1.0)
    glPointSize(5.0)
    glBegin(GL_POINTS)
    glVertex2f(30, 60)
    glEnd()

    # 旋转后的椭圆（绿色）
    # 计算旋转后的椭圆中心
    rotated_xc, rotated_yc = rotate_point(140, 243, 30, 60, 15)
    drawEllipse(rotated_xc, rotated_yc, 100 // 2, 50 // 2, 0.0, 1.0, 0.0)

    glutSwapBuffers()

def main():
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
    glutInitWindowSize(640, 480)
    glutCreateWindow(b"Rotated Ellipse")

    glClearColor(1.0, 1.0, 0.0, 1.0)
    glPointSize(2.0)
    glutDisplayFunc(display)
    glutMainLoop()

if __name__ == "__main__":
    main()