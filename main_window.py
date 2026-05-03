from PyQt6.QtWidgets import (
    QApplication, 
    QMainWindow, 
    QWidget, 
    QGridLayout, 
    QTextEdit,
    QTabWidget,
    QToolBar,
    QLabel,
    QStatusBar,
    QPushButton,
    QScrollBar,
    QDialog,
    )
from PyQt6.QtGui import QAction, QClipboard, QGuiApplication
from PyQt6.QtCore import Qt
from layout_colour_widget import Colour
from custom_dialog import AlertDialog

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Notebook")
        self.setMinimumSize(1000, 700)

        window_layout = QGridLayout()

        self.text_area = QTextEdit()
        self.text_area.setPlaceholderText("Type your notes here")
        self.text_area.setReadOnly(True)
        window_layout.addWidget(self.text_area, 1,0,1,3)

        edit_button = QPushButton()
        edit_button.setText("Edit")
        edit_button.setMaximumWidth(50)
        edit_button.setCheckable(True)
        edit_button.clicked.connect(self.allow_edit)
        window_layout.addWidget(edit_button,0,2)

        save_button = QPushButton()
        save_button.setText("Save")
        save_button.setMaximumWidth(50)
        save_button.clicked.connect(self.save_content)
        window_layout.addWidget(save_button,0,1)

        scrollbar_text_area = QScrollBar()
        self.text_area.setVerticalScrollBar(scrollbar_text_area)

        toolbar = QToolBar("Main Toolbar")
        self.addToolBar(toolbar)

        widget = QWidget()
        widget.setLayout(window_layout)
        self.setCentralWidget(widget)


    def allow_edit(self):
        #change text_area widget to editable
        self.text_area.setReadOnly(False)

    def save_content(self):
        #save content in text_area
        text = self.text_area.toPlainText()
        with open("test.txt", "w") as file:
            file.write(text)
        
        saved = AlertDialog()
        saved.exec()

    def load_content(self):
        #load content into text_area
        with open("test.txt", "r") as file:
            content = file.read()
        self.text_area.setPlainText(content)

    def paste_from_clipboard(self):
        #allow to paste images into text widget from clipboard
        pass
        



app = QApplication([])
window = MainWindow()
window.show()
app.exec()