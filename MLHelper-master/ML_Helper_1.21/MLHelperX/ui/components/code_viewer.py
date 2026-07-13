from PySide6.QtWidgets import (
    QWidget,
    QTextEdit,
    QVBoxLayout,
    QPushButton,
)


class CodeViewer(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        # الكود
        self.editor = QTextEdit()
        self.editor.setAcceptRichText(False)

        # زر التشغيل
        self.run_button = QPushButton("▶ Run")

        # نافذة الـ Output
        self.output = QTextEdit()
        self.output.setReadOnly(True)

        layout.addWidget(self.editor, 4)
        layout.addWidget(self.run_button)
        layout.addWidget(self.output, 1)

    # ----------------------------

    def set_code(self, text):
        self.editor.setPlainText(text)

    # ----------------------------

    def code(self):
        return self.editor.toPlainText()

    # ----------------------------

    def clear(self):
        self.editor.clear()
        self.output.clear()

    # ----------------------------

    def set_output(self, text):
        self.output.setPlainText(text)
