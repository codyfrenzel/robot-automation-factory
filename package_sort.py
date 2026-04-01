#!/usr/bin/env python3
"""Package sorting for a robotic automation factory."""

import math
import sys


def sort(width: float, height: float, length: float, mass: float) -> str:
    """Sort a package into the correct dispatch stack.

    Args:
        width:  Package width in cm.
        height: Package height in cm.
        length: Package length in cm.
        mass:   Package mass in kg.

    Returns:
        "STANDARD"  – not bulky and not heavy.
        "SPECIAL"   – bulky or heavy (but not both).
        "REJECTED"  – both bulky and heavy.

    Raises:
        TypeError:  If any argument is not a real number (bool is rejected).
        ValueError: If any argument is not finite or not strictly positive.
    """
    params = {"width": width, "height": height, "length": length, "mass": mass}
    for name, value in params.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{name} must be a number, got {type(value).__name__!r}")
        if not math.isfinite(value):
            raise ValueError(f"{name} must be finite, got {value}")
        if value <= 0:
            raise ValueError(f"{name} must be positive, got {value}")

    bulky = (
        width * height * length >= 1_000_000
        or width >= 150
        or height >= 150
        or length >= 150
    )
    heavy = mass >= 20

    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"


def main(args: list[str] | None = None) -> int:
    """CLI entry point.

    Usage: package_sort.py <width> <height> <length> <mass>
    """
    if args is None:
        args = sys.argv[1:]

    if len(args) != 4:
        print("Usage: package_sort.py <width> <height> <length> <mass>", file=sys.stderr)
        return 1

    try:
        w, h, l, m = (float(a) for a in args)
        print(sort(w, h, l, m))
        return 0
    except (TypeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
