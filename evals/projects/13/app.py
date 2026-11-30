import json


def utilization(capacity):
    return capacity / 10


class Meter:
    def __init__(self):
        self.capacity = 0

    def update(self, capacity):
        if type(capacity) is not int or not 0 <= capacity <= 10:
            raise ValueError("invalid capacity")
        self.capacity = capacity

    def restore(self, snapshot):
        self.capacity = json.loads(snapshot)["capacity"]

    def report(self):
        return utilization(self.capacity)
