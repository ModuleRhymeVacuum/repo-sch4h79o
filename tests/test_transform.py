"""Tests for textutils.transform module."""

import pytest

from src.textutils.transform import (
    reverse_string,
    capitalize_words,
    snake_to_camel,
    camel_to_snake,
)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            reverse_string(123)


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello") == "Hello"

    def test_empty(self):
        assert capitalize_words("") == ""

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            capitalize_words(42)


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_multiple_underscores(self):
        assert snake_to_camel("one_two_three") == "oneTwoThree"

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            snake_to_camel(None)


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_multiple_humps(self):
        assert camel_to_snake("oneTwoThree") == "one_two_three"

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            camel_to_snake(100)
