"""JavaScript text rules that ported code must reproduce exactly.

Hashes and stored JSON text are compared across the JavaScript and Python
versions, so numbers, strings and key order must be written the same way.
"""

from __future__ import annotations

import json
import math
import re
from decimal import Decimal

from concord.validation import MAX_SAFE_INTEGER

_SURROGATE = re.compile(f"[{chr(0xD800)}-{chr(0xDFFF)}]")


def is_index_key(key: str) -> bool:
    """True for keys JavaScript treats as array indexes: "0", "7", "42", not "07"."""
    return len(key) <= 10 and key.isascii() and key.isdigit() and (key == "0" or key[0] != "0") and int(key) < 2**32 - 1


def javascript_number(value: float) -> str:
    """Write a decimal number the way JavaScript's ``String(number)`` does."""
    if value == 0:
        return "0"
    sign = "-" if value < 0 else ""
    _, digit_tuple, exponent = Decimal(float.__repr__(abs(value))).as_tuple()
    digits = "".join(map(str, digit_tuple)).rstrip("0")
    point = len(digit_tuple) + exponent  # the value is 0.<digits> x 10**point
    count = len(digits)
    if count <= point <= 21:
        return sign + digits + "0" * (point - count)
    if 0 < point <= 21:
        return sign + digits[:point] + "." + digits[point:]
    if -6 < point <= 0:
        return sign + "0." + "0" * -point + digits
    power = point - 1
    mantissa = digits if count == 1 else digits[0] + "." + digits[1:]
    return f"{sign}{mantissa}e{'+' if power > 0 else '-'}{abs(power)}"


def javascript_string(value: str) -> str:
    """Write text the way ``JSON.stringify`` does, including half surrogate pairs.

    JavaScript writes a lone surrogate as an escape (``\\ud800``) and a proper
    pair as the character itself. Python can hold a pair as two separate code
    points, so they are joined first.
    """
    joined = str.encode(value, "utf-16-le", "surrogatepass").decode("utf-16-le", "surrogatepass")
    text = json.dumps(joined, ensure_ascii=False)
    return _SURROGATE.sub(lambda found: f"\\u{ord(found.group()):04x}", text)


def parse_whole_number(text: str) -> int | float:
    """Read a stored whole number as JavaScript would: exactly, or as the nearest decimal."""
    if text == "-0":
        return -0.0
    if len(text) <= 17:
        number = int(text)
        if -MAX_SAFE_INTEGER <= number <= MAX_SAFE_INTEGER:
            return number
    return float(text)


def parse_json(text: str) -> object:
    """Read JSON text as JavaScript's ``JSON.parse`` would: no NaN or Infinity, numbers as JavaScript holds them."""

    def refuse(name: str) -> object:
        raise ValueError(f"{name} is not JSON")

    return json.loads(text, parse_int=parse_whole_number, parse_constant=refuse)


def to_string(value: object) -> str:
    """JavaScript's ``String(value)`` for plain JSON data.

    An object with its own ``toString`` key cannot be converted (no JSON value
    is callable), so JavaScript throws ``TypeError``; so does this.
    """
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, str):
        return value
    if isinstance(value, int):
        return int.__repr__(value)
    if isinstance(value, float):
        if math.isnan(value):
            return "NaN"
        if math.isinf(value):
            return "Infinity" if value > 0 else "-Infinity"
        return javascript_number(value)
    if isinstance(value, list):
        return ",".join("" if item is None else to_string(item) for item in value)
    if isinstance(value, dict):
        if "toString" in value:
            raise TypeError("Cannot convert object to primitive value")
        return "[object Object]"
    return str(value)
