def frequency_analysis(text):
    """Return Latin letters ordered by descending frequency, then alphabetically."""
    counts = {}

    for char in text.lower():
        if "a" <= char <= "z":
            counts[char] = counts.get(char, 0) + 1

    return sorted(counts, key=lambda char: (-counts[char], char))
