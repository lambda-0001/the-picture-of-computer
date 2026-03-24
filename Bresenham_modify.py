import sys
import math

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


def drawOneLine(x1, y1, x2, y2):
    glBegin(GL_LINES)
    glVertex2f(x1, y1)
    glVertex2f(x2, y2)
    glEnd()


def drawPoint(x, y):
    glBegin(GL_POINTS)
    glVertex2f(x, y)
    glEnd()


def init():
    glClearColor(1.0, 1.0, 1.0, 1.0)  # 定义背景为白色
    glShadeModel(GL_FLAT)


def draw_region_1(x1, y1, x2, y2):
    """|k|<1,dx>0,dy>0

    Args:
        x1 (_type_): _description_
        y1 (_type_): _description_
        x2 (_type_): _description_
        y2 (_type_): _description_
    """
    print("draw region1")
    xi = x1
    yi = y1
    dx = math.fabs(x2 - x1)
    dy = math.fabs(y2 - y1)
    pi = 2*dy - dx
    print(xi, yi, pi)
    drawPoint(xi, yi)
    while xi != x2:
        if pi < 0:
            pi = pi + 2*dy
            yi = yi
        else:
            pi = pi + 2*dy - 2*dx
            yi = yi + 1
        # 将下一个像素(x,y)涂色
        print(xi, yi)
        drawPoint(xi, yi)
        xi = xi + 1


def draw_region_2(x1, y1, x2, y2):
    """|k|>1,dx>0,dy>0

    Args:
        x1 (_type_): _description_
        y1 (_type_): _description_
        x2 (_type_): _description_
        y2 (_type_): _description_
    """
    print("draw region2")
    xi = x1
    yi = y1

    dx = math.fabs(x2 - x1)
    dy = math.fabs(y2 - y1)

    pi = 2 * dx - dy

    print(xi, yi, pi)
    drawPoint(xi, yi)
    while yi != y2:
        if pi < 0:
            pi = pi + 2 * dx
            xi = xi
        else:
            pi = pi + 2 * dx - 2 * dy
            xi = xi + 1
        # 将下一个像素(x,y)涂色
        print(xi, yi)
        drawPoint(xi, yi)
        yi = yi + 1


def draw_region_3(x1, y1, x2, y2):
    """|k|>1,dx<0,dy>0

    Args:
        x1 (_type_): _description_
        y1 (_type_): _description_
        x2 (_type_): _description_
        y2 (_type_): _description_
    """
    print("draw region3")
    xi = -x1
    yi = y1

    dx = math.fabs(x2 - x1)
    dy = math.fabs(y2 - y1)

    pi = 2 * dx - dy

    print(-xi, yi, pi)
    drawPoint(-xi, yi)
    while yi != y2:
        if pi < 0:
            pi = pi + 2 * dx
            xi = xi
        else:
            pi = pi + 2 * dx - 2 * dy
            xi = xi + 1
        # 将下一个像素(x,y)涂色
        print(-xi, yi)
        drawPoint(-xi, yi)
        yi = yi + 1


def draw_region_4(x1, y1, x2, y2):
    """|k|<1,dx<0,dy>0

    Args:
        x1 (_type_): _description_
        y1 (_type_): _description_
        x2 (_type_): _description_
        y2 (_type_): _description_
    """
    print("draw region4")
    xi = -x1
    yi = y1

    dx = math.fabs(x2 - x1)
    dy = math.fabs(y2 - y1)

    pi = 2 * dy - dx

    print(-xi, yi, pi)
    drawPoint(-xi, yi)
    while xi != -x2:
        if pi < 0:
            pi = pi + 2 * dy
            yi = yi
        else:
            pi = pi + 2 * dy - 2 * dx
            yi = yi + 1
        # 将下一个像素(x,y)涂色
        print(-xi, yi)
        drawPoint(-xi, yi)
        xi = xi + 1


def draw_region_5(x1, y1, x2, y2):
    """|k|<1,dx<0,dy<0

    Args:
        x1 (_type_): _description_
        y1 (_type_): _description_
        x2 (_type_): _description_
        y2 (_type_): _description_
    """
    print("draw region5")
    xi = -x1
    yi = -y1
    dx = math.fabs(x2 - x1)
    dy = math.fabs(y2 - y1)
    pi = 2 * dy - dx
    print(-xi, -yi, pi)
    drawPoint(-xi, -yi)
    while xi != -x2:
        if pi < 0:
            pi = pi + 2 * dy
            yi = yi
        else:
            pi = pi + 2 * dy - 2 * dx
            yi = yi + 1
        # 将下一个像素(x,y)涂色
        print(-xi, -yi)
        drawPoint(-xi, -yi)
        xi = xi + 1


def draw_region_6(x1, y1, x2, y2):
    """|k|>1,dx<0,dy<0

    Args:
        x1 (_type_): _description_
        y1 (_type_): _description_
        x2 (_type_): _description_
        y2 (_type_): _description_
    """
    print("draw region6")
    xi = -x1
    yi = -y1
    dx = math.fabs(x2 - x1)
    dy = math.fabs(y2 - y1)
    pi = 2 * dx - dy
    print(-xi, -yi, pi)
    drawPoint(-xi, -yi)
    while yi != -y2:
        if pi < 0:
            pi = pi + 2 * dx
            xi = xi
        else:
            pi = pi + 2 * dx - 2 * dy
            xi = xi + 1
        # 将下一个像素(x,y)涂色
        print(-xi, -yi)
        drawPoint(-xi, -yi)
        yi = yi + 1


