"""Text sanitization utilities."""

import re


def strip_html(text):
    """Remove HTML tags from text.

    Raises:
        TypeError: If text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("Expected a string")
    return re.sub(r"<[^>]+>", "", text)


def escape_special(text):
    """Escape special regex characters in text.

    Raises:
        TypeError: If text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("Expected a string")
    return re.escape(text)


def normalize_whitespace(text):
    """Replace multiple whitespace characters with a single space and strip.

    Raises:
        TypeError: If text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("Expected a string")
    return re.sub(r"\s+", " ", text).strip()


def truncate(text, max_length, suffix="..."):
    """Truncate text to max_length, appending suffix if truncated.

    Raises:
        TypeError: If text is not a string.
        ValueError: If max_length is less than len(suffix).
    """
    if not isinstance(text, str):
        raise TypeError("Expected a string")
    if max_length < len(suffix):
        raise ValueError("max_length must be at least as long as suffix")
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix
