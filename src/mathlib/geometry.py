"""Geometric calculations."""

import math


def circle_area(radius):
    """Return the area of a circle.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return math.pi * radius ** 2


def rectangle_area(width, height):
    """Return the area of a rectangle.

    Raises:
        ValueError: If width or height is negative.
    """
    if width < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative")
    return width * height


def triangle_area(base, height):
    """Return the area of a triangle.

    Raises:
        ValueError: If base or height is negative.
    """
    if base < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative")
    return 0.5 * base * height


def sphere_volume(radius):
    """Return the volume of a sphere.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return (4 / 3) * math.pi * radius ** 3


def cylinder_volume(radius, height):
    """Return the volume of a cylinder.

    Raises:
        ValueError: If radius or height is negative.
    """
    if radius < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative")
    return math.pi * radius ** 2 * height
