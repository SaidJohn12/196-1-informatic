def knapsack_bruteforce(items, capacity):
    best = 0
    n = len(items)

    for mask in range(1 << n):
        w = 0
        v = 0
        for i in range(n):
            if mask & (1 << i):
                w += items[i][0]
                v += items[i][1]
        if w <= capacity and v > best:
            best = v

    return best