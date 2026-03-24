import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import numpy as np

# 初始化控制点
control_points1 = [
    [-1.5, 0.0, 0.0],
    [-0.5, 1.5, 0.0],
    [0.5, 1.5, 0.0],
    [1.5, 0.0, 0.0]
]

control_points2 = [
    [-1.5, -1.0, 0.0],
    [-0.5, 0.5, 0.0],
    [0.5, 0.5, 0.0],
    [1.5, -1.0, 0.0]
]

selected_point = None


def bezier_curve(points, num_segments=100):
    curve = []
    for i in range(num_segments + 1):
        t = i / num_segments
        # 三次贝塞尔曲线公式
        x = (1 - t) ** 3 * points[0][0] + 3 * (1 - t) ** 2 * t * points[1][0] + 3 * (1 - t) * t ** 2 * points[2][
            0] + t ** 3 * points[3][0]
        y = (1 - t) ** 3 * points[0][1] + 3 * (1 - t) ** 2 * t * points[1][1] + 3 * (1 - t) * t ** 2 * points[2][
            1] + t ** 3 * points[3][1]
        z = (1 - t) ** 3 * points[0][2] + 3 * (1 - t) ** 2 * t * points[1][2] + 3 * (1 - t) * t ** 2 * points[2][
            2] + t ** 3 * points[3][2]
        curve.append([x, y, z])
    return curve


def draw_curve(curve):
    glBegin(GL_LINE_STRIP)
    for point in curve:
        glVertex3fv(point)
    glEnd()


def draw_control_points(points, color=(1.0, 1.0, 1.0)):
    glColor3fv(color)
    glPointSize(10.0)
    glBegin(GL_POINTS)
    for point in points:
        glVertex3fv(point)
    glEnd()

    glColor3fv(color)
    glBegin(GL_LINE_STRIP)
    for point in points:
        glVertex3fv(point)
    glEnd()


def find_nearest_point(mouse_x, mouse_y, points):
    viewport = glGetIntegerv(GL_VIEWPORT)
    modelview = glGetDoublev(GL_MODELVIEW_MATRIX)
    projection = glGetDoublev(GL_PROJECTION_MATRIX)

    nearest_point = None
    min_distance = float('inf')

    for i, point in enumerate(points):
        # 将3D点转换为屏幕坐标
        win_x, win_y, win_z = gluProject(point[0], point[1], point[2],
                                         modelview, projection, viewport)

        # 计算鼠标位置与控制点的距离
        distance = ((mouse_x - win_x) ** 2 + (viewport[3] - mouse_y - win_y) ** 2) ** 0.5

        if distance < 20 and distance < min_distance:  # 20像素的阈值
            min_distance = distance
            nearest_point = i

    return nearest_point


def main():
    global selected_point, control_points1, control_points2

    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("交互式三次贝塞尔曲线绘制")

    gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)
    glTranslatef(0.0, 0.0, -5.0)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # 左键
                    mouse_x, mouse_y = event.pos
                    # 检查是否点击了第一条曲线的控制点
                    point_idx = find_nearest_point(mouse_x, mouse_y, control_points1)
                    if point_idx is not None:
                        selected_point = (1, point_idx)
                    else:
                        # 检查是否点击了第二条曲线的控制点
                        point_idx = find_nearest_point(mouse_x, mouse_y, control_points2)
                        if point_idx is not None:
                            selected_point = (2, point_idx)

            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:  # 左键释放
                    selected_point = None

            elif event.type == pygame.MOUSEMOTION and selected_point is not None:
                mouse_x, mouse_y = event.pos
                viewport = glGetIntegerv(GL_VIEWPORT)
                modelview = glGetDoublev(GL_MODELVIEW_MATRIX)
                projection = glGetDoublev(GL_PROJECTION_MATRIX)

                # 获取当前深度值
                _, _, win_z = gluProject(0, 0, 0, modelview, projection, viewport)

                # 将屏幕坐标转换为3D坐标
                world_x, world_y, world_z = gluUnProject(mouse_x, viewport[3] - mouse_y, win_z,
                                                         modelview, projection, viewport)

                # 更新控制点位置
                if selected_point[0] == 1:
                    control_points1[selected_point[1]] = [world_x, world_y, 0.0]
                else:
                    control_points2[selected_point[1]] = [world_x, world_y, 0.0]

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # 绘制坐标轴
        glBegin(GL_LINES)
        glColor3f(1.0, 0.0, 0.0)  # X轴 - 红色
        glVertex3f(-2.0, 0.0, 0.0)
        glVertex3f(2.0, 0.0, 0.0)

        glColor3f(0.0, 1.0, 0.0)  # Y轴 - 绿色
        glVertex3f(0.0, -2.0, 0.0)
        glVertex3f(0.0, 2.0, 0.0)
        glEnd()

        # 绘制第一条贝塞尔曲线和控制点
        curve1 = bezier_curve(control_points1)
        glColor3f(0.0, 0.0, 1.0)  # 蓝色曲线
        draw_curve(curve1)
        draw_control_points(control_points1, (0.0, 1.0, 1.0))  # 青色控制点

        # 绘制第二条贝塞尔曲线和控制点
        curve2 = bezier_curve(control_points2)
        glColor3f(1.0, 0.0, 1.0)  # 紫色曲线
        draw_curve(curve2)
        draw_control_points(control_points2, (1.0, 1.0, 0.0))  # 黄色控制点

        pygame.display.flip()
        pygame.time.wait(10)


if __name__ == "__main__":
    main()