from myinputdlg import Ui_InputDlg
from PySide6.QtWidgets import QApplication, QDialog, QMessageBox


class InputDlgWnd(QDialog,Ui_InputDlg):
    def __init__(self,parent=None):
        super(InputDlgWnd, self).__init__(parent)
        self.setupUi(self)
        self.bind_event()
    def bind_event(self):
        self.ok_btn.clicked.connect(self.on_ok_btn_clicked)
        self.cancel_btn.clicked.connect(self.on_cancel_btn_clicked)
    def on_ok_btn_clicked(self):
        self.accept()
    def on_cancel_btn_clicked(self):
        self.reject()
    #加入对于关闭对话框的处理
    def closeEvent(self, event):
        reply = QMessageBox.question(self, 'Message',
                                     "Are you sure to quit?", QMessageBox.Yes |
                                     QMessageBox.No, QMessageBox.No)

        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()

if __name__ == '__main__':
    app = QApplication([])
    dlg = InputDlgWnd()
    dlg.show()
    app.exec()


