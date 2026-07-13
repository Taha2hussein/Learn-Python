from pathlib import Path


class FileLoader:

    @staticmethod
    def read(path: str) -> str:
        """
        Read any text file and return its contents.
        """

        path = Path(path)

        if not path.exists():
            raise FileNotFoundError(path)

        return path.read_text(encoding="utf-8", errors="ignore")
