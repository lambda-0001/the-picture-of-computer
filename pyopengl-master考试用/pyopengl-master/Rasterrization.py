import sys
import math
# 导入opengl相关库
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
# 对于光栅化图形的总结
def drawPolyGon(points,R,G,B):
    """利用opengl绘制多边形

    Args:
        points (_type_): _description_
    """
    glBegin(GL_POLYGON)
    glColor3f(R, G, B)
    for p in points:
        glVertex2f(p.x,p.y)
    glEnd()
def drawTriangle(points,R,G,B):
    """2维平面绘制三角形，直接绘制不是扫描线

    Args:
        points (_type_): Point类对象的序列
        R (_type_): _description_
        G (_type_): _description_
        B (_type_): _description_
    """
    glBegin(GL_TRIANGLES)
    glColor3f(R, G, B)
    for p in points:
        glVertex2f(p.x,p.y)
    glEnd()

def drawPolyGon_3D(points, R=1.0, G=0.0, B=0.0):
    """利用opengl绘制多边形

    Args:
        points (_type_): _description_
    """
    if len(points) < 3:
        print('Not a polygon - need 3+ points')
        return
    for i in range(len(points)):
        drawLine_3D_Point(points[i], points[(i + 1) % len(points)])

def drawLine_3D_Point(p1, p2,R=1.0, G=0.0, B=0.0):
    """按照class Point进行绘制

    Args:
        p1 (_type_): _description_
        p2 (_type_): _description_
        R (float, optional): _description_. Defaults to 1.0.
        G (float, optional): _description_. Defaults to 0.0.
        B (float, optional): _description_. Defaults to 0.0.
    """
    drawLine_3D(p1.x, p1.y,p1.z, p2.x, p2.y,p2.z,R,G,B)
def drawLine_3D(x1, y1,z1, x2, y2, z2,R=1.0, G=0.0, B=0.0):
    """绘制一个直线，利用opengl,颜色R,G,B

    Args:
        x1 (_type_): 第一个点的横坐标
        y1 (_type_):第一个点的纵坐标_
        x2 (_type_): 第二个点的横坐标
        y2 (_type_):第二个点的纵坐标
        R (float, optional): 红色通道. Defaults to 1.0.
        G (float, optional): 绿色通道. Defaults to 0.0.
        B (float, optional): 蓝色通道. Defaults to 0.0.
    """
    glBegin(GL_LINES)
    glColor3f(R, G, B)  # 设定颜色RGB
    glVertex3f(x1, y1,z1)
    glVertex3f(x2, y2,z2)
    glEnd()


def drawLine(x1, y1, x2, y2, R=1.0, G=0.0, B=0.0):
    """绘制一个直线，利用opengl,颜色R,G,B

    Args:
        x1 (_type_): 第一个点的横坐标
        y1 (_type_):第一个点的纵坐标_
        x2 (_type_): 第二个点的横坐标
        y2 (_type_):第二个点的纵坐标
        R (float, optional): 红色通道. Defaults to 1.0.
        G (float, optional): 绿色通道. Defaults to 0.0.
        B (float, optional): 蓝色通道. Defaults to 0.0.
    """
    glBegin(GL_LINES)
    glColor3f(R, G, B)  # 设定颜色RGB
    glVertex2f(x1, y1)
    glVertex2f(x2, y2)
    glEnd()


def drawPoint_3D(x, y, z,R=1.0, G=0.0, B=0.0):
    """绘制一个点

    Args:
        x (_type_): _description_
        y (_type_): _description_
        R (float, optional): 红色通道. Defaults to 1.0.
        G (float, optional): 绿色通道. Defaults to 0.0.
        B (float, optional): 蓝色通道. Defaults to 0.0.
    """
    glBegin(GL_POINTS)
    glColor3f(R, G, B)  # 设定颜色RGB
    glVertex3f(x, y,z)
    glEnd()
