def greedy_knapsack(items, capacity):
    items = sorted(items, key=lambda x: -x[1])

    w = 0
    v = 0
    for weight, value in items:
        if w + weight <= capacity:
            w += weight
            v += value

    return v