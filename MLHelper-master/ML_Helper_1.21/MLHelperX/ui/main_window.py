from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QTreeWidget,
    QTreeWidgetItem,
    QTextEdit,
)
import os


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("MLHelper X")
        self.resize(1200, 700)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QHBoxLayout(central)

        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)

        self.viewer = QTextEdit()
        self.viewer.setReadOnly(True)

        layout.addWidget(self.tree, 1)
        layout.addWidget(self.viewer, 3)

        self.load_data()

        self.tree.itemClicked.connect(self.open_item)

    def load_data(self):

        ROOT = "/Users/macos/Desktop/Learn Python/MLHelper-master/ML_Helper_1.21/Data/Code Dictionary"

        for category in sorted(os.listdir(ROOT)):

            path = os.path.join(ROOT, category)

            if not os.path.isdir(path):
                continue

            parent = QTreeWidgetItem([category])

            self.tree.addTopLevelItem(parent)

            for folder in sorted(os.listdir(path)):

                folder_path = os.path.join(path, folder)

                if not os.path.isdir(folder_path):
                    continue

                child = QTreeWidgetItem([folder])

                child.setData(
                    0,
                    1,
                    os.path.join(folder_path, "0.cod"),
                )

                parent.addChild(child)

    def open_item(self, item):

        path = item.data(0, 1)

        if not path:
            return

        if os.path.exists(path):

            with open(path, encoding="utf8") as f:

                self.viewer.setPlainText(f.read())
