def duplicate_encode(text):
    low = text.lower()
    counts = {}
    for ch in low:
        counts[ch] = counts.get(ch, 0) + 1
    return "".join(")" if counts[ch] > 1 else "(" for ch in low)
