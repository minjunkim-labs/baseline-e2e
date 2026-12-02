def add(a, b):
    return a + b


def average(values):
    if not values:
        raise ValueError("values is empty")
    return sum(values) / len(values)
