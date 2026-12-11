def has_common_bits(x, y):
    """Return True if x and y have at least two common set bits."""
    if x < 0 or y < 0:
        raise ValueError("Arguments must be non-negative")

    return (x & y).bit_count() >= 2
