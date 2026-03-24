from PyQt5.QtCore import QPoint
import math


def translate(point, tx, ty):
    """平移变换"""
    return QPoint(point.x() + tx, point.y() + ty)


def rotate(point, center, angle):
    """旋转变换"""
    # 转换为弧度
    rad = math.radians(angle)

    # 平移至原点
    x = point.x() - center.x()
    y = point.y() - center.y()

    # 旋转
    new_x = x * math.cos(rad) - y * math.sin(rad)
    new_y = x * math.sin(rad) + y * math.cos(rad)

    # 平移回原位置
    return QPoint(int(new_x + center.x()), int(new_y + center.y()))


def scale(point, center, scale_factor):
    """缩放变换"""
    # 平移至原点
    x = point.x() - center.x()
    y = point.y() - center.y()

    # 缩放
    new_x = x * scale_factor
    new_y = y * scale_factor

    # 平移回原位置
    return QPoint(int(new_x + center.x()), int(new_y + center.y()))