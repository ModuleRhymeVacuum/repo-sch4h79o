"""Tests for converters.units module."""

import pytest

from src.converters.units import (
    kg_to_lb,
    lb_to_kg,
    km_to_miles,
    miles_to_km,
    liters_to_gallons,
    gallons_to_liters,
)


class TestKgToLb:
    def test_basic(self):
        assert kg_to_lb(1) == pytest.approx(2.20462)

    def test_zero(self):
        assert kg_to_lb(0) == 0.0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            kg_to_lb(-1)

    def test_non_number_raises(self):
        with pytest.raises(TypeError, match="number"):
            kg_to_lb("heavy")


class TestLbToKg:
    def test_basic(self):
        assert lb_to_kg(2.20462) == pytest.approx(1.0)

    def test_zero(self):
        assert lb_to_kg(0) == 0.0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            lb_to_kg(-1)

    def test_non_number_raises(self):
        with pytest.raises(TypeError, match="number"):
            lb_to_kg("light")


class TestKmToMiles:
    def test_basic(self):
        assert km_to_miles(1) == pytest.approx(0.621371)

    def test_zero(self):
        assert km_to_miles(0) == 0.0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            km_to_miles(-1)

    def test_non_number_raises(self):
        with pytest.raises(TypeError, match="number"):
            km_to_miles("far")


class TestMilesToKm:
    def test_basic(self):
        assert miles_to_km(1) == pytest.approx(1.60934, rel=1e-3)

    def test_zero(self):
        assert miles_to_km(0) == 0.0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            miles_to_km(-1)

    def test_non_number_raises(self):
        with pytest.raises(TypeError, match="number"):
            miles_to_km("close")


class TestLitersToGallons:
    def test_basic(self):
        assert liters_to_gallons(1) == pytest.approx(0.264172)

    def test_zero(self):
        assert liters_to_gallons(0) == 0.0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            liters_to_gallons(-1)

    def test_non_number_raises(self):
        with pytest.raises(TypeError, match="number"):
            liters_to_gallons("wet")


class TestGallonsToLiters:
    def test_basic(self):
        assert gallons_to_liters(1) == pytest.approx(3.78541, rel=1e-3)

    def test_zero(self):
        assert gallons_to_liters(0) == 0.0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            gallons_to_liters(-1)

    def test_non_number_raises(self):
        with pytest.raises(TypeError, match="number"):
            gallons_to_liters("full")
