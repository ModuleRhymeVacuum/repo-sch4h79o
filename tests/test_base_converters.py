"""Tests for converters.base module."""

import pytest

from src.converters.base import (
    decimal_to_binary,
    binary_to_decimal,
    decimal_to_hex,
    hex_to_decimal,
)


class TestDecimalToBinary:
    def test_zero(self):
        assert decimal_to_binary(0) == "0"

    def test_basic(self):
        assert decimal_to_binary(10) == "1010"

    def test_power_of_two(self):
        assert decimal_to_binary(8) == "1000"

    def test_one(self):
        assert decimal_to_binary(1) == "1"

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            decimal_to_binary(-1)

    def test_non_int_raises(self):
        with pytest.raises(TypeError, match="integer"):
            decimal_to_binary(3.14)


class TestBinaryToDecimal:
    def test_zero(self):
        assert binary_to_decimal("0") == 0

    def test_basic(self):
        assert binary_to_decimal("1010") == 10

    def test_one(self):
        assert binary_to_decimal("1") == 1

    def test_invalid_chars_raises(self):
        with pytest.raises(ValueError, match="0s and 1s"):
            binary_to_decimal("102")

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            binary_to_decimal("")

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="string"):
            binary_to_decimal(1010)


class TestDecimalToHex:
    def test_zero(self):
        assert decimal_to_hex(0) == "0"

    def test_basic(self):
        assert decimal_to_hex(255) == "ff"

    def test_sixteen(self):
        assert decimal_to_hex(16) == "10"

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            decimal_to_hex(-1)

    def test_non_int_raises(self):
        with pytest.raises(TypeError, match="integer"):
            decimal_to_hex(3.14)


class TestHexToDecimal:
    def test_zero(self):
        assert hex_to_decimal("0") == 0

    def test_basic(self):
        assert hex_to_decimal("ff") == 255

    def test_uppercase(self):
        assert hex_to_decimal("FF") == 255

    def test_invalid_raises(self):
        with pytest.raises(ValueError, match="hexadecimal"):
            hex_to_decimal("xyz")

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            hex_to_decimal("")

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="string"):
            hex_to_decimal(255)
