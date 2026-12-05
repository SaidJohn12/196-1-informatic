def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def reduce_fraction(fraction):
    num, den = fraction
    g = gcd(num, den)
    return (num // g, den // g)
