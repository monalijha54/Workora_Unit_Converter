"""conversions.py: one function for each conversion, and the table the menu is built from."""

from __future__ import annotations

METRES_PER_MILE = 1609.344
METRES_PER_FOOT = 0.3048
CM_PER_INCH = 2.54
KG_PER_POUND = 0.45359237
GRAMS_PER_OUNCE = 28.349523125

ABSOLUTE_ZERO_C = -273.15


# ------------------------------------------------------------------------------ length
def km_to_miles(km: float) -> float:
    return km * 1000 / METRES_PER_MILE


def miles_to_km(miles: float) -> float:
    return miles * METRES_PER_MILE / 1000


def metres_to_feet(metres: float) -> float:
    return metres / METRES_PER_FOOT


def feet_to_metres(feet: float) -> float:
    return feet * METRES_PER_FOOT


def cm_to_inches(cm: float) -> float:
    return cm / CM_PER_INCH


def inches_to_cm(inches: float) -> float:
    return inches * CM_PER_INCH


def kg_to_pounds(kg: float) -> float:
    return kg / KG_PER_POUND


def pounds_to_kg(pounds: float) -> float:
    return pounds * KG_PER_POUND


def grams_to_ounces(grams: float) -> float:
    return grams / GRAMS_PER_OUNCE


def ounces_to_grams(ounces: float) -> float:
    return ounces * GRAMS_PER_OUNCE


# ------------------------------------------------------------------------------ temperature
def check_not_below_absolute_zero(celsius: float, shown: str):
    if celsius < ABSOLUTE_ZERO_C:
        raise ValueError(f'{shown} is below absolute zero ({ABSOLUTE_ZERO_C} Celsius), so it cannot exist.')


def celsius_to_fahrenheit(celsius: float) -> float:
    check_not_below_absolute_zero(celsius, f'{celsius:.2f} Celsius')
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    celsius = (fahrenheit - 32) * 5 / 9
    check_not_below_absolute_zero(celsius, f'{fahrenheit:.2f} Fahrenheit')
    return celsius


def celsius_to_kelvin(celsius: float) -> float:
    check_not_below_absolute_zero(celsius, f'{celsius:.2f} Celsius')
    return celsius - ABSOLUTE_ZERO_C


def kelvin_to_celsius(kelvin: float) -> float:
    celsius = kelvin + ABSOLUTE_ZERO_C
    check_not_below_absolute_zero(celsius, f'{kelvin:.2f} Kelvin')
    return celsius


# ------------------------------------------------------------------------------ the menu's table
CONVERSIONS = [
    ('Length', 'km', 'miles', km_to_miles),
    ('Length', 'miles', 'km', miles_to_km),
    ('Length', 'm', 'feet', metres_to_feet),
    ('Length', 'feet', 'm', feet_to_metres),
    ('Length', 'cm', 'inches', cm_to_inches),
    ('Length', 'inches', 'cm', inches_to_cm),
    ('Weight', 'kg', 'pounds', kg_to_pounds),
    ('Weight', 'pounds', 'kg', pounds_to_kg),
    ('Weight', 'g', 'ounces', grams_to_ounces),
    ('Weight', 'ounces', 'g', ounces_to_grams),
    ('Temperature', 'Celsius', 'Fahrenheit', celsius_to_fahrenheit),
    ('Temperature', 'Fahrenheit', 'Celsius', fahrenheit_to_celsius),
    ('Temperature', 'Celsius', 'Kelvin', celsius_to_kelvin),
    ('Temperature', 'Kelvin', 'Celsius', kelvin_to_celsius),
]