import glfw
import numpy as np
from OpenGL.GL import *
from ShaderExample import get_file, Create_Shader, Compile_Shader


def CreateBuffer():
    global VBO

    # 矩形顶点数据 (4个顶点)
    vertex = np.array([
        [-1.0, -1.0],  # 左下
        [1.0, -1.0],  # 右下
        [1.0, 1.0],  # 右上
        [-1.0, 1.0]  # 左上
    ], dtype="float32")

    # 顶点颜色 (每个顶点一个颜色)
    color = np.array([
        [1, 0, 0],  # 红
        [0, 1, 0],  # 绿
        [0, 0, 1],  # 蓝
        [1, 1, 0]  # 黄
    ], dtype="float32")

    # 4个实例的偏移量 (x从-0.4到0.6, y从-0.4到0.6)
    offsets = np.array([
        [-0.5, -0.4],  # 左下
        [0.1, -0.4],  # 右下
        [0.1, 1.0],  # 右上
        [-0.5, 1.0]  # 左上
    ], dtype="float32")

    # 创建3个缓冲区
    VBO = glGenBuffers(3)

    # 顶点数据
    glBindBuffer(GL_ARRAY_BUFFER, VBO[0])
    glBufferData(GL_ARRAY_BUFFER, vertex.nbytes, vertex, GL_STATIC_DRAW)

    # 颜色数据
    glBindBuffer(GL_ARRAY_BUFFER, VBO[1])
    glBufferData(GL_ARRAY_BUFFER, color.nbytes, color, GL_STATIC_DRAW)

    # 偏移数据
    glBindBuffer(GL_ARRAY_BUFFER, VBO[2])
    glBufferData(GL_ARRAY_BUFFER, offsets.nbytes, offsets, GL_STATIC_DRAW)


def main():
    # 初始化GLFW
    if not glfw.init():
        return

    # 创建窗口
    window = glfw.create_window(800, 600, "矩形实例化绘制", None, None)
    if not window:
        glfw.terminate()
        return

    glfw.make_context_current(window)

    # 创建缓冲区和着色器
    CreateBuffer()
    Shader_Program = Compile_Shader()

    # 主循环
    while not glfw.window_should_close(window):
        glClear(GL_COLOR_BUFFER_BIT)
        glClearColor(1, 1, 1, 1)  # 白色背景

        # 设置顶点属性
        glBindBuffer(GL_ARRAY_BUFFER, VBO[0])
        glVertexAttribPointer(0, 2, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(0)

        glBindBuffer(GL_ARRAY_BUFFER, VBO[1])
        glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(1)

        glBindBuffer(GL_ARRAY_BUFFER, VBO[2])
        glVertexAttribPointer(2, 2, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(2)
        glVertexAttribDivisor(2, 1)  # 每实例更新一次偏移

        # 绘制4个矩形实例 (使用GL_TRIANGLE_FAN绘制矩形)
        glDrawArraysInstanced(GL_TRIANGLE_FAN, 0, 4, 4)

        # 禁用属性
        glDisableVertexAttribArray(0)
        glDisableVertexAttribArray(1)
        glDisableVertexAttribArray(2)

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()


if __name__ == "__main__":
    main()