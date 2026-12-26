"""Compare a regenerated Orion design result with its stored record."""
# numpy picks different vector instructions on different processors, which moves
# the last digit or two of some results. Floats may differ by one part in a
# billion. Structure, counts, flags and text must still match exactly.

from __future__ import annotations

import math

RELATIVE = 1e-9
ABSOLUTE = 1e-12


def _leaf(actual, expected, where: str) -> str:
    """Compare two plain values."""
    if isinstance(actual, float) and math.isclose(actual, expected, rel_tol=RELATIVE, abs_tol=ABSOLUTE):
        return ""
    return "" if actual == expected else f"{where}: {actual!r} is not {expected!r}"


def _children(value):
    """Return the keys or indexes of a container, or None for a plain value."""
    if isinstance(value, dict):
        return sorted(value)
    return list(range(len(value))) if isinstance(value, list) else None


def difference(actual, expected, where: str = "result") -> str:
    """Describe the first real difference, or return an empty string."""
    if type(actual) is not type(expected):
        return f"{where}: {type(actual).__name__} is not {type(expected).__name__}"
    children = _children(actual)
    if children is None:
        return _leaf(actual, expected, where)
    if children != _children(expected):
        return f"{where}: keys or length differ"
    nested = (difference(actual[key], expected[key], f"{where}.{key}") for key in children)
    return next((found for found in nested if found), "")
