"""Text analysis utilities."""

from collections import Counter


def word_count(text):
    """Return the number of words in the text.

    Raises:
        TypeError: If text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("Expected a string")
    words = text.split()
    return len(words)


def char_frequency(text):
    """Return a dict mapping each character to its frequency.

    Raises:
        TypeError: If text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("Expected a string")
    return dict(Counter(text))


def is_palindrome(text):
    """Check if the text is a palindrome (ignoring case and non-alphanumeric chars).

    Raises:
        TypeError: If text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("Expected a string")
    cleaned = "".join(c.lower() for c in text if c.isalnum())
    return cleaned == cleaned[::-1]


def longest_word(text):
    """Return the longest word in the text.

    If there are ties, return the first one found.

    Raises:
        TypeError: If text is not a string.
        ValueError: If text contains no words.
    """
    if not isinstance(text, str):
        raise TypeError("Expected a string")
    words = text.split()
    if not words:
        raise ValueError("Text contains no words")
    return max(words, key=len)
