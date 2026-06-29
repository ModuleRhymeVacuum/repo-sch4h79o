"""Tests for mathlib.statistics module."""

import math

import pytest

from src.mathlib.statistics import mean, median, mode, variance, standard_deviation


class TestMean:
    def test_single_value(self):
        assert mean([5]) == 5

    def test_multiple_values(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_negative_values(self):
        assert mean([-2, -4, -6]) == -4.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_value(self):
        assert median([42]) == 42

    def test_unsorted_input(self):
        assert median([5, 1, 3]) == 3

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            median([])


class TestMode:
    def test_single_mode(self):
        assert mode([1, 2, 2, 3]) == 2

    def test_all_same(self):
        assert mode([7, 7, 7]) == 7

    def test_multiple_modes_returns_smallest(self):
        assert mode([1, 2, 3]) == 1

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            mode([])


class TestVariance:
    def test_zero_variance(self):
        assert variance([5, 5, 5]) == 0.0

    def test_simple_variance(self):
        assert variance([2, 4, 4, 4, 5, 5, 7, 9]) == 4.0

    def test_single_value(self):
        assert variance([10]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            variance([])


class TestStandardDeviation:
    def test_zero_std(self):
        assert standard_deviation([3, 3, 3]) == 0.0

    def test_known_value(self):
        assert standard_deviation([2, 4, 4, 4, 5, 5, 7, 9]) == 2.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            standard_deviation([])
