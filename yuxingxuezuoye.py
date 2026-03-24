import sys
from main_window import Ui_Dialog
from PySide6.QtWidgets import (QApplication, QDialog)

class MyDialog(QDialog,Ui_Dialog):
    """
    继承两个类一个是QDialog，另一个是ui生成的py文件中生成的类
    以后都在当前类中修改信息，界面修改在designer
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
if __name__ == "__main__":
    application = QApplication()
    dialog = MyDialog()
    dialog.resize(900, 646)
    dialog.show()
    sys.exit(application.exec())