from PySide6.QtWidgets import QTextEdit
from PySide6.QtGui import QFont


class OutputPanel(QTextEdit):

    def __init__(self):
        super().__init__()

        self.setReadOnly(True)

        self.setMaximumHeight(180)

        self.setFont(QFont("Menlo", 12))
