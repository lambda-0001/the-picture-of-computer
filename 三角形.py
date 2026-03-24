import sys
from OpenGL.GL import *
from OpenGL.GLUT import *


def draw_triangle_compatible(vertices, R, G, B):
    class TempPoint:
        def __init__(self, coord):
            self.x, self.y = coord

    from Rasterrization import drawTriangle
    drawTriangle([TempPoint(v) for v in vertices], R, G, B)


class TriangleDrawer:
    def __init__(self):
        glutInit(sys.argv)
        glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
        glutInitWindowSize(600, 600)
        glutCreateWindow(b"Triangle with Adapter")
        glClearColor(1.0, 1.0, 1.0, 1.0)  # 白色背景
        glutDisplayFunc(self.draw)

    def draw(self):
        glClear(GL_COLOR_BUFFER_BIT)

        # 设置坐标系（关键修复！）
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        glOrtho(0, 600, 0, 600, -1, 1)  # 匹配顶点范围
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()

        # 绘制三角形
        triangle_vertices = [(80, 203), (119, 170), (22, 288)]
        draw_triangle_compatible(triangle_vertices, R=0.0, G=0.0, B=0.0)

        # 标记顶点
        from Rasterrization import drawPoint_with_size
        colors = [(0, 0, 1), (1, 0, 0), (1, 0, 0,)]  # 蓝、绿、红
        for (x, y), (r, g, b) in zip(triangle_vertices, colors):
            drawPoint_with_size(x, y, size=5, R=r, G=g, B=b)

        glutSwapBuffers()


if __name__ == "__main__":
    drawer = TriangleDrawer()
    glutMainLoop()