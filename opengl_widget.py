from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt, QTimer, QSize
from PySide6.QtGui import QOpenGLContext, QSurfaceFormat
from OpenGL.GL import *
from OpenGL.GLU import *
import numpy as np


class QtOpenGLWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(QSize(400, 300))

        # 创建并配置 OpenGL 上下文
        self.context = QOpenGLContext()
        format = QSurfaceFormat()
        format.setVersion(3, 3)
        format.setProfile(QSurfaceFormat.CoreProfile)
        format.setDepthBufferSize(24)
        self.context.setFormat(format)

        if not self.context.create():
            raise RuntimeError("无法创建 OpenGL 上下文")

        # 3D 场景参数
        self.rotation_x = 0.0
        self.rotation_y = 0.0
        self.zoom = -5.0
        self.objects = []

        # 定时器动画
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.updateGL)
        self.timer.start(16)

        # 鼠标交互
        self.last_pos = None

        # 标记上下文是否已初始化
        self.context_initialized = False

    def initializeGL(self):
        """初始化 OpenGL 环境"""
        if not self.context.makeCurrent(self.windowHandle()):
            raise RuntimeError("无法激活 OpenGL 上下文")

        # 设置视口和投影矩阵
        glViewport(0, 0, self.width(), self.height())
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(45.0, self.width() / self.height(), 0.1, 100.0)

        # 启用深度测试和光照
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)

        # 设置光源
        light_position = [1.0, 1.0, 1.0, 0.0]
        light_diffuse = [1.0, 1.0, 1.0, 1.0]
        glLightfv(GL_LIGHT0, GL_POSITION, light_position)
        glLightfv(GL_LIGHT0, GL_DIFFUSE, light_diffuse)

        # 设置材质
        glMaterialfv(GL_FRONT, GL_AMBIENT_AND_DIFFUSE, [1.0, 1.0, 1.0, 1.0])

        # 创建测试对象
        self.create_test_objects()

        # 标记初始化完成
        self.context_initialized = True

    def create_test_objects(self):
        """创建测试立方体"""
        vertices = np.array([
            [-1, -1, 1], [1, -1, 1], [1, 1, 1], [-1, 1, 1],
            [-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1]
        ], dtype=np.float32)

        faces = np.array([
            [0, 1, 2, 3], [4, 5, 6, 7], [0, 3, 7, 4],
            [1, 2, 6, 5], [0, 1, 5, 4], [2, 3, 7, 6]
        ], dtype=np.uint32)

        colors = np.array([
            [1.0, 0.0, 0.0, 1.0], [0.0, 1.0, 0.0, 1.0],
            [0.0, 0.0, 1.0, 1.0], [1.0, 1.0, 0.0, 1.0],
            [1.0, 0.0, 1.0, 1.0], [0.0, 1.0, 1.0, 1.0]
        ], dtype=np.float32)

        self.objects.append({'vertices': vertices, 'faces': faces, 'colors': colors})

    def paintEvent(self, event):
        """处理绘制事件"""
        # 确保上下文已创建并初始化
        if not self.context_initialized:
            self.initializeGL()

        # 激活上下文
        if not self.context.makeCurrent(self.windowHandle()):
            return

        # 调整视口（窗口大小变化时）
        glViewport(0, 0, self.width(), self.height())

        # 清除缓冲区
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # 设置模型视图矩阵
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        glTranslatef(0.0, 0.0, self.zoom)
        glRotatef(self.rotation_x, 1.0, 0.0, 0.0)
        glRotatef(self.rotation_y, 0.0, 1.0, 0.0)

        # 绘制对象
        for obj in self.objects:
            glBegin(GL_QUADS)
            for i, face in enumerate(obj['faces']):
                glColor4fv(obj['colors'][i])
                for vertex_idx in face:
                    glVertex3fv(obj['vertices'][vertex_idx])
            glEnd()

        # 交换缓冲区
        self.context.swapBuffers(self.windowHandle())

    def updateGL(self):
        """更新场景并触发重绘"""
        self.rotation_x += 0.5
        self.rotation_y += 0.3
        if self.rotation_x >= 360:
            self.rotation_x -= 360
        if self.rotation_y >= 360:
            self.rotation_y -= 360
        self.update()

    # 鼠标事件处理（与之前相同）
    def mousePressEvent(self, event):
        self.last_pos = event.pos()

    def mouseMoveEvent(self, event):
        if self.last_pos:
            dx = event.x() - self.last_pos.x()
            dy = event.y() - self.last_pos.y()
            self.rotation_x += dy * 0.5
            self.rotation_y += dx * 0.5
            self.last_pos = event.pos()
            self.update()

    def wheelEvent(self, event):
        delta = event.angleDelta().y()
        self.zoom += 0.5 if delta > 0 else -0.5
        self.update()