class CodeNormalizer:

    @staticmethod
    def normalize(code: str) -> str:

        lines = []
        skip_output = False

        for line in code.splitlines():

            stripped = line.strip()

            # تجاهل أوامر Jupyter
            if stripped.startswith("%"):
                continue

            # تجاهل أوامر Shell
            if stripped.startswith("!"):
                continue

            # أول بديل فقط
            if stripped.lower() == "or":
                break

            # بداية output محفوظ
            if stripped.startswith("[["):
                skip_output = True
                continue

            # أي سطر عبارة عن ==== يعتبر Output محفوظ
            if set(stripped) == {"="}:
                skip_output = True
                continue

            if skip_output:

                # نهاية المصفوفة
                if stripped.endswith("]]"):
                    skip_output = False

                continue

            lines.append(line)

        return "\n".join(lines)
