import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QDialog, QGridLayout
from graphics_gui import Ui_Dialog  # 确保 UI 文件已正确生成
from draw_widget import DrawWidget
from opengl_widget import QtOpenGLWidget


class GraphicsDialog(QDialog, Ui_Dialog):
    def __init__(self):
        super().__init__()
        print("初始化窗口...")
        self.setupUi(self)
        print("界面加载完成")

        # 确保有布局（若 UI 文件未设置布局）
        if not self.layout():
            main_layout = QGridLayout(self)
            self.setLayout(main_layout)

        # 先显示窗口，确保窗口句柄有效
        self.show()

        # 延迟创建 OpenGL 部件（在窗口显示后）
        self.createOpenGLWidget()

        # 绑定按钮事件
        self.btn_drawLine.clicked.connect(self.drawLine)
        self.btn_drawCircle.clicked.connect(self.drawCircle)
        self.btn_clear.clicked.connect(self.clearCanvas)
        self.btn_rotate.clicked.connect(self.rotateOpenGL)

        # 设置窗口标题
        self.setWindowTitle("计算机图形学演示")

    def createOpenGLWidget(self):
        """在窗口显示后创建 OpenGL 部件，确保上下文有效"""
        # 替换默认 QWidget 为自定义 DrawWidget
        self.draw_widget = DrawWidget(self)
        pos = self.widget_drawArea.pos()
        size = self.widget_drawArea.size()
        self.widget_drawArea.setParent(None)
        self.layout().addWidget(self.draw_widget, 2, 0, 1, 4)
        self.draw_widget.setGeometry(pos.x(), pos.y(), size.width(), size.height())

        # 替换默认 OpenGLWidget 为自定义 QtOpenGLWidget
        self.opengl_widget = QtOpenGLWidget(self)
        pos = self.openGLWidget_3D.pos()
        size = self.openGLWidget_3D.size()
        self.openGLWidget_3D.setParent(None)
        self.layout().addWidget(self.opengl_widget, 3, 0, 1, 4)
        self.opengl_widget.setGeometry(pos.x(), pos.y(), size.width(), size.height())

    def drawLine(self):
        try:
            x1 = int(self.lineEdit_x1.text())
            y1 = int(self.lineEdit_y1.text())
            x2 = int(self.lineEdit_x2.text())
            y2 = int(self.lineEdit_y2.text())
            self.draw_widget.addLine(x1, y1, x2, y2)
            print(f"绘制直线: ({x1}, {y1}) -> ({x2}, {y2})")
        except ValueError as e:
            print(f"输入错误: {e}. 请输入有效整数坐标！")

    def drawCircle(self):
        try:
            cx = int(self.lineEdit_cx.text())
            cy = int(self.lineEdit_cy.text())
            r = int(self.lineEdit_r.text())
            self.draw_widget.addCircle(cx, cy, r)
            print(f"绘制圆: 圆心({cx}, {cy}), 半径{r}")
        except ValueError as e:
            print(f"输入错误: {e}. 请输入有效整数参数！")

    def clearCanvas(self):
        self.draw_widget.clear()
        print("画布已清除")

    def rotateOpenGL(self):
        self.opengl_widget.rotateScene()
        print("3D 场景已旋转")


if __name__ == "__main__":
    print("启动应用程序...")
    app = QApplication(sys.argv)

    # 设置高 DPI 支持（可选）
    app.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    dialog = GraphicsDialog()
    dialog.resize(800, 600)  # 设置初始窗口大小
    # dialog.show()  # 已在 __init__ 中调用

    print("应用程序已启动")
    sys.exit(app.exec())