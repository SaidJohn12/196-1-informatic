def power_set(items):
    result = [()]

    for x in items:
        new = []
        for s in result:
            new.append(s + (x,))
        result = result + new

    return result
