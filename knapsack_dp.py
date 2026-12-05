def knapsack_dp(items, capacity):
    dp = [0] * (capacity + 1)

    for weight, value in items:
        for c in range(capacity, weight - 1, -1):
            if dp[c - weight] + value > dp[c]:
                dp[c] = dp[c - weight] + value

    return dp[capacity]
