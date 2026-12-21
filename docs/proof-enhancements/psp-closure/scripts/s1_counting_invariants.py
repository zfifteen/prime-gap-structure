#!/usr/bin/env python3
"""Check the local obstruction to the proposed square-row exclusion."""
from math import isqrt


def check_local_row():
    r, m, limit = 83, 1, 32
    row = r * r - 2 * m
    least = next(a for a in range(2, isqrt(row) + 1) if row % a == 0)
    h = r - least
    d = row // least - r - h
    if (least, h, d) != (71, 12, 2):
        raise ValueError("Unexpected factorization")
    if not (least > limit and h * h + h >= r + 2 * m and 4 * m * m <= r):
        raise ValueError("Expected a rough row in the supposedly forbidden range")
    if not (h * h + d * (h - r) == 2 * m < h * h + (h - r)):
        raise ValueError("The coefficient of d must be negative")
    # Row one is inside the gap, but the full 32-row activation is absent.
    if not (6883 < row < r * r < 6899 and r * r - 6883 <= 2 * limit):
        raise ValueError("This example must satisfy the square bound")


if __name__ == "__main__":
    check_local_row()
    print("Local exclusion refuted at r=83 and m=1. Square offset is 6.")
