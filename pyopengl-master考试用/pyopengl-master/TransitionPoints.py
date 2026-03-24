import numpy as np
import math
""""
定义对于特定点的齐次坐标下变换
"""

def rotate_matrix(angle):
    """旋转矩阵,齐次坐标下

    Args:
        angle (_type_): _description_
    """
    radians=np.radians(angle)
    temp_matrix = np.float32(
        [
            [
                math.cos(radians),
                -math.sin(radians),
                0,
            ],
            [
                math.sin(radians),
                math.cos(radians),
                0,
            ],
            [0, 0, 1],
        ]
    )
    return temp_matrix
def scale_matrix(scale_x,scale_y):
    """得到缩放操作的齐次坐标下变换矩阵

    Args:
        scale_x (_type_): _description_
        scale_y (_type_): _description_
    """
    #得到齐次坐标下缩放矩阵
    temp_matrix = np.float32([[scale_x, 0, 0], [0, scale_y, 0],[0,0,1]])
    return temp_matrix
def translate_matrix(x_translate,y_translate):
    """平移变换下齐次矩阵

    Args:
        x_translate (_type_): _description_
        y_translate (_type_): _description_
    """
    temp_matrix = np.float32([[1, 0, x_translate], [0, 1, y_translate],[0,0,1]])
    return temp_matrix
def shear_matrix(shear_x,shear_y):
    """错切变换齐次矩阵

    Args:
        shear_x (_type_): _description_
        shear_y (_type_): _description_
    """
    temp_matrix = np.float32([[1, shear_x, 0], [shear_y, 1, 0],[0,0,1]])
    return temp_matrix
def reflection_matrix(x_reflect,y_reflect):
    """反射变换矩阵

    Args:
        x_reflect (_type_): _description_
        y_reflect (_type_): _description_
    """
    temp_matrix = np.float32([[1-2*x_reflect, 0, 0], [0, 1-2*y_reflect, 0],[0,0,1]])
    return temp_matrix
def map_pos(M,x,y):
    """对于位置x,y处的像素进行矩阵变换

    Args:
        M (_type_): _description_
        x (_type_): _description_
        y (_type_): _description_
    """
    p=np.float32([x,y,1])
    temp_p=np.dot(M,p)
    temp_p=temp_p/temp_p[2]
    return temp_p
def map_point(M,point):
    """对某个点进行矩阵运算

    Args:
        M (_type_): _description_
        point (_type_): Point类型
    """
    return map_pos(M,point.x,point.y)
def compostion_matrix(**args):
    """组合变换矩阵，按照参数顺序进行变换，第一个参数第一次变换
       scale=(scale_x,scale_y)#缩放系数
       reflection=(x,y)#x,y为1有效
       rotate=(x,y,angle)#传入位置角度
       translate=(x,y)
       shear=(shearx,sheary)#比例系数
    Args:
        **args (_type_): _description_
    """
    # 定义单位矩阵
    M=np.float32([[1,0,0],[0,1,0],[0,0,1]])
    for key,value in args.items():
        if key=='translate':
            temp_M=translate_matrix(value[0],value[1])
            M=np.dot(temp_M,M)
        elif key=='rotate':
            # 首先移动到原点，然后旋转，最后移动回去
            temp_M=translate_matrix(-value[0],-value[1])
            M=np.dot(temp_M,M)
            temp_M=rotate_matrix(value[2])
            M=np.dot(temp_M,M)
            temp_M=translate_matrix(value[0],value[1])
            M=np.dot(temp_M,M)
        elif key=='reflection':
            temp_M=reflection_matrix(value[0],value[1])
            M=np.dot(temp_M,M)
        elif key=='shear':
            temp_M=shear_matrix(value[0],value[1])
            M=np.dot(temp_M,M)
        elif key=='scale':
            temp_M=scale_matrix(value[0],value[1])
            M=np.dot(temp_M,M)
    return M
