"""Number base conversion utilities."""


def decimal_to_binary(n):
    """Convert a non-negative integer to its binary string representation.

    Raises:
        TypeError: If n is not an integer.
        ValueError: If n is negative.
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 0:
        raise ValueError("Input must be non-negative")
    if n == 0:
        return "0"
    return bin(n)[2:]


def binary_to_decimal(s):
    """Convert a binary string to a decimal integer.

    Raises:
        TypeError: If s is not a string.
        ValueError: If s is not a valid binary string.
    """
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    if not s:
        raise ValueError("Input must not be empty")
    if not all(c in "01" for c in s):
        raise ValueError("Input must contain only 0s and 1s")
    return int(s, 2)


def decimal_to_hex(n):
    """Convert a non-negative integer to its hexadecimal string representation.

    Raises:
        TypeError: If n is not an integer.
        ValueError: If n is negative.
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 0:
        raise ValueError("Input must be non-negative")
    if n == 0:
        return "0"
    return hex(n)[2:]


def hex_to_decimal(s):
    """Convert a hexadecimal string to a decimal integer.

    Raises:
        TypeError: If s is not a string.
        ValueError: If s is not a valid hex string.
    """
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    if not s:
        raise ValueError("Input must not be empty")
    try:
        return int(s, 16)
    except ValueError:
        raise ValueError("Input must be a valid hexadecimal string")
