from math import gcd


def gcd_bit_count(x, y):
    """Return the number of set bits in the binary representation of gcd(x, y)."""
    return gcd(x, y).bit_count()
