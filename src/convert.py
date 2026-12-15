# UC4 requires Celsius as the default unit when the user omits a choice.
DEFAULT_UNIT = "C"
SUPPORTED_UNITS = {"C", "R", "F", "K"}


def normalize_unit(unit_input):
    """Normalize a temperature unit string into a supported unit code.

    Args:
        unit_input (str): Raw unit input from the user.

    Returns:
        str: One of 'C', 'R', 'F', or 'K'; falls back to DEFAULT_UNIT if unsupported.
    """
    unit = unit_input.strip().upper()
    return unit if unit in SUPPORTED_UNITS else DEFAULT_UNIT


def format_temperature(celsius, unit=DEFAULT_UNIT):
    """Convert a Celsius temperature into the target unit and format it for display.

    Args:
        celsius (float): Temperature value in Celsius (Open-Meteo's default unit).
        unit (str): Target unit code ('C', 'R', 'F', or 'K').

    Returns:
        str: Formatted temperature string rounded to one decimal place.
    """
    if unit == "R":
        return f"{celsius * 4 / 5:.1f}°R"
    if unit == "F":
        return f"{(celsius * 9 / 5) + 32:.1f}°F"
    if unit == "K":
        return f"{celsius + 273.15:.1f} K"
    return f"{celsius:.1f}°C"