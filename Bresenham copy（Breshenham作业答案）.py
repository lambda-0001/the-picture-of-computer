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


def display():
    x1 = 15
    y1 = 15
    x2 = 300
    y2 = 400
    glClear(GL_COLOR_BUFFER_BIT)
    # select white for all lines
    glColor3f(1.0, 0.0, 0.0)  # 设定颜色RGB
    # 绘制DDE算法
    dx = x2 - x1
    dy = y2 - y1
    k = dy / (float(dx))
    if math.fabs(k) > 1:
        e = math.fabs(dy)
    else:
        e = math.fabs(dx)
    xadd = float(dx / e)
    yadd = float(dy / e)
    xbegin = x1
    ybegin = y1
    for i in range(int(e)):
        drawPoint(int(xbegin), int(ybegin))
        xbegin = xbegin + xadd
        ybegin = ybegin + yadd

    # 绘制坐标轴
    drawOneLine(0, 0, 780, 0)
    drawOneLine(5, 0, 5, 580)
    glFlush()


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
    print(xi,yi,pi)
    drawPoint(xi, yi)
    while xi != x2 :
        if pi < 0:
            pi = pi + 2*dy
            yi = yi
        else:
            pi = pi + 2*dy - 2*dx

            yi = yi + 1
        # 将下一个像素(x,y)涂色
        print(xi,yi)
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
        
def bresenham_totle(x1, y1, x2, y2):
    """画线算法

    Args:
        x1 (_type_): _description_
        y1 (_type_): _description_
        x2 (_type_): _description_
        y2 (_type_): _description_
    """
    dx = x2 - x1
    dy = y2 - y1
    if dx == 0 or dy==0:
        drawOneLine(x1, y1, x2, y2)
        return
    sx=1
    sy=1
    if dx < 0:
        sx=-1
    if dy < 0:
        sy=-1
    # 观察只有dx,dy<0,xi,yi才变号
    xi=sx*x1
    yi=sy*y1
    # 计算递增时仅计算绝对值
    delta_x=math.fabs(dx)
    delta_y=math.fabs(dy)
    print(sx*xi,sy*yi)
    drawPoint(sx * xi, sy * yi)
   
    # 对于dx和dy进行比较
    if delta_x > delta_y:#对应斜率小于1
        pi = 2 * delta_y- delta_x
        while xi != sx*x2:
            if pi < 0:
                pi = pi + 2 *delta_y
                yi = yi
            else:
                pi = pi + 2 * delta_y - 2 * delta_x
                yi = yi + 1
            # 将下一个像素(x,y)涂色
            print(sx*xi,sy*yi)
            drawPoint(sx * xi, sy * yi)
            xi = xi + 1
    else:
        pi = 2 * delta_x- delta_y
        while yi != sy*y2:
            if pi < 0:
                pi = pi + 2 * delta_x
                xi = xi
            else:
                pi = pi + 2 * delta_x - 2 * delta_y
                xi = xi + 1
            # 将下一个像素(x,y)涂色
            print(sx*xi,sy*yi)
            drawPoint(sx * xi, sy * yi)
            yi = yi + 1


def line_1(x1, y1, x2, y2):
    """第一个八分象限的画法

    Args:
        x1 (_type_): _description_
        y1 (_type_): _description_
        x2 (_type_): _description_
        y2 (_type_): _description_
    """
    print("line_1")
    dx = x2 - x1
    dy = y2 - y1

    xi = x1
    yi = y1
    pi = 2 * dy - dx
    drawPoint(xi, yi)
    print(xi, yi, pi)
    while xi != x2 + 1:
        if pi < 0:
            pi = pi + 2 * dy
            yi = yi
        else:
            pi = pi + 2 * dy - 2 * dx

            yi = yi + 1
        xi=xi+1
        print(xi, yi, pi)
        drawPoint(xi, yi)


def line_2(x1, y1, x2, y2):
    """第二个八分象限的画法

    Args:
        x1 (_type_): _description_
        y1 (_type_): _description_
        x2 (_type_): _description_
        y2 (_type_): _description_
    """
    print("line_2")
    dx = x2 - x1
    dy = y2 - y1

    xi = x1
    yi = y1
    pi = 2 * dx - dy
    drawPoint(xi, yi)
    print(xi, yi, pi)
    while yi != y2 + 1:
        if pi < 0:
            pi = pi + 2 * dx
            xi = xi
        else:
            pi = pi + 2 * dx - 2 * dy

            xi = xi + 1
        yi=yi+1
        print(xi, yi, pi)
        drawPoint(xi, yi)


