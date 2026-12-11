def hamming_distance(s1, s2):
    """Return the number of positions at which two equal-length strings differ."""
    if len(s1) != len(s2):
        raise ValueError("Strings must have equal length")

    return sum(char1 != char2 for char1, char2 in zip(s1, s2))
