def double_factorial(n):
    result = 1
    x = n
    while x > 1:
        result *= x
        x -= 2
    return result
