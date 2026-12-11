def filter_numbers(items):
    return [x for x in items if isinstance(x, int) and not isinstance(x, bool)]
