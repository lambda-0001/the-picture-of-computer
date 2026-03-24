import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QFileDialog, QMessageBox
from PyQt5.QtCore import Qt, QPoint
from PyQt5.QtGui import QPainter, QColor, QPen, QImage, QPixmap
from ui_mainwindow import Ui_MainWindow
from modules.rasterization import BresenhamLine, MidpointCircle, MidpointEllipse, scanline_fill
from modules.transformations import translate, rotate, scale
from modules.opengl_widget import OpenGLWidget


class GraphicsWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # 初始化变量
        self.current_tool = "line"
        self.start_point = None
        self.end_point = None
        self.shapes = []
        self.selected_shape = None
        self.transform_mode = "translate"
        self.transform_x = 0
        self.transform_y = 0
        self.transform_angle = 0
        self.transform_scale = 1.0

        # 设置绘图区域
        self.drawing_area.setMouseTracking(True)
        self.drawing_area.mousePressEvent = self.mouse_press
        self.drawing_area.mouseMoveEvent = self.mouse_move
        self.drawing_area.mouseReleaseEvent = self.mouse_release
        self.drawing_area.paintEvent = self.paint_event

        # 连接信号槽
        self.actionNew.triggered.connect(self.new_document)
        self.actionSave.triggered.connect(self.save_image)
        self.actionExit.triggered.connect(self.close)
        self.actionLine.toggled.connect(lambda: self.set_tool("line"))
        self.actionCircle.toggled.connect(lambda: self.set_tool("circle"))
        self.actionEllipse.toggled.connect(lambda: self.set_tool("ellipse"))
        self.actionPolygon.toggled.connect(lambda: self.set_tool("polygon"))
        self.action3D.triggered.connect(self.show_3d_view)
        self.btn_apply_transform.clicked.connect(self.apply_transformation)
        self.btn_clear.clicked.connect(self.clear_canvas)

        # 初始化变换参数
        self.spin_translate_x.valueChanged.connect(self.update_transform_params)
        self.spin_translate_y.valueChanged.connect(self.update_transform_params)
        self.spin_rotate.valueChanged.connect(self.update_transform_params)
        self.spin_scale.valueChanged.connect(self.update_transform_params)
        self.radio_translate.toggled.connect(self.update_transform_mode)
        self.radio_rotate.toggled.connect(self.update_transform_mode)
        self.radio_scale.toggled.connect(self.update_transform_mode)

        # 设置初始状态
        self.actionLine.setChecked(True)
        self.update_transform_params()

    def set_tool(self, tool):
        self.current_tool = tool
        self.statusbar.showMessage(f"当前工具: {tool.capitalize()}")

    def mouse_press(self, event):
        if event.button() == Qt.LeftButton:
            self.start_point = event.pos()
            self.end_point = event.pos()
            self.drawing_area.update()

    def mouse_move(self, event):
        if self.start_point and event.buttons() & Qt.LeftButton:
            self.end_point = event.pos()
            self.drawing_area.update()

    def mouse_release(self, event):
        if event.button() == Qt.LeftButton:
            if self.current_tool == "line":
                self.shapes.append({
                    'type': 'line',
                    'start': self.start_point,
                    'end': self.end_point,
                    'color': QColor(0, 0, 255)
                })
            elif self.current_tool == "circle":
                radius = int(((self.end_point.x() - self.start_point.x()) ** 2 +
                              (self.end_point.y() - self.start_point.y()) ** 2) ** 0.5)
                self.shapes.append({
                    'type': 'circle',
                    'center': self.start_point,
                    'radius': radius,
                    'color': QColor(255, 0, 0)
                })
            elif self.current_tool == "ellipse":
                rx = abs(self.end_point.x() - self.start_point.x())
                ry = abs(self.end_point.y() - self.start_point.y())
                self.shapes.append({
                    'type': 'ellipse',
                    'center': self.start_point,
                    'rx': rx,
                    'ry': ry,
                    'color': QColor(0, 255, 0)
                })
            elif self.current_tool == "polygon":
                if not hasattr(self, 'polygon_points'):
                    self.polygon_points = [self.start_point]
                else:
                    self.polygon_points.append(self.start_point)

                if event.modifiers() & Qt.ShiftModifier:
                    self.shapes.append({
                        'type': 'polygon',
                        'points': self.polygon_points.copy(),
                        'color': QColor(255, 165, 0)
                    })
                    del self.polygon_points
                    self.statusbar.showMessage("多边形绘制完成")
                else:
                    self.statusbar.showMessage(f"多边形已添加{len(self.polygon_points)}个点，按Shift结束绘制")

            self.start_point = None
            self.end_point = None
            self.drawing_area.update()

    def paint_event(self, event):
        painter = QPainter(self.drawing_area)
        painter.fillRect(self.drawing_area.rect(), Qt.white)

        # 绘制所有已保存的形状
        for shape in self.shapes:
            painter.setPen(QPen(shape['color'], 1))
            if shape['type'] == 'line':
                points = BresenhamLine(
                    shape['start'].x(), shape['start'].y(),
                    shape['end'].x(), shape['end'].y()
                )
                for x, y in points:
                    painter.drawPoint(x, y)
            elif shape['type'] == 'circle':
                points = MidpointCircle(
                    shape['center'].x(), shape['center'].y(),
                    shape['radius']
                )
                for x, y in points:
                    painter.drawPoint(x, y)
            elif shape['type'] == 'ellipse':
                points = MidpointEllipse(
                    shape['center'].x(), shape['center'].y(),
                    shape['rx'], shape['ry']
                )
                for x, y in points:
                    painter.drawPoint(x, y)
            elif shape['type'] == 'polygon':
                # 绘制多边形边界
                points = shape['points']
                for i in range(len(points)):
                    start = points[i]
                    end = points[(i + 1) % len(points)]
                    line_points = BresenhamLine(start.x(), start.y(), end.x(), end.y())
                    for x, y in line_points:
                        painter.drawPoint(x, y)

                # 填充多边形
                fill_points = scanline_fill([(p.x(), p.y()) for p in points])
                for x, y in fill_points:
                    painter.drawPoint(x, y)

        # 绘制当前正在绘制的形状
        if self.start_point and self.end_point:
            painter.setPen(QPen(Qt.blue, 1, Qt.DashLine))
            if self.current_tool == "line":
                painter.drawLine(self.start_point, self.end_point)
            elif self.current_tool == "circle":
                radius = int(((self.end_point.x() - self.start_point.x()) ** 2 +
                              (self.end_point.y() - self.start_point.y()) ** 2) ** 0.5)
                painter.drawEllipse(self.start_point, radius, radius)
            elif self.current_tool == "ellipse":
                rx = abs(self.end_point.x() - self.start_point.x())
                ry = abs(self.end_point.y() - self.start_point.y())
                painter.drawEllipse(self.start_point, rx, ry)
            elif self.current_tool == "polygon" and hasattr(self, 'polygon_points'):
                for i in range(len(self.polygon_points)):
                    painter.drawLine(self.polygon_points[i], self.start_point)

    def new_document(self):
        self.shapes = []
        self.drawing_area.update()

    def save_image(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self, "保存图像", "", "PNG图像 (*.png);;JPEG图像 (*.jpg *.jpeg)"
        )
        if file_path:
            image = QImage(self.drawing_area.size(), QImage.Format_ARGB32)
            image.fill(Qt.white)
            painter = QPainter(image)
            self.drawing_area.render(painter)
            painter.end()
            image.save(file_path)

    def update_transform_mode(self):
        if self.radio_translate.isChecked():
            self.transform_mode = "translate"
        elif self.radio_rotate.isChecked():
            self.transform_mode = "rotate"
        elif self.radio_scale.isChecked():
            self.transform_mode = "scale"

    def update_transform_params(self):
        self.transform_x = self.spin_translate_x.value()
        self.transform_y = self.spin_translate_y.value()
        self.transform_angle = self.spin_rotate.value()
        self.transform_scale = self.spin_scale.value() / 100.0

    def apply_transformation(self):
        if not self.shapes:
            QMessageBox.warning(self, "警告", "没有可变换的图形")d
            return

        # 应用变换到所有图形
        for shape in self.shapes:
            if self.transform_mode == "translate":
                if shape['type'] == 'line':
                    shape['start'] = translate(shape['start'], self.transform_x, self.transform_y)
                    shape['end'] = translate(shape['end'], self.transform_x, self.transform_y)
                elif shape['type'] == 'circle':
                    shape['center'] = translate(shape['center'], self.transform_x, self.transform_y)
                elif shape['type'] == 'ellipse':
                    shape['center'] = translate(shape['center'], self.transform_x, self.transform_y)
                elif shape['type'] == 'polygon':
                    shape['points'] = [translate(p, self.transform_x, self.transform_y) for p in shape['points']]

            elif self.transform_mode == "rotate":
                center_x = self.drawing_area.width() // 2
                center_y = self.drawing_area.height() // 2
                center = QPoint(center_x, center_y)

                if shape['type'] == 'line':
                    shape['start'] = rotate(shape['start'], center, self.transform_angle)
                    shape['end'] = rotate(shape['end'], center, self.transform_angle)
                elif shape['type'] == 'circle':
                    shape['center'] = rotate(shape['center'], center, self.transform_angle)
                elif shape['type'] == 'ellipse':
                    shape['center'] = rotate(shape['center'], center, self.transform_angle)
                elif shape['type'] == 'polygon':
                    shape['points'] = [rotate(p, center, self.transform_angle) for p in shape['points']]

            elif self.transform_mode == "scale":
                center_x = self.drawing_area.width() // 2
                center_y = self.drawing_area.height() // 2
                center = QPoint(center_x, center_y)

                if shape['type'] == 'line':
                    shape['start'] = scale(shape['start'], center, self.transform_scale)
                    shape['end'] = scale(shape['end'], center, self.transform_scale)
                elif shape['type'] == 'circle':
                    shape['center'] = scale(shape['center'], center, self.transform_scale)
                    shape['radius'] = int(shape['radius'] * self.transform_scale)
                elif shape['type'] == 'ellipse':
                    shape['center'] = scale(shape['center'], center, self.transform_scale)
                    shape['rx'] = int(shape['rx'] * self.transform_scale)
                    shape['ry'] = int(shape['ry'] * self.transform_scale)
                elif shape['type'] == 'polygon':
                    shape['points'] = [scale(p, center, self.transform_scale) for p in shape['points']]

        self.drawing_area.update()

    def clear_canvas(self):
        self.shapes = []
        if hasattr(self, 'polygon_points'):
            del self.polygon_points
        self.drawing_area.update()

    def show_3d_view(self):
        try:
            # 创建并显示3D视图窗口
            self.teapot_window = OpenGLWidget()
            self.teapot_window.setWindowTitle("3D 彩色长方体")
            self.teapot_window.setGeometry(100, 100, 800, 600)
            self.teapot_window.show()
        except Exception as e:
            QMessageBox.critical(self, "错误", f"显示3D视图时发生错误: {str(e)}")
            print(f"OpenGL错误: {str(e)}")


if __name__ == "__main__":
    # 设置OpenGL上下文版本 (如果需要)
    # from PyQt5.QtGui import QSurfaceFormat
    # format = QSurfaceFormat()
    # format.setVersion(3, 3)
    # format.setProfile(QSurfaceFormat.CoreProfile)
    # QSurfaceFormat.setDefaultFormat(format)

    app = QApplication(sys.argv)
    window = GraphicsWindow()
    window.show()
    sys.exit(app.exec_())