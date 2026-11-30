class Display:
    def __init__(self):
        self.listeners = []
        self.history = []

    def open(self):
        self.history = []
        self.listeners.append(self.history_event)

    def history_event(self, value):
        self.history.append(value)

    def observe(self, value):
        for listener in self.listeners:
            listener(value)
