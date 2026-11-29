import app

def allows(queue, value):
    return value > 0 and len(queue.items) < 1
