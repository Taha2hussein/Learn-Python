from pathlib import Path


class LibraryService:

    def __init__(self, root_path: str):
        self.root = Path(root_path)

    def libraries(self):

        libs = []

        for folder in sorted(self.root.iterdir()):

            if folder.is_dir():
                libs.append(folder)

        return libs

    def methods(self, library):

        methods = []

        for folder in sorted(library.iterdir()):

            if folder.is_dir():
                methods.append(folder)

        return methods

    def read_method(self, method):

        file = method / "0.cod"

        if file.exists():

            return file.read_text(
                encoding="utf-8",
                errors="ignore",
            )

        return ""