def drawPoint_with_size(x,y,size=5,R=1.0, G=0.0, B=0.0):
    """绘制点，具有大小信息

    Args:
        x (_type_): _description_
        y (_type_): _description_
        size (_type_): _description_
        R (float, optional): _description_. Defaults to 1.0.
        G (float, optional): _description_. Defaults to 0.0.
        B (float, optional): _description_. Defaults to 0.0.
    """
    glPointSize(size)
    glBegin(GL_POINTS)
    glColor3f(R, G, B)  # 设定颜色RGB
    glVertex2f(x, y)
    glEnd()
    glPointSize(1)


def draw3DPoint(p, R=1.0, G=0.0, B=0.0):
    """绘制一个三维的点

    Args:
        p (_type_): _description_        
        R (float, optional): 红色通道. Defaults to 1.0.
        G (float, optional): 绿色通道. Defaults to 0.0.
        B (float, optional): 蓝色通道. Defaults to 0.0.
    """
    glBegin(GL_POINTS)
    glColor3f(R, G, B)  # 设定颜色RGB
    glVertex3fv(p)
    glEnd()
  

def drawPoint(x, y, R=1.0, G=0.0, B=0.0):
    """绘制一个点

    Args:
        x (_type_): _description_
        y (_type_): _description_
        R (float, optional): 红色通道. Defaults to 1.0.
        G (float, optional): 绿色通道. Defaults to 0.0.
        B (float, optional): 蓝色通道. Defaults to 0.0.
    """
    glBegin(GL_POINTS)
    glColor3f(R, G, B)  # 设定颜色RGB
    glVertex2f(x, y)
    glEnd()


def drawEllipse(xc_, yc_, a, b, R=1.0, G=0.0, B=0.0):
    """_绘制椭圆,默认红色

    Args:
        xc_ (_type_): 椭圆中心横坐标
        yc_ (_type_): 椭圆中心纵坐标
        a (_type_): 长轴（X方向）
        b (_type_): 短轴（Y方向）
        R (float, optional): 红色通道. Defaults to 1.0.
        G (float, optional): 绿色通道. Defaults to 0.0.
        B (float, optional): 蓝色通道. Defaults to 0.0.
    """
    d = b * b + a * a * (-b + 0.25)
    # 注意绘制开始是先按照中心在原点进行机损的，在真正绘制时，是把原点移动到真实的椭圆原点
    x = 0  # 从纵坐标为短轴，横坐标为0开始绘制
    y = b
    # 斜率等于-1点的横坐标：
    # 椭圆第一部分
    fc = int(a * a / ((a * a + b * b) ** 0.5))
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


# 来自：https://www.geeksforgeeks.org/midpoint-ellipse-drawing-algorithm/
def drawEllipse2(xc, yc, rx, ry, R=1.0, G=0.0, B=0.0):
    """绘制椭圆的第二个代码，与上面的类似都是基于Bresenham（整数）

    Args:
        xc_ (_type_): 椭圆中心横坐标
        yc_ (_type_): 椭圆中心纵坐标
        rx (_type_): 长轴（X方向）
        ry (_type_): 短轴（Y方向）
        R (float, optional): 红色通道. Defaults to 1.0.
        G (float, optional): 绿色通道. Defaults to 0.0.
        B (float, optional): 蓝色通道. Defaults to 0.0.
    """
    # 注意绘制开始是先按照中心在原点进行机损的，在真正绘制时，是把原点移动到真实的椭圆原点
    x = 0
    y = ry

    # Initial decision parameter of region 1
    d1 = (ry * ry) - (rx * rx * ry) + (0.25 * rx * rx)
    # 这是直接微分得到dx,dy
    dx = 2 * ry * ry * x
    dy = 2 * rx * rx * y

    # For region 1

    while dx < dy:

        # Print points based on 4-way symmetry

        drawEllipsePoints(xc, yc, x, y, R, G, B)

        # Checking and updating value of
        # decision parameter based on algorithm
        if d1 < 0:
            x += 1
            dx = dx + (2 * ry * ry)
            d1 = d1 + dx + (ry * ry)
        else:
            x += 1
            y -= 1
            dx = dx + (2 * ry * ry)
            dy = dy - (2 * rx * rx)
            d1 = d1 + dx - dy + (ry * ry)

    # Decision parameter of region 2
    d2 = (
        ((ry * ry) * ((x + 0.5) * (x + 0.5)))
        + ((rx * rx) * ((y - 1) * (y - 1)))
        - (rx * rx * ry * ry)
    )

    # Plotting points of region 2
    while y >= 0:

        # printing points based on 4-way symmetry
        drawEllipsePoints(xc, yc, x, y, R, G, B)

        # Checking and updating parameter
        # value based on algorithm
        if d2 > 0:
            y -= 1
            dy = dy - (2 * rx * rx)
            d2 = d2 + (rx * rx) - dy
        else:
            y -= 1
            x += 1
            dx = dx + (2 * ry * ry)
            dy = dy - (2 * rx * rx)
            d2 = d2 + dx - dy + (rx * rx)

