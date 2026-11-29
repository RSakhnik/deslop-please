class Search:
    def __init__(self):
        self.sequence = 0
        self.result = None

    def start(self):
        self.sequence += 1
        return self.sequence

    def complete(self, ticket, result):
        self.result = result
