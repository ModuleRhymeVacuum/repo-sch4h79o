"""Tests for mathlib.geometry module."""

import math

import pytest

from src.mathlib.geometry import (
    circle_area,
    rectangle_area,
    triangle_area,
    sphere_volume,
    cylinder_volume,
)


class TestCircleArea:
    def test_unit_circle(self):
        assert circle_area(1) == pytest.approx(math.pi)

    def test_zero_radius(self):
        assert circle_area(0) == 0.0

    def test_large_radius(self):
        assert circle_area(10) == pytest.approx(math.pi * 100)

    def test_negative_radius_raises(self):
        with pytest.raises(ValueError, match="negative"):
            circle_area(-1)


class TestRectangleArea:
    def test_square(self):
        assert rectangle_area(5, 5) == 25

    def test_rectangle(self):
        assert rectangle_area(3, 7) == 21

    def test_zero_dimension(self):
        assert rectangle_area(0, 10) == 0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            rectangle_area(-1, 5)


class TestTriangleArea:
    def test_basic(self):
        assert triangle_area(10, 5) == 25.0

    def test_zero(self):
        assert triangle_area(0, 10) == 0.0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            triangle_area(-3, 4)


class TestSphereVolume:
    def test_unit_sphere(self):
        assert sphere_volume(1) == pytest.approx((4 / 3) * math.pi)

    def test_zero_radius(self):
        assert sphere_volume(0) == 0.0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            sphere_volume(-2)


class TestCylinderVolume:
    def test_basic(self):
        assert cylinder_volume(1, 1) == pytest.approx(math.pi)

    def test_zero_height(self):
        assert cylinder_volume(5, 0) == 0.0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            cylinder_volume(-1, 5)
