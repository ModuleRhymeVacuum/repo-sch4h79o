"""Tests for textutils.sanitize module."""

import pytest

from src.textutils.sanitize import strip_html, escape_special, normalize_whitespace, truncate


class TestStripHtml:
    def test_basic_tags(self):
        assert strip_html("<b>bold</b>") == "bold"

    def test_nested_tags(self):
        assert strip_html("<div><p>text</p></div>") == "text"

    def test_no_tags(self):
        assert strip_html("plain text") == "plain text"

    def test_empty(self):
        assert strip_html("") == ""

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            strip_html(None)


class TestEscapeSpecial:
    def test_dot(self):
        result = escape_special("a.b")
        assert "\\." in result

    def test_no_specials(self):
        assert escape_special("hello") == "hello"

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            escape_special(123)


class TestNormalizeWhitespace:
    def test_multiple_spaces(self):
        assert normalize_whitespace("  hello   world  ") == "hello world"

    def test_tabs_and_newlines(self):
        assert normalize_whitespace("a\t\nb") == "a b"

    def test_already_normal(self):
        assert normalize_whitespace("hello world") == "hello world"

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            normalize_whitespace(42)


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 7, suffix="--") == "hello--"

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_max_length_too_small_raises(self):
        with pytest.raises(ValueError, match="max_length"):
            truncate("hello", 2, suffix="...")

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            truncate(123, 5)
