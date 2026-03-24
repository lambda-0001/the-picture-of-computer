import sys
import traceback
from main_window import Ui_Dialog
from PySide6.QtWidgets import QApplication, QDialog, QDialogButtonBox


class MyDialog(QDialog, Ui_Dialog):
    """
    继承两个类一个是QDialog，另一个是ui生成的py文件中生成的类
    以后都在当前类中修改信息，界面修改在designer
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        # 将所有label都绑定到labelclicked槽函数
        self.bind_label(self.labelclicked)

    def bind_label(self, func):
        """将ui界面上所有计算器按键（ClickedLabel模块内定义的ClickedLabel类型）
           clicked信号绑定槽函数，因为它们十分类似，所以绑定的同一个槽函数

        Args:
            func (_type_): 槽函数
        """

        self.label_01.clicked.connect(func)
        self.label_02.clicked.connect(func)
        self.label_03.clicked.connect(func)
        self.label_04.clicked.connect(func)
        self.label_05.clicked.connect(func)
        self.label_06.clicked.connect(func)
        self.label_07.clicked.connect(func)
        self.label_08.clicked.connect(func)
        self.label_09.clicked.connect(func)
        self.label_00.clicked.connect(func)
        self.label_add.clicked.connect(func)
        self.label_sub.clicked.connect(func)
        self.label_mul.clicked.connect(func)
        self.label_div.clicked.connect(func)
        self.label_equal.clicked.connect(func)
        self.label_clear.clicked.connect(func)

        self.abc.clicked.connect(func)  # 左括号
        self.abcd.clicked.connect(func)  # 右括号
        self.abcde.clicked.connect(func)  # 小数点


    def labelclicked(self):
        """对于按键点击的槽函数
        """
        # 得到触发该槽函数的控件
        sender = self.sender()
        # 在计算器显示窗口目前的文字，字符串类型
        orig_text = self.lineEdit.text()
        # sender是控件对象，是ClickedLabel类型变量，具有text函数得到显示内容
        if sender.text() == "CE":
            # 清空计算器显示内容
            self.lineEdit.clear()
        elif sender.text() == "=":
            # 按下等号计算
            try:
                # eval函数相当于将字符串的外层引号去掉
                # eval("a+b")返回a+b
                txt = eval(orig_text)
                # txt一般应该是整数，所以这里需要将其通过字符串格式化f进行转换
                # 写入到计算器的显示窗口
                self.lineEdit.setText(f"{txt}")
                # 添加历史记录
                self.listWidget.addItem(f"{orig_text} = {txt}")
            except:
                # 对于非法运算，打印异常信息
                self.lineEdit.setText(f"Cannot compute:{orig_text}.Error")
                traceback.print_exc()
        else:
            self.lineEdit.setText(orig_text + sender.text())


if __name__ == "__main__":
    # 测试信息
    application = QApplication(sys.argv)
    dialog = MyDialog()
    dialog.show()
    sys.exit(application.exec())
import sys
import traceback
from main_window import Ui_Dialog
from PySide6.QtWidgets import QApplication, QDialog, QDialogButtonBox


class MyDialog(QDialog, Ui_Dialog):
    """
    继承两个类一个是QDialog，另一个是ui生成的py文件中生成的类
    以后都在当前类中修改信息，界面修改在designer
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        # 将所有label都绑定到labelclicked槽函数
        self.bind_label(self.labelclicked)

    def bind_label(self, func):
        """将ui界面上所有计算器按键（ClickedLabel模块内定义的ClickedLabel类型）
           clicked信号绑定槽函数，因为它们十分类似，所以绑定的同一个槽函数

        Args:
            func (_type_): 槽函数
        """

        self.label_01.clicked.connect(func)
        self.label_02.clicked.connect(func)
        self.label_03.clicked.connect(func)
        self.label_04.clicked.connect(func)
        self.label_05.clicked.connect(func)
        self.label_06.clicked.connect(func)
        self.label_07.clicked.connect(func)
        self.label_08.clicked.connect(func)
        self.label_09.clicked.connect(func)
        self.label_00.clicked.connect(func)
        self.label_add.clicked.connect(func)
        self.label_sub.clicked.connect(func)
        self.label_mul.clicked.connect(func)
        self.label_div.clicked.connect(func)
        self.label_equal.clicked.connect(func)
        self.label_clear.clicked.connect(func)

        self.abc.clicked.connect(func)  # 左括号
        self.abcd.clicked.connect(func)  # 右括号
        self.abcde.clicked.connect(func)  # 小数点


    def labelclicked(self):
        """对于按键点击的槽函数
        """
        # 得到触发该槽函数的控件
        sender = self.sender()
        # 在计算器显示窗口目前的文字，字符串类型
        orig_text = self.lineEdit.text()
        # sender是控件对象，是ClickedLabel类型变量，具有text函数得到显示内容
        if sender.text() == "CE":
            # 清空计算器显示内容
            self.lineEdit.clear()
        elif sender.text() == "=":
            # 按下等号计算
            try:
                # eval函数相当于将字符串的外层引号去掉
                # eval("a+b")返回a+b
                txt = eval(orig_text)
                # txt一般应该是整数，所以这里需要将其通过字符串格式化f进行转换
                # 写入到计算器的显示窗口
                self.lineEdit.setText(f"{txt}")
                # 添加历史记录
                self.listWidget.addItem(f"{orig_text} = {txt}")
            except:
                # 对于非法运算，打印异常信息
                self.lineEdit.setText(f"Cannot compute:{orig_text}.Error")
                traceback.print_exc()
        else:
            self.lineEdit.setText(orig_text + sender.text())


if __name__ == "__main__":
    # 测试信息
    application = QApplication(sys.argv)
    dialog = MyDialog()
    dialog.show()
    sys.exit(application.exec())
