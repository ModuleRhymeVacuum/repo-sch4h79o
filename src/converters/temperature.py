"""Temperature conversion utilities."""


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit.

    Raises:
        TypeError: If celsius is not a number.
    """
    if not isinstance(celsius, (int, float)):
        raise TypeError("Temperature must be a number")
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius.

    Raises:
        TypeError: If fahrenheit is not a number.
    """
    if not isinstance(fahrenheit, (int, float)):
        raise TypeError("Temperature must be a number")
    return (fahrenheit - 32) * 5 / 9


def celsius_to_kelvin(celsius):
    """Convert Celsius to Kelvin.

    Raises:
        TypeError: If celsius is not a number.
        ValueError: If result would be below absolute zero.
    """
    if not isinstance(celsius, (int, float)):
        raise TypeError("Temperature must be a number")
    kelvin = celsius + 273.15
    if kelvin < 0:
        raise ValueError("Temperature below absolute zero is not physical")
    return kelvin


def kelvin_to_celsius(kelvin):
    """Convert Kelvin to Celsius.

    Raises:
        TypeError: If kelvin is not a number.
        ValueError: If kelvin is negative.
    """
    if not isinstance(kelvin, (int, float)):
        raise TypeError("Temperature must be a number")
    if kelvin < 0:
        raise ValueError("Kelvin cannot be negative")
    return kelvin - 273.15
