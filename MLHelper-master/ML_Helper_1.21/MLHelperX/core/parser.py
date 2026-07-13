from core.models import Example, Method


class CodeParser:

    SEPARATOR = "------------------------------------------"

    @classmethod
    def parse(cls, text):

        sections = [
            s.strip()
            for s in text.split(cls.SEPARATOR)
            if s.strip()
        ]

        if not sections:
            return []

        shared = []

        examples = []

        first = sections[0].splitlines()

        body_started = False

        body = []

        for line in first:

            stripped = line.strip()

            if (
                stripped.startswith("import ")
                or stripped.startswith("from ")
                or stripped == ""
                or stripped.startswith("#")
            ) and not body_started:

                shared.append(line)

            else:

                body_started = True
                body.append(line)

        examples.append("\n".join(shared + [""] + body))

        shared_code = "\n".join(shared)

        for sec in sections[1:]:

            examples.append(shared_code + "\n\n" + sec)

        return examples
