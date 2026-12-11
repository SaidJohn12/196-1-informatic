def last_survivor(text, positions):
    """Delete characters at the given successive indices and return the survivor."""
    chars = list(text)

    for position in positions:
        if not chars:
            raise ValueError("Cannot delete from an empty string")
        if position < 0 or position >= len(chars):
            raise IndexError("Deletion position is out of range")
        chars.pop(position)

    if len(chars) != 1:
        raise ValueError("The operations must leave exactly one character")

    return chars[0]
