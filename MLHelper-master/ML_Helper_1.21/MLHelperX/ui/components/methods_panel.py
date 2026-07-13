from PySide6.QtWidgets import QListWidget


class MethodsPanel(QListWidget):

    def __init__(self):
        super().__init__()

        self.setMinimumWidth(250)
