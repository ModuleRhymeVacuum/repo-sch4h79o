"""Text transformation utilities."""

import re


def reverse_string(s):
    """Return the reversed string."""
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    return s[::-1]


def capitalize_words(s):
    """Capitalize the first letter of each word."""
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    return s.title()


def snake_to_camel(s):
    """Convert snake_case to camelCase.

    Example:
        >>> snake_to_camel("hello_world")
        'helloWorld'
    """
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    parts = s.split("_")
    return parts[0] + "".join(word.capitalize() for word in parts[1:])


def camel_to_snake(s):
    """Convert camelCase to snake_case.

    Example:
        >>> camel_to_snake("helloWorld")
        'hello_world'
    """
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    result = re.sub(r"([A-Z])", r"_\1", s)
    return result.lower().lstrip("_")
