# -*- coding: utf-8 -*-

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
                            QMetaObject, QObject, QPoint, QRect,
                            QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
                           QFont, QFontDatabase, QGradient, QIcon,
                           QImage, QKeySequence, QLinearGradient, QPainter,
                           QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QLineEdit,
                               QPushButton, QSizePolicy, QWidget, QMessageBox)
from SQLiteControl.UserTable import UserDAO


class LoginRegisterDlg(QDialog):
    def __init__(self, parent=None):
        super(LoginRegisterDlg, self).__init__(parent)
        self.setupUi(self)
        self.user_dao = UserDAO()
        self.bind_event()

    def setupUi(self, LoginRegisterDlg):
        if not LoginRegisterDlg.objectName():
            LoginRegisterDlg.setObjectName(u"LoginRegisterDlg")
        LoginRegisterDlg.resize(400, 300)
        self.label = QLabel(LoginRegisterDlg)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(110, 30, 211, 51))
        self.label.setWordWrap(True)
        self.label_2 = QLabel(LoginRegisterDlg)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(60, 100, 131, 16))
        self.label_3 = QLabel(LoginRegisterDlg)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(60, 140, 131, 16))
        self.username_lineEdit = QLineEdit(LoginRegisterDlg)
        self.username_lineEdit.setObjectName(u"username_lineEdit")
        self.username_lineEdit.setGeometry(QRect(220, 100, 113, 21))
        self.password_lineEdit = QLineEdit(LoginRegisterDlg)
        self.password_lineEdit.setObjectName(u"password_lineEdit")
        self.password_lineEdit.setGeometry(QRect(220, 140, 113, 21))
        self.login_btn = QPushButton(LoginRegisterDlg)
        self.login_btn.setObjectName(u"login_btn")
        self.login_btn.setGeometry(QRect(70, 210, 75, 23))
        self.register_btn = QPushButton(LoginRegisterDlg)
        self.register_btn.setObjectName(u"register_btn")
        self.register_btn.setGeometry(QRect(230, 210, 75, 23))

        self.retranslateUi(LoginRegisterDlg)

        QMetaObject.connectSlotsByName(LoginRegisterDlg)

    def retranslateUi(self, LoginRegisterDlg):
        LoginRegisterDlg.setWindowTitle(QCoreApplication.translate("LoginRegisterDlg", u"登录/注册对话框", None))
        self.label.setText(QCoreApplication.translate("LoginRegisterDlg", u"请输入学号和密码进行登录或注册", None))
        self.label_2.setText(QCoreApplication.translate("LoginRegisterDlg", u"学号：", None))
        self.label_3.setText(QCoreApplication.translate("LoginRegisterDlg", u"密码：", None))
        self.login_btn.setText(QCoreApplication.translate("LoginRegisterDlg", u"登录", None))
        self.register_btn.setText(QCoreApplication.translate("LoginRegisterDlg", u"注册", None))

    def bind_event(self):
        self.login_btn.clicked.connect(self.on_login_btn_clicked)
        self.register_btn.clicked.connect(self.on_register_btn_clicked)

    def on_login_btn_clicked(self):
        username = self.username_lineEdit.text()
        password = self.password_lineEdit.text()
        user = self.user_dao.verify_password(username, password)
        if user:
            QMessageBox.information(self, "登录成功", f"欢迎，{user.username}")
            self.accept()
        else:
            QMessageBox.warning(self, "登录失败", "学号或密码错误")

    def on_register_btn_clicked(self):
        username = self.username_lineEdit.text()
        password = self.password_lineEdit.text()
        if not username or not password:
            QMessageBox.warning(self, "注册失败", "学号和密码不能为空")
            return
        try:
            self.user_dao.add_user(username, password, f"{username}@example.com")
            QMessageBox.information(self, "注册成功", "注册成功，请登录")
        except Exception as e:
            QMessageBox.warning(self, "注册失败", f"注册失败：{e}")


if __name__ == '__main__':
    app = QApplication([])
    dlg = LoginRegisterDlg()
    dlg.show()
    app.exec()
def on_login_btn_clicked(self):
    username = self.username_lineEdit.text()
    password = self.password_lineEdit.text()
    user = self.user_dao.verify_password(username, password)
    if user:
        QMessageBox.information(self, "登录成功", f"欢迎，{user.username}")
        self.accept()
    else:
        QMessageBox.warning(self, "登录失败", "学号或密码错误")
def on_register_btn_clicked(self):
    username = self.username_lineEdit.text()
    password = self.password_lineEdit.text()
    if not username or not password:
        QMessageBox.warning(self, "注册失败", "学号和密码不能为空")
        return
    try:
        self.user_dao.add_user(username, password, f"{username}@example.com")
        QMessageBox.information(self, "注册成功", "注册成功，请登录")
    except Exception as e:
        QMessageBox.warning(self, "注册失败", f"注册失败：{e}")