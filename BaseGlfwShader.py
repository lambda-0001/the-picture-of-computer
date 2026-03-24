import glfw
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GL.shaders import compileProgram, compileShader

vertex_src = """
# version 330

layout(location = 0) in vec3 a_position;
layout(location = 1) in vec3 a_color;

out vec3 v_color;

void main()
{
    gl_Position = vec4(a_position, 1.0);
    v_color = a_color;
}
"""

fragment_src = """
# version 330

in vec3 v_color;
out vec4 out_color;

void main()
{
    out_color = vec4(v_color, 1.0);
}
"""


class GLFWBaseShader:
    def __init__(
        self, width=800, height=600, title="GLFW Base", position_x=100, position_y=100
    ):
        global vertex_src, fragment_src
        # 窗口大小
        self.width = width
        self.height = height
        # 窗口标题
        self.title = title
        # glfw窗口
        self.window = None
        # 窗口位置
        self.position_x = position_x
        self.position_y = position_y
        # 顶点着色器源码
        self.vertex_src = vertex_src
        # 片元着色器
        self.fragment_src = fragment_src
        # 模型矩阵
        self.model = None
        # 视图矩阵
        self.view = None
        # 投影矩阵
        self.projection = None
        # 着色器程序
        self.shader = None

    def set_shader(self, vertex_src, fragment_src):
        """设置着色器
        Args:
            vertex_src (_type_): _description_
            fragment_src (_type_): _description_
        """
        self.vertex_src = vertex_src
        self.fragment_src = fragment_src

    def init_glfw(self):
        # 初始化GLFW
        if not glfw.init():
            raise Exception("glfw can not be initialized!")
        # Configure the OpenGL context.
        # 4 MSAA is a good default with wide support
        glfw.window_hint(glfw.SAMPLES, 4)

        # 创建一个窗口
        self.window = glfw.create_window(
            self.width, self.height, self.title, None, None
        )
        if not self.window:
            glfw.terminate()
            raise Exception("glfw window can not be created!")
        glfw.set_window_pos(self.window, self.position_x, self.position_y)
        # 设置上下文
        glfw.make_context_current(self.window)

        # 设置视口大小
        width, height = glfw.get_framebuffer_size(self.window)
        glViewport(0, 0, width, height)

        # set the callback function for window resize
        glfw.set_window_size_callback(self.window, self.window_resize)

        glEnable(GL_DEPTH_TEST)
        # 窗口控制回调函数
        # set the callback function for window resize
        glfw.set_window_size_callback(self.window, self.window_resize)
        # set the mouse position callback
        glfw.set_cursor_pos_callback(self.window, self.mouse_look_clb)
        # set the keyboard input callback
        glfw.set_key_callback(self.window, self.key_input_clb)
        # capture the mouse cursor
        # glfw.set_input_mode(self.window, glfw.CURSOR, glfw.CURSOR_NORMAL)
        # set the mouse enter callback
        glfw.set_cursor_enter_callback(self.window, self.mouse_enter_clb)

        self.prepair_shader()
        self.load_data()

    def prepair_shader(self):
        """首先设置顶点着色器和片段着色器，然后调用"""
        # 准备着色器
        self.shader = compileProgram(
            compileShader(self.vertex_src, GL_VERTEX_SHADER),
            compileShader(self.fragment_src, GL_FRAGMENT_SHADER),
        )
        glUseProgram(self.shader)

    def window_resize(self, window, width, height):
        # set the viewport size
        glViewport(0, 0, width, height)
    def mouse_look_clb(self, window, x, y):
        # 鼠标移动回调函数
        # 这里可以实现鼠标旋转的功能
        pass

    def key_input_clb(self, window, key, scancode, action, mods):
        # 键盘输入回调函数
        # 这里可以实现键盘控制的功能
        if key == glfw.KEY_ESCAPE and action == glfw.PRESS:
            glfw.set_window_should_close(self.window, True)

    def mouse_enter_clb(self, window, entered):
        # 鼠标进入或离开窗口回调函数
        # 这里可以实现鼠标进入或离开窗口时的功能
        pass    
    def load_data(self):
        # 这个方法应该被重写以实现具体的加载逻辑
        pass

    def run(self):
        self.init_glfw()

        if not self.window:
            print("Failed to create GLFW window")
            return

        # 设置清除颜色
        glClearColor(0, 0.1, 0.1, 1.0)

        # 游戏循环
        while not glfw.window_should_close(self.window):
            # 处理事件
            glfw.poll_events()
            # 清除屏幕
            glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

            # 绘制逻辑
            self.draw()

            # 交换缓冲区
            glfw.swap_buffers(self.window)

        # 退出
        glfw.terminate()

    def draw(self):
        # 这个方法应该被重写以实现具体的绘制逻辑
        pass


if __name__ == "__main__":
    game = GLFWBaseShader(800, 600, "My Game")
    game.run()
