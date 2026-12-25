"""menu.py: the menu, reading what the user types, and showing the results."""

from __future__ import annotations

import math
import re
from conversions import CONVERSIONS

QUIT_WORDS = {'0', 'q', 'quit', 'exit'}
PROMPT = 'Choose a conversion (0 to quit): '

UNIT_ALIASES = {
    'km': 'km', 'kilometer': 'km', 'kilometers': 'km', 'kilometre': 'km', 'kilometres': 'km',
    'miles': 'miles', 'mile': 'miles', 'mi': 'miles',
    'm': 'm', 'meter': 'm', 'meters': 'm', 'metre': 'm', 'metres': 'm',
    'feet': 'feet', 'foot': 'feet', 'ft': 'feet',
    'cm': 'cm', 'centimeter': 'cm', 'centimeters': 'cm', 'centimetre': 'cm', 'centimetres': 'cm',
    'inches': 'inches', 'inch': 'inches',
    'kg': 'kg', 'kilogram': 'kg', 'kilograms': 'kg',
    'pounds': 'pounds', 'pound': 'pounds', 'lb': 'pounds', 'lbs': 'pounds',
    'g': 'g', 'gram': 'g', 'grams': 'g',
    'ounces': 'ounces', 'ounce': 'ounces', 'oz': 'ounces',
    'celsius': 'Celsius', 'c': 'Celsius', '°c': 'Celsius',
    'fahrenheit': 'Fahrenheit', 'f': 'Fahrenheit', '°f': 'Fahrenheit',
    'kelvin': 'Kelvin', 'k': 'Kelvin',
}

DIRECT_RE = re.compile(r'^(?P<left>.+?)\s*(?:->|→|\bto\b)\s*(?P<target>[A-Za-z°]+)\.?$', re.IGNORECASE)
AMOUNT_UNIT_RE = re.compile(r'^(?P<amount>[+-]?(?:\d[\d,]*\.?\d*|\.\d+))\s*(?P<unit>[A-Za-z°]+)$')


def show_menu(say=print):
    groups: dict[str, list[str]] = {}
    for number, (group, unit_from, unit_to, _) in enumerate(CONVERSIONS, 1):
        groups.setdefault(group, []).append(f'{number:>3}  {unit_from} to {unit_to}')
    width = max(len(line) for lines in groups.values() for line in lines) + 3
    columns = list(groups.items())
    say('Unit converter: choose a number, then type the amount.')
    say(''.join(f'  {group:<{width - 2}}' for group, _ in columns).rstrip())
    for row in range(max(len(lines) for _, lines in columns)):
        cells = [lines[row] if row < len(lines) else '' for _, lines in columns]
        say(''.join(f'{cell:<{width}}' for cell in cells).rstrip())
    say('  0  quit')


def read_choice(text: str) -> int | None:
    cleaned = text.strip().lower()
    if cleaned in QUIT_WORDS:
        return None
    if not cleaned:
        raise ValueError('Please type a menu number from 0 to 14.')
    if not cleaned.isdecimal():
        raise ValueError(f"'{text.strip()}' is not a menu number: type a number from 0 to 14.")
    number = int(cleaned)
    if number < 1 or number > len(CONVERSIONS):
        raise ValueError(f'There is no option {number}: choose a number from 0 to 14.')
    return number


def read_number(text: str) -> float:
    cleaned = text.strip().replace(',', '')
    if not cleaned:
        raise ValueError('Please type an amount, for example 12.5.')
    try:
        value = float(cleaned)
    except ValueError:
        raise ValueError(f"'{text.strip()}' is not a number: type digits only, for example 12.5.") from None
    if not math.isfinite(value):
        raise ValueError(f"'{text.strip()}' is not an amount you can convert: type a normal number, for example 12.5.")
    return value


def parse_conversion_phrase(text: str):
    """Read a phrase like '155 cm to inches' or 'cm to inches'. Return None if it is not a phrase."""
    match = DIRECT_RE.match(text.strip())
    if not match:
        return None

    left = match.group('left').strip()
    target_text = match.group('target').strip()
    target_key = target_text.lower()
    amount_match = AMOUNT_UNIT_RE.match(left)
    amount = None
    if amount_match:
        amount = read_number(amount_match.group('amount'))
        unit_key = amount_match.group('unit').lower()
    else:
        unit_key = left.lower()

    if unit_key not in UNIT_ALIASES or target_key not in UNIT_ALIASES:
        raise ValueError(
            f"Cannot convert '{left}' to '{target_text}': type a menu number from 0 to 14, "
            f"or a conversion like '155 cm to inches'."
        )

    unit_from = UNIT_ALIASES[unit_key]
    unit_to = UNIT_ALIASES[target_key]
    for _, from_name, to_name, convert in CONVERSIONS:
        if from_name == unit_from and to_name == unit_to:
            return amount, unit_from, unit_to, convert

    raise ValueError(
        f'Cannot convert {unit_from} to {unit_to}: choose a menu number from 0 to 14.'
    )


def format_result(amount: float, unit_from: str, result: float, unit_to: str) -> str:
    # Avoid showing a rounded tiny negative result as "-0.00".
    if abs(result) < 0.005:
        result = 0.0
    return f'{amount:.2f} {unit_from} = {result:.2f} {unit_to}'


def run(ask, say) -> int:
    show_menu(say)
    count = 0

    while True:
        try:
            choice_text = ask(PROMPT)
            direct = parse_conversion_phrase(choice_text)
            if direct is not None:
                direct_amount, unit_from, unit_to, convert = direct
                if direct_amount is None:
                    amount = read_number(ask(f'Amount in {unit_from}: '))
                else:
                    amount = direct_amount
            else:
                choice = read_choice(choice_text)
                if choice is None:
                    break

                group, unit_from, unit_to, convert = CONVERSIONS[choice - 1]
                amount_text = ask(f'Amount in {unit_from}: ')
                amount = read_number(amount_text)

            result = convert(amount)
            say(format_result(amount, unit_from, result, unit_to))
            count += 1

        except ValueError as err:
            say(str(err))
        except (EOFError, KeyboardInterrupt):
            break

    return count