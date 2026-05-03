from PyQt6.QtWidgets import QDialog, QDialogButtonBox, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt


class AlertDialog(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Content Saved")
        dialog_buttons = (QDialogButtonBox.StandardButton.Ok)

        self.buttonBox = QDialogButtonBox(dialog_buttons)
        self.buttonBox.accepted.connect(self.accept)

        layout = QVBoxLayout()
        message = QLabel("Page has been saved")
        layout.addWidget(message, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.buttonBox, alignment=Qt.AlignmentFlag.AlignCenter)
        self.setLayout(layout)

        

        