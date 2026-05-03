from PyQt6.QtGui import QColor, QPalette
from PyQt6.QtWidgets import QWidget


class Colour(QWidget):

    """Subclass QWidget class to create own custom widget called Colour
    When creating an object of this class, accept parameter - colour - a str,
    """
    def __init__(self, colour):
        super().__init__()
        self.setAutoFillBackground(True) #Tells widget to automatically fill its bg
        #with the window colour

        palette = self.palette() #get the current palette (global desktop palette by default)
        palette.setColor(QPalette.ColorRole.Window, QColor(colour)) #change current QPalette.Window colour
        #to a new Qcolour described bt the colour value we passed in
        self.setPalette(palette) #apply this palette back tot he widget
        #results in a widget filed with a solid colour, whihc we specified when we created it
