import policy

class Queue:
    def __init__(self):
        self.items = []

    def add(self, value):
        if policy.allows(self, value):
            self.items.append(value)
