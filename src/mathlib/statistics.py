"""Statistical functions."""

from collections import Counter
import math


def mean(data):
    """Return the arithmetic mean of a list of numbers.

    Raises:
        ValueError: If data is empty.
    """
    if not data:
        raise ValueError("Cannot compute mean of empty dataset")
    return sum(data) / len(data)


def median(data):
    """Return the median of a list of numbers.

    Raises:
        ValueError: If data is empty.
    """
    if not data:
        raise ValueError("Cannot compute median of empty dataset")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2
    return sorted_data[mid]


def mode(data):
    """Return the most common value in a list.

    If there are multiple modes, return the smallest one.

    Raises:
        ValueError: If data is empty.
    """
    if not data:
        raise ValueError("Cannot compute mode of empty dataset")
    counts = Counter(data)
    max_count = max(counts.values())
    modes = [value for value, count in counts.items() if count == max_count]
    return min(modes)


def variance(data):
    """Return the population variance of a list of numbers.

    Raises:
        ValueError: If data is empty.
    """
    if not data:
        raise ValueError("Cannot compute variance of empty dataset")
    m = mean(data)
    return sum((x - m) ** 2 for x in data) / len(data)


def standard_deviation(data):
    """Return the population standard deviation of a list of numbers.

    Raises:
        ValueError: If data is empty.
    """
    return math.sqrt(variance(data))
