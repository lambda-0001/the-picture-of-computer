# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainwindow.ui'
##
## Created by: Qt User Interface Compiler version 6.6.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.actionOpenFileDlg = QAction(MainWindow)
        self.actionOpenFileDlg.setObjectName(u"actionOpenFileDlg")
        self.actionOpenSaveDlg = QAction(MainWindow)
        self.actionOpenSaveDlg.setObjectName(u"actionOpenSaveDlg")
        self.actionOpenSelfDlg = QAction(MainWindow)
        self.actionOpenSelfDlg.setObjectName(u"actionOpenSelfDlg")
        self.actionExit = QAction(MainWindow)
        self.actionExit.setObjectName(u"actionExit")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 21))
        self.menu = QMenu(self.menubar)
        self.menu.setObjectName(u"menu")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menu.menuAction())
        self.menu.addAction(self.actionOpenFileDlg)
        self.menu.addAction(self.actionOpenSaveDlg)
        self.menu.addSeparator()
        self.menu.addAction(self.actionOpenSelfDlg)
        self.menu.addAction(self.actionExit)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u7a0b\u5e8f\u4e3b\u4f53\u7a97\u53e3", None))
        self.actionOpenFileDlg.setText(QCoreApplication.translate("MainWindow", u"\u6253\u5f00\u6587\u4ef6\u5bf9\u8bdd\u6846", None))
        self.actionOpenSaveDlg.setText(QCoreApplication.translate("MainWindow", u"\u4fdd\u5b58\u6587\u4ef6\u5bf9\u8bdd\u6846", None))
        self.actionOpenSelfDlg.setText(QCoreApplication.translate("MainWindow", u"\u6253\u5f00\u81ea\u5b9a\u4e49\u5bf9\u8bdd\u6846", None))
        self.actionExit.setText(QCoreApplication.translate("MainWindow", u"\u9000\u51fa", None))
        self.menu.setTitle(QCoreApplication.translate("MainWindow", u"\u6587\u4ef6", None))
    # retranslateUi

