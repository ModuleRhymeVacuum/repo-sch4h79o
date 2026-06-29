"""Tests for textutils.analysis module."""

import pytest

from src.textutils.analysis import word_count, char_frequency, is_palindrome, longest_word


class TestWordCount:
    def test_basic(self):
        assert word_count("hello world") == 2

    def test_empty(self):
        assert word_count("") == 0

    def test_extra_spaces(self):
        assert word_count("  hello   world  ") == 2

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            word_count(123)


class TestCharFrequency:
    def test_basic(self):
        result = char_frequency("aab")
        assert result == {"a": 2, "b": 1}

    def test_empty(self):
        assert char_frequency("") == {}

    def test_spaces_included(self):
        result = char_frequency("a b")
        assert result == {"a": 1, " ": 1, "b": 1}

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            char_frequency(42)


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_non_palindrome(self):
        assert is_palindrome("hello") is False

    def test_mixed_case(self):
        assert is_palindrome("Racecar") is True

    def test_with_spaces_and_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_empty(self):
        assert is_palindrome("") is True

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            is_palindrome(None)


class TestLongestWord:
    def test_basic(self):
        assert longest_word("the quick brown fox") == "quick"

    def test_single_word(self):
        assert longest_word("hello") == "hello"

    def test_tie_returns_first(self):
        assert longest_word("ab cd") == "ab"

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="no words"):
            longest_word("")

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            longest_word(42)
