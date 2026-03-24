from InputDlgWnd import InputDlgWnd
from mainwindow import Ui_MainWindow
from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog, QMessageBox,QDialog


class MainWnd(QMainWindow,Ui_MainWindow):

    def __init__(self,parent=None):
        super(MainWnd,self).__init__(parent)
        self.setupUi(self)
        self.bind_menu()
    def bind_menu(self):
        #对窗口中各个菜单进行槽函数的绑定
        #菜单绑定方式不是clicked二是triggered
        self.actionOpenFileDlg.triggered.connect(self.open_file)
        self.actionOpenSaveDlg.triggered.connect(self.save_file)
        self.actionOpenSelfDlg.triggered.connect(self.open_dlg)
        #直接调用退出程序
        self.actionExit.triggered.connect(self.close)
    def open_dlg(self):
        dlg=InputDlgWnd(self)
        if dlg.exec():
            QMessageBox().information(self,"输入信息","您输入的信息是："+dlg.lineEdit.text())
        else:
            QMessageBox().information(self,"输入信息","您没有输入任何信息")
    def open_file(self):
        #打开文件
        file_name,file_type = QFileDialog.getOpenFileName(self,"打开文件","","文本文件(*.txt);;所有文件(*.*)")
        #print(file_name,file_type)
        if file_name:
            QMessageBox().information(self,"打开文件","文件名："+file_name+"\n文件类型："+file_type)
        else:
            QMessageBox().information(self,"打开文件","您没有选择任何文件")
    def save_file(self):
        #保存文件
        file_name,file_type = QFileDialog.getSaveFileName(self,"保存文件","","文本文件(*.txt);;所有文件(*.*)")
        if file_name:
            QMessageBox().information(self,"保存文件","文件名："+file_name+"\n文件类型："+file_type)
        else:
            QMessageBox().information(self,"保存文件","您没有选择任何文件")
if __name__ == '__main__':
    app = QApplication([])
    mainWnd = MainWnd()
    mainWnd.show()
    app.exec()

