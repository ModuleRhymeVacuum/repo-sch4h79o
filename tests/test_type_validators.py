"""Tests for validators.type_validators module."""

import pytest

from src.validators.type_validators import (
    ensure_type,
    ensure_positive,
    ensure_non_empty,
    ensure_in_range,
)


class TestEnsureType:
    def test_correct_type(self):
        assert ensure_type(42, int) == 42

    def test_string_type(self):
        assert ensure_type("hello", str) == "hello"

    def test_wrong_type_raises(self):
        with pytest.raises(TypeError, match="must be"):
            ensure_type("not_int", int)

    def test_custom_name(self):
        with pytest.raises(TypeError, match="age"):
            ensure_type("old", int, name="age")


class TestEnsurePositive:
    def test_positive_int(self):
        assert ensure_positive(5) == 5

    def test_positive_float(self):
        assert ensure_positive(0.1) == 0.1

    def test_zero_raises(self):
        with pytest.raises(ValueError, match="positive"):
            ensure_positive(0)

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="positive"):
            ensure_positive(-1)

    def test_non_number_raises(self):
        with pytest.raises(TypeError, match="number"):
            ensure_positive("five")


class TestEnsureNonEmpty:
    def test_non_empty_string(self):
        assert ensure_non_empty("hello") == "hello"

    def test_non_empty_list(self):
        assert ensure_non_empty([1, 2]) == [1, 2]

    def test_empty_string_raises(self):
        with pytest.raises(ValueError, match="empty"):
            ensure_non_empty("")

    def test_empty_list_raises(self):
        with pytest.raises(ValueError, match="empty"):
            ensure_non_empty([])

    def test_none_raises(self):
        with pytest.raises(ValueError, match="empty"):
            ensure_non_empty(None)


class TestEnsureInRange:
    def test_in_range(self):
        assert ensure_in_range(5, 1, 10) == 5

    def test_at_min(self):
        assert ensure_in_range(1, 1, 10) == 1

    def test_at_max(self):
        assert ensure_in_range(10, 1, 10) == 10

    def test_below_min_raises(self):
        with pytest.raises(ValueError, match="between"):
            ensure_in_range(0, 1, 10)

    def test_above_max_raises(self):
        with pytest.raises(ValueError, match="between"):
            ensure_in_range(11, 1, 10)

    def test_non_number_raises(self):
        with pytest.raises(TypeError, match="number"):
            ensure_in_range("five", 1, 10)
