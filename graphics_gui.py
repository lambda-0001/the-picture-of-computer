# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'graphics_gui.ui'
##
## Created by: Qt User Interface Compiler version 6.9.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractButton, QApplication, QDialog, QDialogButtonBox,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(526, 642)
        self.buttonBox = QDialogButtonBox(Dialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setGeometry(QRect(350, 610, 156, 24))
        self.buttonBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Ok)
        self.label = QLabel(Dialog)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(0, 50, 54, 16))
        self.label_3 = QLabel(Dialog)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(0, 90, 54, 16))
        self.label_4 = QLabel(Dialog)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(0, 140, 54, 16))
        self.lineEdit_x1 = QLineEdit(Dialog)
        self.lineEdit_x1.setObjectName(u"lineEdit_x1")
        self.lineEdit_x1.setGeometry(QRect(110, 10, 113, 40))
        self.lineEdit_y1 = QLineEdit(Dialog)
        self.lineEdit_y1.setObjectName(u"lineEdit_y1")
        self.lineEdit_y1.setGeometry(QRect(110, 50, 113, 40))
        self.lineEdit_x2 = QLineEdit(Dialog)
        self.lineEdit_x2.setObjectName(u"lineEdit_x2")
        self.lineEdit_x2.setGeometry(QRect(110, 90, 113, 40))
        self.lineEdit_y2 = QLineEdit(Dialog)
        self.lineEdit_y2.setObjectName(u"lineEdit_y2")
        self.lineEdit_y2.setGeometry(QRect(110, 140, 113, 40))
        self.horizontalLayoutWidget = QWidget(Dialog)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(0, 170, 351, 80))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.btn_drawLine = QPushButton(self.horizontalLayoutWidget)
        self.btn_drawLine.setObjectName(u"btn_drawLine")

        self.horizontalLayout.addWidget(self.btn_drawLine)

        self.btn_drawCircle = QPushButton(self.horizontalLayoutWidget)
        self.btn_drawCircle.setObjectName(u"btn_drawCircle")

        self.horizontalLayout.addWidget(self.btn_drawCircle)

        self.btn_clear = QPushButton(self.horizontalLayoutWidget)
        self.btn_clear.setObjectName(u"btn_clear")

        self.horizontalLayout.addWidget(self.btn_clear)

        self.widget_drawArea = QWidget(Dialog)
        self.widget_drawArea.setObjectName(u"widget_drawArea")
        self.widget_drawArea.setGeometry(QRect(60, 270, 400, 300))
        self.label_2 = QLabel(Dialog)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(0, 10, 54, 16))
        self.openGLWidget_3D = QWidget(Dialog)
        self.openGLWidget_3D.setObjectName(u"openGLWidget_3D")
        self.openGLWidget_3D.setGeometry(QRect(400, 110, 120, 80))
        self.btn_rotate = QPushButton(Dialog)
        self.btn_rotate.setObjectName(u"btn_rotate")
        self.btn_rotate.setGeometry(QRect(400, 50, 75, 41))

        self.retranslateUi(Dialog)
        self.buttonBox.accepted.connect(Dialog.accept)
        self.buttonBox.rejected.connect(Dialog.reject)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"\u76f4\u7ebf\u8d77\u70b9y", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"\u76f4\u7ebf\u7ec8\u70b9x", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"\u76f4\u7ebf\u7ec8\u70b9y", None))
        self.btn_drawLine.setText(QCoreApplication.translate("Dialog", u"\u7ed8\u5236\u76f4\u7ebf", None))
        self.btn_drawCircle.setText(QCoreApplication.translate("Dialog", u"\u7ed8\u5236\u5706", None))
        self.btn_clear.setText(QCoreApplication.translate("Dialog", u"\u6e05\u7a7a", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"\u76f4\u7ebf\u8d77\u70b9xl", None))
        self.btn_rotate.setText(QCoreApplication.translate("Dialog", u"\u65cb\u8f6c3D", None))
    # retranslateUi

