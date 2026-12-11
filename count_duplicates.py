def count_duplicates(text):
    counts = {}
    for ch in text.lower():
        counts[ch] = counts.get(ch, 0) + 1
    return sum(1 for c in counts.values() if c > 1)
