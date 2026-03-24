# modules/opengl_widget.py
from PyQt5.QtWidgets import QOpenGLWidget
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QOpenGLContext
from OpenGL.GL import *
from OpenGL.GLU import *
import sys


class OpenGLWidget(QOpenGLWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(800, 600)
        self.rotation_x = 0
        self.rotation_y = 0
        self.zoom = -8.0
        self.last_x = 0
        self.last_y = 0
        self.mouse_pressed = False

        # 自动旋转参数
        self.auto_rotate = True  # 初始启用自动旋转
        self.rotate_speed = 1.0  # 旋转速度

        # 设置定时器用于动画
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update)
        self.timer.start(16)  # 约60fps

    def initializeGL(self):
        """初始化OpenGL上下文"""
        version = glGetString(GL_VERSION).decode('utf-8')
        print(f"OpenGL版本: {version}")

        glClearColor(0.2, 0.3, 0.3, 1.0)
        glEnable(GL_DEPTH_TEST)

        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)

        glEnable(GL_COLOR_MATERIAL)
        glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

        light_position = [2.0, 2.0, 2.0, 0.0]
        light_ambient = [0.2, 0.2, 0.2, 1.0]
        light_diffuse = [1.0, 1.0, 1.0, 1.0]
        light_specular = [1.0, 1.0, 1.0, 1.0]

        glLightfv(GL_LIGHT0, GL_POSITION, light_position)
        glLightfv(GL_LIGHT0, GL_AMBIENT, light_ambient)
        glLightfv(GL_LIGHT0, GL_DIFFUSE, light_diffuse)
        glLightfv(GL_LIGHT0, GL_SPECULAR, light_specular)

    def resizeGL(self, width, height):
        if height == 0:
            height = 1

        glViewport(0, 0, width, height)
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(45.0, width / height, 0.1, 100.0)

    def paintGL(self):
        """绘制场景"""
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()

        # 设置相机位置
        glTranslatef(0.0, 0.0, self.zoom)

        # 应用自动旋转
        if self.auto_rotate:
            self.rotation_x += 0.5 * self.rotate_speed
            self.rotation_y += 0.3 * self.rotate_speed

        glRotatef(self.rotation_x, 1.0, 0.0, 0.0)
        glRotatef(self.rotation_y, 0.0, 1.0, 0.0)

        self.draw_coordinate_system()
        self.draw_pyramid()  # 绘制四棱锥

    def draw_coordinate_system(self):
        glDisable(GL_LIGHTING)

        glColor3f(1.0, 0.0, 0.0)
        glBegin(GL_LINES)
        glVertex3f(0.0, 0.0, 0.0)
        glVertex3f(3.0, 0.0, 0.0)
        glEnd()

        glColor3f(0.0, 1.0, 0.0)
        glBegin(GL_LINES)
        glVertex3f(0.0, 0.0, 0.0)
        glVertex3f(0.0, 3.0, 0.0)
        glEnd()

        glColor3f(0.0, 0.0, 1.0)
        glBegin(GL_LINES)
        glVertex3f(0.0, 0.0, 0.0)
        glVertex3f(0.0, 0.0, 3.0)
        glEnd()

        glEnable(GL_LIGHTING)

    def draw_pyramid(self):
        """绘制四棱锥"""
        # 定义四棱锥的顶点（底面为正方形，顶点在z轴正方向）
        vertices = [
            [0.0, 0.0, 1.0],  # 0: 顶点
            [-1.0, -1.0, -0.5],  # 1: 底面左前角
            [1.0, -1.0, -0.5],  # 2: 底面右前角
            [1.0, 1.0, -0.5],  # 3: 底面右后角
            [-1.0, 1.0, -0.5]  # 4: 底面左后角
        ]

        # 定义四棱锥的面（4个三角形侧面和1个正方形底面）
        faces = [
            [0, 1, 2],  # 前面
            [0, 2, 3],  # 右面
            [0, 3, 4],  # 后面
            [0, 4, 1],  # 左面
            [1, 4, 3, 2]  # 底面
        ]

        # 为每个面定义不同的颜色
        colors = [
            [1.0, 0.4, 0.4],  # 浅红色 - 前面
            [0.4, 1.0, 0.4],  # 浅绿色 - 右面
            [0.4, 0.4, 1.0],  # 浅蓝色 - 后面
            [1.0, 1.0, 0.4],  # 浅黄色 - 左面
            [0.4, 1.0, 1.0]  # 浅青色 - 底面
        ]

        glBegin(GL_TRIANGLES)  # 绘制4个三角形侧面
        for i in range(4):
            face = faces[i]
            glColor3f(*colors[i])

            # 计算三角形面的法向量
            v1 = [vertices[face[1]][j] - vertices[face[0]][j] for j in range(3)]
            v2 = [vertices[face[2]][j] - vertices[face[0]][j] for j in range(3)]
            normal = [
                v1[1] * v2[2] - v1[2] * v2[1],
                v1[2] * v2[0] - v1[0] * v2[2],
                v1[0] * v2[1] - v1[1] * v2[0]
            ]
            # 归一化法向量
            length = (normal[0] ** 2 + normal[1] ** 2 + normal[2] ** 2) ** 0.5
            normal = [n / length for n in normal]

            glNormal3f(*normal)

            for vertex in face:
                glVertex3f(*vertices[vertex])
        glEnd()

        glBegin(GL_QUADS)  # 绘制底面
        i = 4
        face = faces[i]
        glColor3f(*colors[i])
        glNormal3f(0.0, 0.0, -1.0)  # 底面法向量朝下
        for vertex in face:
            glVertex3f(*vertices[vertex])
        glEnd()

    def mousePressEvent(self, event):
        """鼠标按下时暂停自动旋转"""
        if event.button() == Qt.LeftButton:
            self.mouse_pressed = True
            self.last_x = event.x()
            self.last_y = event.y()
            self.auto_rotate = False  # 鼠标交互时暂停自动旋转

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.mouse_pressed = False

    def mouseMoveEvent(self, event):
        if self.mouse_pressed:
            dx = event.x() - self.last_x
            dy = event.y() - self.last_y

            self.rotation_y += dx
            self.rotation_x += dy

            self.last_x = event.x()
            self.last_y = event.y()
            self.update()

    def wheelEvent(self, event):
        """鼠标滚轮事件"""
        delta = event.angleDelta().y()
        self.zoom += delta / 120.0 * 0.2
        self.update()

    def keyPressEvent(self, event):
        """键盘事件：按空格键切换自动旋转状态"""
        if event.key() == Qt.Key_Space:
            self.auto_rotate = not self.auto_rotate

    def closeEvent(self, event):
        self.timer.stop()
        super().closeEvent(event)