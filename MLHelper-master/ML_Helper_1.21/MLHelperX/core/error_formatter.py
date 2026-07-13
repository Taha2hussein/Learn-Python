class ErrorFormatter:

    @staticmethod
    def format(error: str):

        if "FileNotFoundError" in error:

            return (
                "⚠ Missing data file.\n\n"
                + error.split("FileNotFoundError:")[-1].strip()
            )

        return error