def create_circle_point(xx,yc,R,delta=5):
    """根据圆心生成圆上的点，坐标保留整数

    Args:
        xx (_type_): 圆形横坐标
        yc (_type_): 圆心纵坐标
        R (_type_): 半径长度
        delta (int, optional): 每隔多少角度形成一个点. Defaults to 5.
    """
    x_result=[]
    y_result=[]
    #在0-360之间形成数据点，每隔delta角度采样一次
    for theta in range(0,360,delta):
        #因为math的正余弦计算都是弧度，这里将角度变成弧度
        x=xx+int(R*math.cos(math.radians(theta)))
        y=yc+int(R*math.sin(math.radians(theta)))
        x_result.append(x)
        y_result.append(y)
    #返回横纵坐标序列   
    return x_result,y_result

def drawEllipsePoints(xc_, yc_, x, y, R=1.0, G=0.0, B=0.0):
    """椭圆的四个象限的对称点画法

    Args:
        xc_ (_type_): 椭圆圆心横坐标
        yc_ (_type_): 椭圆圆心纵坐标
        x (_type_): 假设在原点时，计算得到的当前点横坐标，通过符号变换得到对称点
        y (_type_): 假设在原点时，计算得到的当前点纵坐标，通过符号变换得到对称点
        R (float, optional): 红色通道. Defaults to 1.0.
        G (float, optional): 绿色通道. Defaults to 0.0.
        B (float, optional): 蓝色通道. Defaults to 0.0.
    """
    drawPoint(xc_ + x, yc_ + y, R, G, B)
    drawPoint(xc_ - x, yc_ + y, R, G, B)
    drawPoint(xc_ + x, yc_ - y, R, G, B)
    drawPoint(xc_ - x, yc_ - y, R, G, B)


def drawCiclePoints(xc_, yc_, x, y, R=1.0, G=0.0, B=0.0):
    """圆的八个分象限的对称画法

    Args:
        xc_ (_type_): 当前圆心，横坐标
        yc_ (_type_): 当前圆心，纵坐标
        x (_type_): 假设在原点时，计算得到的当前点横坐标，通过符号变换得到对称点
        y (_type_): 假设在原点时，计算得到的当前点纵坐标，通过符号变换得到对称点
        R (float, optional): _description_. Defaults to 1.0.
        G (float, optional): _description_. Defaults to 0.0.
        B (float, optional): _description_. Defaults to 0.0.
    """

    drawPoint(xc_ + x, yc_ + y, R, G, B)
    drawPoint(xc_ - x, yc_ + y, R, G, B)
    drawPoint(xc_ + x, yc_ - y, R, G, B)
    drawPoint(xc_ - x, yc_ - y, R, G, B)
    drawPoint(xc_ + y, yc_ + x, R, G, B)
    drawPoint(xc_ - y, yc_ + x, R, G, B)
    drawPoint(xc_ + y, yc_ - x, R, G, B)
    drawPoint(xc_ - y, yc_ - x, R, G, B)


