"""Unit conversion utilities."""


def kg_to_lb(kg):
    """Convert kilograms to pounds.

    Raises:
        TypeError: If kg is not a number.
        ValueError: If kg is negative.
    """
    if not isinstance(kg, (int, float)):
        raise TypeError("Weight must be a number")
    if kg < 0:
        raise ValueError("Weight cannot be negative")
    return kg * 2.20462


def lb_to_kg(lb):
    """Convert pounds to kilograms.

    Raises:
        TypeError: If lb is not a number.
        ValueError: If lb is negative.
    """
    if not isinstance(lb, (int, float)):
        raise TypeError("Weight must be a number")
    if lb < 0:
        raise ValueError("Weight cannot be negative")
    return lb / 2.20462


def km_to_miles(km):
    """Convert kilometers to miles.

    Raises:
        TypeError: If km is not a number.
        ValueError: If km is negative.
    """
    if not isinstance(km, (int, float)):
        raise TypeError("Distance must be a number")
    if km < 0:
        raise ValueError("Distance cannot be negative")
    return km * 0.621371


def miles_to_km(miles):
    """Convert miles to kilometers.

    Raises:
        TypeError: If miles is not a number.
        ValueError: If miles is negative.
    """
    if not isinstance(miles, (int, float)):
        raise TypeError("Distance must be a number")
    if miles < 0:
        raise ValueError("Distance cannot be negative")
    return miles / 0.621371


def liters_to_gallons(liters):
    """Convert liters to US gallons.

    Raises:
        TypeError: If liters is not a number.
        ValueError: If liters is negative.
    """
    if not isinstance(liters, (int, float)):
        raise TypeError("Volume must be a number")
    if liters < 0:
        raise ValueError("Volume cannot be negative")
    return liters * 0.264172


def gallons_to_liters(gallons):
    """Convert US gallons to liters.

    Raises:
        TypeError: If gallons is not a number.
        ValueError: If gallons is negative.
    """
    if not isinstance(gallons, (int, float)):
        raise TypeError("Volume must be a number")
    if gallons < 0:
        raise ValueError("Volume cannot be negative")
    return gallons / 0.264172
