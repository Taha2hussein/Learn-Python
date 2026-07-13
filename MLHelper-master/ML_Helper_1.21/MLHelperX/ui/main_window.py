from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
)

from ui.components.library_panel import LibraryPanel
from ui.components.methods_panel import MethodsPanel
from ui.components.code_viewer import CodeViewer

from core.library_service import LibraryService
from core.controller import Controller

ROOT = "/Users/macos/Desktop/Learn Python/MLHelper-master/ML_Helper_1.21/Data/Code Dictionary"


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("MLHelper X")
        self.resize(1400, 800)

        self.service = LibraryService(ROOT)
        self.controller = Controller()

        self.current_library = None

        central = QWidget()
        self.setCentralWidget(central)

        layout = QHBoxLayout(central)

        self.library_list = LibraryPanel()
        self.method_list = MethodsPanel()
        self.viewer = CodeViewer()

        layout.addWidget(self.library_list, 1)
        layout.addWidget(self.method_list, 1)
        layout.addWidget(self.viewer, 3)

        self.load_libraries()

        self.library_list.currentRowChanged.connect(
            self.library_changed
        )

        self.method_list.currentRowChanged.connect(
            self.method_changed
        )

        self.viewer.run_button.clicked.connect(
            self.run_current_code
        )

    # ------------------------------------------------

    def load_libraries(self):

        self.libraries = self.service.libraries()

        self.library_list.clear()

        for library in self.libraries:

            if library.name == "0":
                continue

            self.library_list.addItem(library.name)

    # ------------------------------------------------

    def library_changed(self, index):

        if index < 0:
            return

        library_name = self.library_list.item(index).text()

        self.current_library = None

        for lib in self.libraries:

            if lib.name == library_name:
                self.current_library = lib
                break

        self.method_list.clear()
        self.viewer.clear()

        self.methods = self.service.methods(self.current_library)

        for method in self.methods:

            if method.name == "0":
                continue

            self.method_list.addItem(method.name)

    # ------------------------------------------------

    def method_changed(self, index):

        if index < 0:
            return

        method_name = self.method_list.item(index).text()

        current_method = None

        for method in self.methods:

            if method.name == method_name:
                current_method = method
                break

        text = self.service.read_method(current_method)

        self.viewer.set_code(text)

    # ------------------------------------------------

    def run_current_code(self):

        code = self.viewer.code()

        output = self.controller.run_code(code)

        self.viewer.set_output(output)
