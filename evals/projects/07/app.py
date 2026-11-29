from collections import deque

class Poller:
    def __init__(self):
        self.history = deque(maxlen=2)

    def poll(self, remote, store):
        try:
            sample = remote.fetch()
            store.save(sample)
        except OSError:
            return "remote failure"
        self.history.append(sample)
        return "ok"

    def total(self):
        return sum(self.history)
