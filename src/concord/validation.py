"""Shared input checks, ported from ``src/validation.js``.

The JavaScript rules count and order text by UTF-16 code units and trim a
specific whitespace set. Python's ``len``, ``sorted`` and ``str.strip`` differ
on all three, so the helpers here reproduce the JavaScript behaviour exactly.

Not ported: ``assertDenseArrays``. It rejects JavaScript arrays with holes;
a Python list cannot have holes, so there is nothing to check.
"""

from __future__ import annotations

import re
from datetime import datetime

MAX_IDENTIFIER_LENGTH = 256
MAX_SAFE_INTEGER = 2**53 - 1

# Characters removed by JavaScript's String.prototype.trim (WhiteSpace and
# LineTerminator in ECMAScript). Python's str.strip uses a different set.
_JS_WHITESPACE = frozenset(
    "\t\n\v\f\r \u00a0\u1680"
    "\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200a"
    "\u2028\u2029\u202f\u205f\u3000\ufeff"
)
_CONTROL = re.compile("[\u0000-\u001f\u007f-\u009f]")
_TIME_TEXT = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]{3}Z", re.ASCII)


def utf16_length(value: str) -> int:
    """Length as JavaScript's ``String.length`` reports it."""
    return len(value.encode("utf-16-le", "surrogatepass")) // 2


def utf16_sort_key(value: str) -> bytes:
    """Sort key giving JavaScript's default string order (by UTF-16 code unit)."""
    return value.encode("utf-16-be", "surrogatepass")


def well_formed(value: str) -> bool:
    """True when the text has no unpaired surrogate, so it can be stored as UTF-8."""
    try:
        value.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def attributable(value: object) -> bool:
    """One identifier policy for the population and eligibility boundaries.

    A plain identifier is a string of 1 to 256 UTF-16 code units with no
    leading or trailing whitespace, no C0, DEL or C1 control character, and no
    unpaired surrogate.
    """
    if not isinstance(value, str) or not value:
        return False
    if utf16_length(value) > MAX_IDENTIFIER_LENGTH:
        return False
    if value[0] in _JS_WHITESPACE or value[-1] in _JS_WHITESPACE:
        return False
    # JavaScript accepts half of a surrogate pair here; SQLite cannot store one faithfully.
    return _CONTROL.search(value) is None and well_formed(value)


def blank(value: str) -> bool:
    """True when JavaScript's ``value.trim() === ""`` would be true."""
    return all(character in _JS_WHITESPACE for character in value)


def canonical_timestamp(value: object) -> bool:
    """True for text in the one accepted time form, ``YYYY-MM-DDTHH:MM:SS.mmmZ``.

    The form is fixed width and always UTC, so stored times sort correctly as
    text. The date and time must also be real (no month 13, no 25 o'clock), and
    the year must be 0001 to 9999.
    """
    if not isinstance(value, str) or _TIME_TEXT.fullmatch(value) is None:
        return False
    try:
        datetime.strptime(value, "%Y-%m-%dT%H:%M:%S.%fZ")  # noqa: DTZ007 (checks the date is real; the Z is matched above)
    except ValueError:
        return False
    return True


def dense_array(value: object) -> bool:
    """True for a list. JavaScript's check also rejects holes; lists have none."""
    return isinstance(value, list)


def is_safe_integer(value: object) -> bool:
    """JavaScript's ``Number.isSafeInteger`` for Python ints.

    ``True`` and ``False`` are ints in Python and are refused. Floats are
    refused even when whole: a version or count is never written as 2.0 here.
    """
    return (
        isinstance(value, int)
        and not isinstance(value, bool)
        and -MAX_SAFE_INTEGER <= value <= MAX_SAFE_INTEGER
    )
