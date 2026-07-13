from core.execution_session import ExecutionSession
from core.normalizer import CodeNormalizer


class Runner:

    def run(self, code: str):

        session = ExecutionSession()

        examples = [
            part.strip()
            for part in code.split("------------------------------------------")
            if part.strip()
        ]

        output = []

        for i, example in enumerate(examples, start=1):

            clean_code = CodeNormalizer.normalize(example)

            print("\n" + "=" * 80)
            print(f"Example {i}")
            print("=" * 80)
            print(clean_code)
            print("=" * 80)

            result = session.execute(clean_code)

            output.append(f"========== Example {i} ==========\n")

            if result.strip():
                output.append(result)

            output.append("\n")

        return "".join(output)
