"""Tests for converters.temperature module."""

import pytest

from src.converters.temperature import (
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    celsius_to_kelvin,
    kelvin_to_celsius,
)


class TestCelsiusToFahrenheit:
    def test_freezing_point(self):
        assert celsius_to_fahrenheit(0) == 32.0

    def test_boiling_point(self):
        assert celsius_to_fahrenheit(100) == 212.0

    def test_negative(self):
        assert celsius_to_fahrenheit(-40) == -40.0

    def test_non_number_raises(self):
        with pytest.raises(TypeError):
            celsius_to_fahrenheit("hot")


class TestFahrenheitToCelsius:
    def test_freezing_point(self):
        assert fahrenheit_to_celsius(32) == 0.0

    def test_boiling_point(self):
        assert fahrenheit_to_celsius(212) == 100.0

    def test_non_number_raises(self):
        with pytest.raises(TypeError):
            fahrenheit_to_celsius("cold")


class TestCelsiusToKelvin:
    def test_absolute_zero(self):
        assert celsius_to_kelvin(-273.15) == pytest.approx(0.0)

    def test_zero_celsius(self):
        assert celsius_to_kelvin(0) == pytest.approx(273.15)

    def test_below_absolute_zero_raises(self):
        with pytest.raises(ValueError, match="absolute zero"):
            celsius_to_kelvin(-274)

    def test_non_number_raises(self):
        with pytest.raises(TypeError):
            celsius_to_kelvin("warm")


class TestKelvinToCelsius:
    def test_absolute_zero(self):
        assert kelvin_to_celsius(0) == pytest.approx(-273.15)

    def test_room_temp(self):
        assert kelvin_to_celsius(293.15) == pytest.approx(20.0)

    def test_negative_kelvin_raises(self):
        with pytest.raises(ValueError, match="negative"):
            kelvin_to_celsius(-1)

    def test_non_number_raises(self):
        with pytest.raises(TypeError):
            kelvin_to_celsius(None)
