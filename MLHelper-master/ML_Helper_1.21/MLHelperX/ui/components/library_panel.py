from PySide6.QtWidgets import QListWidget


class LibraryPanel(QListWidget):

    def __init__(self):
        super().__init__()

        self.setMinimumWidth(250)
