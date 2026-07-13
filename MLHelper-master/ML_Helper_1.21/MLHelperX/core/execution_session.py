import io
import traceback
from contextlib import redirect_stdout

from core.normalizer import CodeNormalizer
from core.bootstrap import DEFAULT_IMPORTS


class ExecutionSession:

    def __init__(self):

        self.scope = {}

        # تجهيز بيئة التنفيذ مرة واحدة
        exec(DEFAULT_IMPORTS, self.scope)

    def execute(self, code: str):

        clean_code = CodeNormalizer.normalize(code)

        print("\n========== EXECUTING ==========")
        print(clean_code)
        print("===============================")

        buffer = io.StringIO()

        try:

            with redirect_stdout(buffer):

                exec(clean_code, self.scope)

            print("FINISHED")

        except Exception:

            print("ERROR")

            buffer.write(traceback.format_exc())

        return buffer.getvalue()