def line_3(x1, y1, x2, y2):
    """第二个八分象限的画法

    Args:
        x1 (_type_): _description_
        y1 (_type_): _description_
        x2 (_type_): _description_
        y2 (_type_): _description_
    """
    print("line_3")
    dx = math.fabs(x2 - x1)
    dy = math.fabs(y2 - y1)

    xi = -x1
    yi = y1
    pi = 2 * dx - dy
    drawPoint(-xi, yi)
    print(-xi, yi, pi)
    while yi != y2 + 1:
        if pi < 0:
            pi = pi + 2 * dx
            xi = xi
        else:
            pi = pi + 2 * dx - 2 * dy

            xi = xi + 1
        yi = yi + 1
        print(-xi, yi, pi)
        drawPoint(-xi, yi)


def bresenham_line(x1, y1, x2, y2):
    """利用bresenham绘制直线

    Args:
        x1 (_type_): 第一个点的横坐标
        y1 (_type_):第一个点的纵坐标_
        x2 (_type_): 第二个点的横坐标
        y2 (_type_):第二个点的纵坐标
        R (int, optional): _description_. Defaults to 1.
        G (int, optional): _description_. Defaults to 0.
        B (int, optional): _description_. Defaults to 0.
    """
    print("bresenham line function")
    dx = x2 - x1
    dy = y2 - y1
    m = math.fabs(dy / dx)
    if dx>0 and dy>0 and 0<m<1:
        line_1(x1, y1, x2, y2)
    elif dx>0 and dy>0 and m>=1:
        line_2(x1, y1, x2, y2)
    elif dx<0 and dy>0 and m>1:
        line_3(x1, y1, x2, y2)


def bresenham2(x1,y1,x2,y2):
    """绘制bresenham
    参考：https://zhuanlan.zhihu.com/p/106155534
    """
    dx = x2 - x1
    dy = y2 - y1
    m = dy / dx

    xi = x1
    yi = y1

    xi = x1
    yi =- y1
    pi = 2 * dy - dx
    pi = 2*dy - dx
    print(xi,yi,pi)
    while xi != x2 :
        if pi < 0:
            pi = pi + 2*dy
            yi = yi
        else:
            pi = pi + 2*dy - 2*dx

            yi = yi + 1
        # 将下一个像素(x,y)涂色
        print(xi,yi)
        drawPoint(xi, yi)
        xi = xi + 1

x1 = 110
y1 = 10
x2 = 10
y2 = 60

def create_circle_point(xx,yc,R,delta=5):
    """根据圆心生成圆上的点，坐标保留整数

    Args:
        xx (_type_): _description_
        yc (_type_): _description_
        R (_type_): _description_
        delta (int, optional): _description_. Defaults to 5.
    """
    x_result=[]
    y_result=[]
    for theta in range(0,360,delta):
        x=xx+int(R*math.cos(math.radians(theta)))
        y=yc+int(R*math.sin(math.radians(theta)))
        x_result.append(x)
        y_result.append(y)
    return x_result,y_result
def base_bresenham(x1,y1,x2,y2):
    dx = x2 - x1
    dy = y2 - y1

    if dx == 0 or dy==0:
        drawOneLine(x1, y1, x2, y2)
        return
    
    m = math.fabs(dy / dx)

    

    if dx>0 and dy>0 and 0<m<1:

        draw_region_1(x1, y1, x2, y2)
    elif dx>0 and dy>0 and m>=1:
        draw_region_2(x1, y1, x2, y2)
    elif dx<0 and dy>0 and m>=1:
        draw_region_3(x1, y1, x2, y2)
    elif dx<0 and dy>0 and 0<m<1:
        draw_region_4(x1, y1, x2, y2)
    elif dx<0 and dy<0 and 0<m<1:
        draw_region_5(x1, y1, x2, y2)
    elif dx<0 and dy<0 and m>=1:
        draw_region_6(x1, y1, x2, y2)
    elif dx>0 and dy<0 and m>=1:
        draw_region_7(x1, y1, x2, y2)
    elif dx>0 and dy<0 and 0<m<1:
        draw_region_8(x1, y1, x2, y2)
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
    xc=400
    yc=300
    R=100
    X_,Y_=create_circle_point(xc,yc,R)
    for i in range(len(X_)):
        bresenham_totle(xc,yc,X_[i],Y_[i])
        # base_bresenham(xc,yc,X_[i],Y_[i])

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
    # xc = 100
    # yc = 100
    # R = 50
    # X_, Y_ = create_circle_point(xc, yc, R)
    # print(X_)
    # print(Y_)
