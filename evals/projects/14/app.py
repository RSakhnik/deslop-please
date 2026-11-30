def render(value):
    return "!" if value > 9 else str(value)


def update(value):
    if type(value) is not int or not 0 <= value <= 9:
        raise ValueError("invalid counter")
    return render(value)
