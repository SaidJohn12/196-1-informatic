def letter_substitution(text):
    """Repeatedly replace each pair of equal letters with the next letter."""
    counts = [0] * 26

    for char in text.lower():
        if "a" <= char <= "z":
            counts[ord(char) - ord("a")] += 1

    while any(count >= 2 for count in counts):
        for index in range(26):
            pairs = counts[index] // 2
            counts[index] %= 2
            counts[(index + 1) % 26] += pairs

    result = []
    for index, count in enumerate(counts):
        result.extend([chr(ord("a") + index)] * count)

    return "".join(result)
