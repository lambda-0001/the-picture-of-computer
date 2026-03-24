import sys
from utils import *

try:
    from OpenGL.GLUT import *
    from OpenGL.GL import *
    from OpenGL.GLU import *
except:
    print(
        """
ERROR: PyOpenGL not installed properly.
        """
    )
    sys.exit()


def drawOnePoint(P, R=0.0, G=0.0, B=0.0):
    """绘制一个点，以类形式传入点坐标

    Args:
        P (_type_): _description_
        R (float, optional): _description_. Defaults to 0.0.
        G (float, optional): _description_. Defaults to 0.0.
        B (float, optional): _description_. Defaults to 0.0.
    """
    drawPoint(P.x, P.y, R, G, B)


def drawPloygon(polygon, R=0.0, G=0.0, B=0.0):
    """绘制多边形
    请补全代码，利用多边形分割，将传入多边形分割成多个三角形，并把每个三角形图上颜色
    Args:
        polygon (_type_): Polygon类对象
        R (float, optional): _description_. Defaults to 0.0.
        G (float, optional): _description_. Defaults to 0.0.
        B (float, optional): _description_. Defaults to 0.0.
    """
    poly_points = polygon.getPointsAsNPArray()
    # 利用ear_clip_triangulation函数将多边形分割成多个三角形
    triangles = ear_clip_triangulation(poly_points)
    # 遍历每个三角形并进行填充
    for triangle in triangles:
        v1, v2, v3 = [Point(int(p[0]), int(p[1])) for p in triangle]
        drawTriangle(v1, v2, v3, R, G, B)


def drawPoint(x, y, R=0.0, G=0.0, B=0.0):
    """绘制一个点

    Args:
        x (_type_): _description_
        y (_type_): _description_
        R (float, optional): _description_. Defaults to 0.0.
        G (float, optional): _description_. Defaults to 0.0.
        B (float, optional): _description_. Defaults to 0.0.
    """
    glBegin(GL_POINTS)
    glColor3f(R, G, B)  # 设定颜色RGB
    glVertex2f(x, y)
    glEnd()


# 类似;https://zhuanlan.zhihu.com/p/126365249
# https://codereview.stackexchange.com/questions/248835/scan-line-algorithm-to-fill-in-a-triangle

# def getLine(start, end):
# # RETURNS ALL THE PIXELS THAT NEEDS TO BE FILLED TO FORM A LINE
# x1, y1 = int(start.x), int(start.y)
# x2, y2 = int(end.x), int(end.y)
# dx = x2 - x1
# dy = y2 - y1

# is_steep = abs(dy) > abs(dx)
# #斜率是否大于1，大于1，置换x,y方向
# if is_steep:
#     x1, y1 = y1, x1
#     x2, y2 = y2, x2

# swapped = False
# #横坐标保证从小到大
# if x1 > x2:
#     x1, x2 = x2, x1
#     y1, y2 = y2, y1
#     swapped = True

# dx = x2 - x1
# dy = y2 - y1

# #error = int(dx / 2.0)
# ystep = 1 if y1 < y2 else -1

# y = y1
# points = []
# for x in range(x1, x2 + 1):
#     #如果陡峭（k>1)再次置换回来，
#     coord = Point(y, x) if is_steep else Point(x, y)
#     #节点序列
#     points.append(coord)


#     # error -= abs(dy)
#     # if error < 0:
#     #     y += ystep
#     #     error += dx

# if swapped:
#     points.reverse()

# return points


# RED = (255, 0, 0)
# BLUE = (0, 105, 255)
# GREEN = (0, 255, 0)


def drawHLine(p1, p2, R, G, B):
    if int(p1.y) != int(p2.y):
        raise Exception("Not a horizontal line")
    x1 = min(p1.x, p2.x)
    x2 = max(p1.x, p2.x)
    for x in range(x1, x2 + 1):
        drawPoint(x, p1.y, R, G, B)


def fillFlatBottom(v1, v2, v3, R=1, G=0, B=0):
    # FILL IN TRIANGLE WITH A FLAT BOTTOM
    invm1 = (v1.x - v2.x) / (v1.y - v2.y)
    invm2 = (v1.x - v3.x) / (v1.y - v3.y)

    curx1 = v1.x
    curx2 = v1.x

    for y in range(int(v1.y), int(v2.y + 1)):
        drawHLine(Point(curx1, y), Point(curx2, y), R, G, B)
        curx1 += invm1
        curx2 += invm2


def fillFlatTop(v1, v2, v3, R=1, G=0, B=0):
    # FILL IN TRIANGLE WITH A FLAT TOP
    invm1 = (v3.x - v2.x) / (v3.y - v2.y)
    invm2 = (v3.x - v1.x) / (v3.y - v1.y)

    curx1 = v3.x
    curx2 = v3.x

    for y in range(int(v3.y), int(v1.y), -1):
        drawHLine(Point(curx1, y), Point(curx2, y), R, G, B)
        curx1 -= invm1
        curx2 -= invm2


# TRIANGLE
p1 = Point(250, 300)
p2 = Point(10, 200)
p3 = Point(400, 10)


def drawTriangle(v1, v2, v3, R=1, G=0, B=0):
    """填充三角形

    Args:
        v1 (_type_): _description_
        v2 (_type_): _description_
        v3 (_type_): _description_
        R (int, optional): _description_. Defaults to 1.
        G (int, optional): _description_. Defaults to 0.
        B (int, optional): _description_. Defaults to 0.

    Raises:
        Exception: _description_
    """
    # DRAWS ANY TRIANGLE BY SPLITTING THEM INTO FLAT TOP AND
    # FLAT BOTTOM
    v = [v1, v2, v3]
    v.sort(key=lambda x: x.y, reverse=False)

    v1, v2, v3 = v[0], v[1], v[2]

    if v1.y == v2.y == v3.y:
        raise Exception("Can't draw flat triangle")

    elif v2.y == v3.y:
        fillFlatBottom(v1, v2, v3, R, G, B)
    elif v1.y == v2.y:
        fillFlatTop(v1, v2, v3, R, G, B)
    else:
        v4 = Point(v1.x + ((v2.y - v1.y) / (v3.y - v1.y)) * (v3.x - v1.x), v2.y)
        fillFlatBottom(v1, v2, v4, R, G, B)
        fillFlatTop(v2, v4, v3, R, G, B)


def reshape(w, h):
    glViewport(0, 0, w, h)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0.0, w, 0.0, h)


def keyboard(key, x, y):
    if key == chr(27):
        sys.exit(0)


def displays():
    """绘制多个"""
    glClear(GL_COLOR_BUFFER_BIT)
    points = [Point(100, 100), Point(100, 500), Point(500, 100), Point(500, 500)]
    polygon = Polygon(points)
    drawPloygon(polygon, 0, 0, 1)
    # drawTriangle(p1,p2,p3, 0, 0, 1)
    glFlush()


def main_window():

    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(800, 600)
    glutInitWindowPosition(100, 100)
    glutCreateWindow("绘制图形".encode("utf-8"))
    init_background()

    glutDisplayFunc(displays)
    glutReshapeFunc(reshape)
    glutKeyboardFunc(keyboard)
    glutMainLoop()


def init_background(R=1, G=1, B=1):
    """初始化北京

    Args:
        R (int, optional): _description_. Defaults to 1.
        G (int, optional): _description_. Defaults to 1.
        B (int, optional): _description_. Defaults to 1.
    """
    glClearColor(R, G, B, 1.0)  # 定义背景为白色
    glShadeModel(GL_FLAT)


if __name__ == "__main__":
    main_window()
