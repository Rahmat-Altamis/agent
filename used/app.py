from PyQt5.QtCore import QSize, Qt
import PyQt5.QtWidgets
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QMainWindow, QLineEdit, QApplication, QLineEdit, QPushButton, QVBoxLayout, QWidget
import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Agent")
        box = QLineEdit(placeholderText="Enter name...")
        btn = QPushButton("Print", clicked=lambda: print(box.text()))
        win = QWidget(); layout = QVBoxLayout(win); layout.addWidget(box); layout.addWidget(btn); win.show(); app.exec()
        button = QPushButton("press me")
        self.setBaseSize(QSize(400, 300))
        self.setCentralWidget(button)

app = QApplication(sys.argv)



window= MainWindow()
window.show()

app.exec()