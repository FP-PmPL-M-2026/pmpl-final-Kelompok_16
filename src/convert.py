DEFAULT_UNIT = "C"
SUPPORTED_UNITS = {"C", "R", "F", "K"}


def normalize_unit(unit_input):
    unit = unit_input.strip().upper()
    return unit if unit in SUPPORTED_UNITS else DEFAULT_UNIT


def format_temperature(celsius, unit=DEFAULT_UNIT):
    if unit == "R":
        return f"{celsius * 4 / 5:.1f}°R"
    if unit == "F":
        return f"{(celsius * 9 / 5) + 32:.1f}°F"
    if unit == "K":
        return f"{celsius + 273.15:.1f} K"
    return f"{celsius:.1f}°C"