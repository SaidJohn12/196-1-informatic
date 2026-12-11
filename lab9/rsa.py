def modinv(a, m):
    """Return the modular inverse of a modulo m using extended Euclid."""
    if m <= 0:
        raise ValueError("Modulus must be positive")

    old_r, r = a, m
    old_s, s = 1, 0

    while r != 0:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s

    if old_r not in (1, -1):
        raise ValueError("Modular inverse does not exist")

    if old_r == -1:
        old_s = -old_s

    return old_s % m


def rsa_encrypt(m, e, n):
    """Encrypt an integer message using RSA."""
    return pow(m, e, n)


def rsa_decrypt(c, d, n):
    """Decrypt an integer ciphertext using RSA."""
    return pow(c, d, n)
