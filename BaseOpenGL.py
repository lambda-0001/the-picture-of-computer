from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *


class BaseOpenGL:
    """Base class for OpenGL drawing applications."""

    def __init__(self, window_width=800, window_height=600, window_title="OpenGL Window"):
        self.width = window_width
        self.height = window_height
        self.title = window_title

    def initialize(self):
        """Initialize OpenGL settings."""
        glutInit()
        glutInitDisplayMode(GLUT_RGBA | GLUT_SINGLE)
        glutInitWindowSize(self.width, self.height)
        glutCreateWindow(self.title.encode('utf-8'))
        glClearColor(0.0, 0.0, 0.0, 1.0)
        gluOrtho2D(0, self.width, 0, self.height)

    def drawInfor(self):
        """Base drawing method to be overridden by subclasses."""
        pass

    def display(self):
        """OpenGL display callback."""
        glClear(GL_COLOR_BUFFER_BIT)
        self.drawInfor()
        glFlush()

    def main_window(self):
        """Create and run the main OpenGL loop."""
        self.initialize()
        glutDisplayFunc(self.display)
        glutMainLoop()