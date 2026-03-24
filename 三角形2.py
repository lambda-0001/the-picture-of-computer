import sys
from OpenGL.GL import *
from OpenGL.GLUT import *
import numpy as np


def draw_triangle_compatible(vertices, R, G, B):
    class TempPoint:
        def __init__(self, coord):
            self.x, self.y = coord

    from Rasterrization import drawTriangle
    drawTriangle([TempPoint(v) for v in vertices], R, G, B)


def apply_reflection(points, c=280):
    """应用关于x=c的反射变换"""
    # 反射变换矩阵
    T_reflect = np.array([
        [-1, 0, 2 * c],
        [0, 1, 0],
        [0, 0, 1]
    ])

    # 将点转换为齐次坐标
    homogeneous_points = np.column_stack((points, np.ones(len(points))))

    # 应用变换
    reflected_points = np.dot(homogeneous_points, T_reflect.T)

    return reflected_points[:, :2]  # 返回二维坐标


def draw_vertical_line(x, R, G, B):
    """绘制垂直线"""
    glColor3f(R, G, B)
    glBegin(GL_LINES)
    glVertex2f(x, 0)
    glVertex2f(x, 600)
    glEnd()


class TriangleDrawer:
    def __init__(self):
        glutInit(sys.argv)
        glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
        glutInitWindowSize(600, 600)
        glutCreateWindow(b"Triangle Reflection")
        glClearColor(1.0, 1.0, 1.0, 1.0)  # 白色背景
        glutDisplayFunc(self.draw)

    def draw(self):
        glClear(GL_COLOR_BUFFER_BIT)

        # 设置坐标系
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        glOrtho(0, 600, 0, 600, -1, 1)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()

        # 原始三角形顶点
        original_vertices = np.array([(80, 203), (119, 170), (22, 288)])

        # 应用反射变换
        reflected_vertices = apply_reflection(original_vertices, c=280)

        # 绘制反射线x=280（绿色）
        draw_vertical_line(280, 0.0, 1.0, 0.0)

        # 绘制原始三角形（黑色）
        draw_triangle_compatible(original_vertices, 0.0, 0.0, 0.0)

        # 绘制反射后的三角形（红色）
        draw_triangle_compatible(reflected_vertices, 1.0, 0.0, 0.0)

        # 标记原始顶点（蓝色）
        from Rasterrization import drawPoint_with_size
        for (x, y) in original_vertices:
            drawPoint_with_size(x, y, size=5, R=0.0, G=0.0, B=1.0)

        # 标记反射后的顶点（红色）
        for (x, y) in reflected_vertices:
            drawPoint_with_size(x, y, size=5, R=1.0, G=0.0, B=0.0)

        glutSwapBuffers()


if __name__ == "__main__":
    drawer = TriangleDrawer()
    glutMainLoop()