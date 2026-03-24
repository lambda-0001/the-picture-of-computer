# 这个文件由Qt Designer生成，实际项目中需要先设计UI再转换
# 这里提供简化版本，实际开发时使用pyuic5转换
from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1000, 800)

        # 创建中心部件和布局
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName("horizontalLayout")

        # 左侧面板 - 绘图工具
        self.left_panel = QtWidgets.QWidget(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(1)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.left_panel.sizePolicy().hasHeightForWidth())
        self.left_panel.setSizePolicy(sizePolicy)
        self.left_panel.setMinimumSize(QtCore.QSize(200, 0))
        self.left_panel.setObjectName("left_panel")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.left_panel)
        self.verticalLayout_2.setObjectName("verticalLayout_2")

        # 工具组
        self.group_tools = QtWidgets.QGroupBox(self.left_panel)
        self.group_tools.setTitle("绘图工具")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.group_tools)
        self.verticalLayout_3.setObjectName("verticalLayout_3")

        # 工具按钮
        self.actionLine = QtWidgets.QAction(MainWindow)
        self.actionLine.setCheckable(True)
        self.actionLine.setText("直线")

        self.actionCircle = QtWidgets.QAction(MainWindow)
        self.actionCircle.setCheckable(True)
        self.actionCircle.setText("圆")

        self.actionEllipse = QtWidgets.QAction(MainWindow)
        self.actionEllipse.setCheckable(True)
        self.actionEllipse.setText("椭圆")

        self.actionPolygon = QtWidgets.QAction(MainWindow)
        self.actionPolygon.setCheckable(True)
        self.actionPolygon.setText("多边形")

        self.action3D = QtWidgets.QAction(MainWindow)
        self.action3D.setText("3D彩色长方体")

        # 工具按钮添加到工具栏
        self.toolBar = QtWidgets.QToolBar(self.group_tools)
        self.toolBar.setToolButtonStyle(QtCore.Qt.ToolButtonTextUnderIcon)
        self.toolBar.addAction(self.actionLine)
        self.toolBar.addAction(self.actionCircle)
        self.toolBar.addAction(self.actionEllipse)
        self.toolBar.addAction(self.actionPolygon)
        self.toolBar.addAction(self.action3D)

        self.verticalLayout_3.addWidget(self.toolBar)
        self.verticalLayout_2.addWidget(self.group_tools)

        # 变换组
        self.group_transform = QtWidgets.QGroupBox(self.left_panel)
        self.group_transform.setTitle("图形变换")
        self.verticalLayout_4 = QtWidgets.QVBoxLayout(self.group_transform)
        self.verticalLayout_4.setObjectName("verticalLayout_4")

        # 变换类型单选按钮
        self.radio_translate = QtWidgets.QRadioButton(self.group_transform)
        self.radio_translate.setText("平移")
        self.radio_translate.setChecked(True)
        self.verticalLayout_4.addWidget(self.radio_translate)

        self.radio_rotate = QtWidgets.QRadioButton(self.group_transform)
        self.radio_rotate.setText("旋转")
        self.verticalLayout_4.addWidget(self.radio_rotate)

        self.radio_scale = QtWidgets.QRadioButton(self.group_transform)
        self.radio_scale.setText("缩放")
        self.verticalLayout_4.addWidget(self.radio_scale)

        # 平移参数
        self.form_translate = QtWidgets.QFormLayout()
        self.spin_translate_x = QtWidgets.QSpinBox(self.group_transform)
        self.spin_translate_x.setRange(-500, 500)
        self.spin_translate_y = QtWidgets.QSpinBox(self.group_transform)
        self.spin_translate_y.setRange(-500, 500)
        self.form_translate.addRow("X偏移:", self.spin_translate_x)
        self.form_translate.addRow("Y偏移:", self.spin_translate_y)
        self.verticalLayout_4.addLayout(self.form_translate)

        # 旋转参数
        self.form_rotate = QtWidgets.QFormLayout()
        self.spin_rotate = QtWidgets.QSpinBox(self.group_transform)
        self.spin_rotate.setRange(0, 360)
        self.spin_rotate.setSuffix("°")
        self.form_rotate.addRow("旋转角度:", self.spin_rotate)
        self.verticalLayout_4.addLayout(self.form_rotate)

        # 缩放参数
        self.form_scale = QtWidgets.QFormLayout()
        self.spin_scale = QtWidgets.QSpinBox(self.group_transform)
        self.spin_scale.setRange(10, 500)
        self.spin_scale.setValue(100)
        self.spin_scale.setSuffix("%")
        self.form_scale.addRow("缩放比例:", self.spin_scale)
        self.verticalLayout_4.addLayout(self.form_scale)

        # 应用变换按钮
        self.btn_apply_transform = QtWidgets.QPushButton(self.group_transform)
        self.btn_apply_transform.setText("应用变换")
        self.verticalLayout_4.addWidget(self.btn_apply_transform)

        # 清除按钮
        self.btn_clear = QtWidgets.QPushButton(self.group_transform)
        self.btn_clear.setText("清除画布")
        self.verticalLayout_4.addWidget(self.btn_clear)

        self.verticalLayout_2.addWidget(self.group_transform)
        self.verticalLayout_2.addStretch()

        self.horizontalLayout.addWidget(self.left_panel)

        # 绘图区域
        self.drawing_area = QtWidgets.QWidget(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(4)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.drawing_area.sizePolicy().hasHeightForWidth())
        self.drawing_area.setSizePolicy(sizePolicy)
        self.drawing_area.setMinimumSize(QtCore.QSize(400, 400))
        self.drawing_area.setStyleSheet("background-color: white;")
        self.drawing_area.setObjectName("drawing_area")
        self.horizontalLayout.addWidget(self.drawing_area)

        MainWindow.setCentralWidget(self.centralwidget)

        # 菜单栏
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1000, 22))
        self.menubar.setObjectName("menubar")

        # 文件菜单
        self.menu_file = QtWidgets.QMenu(self.menubar)
        self.menu_file.setTitle("文件")

        # 绘图菜单
        self.menu_draw = QtWidgets.QMenu(self.menubar)
        self.menu_draw.setTitle("绘图")

        MainWindow.setMenuBar(self.menubar)

        # 状态栏
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        # 添加菜单项
        self.actionNew = QtWidgets.QAction(MainWindow)
        self.actionNew.setText("新建")

        self.actionSave = QtWidgets.QAction(MainWindow)
        self.actionSave.setText("保存")

        self.actionExit = QtWidgets.QAction(MainWindow)
        self.actionExit.setText("退出")

        self.menu_file.addAction(self.actionNew)
        self.menu_file.addAction(self.actionSave)
        self.menu_file.addSeparator()
        self.menu_file.addAction(self.actionExit)

        self.menu_draw.addAction(self.actionLine)
        self.menu_draw.addAction(self.actionCircle)
        self.menu_draw.addAction(self.actionEllipse)
        self.menu_draw.addAction(self.actionPolygon)
        self.menu_draw.addSeparator()
        self.menu_draw.addAction(self.action3D)

        self.menubar.addAction(self.menu_file.menuAction())
        self.menubar.addAction(self.menu_draw.menuAction())

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "计算机图形学项目"))