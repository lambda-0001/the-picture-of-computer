# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'myinputdlg.ui'
##
## Created by: Qt User Interface Compiler version 6.6.2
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
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QWidget)

class Ui_InputDlg(object):
    def setupUi(self, InputDlg):
        if not InputDlg.objectName():
            InputDlg.setObjectName(u"InputDlg")
        InputDlg.resize(400, 300)
        self.label = QLabel(InputDlg)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(110, 30, 211, 51))
        self.label.setWordWrap(True)
        self.label_2 = QLabel(InputDlg)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(60, 140, 131, 16))
        self.lineEdit = QLineEdit(InputDlg)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setGeometry(QRect(220, 140, 113, 21))
        self.ok_btn = QPushButton(InputDlg)
        self.ok_btn.setObjectName(u"ok_btn")
        self.ok_btn.setGeometry(QRect(70, 210, 75, 23))
        self.cancel_btn = QPushButton(InputDlg)
        self.cancel_btn.setObjectName(u"cancel_btn")
        self.cancel_btn.setGeometry(QRect(230, 210, 75, 23))

        self.retranslateUi(InputDlg)

        QMetaObject.connectSlotsByName(InputDlg)
    # setupUi

    def retranslateUi(self, InputDlg):
        InputDlg.setWindowTitle(QCoreApplication.translate("InputDlg", u"\u8f93\u5165\u5bf9\u8bdd\u6846", None))
        self.label.setText(QCoreApplication.translate("InputDlg", u"\u8fd9\u662f\u4e00\u4e2a\u8f93\u5165\u7a97\u53e3\uff0c\u4f60\u53ef\u4ee5\u8f93\u5165\u4efb\u610f\u4fe1\u606f\uff0c\u8fd9\u4e9b\u4fe1\u606f\u53ef\u4ee5\u4f20\u9012\u7ed9\u5176\u5b83\u5bf9\u8bdd\u6846", None))
        self.label_2.setText(QCoreApplication.translate("InputDlg", u"\u8f93\u5165\u7684\u4fe1\u606f\uff1a", None))
        self.ok_btn.setText(QCoreApplication.translate("InputDlg", u"\u786e\u8ba4", None))
        self.cancel_btn.setText(QCoreApplication.translate("InputDlg", u"\u53d6\u6d88", None))
    # retranslateUi

