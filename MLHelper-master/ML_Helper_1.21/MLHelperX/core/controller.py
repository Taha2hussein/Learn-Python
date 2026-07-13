from core.runner import Runner


class Controller:

    def __init__(self):

        self.runner = Runner()

    def run_code(self, code):

        return self.runner.run(code)
