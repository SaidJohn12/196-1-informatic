from collections import Counter


_ENGLISH_FREQUENCIES = (
    0.08167, 0.01492, 0.02782, 0.04253, 0.12702, 0.02228,
    0.02015, 0.06094, 0.06966, 0.00153, 0.00772, 0.04025,
    0.02406, 0.06749, 0.07507, 0.01929, 0.00095, 0.05987,
    0.06327, 0.09056, 0.02758, 0.00978, 0.02360, 0.00150,
    0.01974, 0.00074,
)


def _best_caesar_shift(column):
    total = len(column)
    if total == 0:
        return 0

    counts = Counter(ord(char) - ord("a") for char in column)
    best_shift = 0
    best_score = float("inf")

    for shift in range(26):
        score = 0.0

        for letter_index, expected_frequency in enumerate(_ENGLISH_FREQUENCIES):
            observed = counts[(letter_index + shift) % 26]
            expected = total * expected_frequency
            score += (observed - expected) ** 2 / expected

        if score < best_score:
            best_score = score
            best_shift = shift

    return best_shift


def break_vigenere(ciphertext, key_length):
    """Decrypt a Vigenere ciphertext when the key length is known."""
    if key_length <= 0:
        raise ValueError("Key length must be positive")

    letters = [char.lower() for char in ciphertext if "a" <= char.lower() <= "z"]
    if not letters:
        return ciphertext

    key_shifts = []
    for column_index in range(key_length):
        column = letters[column_index::key_length]
        key_shifts.append(_best_caesar_shift(column))

    result = []
    letter_index = 0

    for char in ciphertext:
        if "a" <= char <= "z":
            shift = key_shifts[letter_index % key_length]
            result.append(chr((ord(char) - ord("a") - shift) % 26 + ord("a")))
            letter_index += 1
        elif "A" <= char <= "Z":
            shift = key_shifts[letter_index % key_length]
            result.append(chr((ord(char) - ord("A") - shift) % 26 + ord("A")))
            letter_index += 1
        else:
            result.append(char)

    return "".join(result)
