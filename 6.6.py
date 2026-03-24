from BaseGlfwShader import GLFWBaseShader
from OpenGL.GL import *
from OpenGL.GLU import *
import glfw
from math import sin, cos, radians
import numpy as np
import time

vertex_src = """
# version 330

uniform float u_time;  // 添加时间变量用于动画
layout(location = 0) in vec3 a_position;
layout(location = 1) in vec3 a_color;

out vec3 v_color;

void main()
{
    // 创建旋转矩阵 (绕Z轴旋转)
    float angle = u_time * 0.5;  // 控制旋转速度
    mat3 rotation = mat3(
        cos(angle), -sin(angle), 0.0,
        sin(angle), cos(angle), 0.0,
        0.0, 0.0, 1.0
    );

    // 应用旋转
    vec3 rotated_position = rotation * a_position;

    gl_Position = vec4(rotated_position, 1.0);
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


class MyDrawShaderFix(GLFWBaseShader):
    def __init__(self, width=800, height=600, title="GLFW Base", position_x=100, position_y=100):
        super().__init__(width, height, title, position_x, position_y)
        self.start_time = time.time()

    def load_data(self):
        # Vertex data for two triangles
        # Each vertex has position (x,y,z) and color (r,g,b)
        vertices = [
            # First triangle (left)
            -0.9, -0.5, 0.0, 1.0, 0.0, 0.0,  # red
            -0.1, -0.5, 0.0, 0.0, 1.0, 0.0,  # green
            -0.5, 0.5, 0.0, 0.0, 0.0, 1.0,  # blue

            # Second triangle (right)
            0.1, -0.5, 0.0, 1.0, 1.0, 0.0,  # yellow
            0.9, -0.5, 0.0, 0.0, 1.0, 1.0,  # cyan
            0.5, 0.5, 0.0, 1.0, 0.0, 1.0  # magenta
        ]

        vertices = np.array(vertices, dtype=np.float32)

        # Create vertex buffer
        VBO = glGenBuffers(1)
        glBindBuffer(GL_ARRAY_BUFFER, VBO)
        glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)

        # Set vertex attributes
        # Position attribute
        glEnableVertexAttribArray(0)
        glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 24, ctypes.c_void_p(0))

        # Color attribute
        glEnableVertexAttribArray(1)
        glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, 24, ctypes.c_void_p(12))

        return super().load_data()

    def set_shader(self, temp_vertex_src, temp_fragment_src):
        global vertex_src, fragment_src
        return super().set_shader(vertex_src, fragment_src)

    def draw(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # 获取着色器程序
        program = glGetIntegerv(GL_CURRENT_PROGRAM)

        # 设置时间变量
        current_time = time.time() - self.start_time
        time_loc = glGetUniformLocation(program, "u_time")
        glUniform1f(time_loc, current_time)

        glDrawArrays(GL_TRIANGLES, 0, 6)  # Draw 6 vertices (2 triangles)


if __name__ == "__main__":
    my_draw_shader = MyDrawShaderFix()
    my_draw_shader.set_shader(vertex_src, fragment_src)
    my_draw_shader.run()