from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import sys
import numpy as np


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


def drawLine(y, R, G, B):
    """绘制水平线"""
    glColor3f(R, G, B)
    glBegin(GL_LINES)
    glVertex2f(-1000, y)  # 足够长的线
    glVertex2f(1000, y)
    glEnd()


def apply_reflection(points, c=247):
    """应用关于y=c的反射变换"""
    # 反射变换矩阵
    T_reflect = np.array([
        [1, 0, 0],
        [0, -1, 2 * c],
        [0, 0, 1]
    ])

    # 将点转换为齐次坐标
    homogeneous_points = np.column_stack((points, np.ones(len(points))))

    # 应用变换
    reflected_points = np.dot(homogeneous_points, T_reflect.T)

    return reflected_points[:, :2]  # 返回二维坐标


def generate_ellipse_points(xc, yc, a, b, num_points=1000):
    """生成椭圆上的点集"""
    theta = np.linspace(0, 2 * np.pi, num_points)
    x = xc + a * np.cos(theta)
    y = yc + b * np.sin(theta)
    return np.column_stack((x, y))


def draw_points(points, R, G, B):
    """绘制点集"""
    glColor3f(R, G, B)
    glBegin(GL_POINTS)
    for x, y in points:
        glVertex2f(x, y)
    glEnd()


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    # 设置视口和投影
    glViewport(0, 0, 640, 480)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    # 调整投影矩阵使所有图形可见
    gluOrtho2D(-200, 400, -100, 500)  # 调整视口范围以显示所有内容

    glMatrixMode(GL_MODELVIEW)

    # 椭圆参数
    xc, yc = 26, 36
    a, b = 243 // 2, 116 // 2  # 半轴长度

    # 生成原始椭圆点集
    original_points = generate_ellipse_points(xc, yc, a, b)

    # 应用反射变换
    reflected_points = apply_reflection(original_points, c=247)

    # 绘制原始椭圆（红色）
    draw_points(original_points, 1.0, 0.0, 0.0)

    # 绘制反射线y=247（绿色）
    drawLine(247, 0.0, 1.0, 0.0)

    # 绘制反射后的椭圆（蓝色）
    draw_points(reflected_points, 0.0, 0.0, 1.0)

    glutSwapBuffers()


def main():
    # 初始化GLUT
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
    glutInitWindowSize(640, 480)
    glutCreateWindow(b"Ellipse Reflection")

    # 设置清屏颜色为白色
    glClearColor(1.0, 1.0, 1.0, 1.0)

    # 设置点大小（使椭圆点更明显）
    glPointSize(2.0)

    # 注册回调函数
    glutDisplayFunc(display)

    # 进入主循环
    glutMainLoop()


if __name__ == "__main__":
    main()