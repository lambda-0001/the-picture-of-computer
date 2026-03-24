import numpy as np
import math



def ear_clip_triangulation(poly):
    """将numpy类型的数组或List型数组表示的多边形分割成多个三角形
        输入的数组每个元素都是一个坐标对（横坐标，纵坐标）
    来自https://www.5axxw.com/questions/simple/1tbgyj
    调用方式如下：
    poly = np.array([(0, 0), (2, 0), (2, 2), (1, 3), (0, 2)])
    tri = ear_clip_triangulation(poly)
    print(tri)
        Args:
            poly (_type_): _description_

        Returns:
            _type_: _description_
    """
    tri = []
    n = len(poly)
    if n < 3:
        return []
    # 创建顶点数组
    vertices = np.zeros((n, 2))
    for i in range(n):
        vertices[i, :] = poly[i]
    # 建立边数组
    edges = np.zeros((n, 2))
    for i in range(n - 1):
        edges[i, :] = vertices[i + 1, :] - vertices[i, :]
    edges[n - 1, :] = vertices[0, :] - vertices[n - 1, :]
    # 建立法线向量数组
    normals = np.zeros((n, 2))
    for i in range(n):
        normals[i, :] = [-edges[i, 1], edges[i, 0]]
    # 确定顶点是否是“耳朵”
    ear = np.zeros(n, dtype=bool)
    for i in range(n):
        ear[i] = True
        for j in range(n):
            if j != i and j != (i + 1) % n:
                v = vertices[j, :] - vertices[i, :]
                if (
                    np.dot(normals[i, :], v) >= 0
                    and np.dot(normals[(i + 1) % n, :], v) <= 0
                ):
                    ear[i] = False
                    break
    # 利用“耳朵”分割三角形
    while n > 3:
        for i in range(n):
            if ear[i]:
                tri.append(
                    (vertices[(i + 1) % n, :], vertices[i, :], vertices[(i - 1) % n, :])
                )
                vertices = np.delete(vertices, i, 0)
                normals = np.delete(normals, i, 0)
                ear = np.delete(ear, i, 0)
                n = n - 1
                break
        # 更新“耳朵”列表
        for i in range(n):
            ear[i] = True
            for j in range(n):
                if j != i and j != (i + 1) % n:
                    v = vertices[j, :] - vertices[i, :]
                    if (
                        np.dot(normals[i, :], v) >= 0
                        and np.dot(normals[(i + 1) % n, :], v) <= 0
                    ):
                        ear[i] = False
                        break
    tri.append((vertices[2, :], vertices[1, :], vertices[0, :]))
    return tri


class Point:
    """点坐标类"""

    x = 0
    y = 0

    def __init__(self, x, y):
        self.x = int(x)
        self.y = int(y)

    def __str__(self):
        return f"({self.x}, {self.y})"


class Color:
    """颜色类

    Returns:
        _type_: _description_
    """
    R = 1
    G = 0
    B = 0

    def __init__(self, R=1, G=0, B=0):
        """构造函数，默认红色

        Args:
            R (int, optional): _description_. Defaults to 1.
            G (int, optional): _description_. Defaults to 0.
            B (int, optional): _description_. Defaults to 0.
        """
        self.R = R
        self.G = G
        self.B = B

    def __str__(self):
        return f"({self.R}, {self.G}, {self.B})"


class Polygon:
    """多边形类"""

    def __init__(self, vertices):
        """构造函数，每个顶点是Point数据类型

        Args:
            vertices (_type_): _description_
        """
        self.sides = len(vertices)
        self.vertices = vertices

    def area(self):
        """计算面积，AI自动生成

        Returns:
            _type_: _description_
        """
        theta = 2 * math.pi / self.sides
        side = math.sqrt(2 * (1 - math.cos(theta)))
        return side**2 * math.pi
    def getPoints(self):
        return self.vertices
    def getPointsAsNPArray(self):
        """得到numpy形式的点坐标序列
           为了使用多边形分割函数
        Returns:
            _type_: _description_
        """
        result=[]
        for point in self.vertices:
            result.append([point.x,point.y])
        return np.array(result)
            
    def perimeter(self):
        return self.sides * math.pi