def drawCircle2(x_orig, y_orig, radius, R=1.0, G=0, B=0):
    """绘制圆函数，从横轴等于0，纵坐标等于半径处开始顺时针绘图
    绘制1/8圆即可

    Args:
        x_orig (_type_): 圆心横坐标
        y_orig (_type_): 圆心纵坐标
        radius (_type_): 半径
        R (float, optional): _description_. Defaults to 1.0.
        G (int, optional): _description_. Defaults to 0.
        B (int, optional): _description_. Defaults to 0.
    """
    x, y = 0, radius
    decesionParameter = 3 - 2 * radius
    drawCiclePoints(x_orig, y_orig, x, y,R,G,B)
    # 到1/8停止即可
    while y >= x:
        x += 1
        if decesionParameter >= 0:
            y -= 1
            decesionParameter += 4 * (x - y) + 10
        else:
            decesionParameter += 4 * x + 6
        drawCiclePoints(x_orig, y_orig, x, y,R,G,B)


def drawCircle(x_orig, y_orig, radius, R=1.0, G=0, B=0):
    """绘制圆函数，从横轴等于0，纵坐标等于半径处开始顺时针绘图
    绘制1/8圆即可

    Args:
        x_orig (_type_): 圆心横坐标
        y_orig (_type_): 圆心纵坐标
        radius (_type_): 半径
        R (float, optional): _description_. Defaults to 1.0.
        G (int, optional): _description_. Defaults to 0.
        B (int, optional): _description_. Defaults to 0.
    """

    xi = 0
    yi = radius
    delt_i = (xi + 1) * (xi + 1) + (yi - 1) * (yi - 1) - radius * radius
    alpha = 0
    Limit = 0
    while yi >= Limit:
        drawCiclePoints(x_orig, y_orig, xi, yi, R, G, B)
        if delt_i < 0:
            alpha = 2 * delt_i + 2 * yi - 1
            if alpha <= 0:
                xi = xi + 1
                delt_i = delt_i + 2 * xi + 1
            else:
                xi = xi + 1
                yi = yi - 1
                delt_i = delt_i + 2 * xi - 2 * yi + 2
        elif delt_i > 0:
            alpha = 2 * delt_i - 2 * xi - 1
            if alpha <= 0:
                xi = xi + 1
                yi = yi - 1
                delt_i = delt_i + 2 * xi - 2 * yi + 2
            else:
                yi = yi - 1
                delt_i = delt_i - 2 * yi + 1
        else:
            xi = xi + 1
            yi = yi - 1
            delt_i = delt_i + 2 * xi - 2 * yi + 2


def dda_line(x1, y1, x2, y2, R=1, G=0, B=0):
    """利用微分绘图方法绘制直线，默认红色

    Args:
       x1 (_type_): 第一个点的横坐标
        y1 (_type_):第一个点的纵坐标_
        x2 (_type_): 第二个点的横坐标
        y2 (_type_):第二个点的纵坐标
        R:红色分量
        G:绿色分量
        B:蓝色分量
    """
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


def bresenham_line(x1, y1, x2, y2, R=1, G=0, B=0):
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
    dx = x2 - x1
    dy = y2 - y1
    if dx == 0 or dy==0:
        drawLine(x1, y1, x2, y2, R, G, B)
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
    #print(sx*xi,sy*yi)
    drawPoint(sx * xi, sy * yi,R,G,B)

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
            #print(sx*xi,sy*yi)
            drawPoint(sx * xi, sy * yi, R, G, B)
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
            #print(sx*xi,sy*yi)
            drawPoint(sx * xi, sy * yi, R, G, B)
            yi = yi + 1


def draw_circle_bresenham(xc,yc,Radias,R=1,G=0,B=0):
    """利用bresenham绘制多条曲线，形成一个圆形的辐射线

    Args:
        xc (_type_): _description_
        yc (_type_): _description_
        Radias (_type_): _description_
        R (int, optional): _description_. Defaults to 1.
        G (int, optional): _description_. Defaults to 0.
        B (int, optional): _description_. Defaults to 0.
    """
    X_, Y_ = create_circle_point(xc, yc, Radias)
    for i in range(len(X_)):
        drawLine(xc, yc, X_[i], Y_[i], R, G, B)
