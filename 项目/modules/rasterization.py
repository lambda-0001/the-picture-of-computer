# 光栅化算法实现
def BresenhamLine(x1, y1, x2, y2):
    """Bresenham直线算法"""
    points = []
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    steep = dy > dx

    if steep:
        x1, y1 = y1, x1
        x2, y2 = y2, x2
        dx, dy = dy, dx

    if x1 > x2:
        x1, x2 = x2, x1
        y1, y2 = y2, y1

    y_step = 1 if y1 < y2 else -1
    error = dx // 2
    y = y1

    for x in range(x1, x2 + 1):
        coord = (y, x) if steep else (x, y)
        points.append(coord)
        error -= dy
        if error < 0:
            y += y_step
            error += dx

    return points


def MidpointCircle(cx, cy, r):
    """中点圆算法"""
    points = []
    x = 0
    y = r
    d = 1 - r

    # 八分法生成圆上的点
    while x <= y:
        points.append((cx + x, cy + y))
        points.append((cx - x, cy + y))
        points.append((cx + x, cy - y))
        points.append((cx - x, cy - y))
        points.append((cx + y, cy + x))
        points.append((cx - y, cy + x))
        points.append((cx + y, cy - x))
        points.append((cx - y, cy - x))

        if d < 0:
            d += 2 * x + 3
        else:
            d += 2 * (x - y) + 5
            y -= 1
        x += 1

    return points


def MidpointEllipse(cx, cy, rx, ry):
    """中点椭圆算法"""
    points = []
    x = 0
    y = ry
    rx2 = rx * rx
    ry2 = ry * ry
    p = ry2 - rx2 * ry + rx2 / 4

    # 区域1
    while ry2 * x <= rx2 * y:
        points.append((cx + x, cy + y))
        points.append((cx - x, cy + y))
        points.append((cx + x, cy - y))
        points.append((cx - x, cy - y))

        if p < 0:
            p += 2 * ry2 * x + 3 * ry2
        else:
            p += 2 * ry2 * x - 2 * rx2 * y + 2 * rx2 + 3 * ry2
            y -= 1
        x += 1

    # 区域2
    p = ry2 * (x + 0.5) * (x + 0.5) + rx2 * (y - 1) * (y - 1) - rx2 * ry2
    while y >= 0:
        points.append((cx + x, cy + y))
        points.append((cx - x, cy + y))
        points.append((cx + x, cy - y))
        points.append((cx - x, cy - y))

        if p > 0:
            p += -2 * rx2 * y + 3 * rx2
        else:
            p += 2 * ry2 * x - 2 * rx2 * y + 2 * ry2 + 3 * rx2
            x += 1
        y -= 1

    return points


def scanline_fill(vertices):
    """扫描线多边形填充算法"""
    if len(vertices) < 3:
        return []

    # 找到多边形的Y范围
    min_y = min(v[1] for v in vertices)
    max_y = max(v[1] for v in vertices)

    # 创建边表
    edges = []
    for i in range(len(vertices)):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % len(vertices)]

        if y1 == y2:
            continue

        if y1 > y2:
            x1, x2 = x2, x1
            y1, y2 = y2, y1

        dx = (x2 - x1) / (y2 - y1)
        edges.append((y1, y2, x1, dx))

    # 按y_min排序
    edges.sort(key=lambda e: e[0])

    # 活动边表
    active_edges = []
    fill_points = []

    # 扫描线从最小Y到最大Y
    for y in range(min_y, max_y + 1):
        # 添加新边
        while edges and edges[0][0] == y:
            edge = edges.pop(0)
            active_edges.append([edge[1], edge[2], edge[3]])  # y_max, x, dx

        # 移除结束的边
        active_edges = [e for e in active_edges if e[0] > y]

        # 更新x值
        for e in active_edges:
            e[1] += e[2]

        # 按x值排序
        active_edges.sort(key=lambda e: e[1])

        # 填充扫描线
        for i in range(0, len(active_edges), 2):
            if i + 1 < len(active_edges):
                x_start = int(active_edges[i][1])
                x_end = int(active_edges[i + 1][1])
                for x in range(x_start, x_end + 1):
                    fill_points.append((x, y))

    return fill_points