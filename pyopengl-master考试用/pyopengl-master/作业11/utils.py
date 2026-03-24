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

def get_points_list(*args):
    """根据给定的点序列得到Points列表      
    Returns:
        _type_: 类列表
    """
    if len(args) == 0:
        raise ValueError("至少需要一个点")
    return [Point(*arg) for arg in args]

class Point(object):
    """点坐标类"""
    def __init__(self, x, y,z=0):
        self.x = (x)
        self.y = (y)
        self.z=  (z)
    def get_value(self):
        return (self.x,self.y,self.z)
    def __str__(self):
        return f"Point({self.x}, {self.y},{self.z})"
class HomoPoint(Point):
    """齐次点坐标类"""
    def __init__(self, x, y,z=0, w=1):
        super().__init__(x, y,z)
        self.w=w


class Color(object):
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

    def getPoints(self):
        return self.vertices

    def getPointsAsNPArray(self):
        """得到numpy形式的点坐标序列
           为了使用多边形分割函数
        Returns:
            _type_: _description_
        """
        result = []
        for point in self.vertices:
            result.append([point.x, point.y])
        return np.array(result)

    def getEdges(self):
        """得到边的列表

        Returns:
            _type_: _description_
        """
        edges = []
        for i in range(self.sides):
            edges.append((self.vertices[i], self.vertices[(i + 1) % self.sides]))
        return edges

    def getMaxX(self):
        # 得到最大的横坐标
        return max(self.vertices, key=lambda vertex: vertex.x).x

    def getMaxY(self):
        # 得到最大的纵坐标
        return max(self.vertices, key=lambda vertex: vertex.y).y

    def getMinX(self):
        # 得到最小的横坐标
        return min(self.vertices, key=lambda vertex: vertex.x).x

    def getMinY(self):
        # 得到最小的纵坐标
        return min(self.vertices, key=lambda vertex: vertex.y).y

    def get_bounding_box(self):
        """得到多边形的最小外接矩形

        Returns:
            _type_: _description_
        """
        x_coords = [vertex.x for vertex in self.vertices]
        y_coords = [vertex.y for vertex in self.vertices]
        return Polygon(
            [
                Point(min(x_coords), min(y_coords)),
                Point(max(x_coords), min(y_coords)),
                Point(max(x_coords), max(y_coords)),
                Point(min(x_coords), max(y_coords)),
            ]
        )

    # 根据横纵坐标序列生成多边形
    # 这是类方法，第一个参数必须是cls就是当前类的
    @classmethod
    def create_polygon_by_coords(cls, x_points, y_points,z_points=[]):
        if len(x_points) != len(y_points):
            raise ValueError("x和y的坐标数量不一致")
        p = []
        for x, y in zip(x_points, y_points):
            p.append(Point(x, y))
        return cls(p)
    @classmethod
    def create_polygon_by_list(cls, pointsList):
        if len(pointsList)==0:
            raise ValueError("cannot create polygon by empty list")
        p = []
        for x, y ,z in pointsList:
            p.append(Point(x, y,z))
        return cls(p)
class MyTriangle(Polygon):
    """三角形类    

    Args:
        Polygon (_type_): _description_

    Returns:
        _type_: _description_
    """
    def __init__(self, x1, y1, x2, y2, x3, y3):
        super().__init__(
            [
                Point(x1, y1),
                Point(x2, y2),
                Point(x3, y3),
            ]
        )
    
class MyRect(Polygon):
    """四边形类，继承至Polygon
    主要想用在图像信息存储上

    Args:
        Polygon (_type_): _description_
    """

    def __init__(self, x, y, width, height):
        super().__init__(
            [
                Point(x, y),
                Point(x + width, y),
                Point(x + width, y + height),
                Point(x, y + height),
            ]
        )
        self.left_bottom= Point(x,y)
        self.width = width
        self.height = height
    def get_shape(self):
        """得到正方形的高和宽，得到的与numpy类似，都是先高后宽

        Returns:
            _type_: _description_
        """
        return self.height,self.width
    def get_left_bottom(self):
        """得到左下角坐标

        Returns:
            _type_: _description_
        """
        return self.left_bottom

    def get_right_top(self):
        """得到右上角坐标

        Returns:
            _type_: _description_
        """
        return Point(self.left_bottom.x + self.width, self.left_bottom.y + self.height)

    def get_center(self):
        """得到中心点坐标

        Returns:
            _type_: _description_
        """
        return Point(self.x + self.width / 2, self.y + self.height / 2)

    def get_area(self):
        return self.width * self.height
    def __str__(self):
        return f"Rectangle: left_bottom={self.left_bottom}, width={self.width}, height={self.height}"


if __name__ == "__main__":
    # p = Point(100, 10)
    # print(p)
    p1=(10,11,4)
    p2=(12,13,4)
    l=get_points_list(p1,p2)
    for p in l:
        print(p)
   