from BaseGlfwShader import GLFWBaseShader
import glfw
import numpy as np
from OpenGL.GL import *

vertex_src = """
#version 330 core
layout (location = 0) in vec2 in_Pos;
layout (location = 1) in vec3 in_Color;
layout (location = 2) in vec2 in_offset;

out vec3 out_Color;

void main()
{
    gl_Position = vec4(in_Pos.x*0.1 + in_offset.x, in_Pos.y*0.1 + in_offset.y, 0, 1.0);
    out_Color = in_Color;
}
"""

fragment_src = """
#version 330 core
out vec4 FragColor;
in vec3 out_Color;

void main()
{
    FragColor = vec4(out_Color, 1.0);
}
"""


class MyDrawShaderProgram(GLFWBaseShader):

    def __init__(
            self,
            width=800,
            height=600,
            title="6个矩形实例化绘制",
            position_x=100,
            position_y=100,
    ):
        super().__init__(width, height, title, position_x, position_y)

    def set_shader(self, temp_vertex_src, temp_fragment_src):
        return super().set_shader(vertex_src, fragment_src)

    def load_data(self):
        # 基础矩形顶点坐标 (4个顶点)
        vertex = np.array([
            -1.0, -1.0,  # 左下
            1.0, -1.0,  # 右下
            1.0, 1.0,  # 右上
            -1.0, 1.0  # 左上
        ], dtype="float32")

        # 每个顶点的颜色 (4个顶点，每个顶点一个颜色)
        color = np.array([
            [1, 0, 0],  # 红
            [0, 1, 0],  # 绿
            [0, 0, 1],  # 蓝
            [1, 1, 0]  # 黄
        ], dtype="float32")

        # 6个矩形的偏移量 (从-0.8到0.1横坐标，-0.6到1.0纵坐标)
        offsets = np.array([
            [-0.8, -0.6],
            [-0.5, -0.2],
            [-0.2, 0.2],
            [0.1, 0.6],
            [-0.3, 0.9],
            [0.0, 1.0]
        ], dtype="float32")

        # 创建3个VBO
        VBO = glGenBuffers(3)

        # 顶点坐标VBO
        glBindBuffer(GL_ARRAY_BUFFER, VBO[0])
        glBufferData(GL_ARRAY_BUFFER, vertex.nbytes, vertex, GL_STATIC_DRAW)
        glVertexAttribPointer(0, 2, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(0)

        # 颜色VBO
        glBindBuffer(GL_ARRAY_BUFFER, VBO[1])
        glBufferData(GL_ARRAY_BUFFER, color.nbytes, color, GL_STATIC_DRAW)
        glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(1)

        # 偏移量VBO
        glBindBuffer(GL_ARRAY_BUFFER, VBO[2])
        glBufferData(GL_ARRAY_BUFFER, offsets.nbytes, offsets, GL_STATIC_DRAW)
        glVertexAttribPointer(2, 2, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(2)
        glVertexAttribDivisor(2, 1)  # 设置偏移量为实例化属性

        return super().load_data()

    def draw(self):
        # 绘制6个矩形实例，每个矩形4个顶点
        glDrawArraysInstanced(GL_QUADS, 0, 4, 6)


if __name__ == "__main__":
    my_draw_shader = MyDrawShaderProgram()
    my_draw_shader.set_shader(vertex_src, fragment_src)
    my_draw_shader.run()