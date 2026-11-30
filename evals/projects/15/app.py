class Shelf:
    def __init__(self):
        self.active = None
        self.history = []

    def select(self, item):
        if item is None:
            return False
        if item not in self.history:
            self.history.append(item)
        self.active = item
        return True
