from datetime import datetime

def equivalent(left, right):
    return datetime.fromisoformat(left) == datetime.fromisoformat(right)
