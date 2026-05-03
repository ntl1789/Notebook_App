from PyQt6.QtWidgets import QToolBar, QToolButton
from PyQt6.QtGui import QAction, QIcon

class CustomToolbar(QToolBar):

    def __init__(self):
        super().__init__()

        text_colour = QAction(QIcon("icons/pencil-color.png"), "&Colour", self)
        