def draw_region_7(x1, y1, x2, y2):
    """|k|>1,dx>0,dy<0

    Args:
        x1 (_type_): _description_
        y1 (_type_): _description_
        x2 (_type_): _description_
        y2 (_type_): _description_
    """
    print("draw region7")
    xi = x1
    yi = -y1
    dx = math.fabs(x2 - x1)
    dy = math.fabs(y2 - y1)
    pi = 2 * dx - dy
    print(xi, -yi, pi)
    drawPoint(xi, -yi)
    while yi != -y2:
        if pi < 0:
            pi = pi + 2 * dx
            xi = xi
        else:
            pi = pi + 2 * dx - 2 * dy
            xi = xi + 1
        # 将下一个像素(x,y)涂色
        print(xi, -yi)
        drawPoint(xi, -yi)
        yi = yi + 1


def draw_region_8(x1, y1, x2, y2):
    """|k|<1,dx>0,dy<0

    Args:
        x1 (_type_): _description_
        y1 (_type_): _description_
        x2 (_type_): _description_
        y2 (_type_): _description_
    """
    print("draw region8")
    xi = x1
    yi = -y1
    dx = math.fabs(x2 - x1)
    dy = math.fabs(y2 - y1)
    pi = 2 * dy - dx
    print(xi, -yi, pi)
    drawPoint(xi, -yi)
    while xi != x2:
        if pi < 0:
            pi = pi + 2 * dy
            yi = yi
        else:
            pi = pi + 2 * dy - 2 * dx
            yi = yi + 1
        # 将下一个像素(x,y)涂色
        print(xi, -yi)
        drawPoint(xi, -yi)
        xi = xi + 1


def bresenham_line(x1, y1, x2, y2):
    """利用bresenham绘制直线

    Args:
        x1 (_type_): 第一个点的横坐标
        y1 (_type_):第一个点的纵坐标_
        x2 (_type_): 第二个点的横坐标
        y2 (_type_):第二个点的纵坐标

    """
    print("bresenham line function")
    dx = x2 - x1
    dy = y2 - y1

    if dx == 0 or dy == 0:
        drawOneLine(x1, y1, x2, y2)
        return
    m = math.fabs(dy / dx)

    if dx > 0 and dy > 0 and 0 < m < 1:
        draw_region_1(x1, y1, x2, y2)
    elif dx > 0 and dy > 0 and m >= 1:
        draw_region_2(x1, y1, x2, y2)
    elif dx < 0 and dy > 0 and m >= 1:
        draw_region_3(x1, y1, x2, y2)
    elif dx < 0 and dy > 0 and 0 < m < 1:
        draw_region_4(x1, y1, x2, y2)
    elif dx < 0 and dy < 0 and 0 < m < 1:
        draw_region_5(x1, y1, x2, y2)
    elif dx < 0 and dy < 0 and m >= 1:
        draw_region_6(x1, y1, x2, y2)
    elif dx > 0 and dy < 0 and m >= 1:
        draw_region_7(x1, y1, x2, y2)
    elif dx > 0 and dy < 0 and 0 < m < 1:
        draw_region_8(x1, y1, x2, y2)


x1 = 110
y1 = 10
x2 = 10
y2 = 60


def create_circle_point(xx, yc, R, delta=5):
    """根据圆心生成圆上的点，坐标保留整数

    Args:
        xx (_type_): _description_
        yc (_type_): _description_
        R (_type_): _description_
        delta (int, optional): _description_. Defaults to 5.
    """
    x_result = []
    y_result = []
    for theta in range(0, 360, delta):
        x = xx + int(R * math.cos(math.radians(theta)))
        y = yc + int(R * math.sin(math.radians(theta)))
        x_result.append(x)
        y_result.append(y)

    return x_result, y_result


def bresenham():
    """
    参考：https://zhuanlan.zhihu.com/p/106155534
      参考：
    void bresenham(int x0, int y0, int x1, int y1){
        int dx = abs(x1 - x0), sx = x0 < x1 ? 1 : -1;
        int dy = abs(y1 - y0), sy = y0 < y1 ? 1 : -1;
        int erro = (dx > dy ? dx : -dy) / 2;

        while(putpixel(x0,y0), x0 != x1 || y0 != y1){
            int e2 = erro;
            if(e2 > -dx) { erro -= dy; x0 += sx;}
            if(e2 <  dy) { erro += dx; y0 += sy;}
        }
    }
      :return:
    """
    glClear(GL_COLOR_BUFFER_BIT)
    # select white for all lines
    glColor3f(1.0, 0.0, 0.0)  # 设定颜色RGB

    # base_bresenham(x1, y1, x2, y2)
    xc = 400
    yc = 300
    R = 100
    X_, Y_ = create_circle_point(xc, yc, R)
    for i in range(len(X_)):
        bresenham_line(xc, yc, X_[i], Y_[i])

    glFlush()


def reshape(w, h):
    glViewport(0, 0, w, h)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0.0, w, 0.0, h)


def keyboard(key, x, y):
    if key == chr(27):
        sys.exit(0)


def gl_show():
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(800, 600)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Lines")
    init()

    glutDisplayFunc(bresenham)
    glutReshapeFunc(reshape)
    glutKeyboardFunc(keyboard)
    glutMainLoop()


if __name__ == "__main__":
    gl_show()