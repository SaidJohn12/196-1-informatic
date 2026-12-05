def best_deal(prices):
    best = 0
    min_price = None

    for price in prices:
        if min_price is None or price < min_price:
            min_price = price
        if price - min_price > best:
            best = price - min_price

    return best
