import glfw
import numpy as np
from OpenGL.GLUT import *
from OpenGL.GL import *

copy_number = 4
x_offset = -0.4
y_offset = -0.4


def get_vertex():

    vertex = np.array(
        [[-0.7, -0.7],
         [1.3, -0.7],
         [1.3, 1.3],
         [-0.7, 1.3]],
        dtype="float32",
    )
    return vertex


def get_offset(x_offset, y_offset, number, till_value=1):

    x_array = np.linspace(x_offset, x_offset + till_value, number)
    y_array = np.linspace(y_offset, y_offset + till_value, number)
    # 生成偏移量序列
    offsets = np.array(
        [(x_array[i], y_array[i]) for i in range(number)], dtype="float32"
    )
    return offsets


def get_color(number):

    base_color = np.array(
        [
            [1, 0, 0],
            [0, 1, 0],
            [0, 0, 1],
        ],
        dtype="float32",
    )
    result_color = []
    for i in range(number):
        result_color.append(base_color[i % 3])
    return np.array(result_color, dtype="float32")


# 获取文件内容
def get_file(fname):
    tmp = open(fname, "r")
    ret = tmp.read()
    tmp.close()
    return ret


# =======================================
# 创建着色器
def Create_Shader(ShaderProgram, Shader_Type, Source):
    # 创建并且添加着色器
    ShaderObj = glCreateShader(Shader_Type)  # 创建Shader对象
    glShaderSource(ShaderObj, Source)
    glCompileShader(ShaderObj)  # 进行编译
    glAttachShader(ShaderProgram, ShaderObj)  # 将着色器对象关联到程序上


# =======================================
# 编译着色器
def Compile_Shader():
    vs_file = get_file("triangle.vs")
    fs_file = get_file("triangle.fs")

    Shader_Program = glCreateProgram()  # 创建空的着色器程序
    Create_Shader(Shader_Program, GL_VERTEX_SHADER, vs_file)
    Create_Shader(Shader_Program, GL_FRAGMENT_SHADER, fs_file)

    glLinkProgram(Shader_Program)
    glUseProgram(Shader_Program)

    return Shader_Program


# =======================================
def CreateBuffer():  # 创建顶点缓存器
    global VBO  # 设置为全局变量

    # 创建顶点数组
    vertex = get_vertex()
    # 创建顶点颜色
    color = get_color(copy_number)

    # 创建偏移数组
    offsets = get_offset(x_offset, y_offset, copy_number)

    # 创建缓存
    VBO = glGenBuffers(3)

    # 绑定缓冲区
    glBindBuffer(GL_ARRAY_BUFFER, VBO[0])
    # 输入数据
    glBufferData(GL_ARRAY_BUFFER, vertex.nbytes, vertex, GL_STATIC_DRAW)

    # 绑定缓冲区
    glBindBuffer(GL_ARRAY_BUFFER, VBO[1])
    # 输入数据
    glBufferData(GL_ARRAY_BUFFER, color.nbytes, color, GL_STATIC_DRAW)

    # 绑定缓冲区
    glBindBuffer(GL_ARRAY_BUFFER, VBO[2])
    # 输入数据
    glBufferData(GL_ARRAY_BUFFER, offsets.nbytes, offsets, GL_STATIC_DRAW)


# =======================================
if __name__ == "__main__":
    # 初始化GLFW
    glfw.init()

    # 创建窗口
    window = glfw.create_window(640, 480, "实例化绘制", None, None)

    if not window:
        glfw.terminate()

    # 生成窗口上下文设备
    glfw.make_context_current(window)

    CreateBuffer()
    Shader_Program = Compile_Shader()

    # 窗口事件循环
    while not glfw.window_should_close(window):
        glClear(GL_COLOR_BUFFER_BIT)
        # 北京白色，不透明（最后一个1）
        glClearColor(1, 1, 1, 1)
        # 绑定顶点缓冲区
        glBindBuffer(GL_ARRAY_BUFFER, VBO[0])
        # 每个坐标点有2个值，这里0,2后面那个2就是标志这个数，第一个0是值VBO的维度
        glVertexAttribPointer(0, 2, GL_FLOAT, GL_FALSE, 0, None)  # 这里的None不能写为0
        glEnableVertexAttribArray(0)

        # 绑定颜色缓冲区
        glBindBuffer(GL_ARRAY_BUFFER, VBO[1])
        # 每个颜色有3个值，这里1,3后面那个3就是标志这个数，第一个1是值VBO的维度
        glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, 0, None)  # 这里的None不能写为0
        glEnableVertexAttribArray(1)

        # 绑定偏移缓冲区
        glBindBuffer(GL_ARRAY_BUFFER, VBO[2])
        # 每个偏移只有2个值，这里2,2后面那个就是标志这个数，第一个2是值VBO的维度
        glVertexAttribPointer(2, 2, GL_FLOAT, GL_FALSE, 0, None)  # 这里的None不能写为0
        glEnableVertexAttribArray(2)
        glVertexAttribDivisor(2, 1)

        # glVertexAttribDivisor第二个参数含义：
        # 0:默认情况下是0，告诉OpenGL我们需要在顶点着色器的每次迭代时更新顶点属性。将它设置为1时，我们告诉OpenGL我们希望在渲染一个新实例的时候更新顶点属性。
        # 而设置为2时，我们希望每2个实例更新一次属性，以此类推。

        glLineWidth(10)
        glUseProgram(Shader_Program)
        # 绘制三角形
        glDrawArraysInstanced(GL_TRIANGLES, 0, 3, copy_number)
        # 恢复禁止通道
        glDisableVertexAttribArray(0)
        glDisableVertexAttribArray(1)
        glDisableVertexAttribArray(2)
        # 交换缓冲区，提交渲染内容
        glfw.swap_buffers(window)

        # 窗口事件轮询
        glfw.poll_events()

    glfw.terminate()