def _validate_key(key):
    key_letters = [char.lower() for char in key if char.isalpha() and char.isascii()]
    if not key_letters:
        raise ValueError("Key must contain at least one Latin letter")
    return [ord(char) - ord("a") for char in key_letters]


def vigenere_encrypt(text, key):
    """Encrypt Latin letters with the Vigenere cipher; preserve other characters."""
    shifts = _validate_key(key)
    result = []
    key_index = 0

    for char in text:
        if "a" <= char <= "z":
            shift = shifts[key_index % len(shifts)]
            result.append(chr((ord(char) - ord("a") + shift) % 26 + ord("a")))
            key_index += 1
        elif "A" <= char <= "Z":
            shift = shifts[key_index % len(shifts)]
            result.append(chr((ord(char) - ord("A") + shift) % 26 + ord("A")))
            key_index += 1
        else:
            result.append(char)

    return "".join(result)


def vigenere_decrypt(text, key):
    """Decrypt Latin letters with the Vigenere cipher; preserve other characters."""
    shifts = _validate_key(key)
    result = []
    key_index = 0

    for char in text:
        if "a" <= char <= "z":
            shift = shifts[key_index % len(shifts)]
            result.append(chr((ord(char) - ord("a") - shift) % 26 + ord("a")))
            key_index += 1
        elif "A" <= char <= "Z":
            shift = shifts[key_index % len(shifts)]
            result.append(chr((ord(char) - ord("A") - shift) % 26 + ord("A")))
            key_index += 1
        else:
            result.append(char)

    return "".join(result)
