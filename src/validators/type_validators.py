"""Type and value validation utilities."""


def ensure_type(value, expected_type, name="value"):
    """Ensure a value is of the expected type.

    Raises:
        TypeError: If value is not of expected_type.
    """
    if not isinstance(value, expected_type):
        raise TypeError(
            f"{name} must be {expected_type.__name__}, got {type(value).__name__}"
        )
    return value


def ensure_positive(value, name="value"):
    """Ensure a numeric value is positive.

    Raises:
        TypeError: If value is not a number.
        ValueError: If value is not positive.
    """
    if not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number")
    if value <= 0:
        raise ValueError(f"{name} must be positive, got {value}")
    return value


def ensure_non_empty(value, name="value"):
    """Ensure a value is non-empty (works for strings, lists, dicts, etc.).

    Raises:
        ValueError: If value is empty or None.
    """
    if value is None or (hasattr(value, "__len__") and len(value) == 0):
        raise ValueError(f"{name} must not be empty")
    return value


def ensure_in_range(value, min_val, max_val, name="value"):
    """Ensure a numeric value is within [min_val, max_val].

    Raises:
        TypeError: If value is not a number.
        ValueError: If value is out of range.
    """
    if not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number")
    if value < min_val or value > max_val:
        raise ValueError(
            f"{name} must be between {min_val} and {max_val}, got {value}"
        )
    return value
