"""Exact bounded PGS audit for the 2026-12-19 research note.

Classical arithmetic below is downstream audit only, not a PGS generator.
No nth-prime prediction or validation. Python standard library.
"""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod

ROOT_LIMIT = 20_000
M = 32
H_VALUES = (8, 32, 64)


def primes_through(limit):
    marks = bytearray(b"\x01") * (limit + 1)
    marks[:2] = b"\x00\x00"
    for k in range(2, isqrt(limit) + 1):
        if marks[k]:
            marks[k*k::k] = b"\x00" * ((limit-k*k)//k + 1)
    return [k for k in range(2, limit+1) if marks[k]]


DIVISOR_LIMIT = 2 * ROOT_LIMIT + 5
PRIMES = primes_through(DIVISOR_LIMIT)


def is_prime_exact(n):
    if n < 2:
        return False
    assert isqrt(n) <= DIVISOR_LIMIT
    for ell in PRIMES:
        if ell*ell > n:
            break
        if n % ell == 0:
            return False
    return True


def enclosing_gap(r):
    x = r*r
    p = x-2
    while not is_prime_exact(p):
        p -= 2
    q = x+2
    while not is_prime_exact(q):
        q += 2
    return p, q


def least_factor(n):
    assert isqrt(n) <= DIVISOR_LIMIT
    for ell in PRIMES:
        if ell*ell > n:
            return n
        if n % ell == 0:
            return ell
    raise AssertionError(n)


def tau_small(n):
    return sum(1 + (a*a != n) for a in range(1, isqrt(n)+1) if n % a == 0)


# 1. Exact CRT finite-set control. Count allowed reduced root classes
#    explicitly; this is not a simulation of prime distribution.
mods = (17, 41, 73)
assert all(is_prime_exact(ell) and ell % 8 == 1 for ell in mods)
Q = prod(mods)
allowed = total = 0
for a in range(Q):
    if gcd(a, Q) != 1:
        continue
    total += 1
    if all((a*a-2) % ell for ell in mods):
        allowed += 1
expected = prod(ell-3 for ell in mods)
assert total == prod(ell-1 for ell in mods) and allowed == expected
print("CRT control", Q, "reduced classes", total, "survivors", allowed,
      "ratio", Fraction(allowed, total))

small_odd = [ell for ell in PRIMES if 2 < ell <= M]
density = prod(Fraction(ell-1-sum((a*a-2) % ell == 0
                                  for a in range(1, ell)), ell-1)
               for ell in small_odd)
assert density > 0
print("fixed M=32 rough m=1 relative density formula", density)

# 2. Full-gap fixed-window control. Unlike r=83, this is an actual
#    first-square winner with all 32 fixed odd rows activated.
r = 4909
p, q = enclosing_gap(r)
x = r*r-2
ell = least_factor(x)
h, d = r-ell, x//ell-(r+(r-ell))
assert is_prime_exact(r) and (p, q) == (24098209, 24098287)
assert all(not is_prime_exact(n) for n in range(p+1, q))
assert (r-1)**2 < p < r*r < q < (r+1)**2
assert r*r-p == 72 > 2*M
assert x == 191*126169 and ell == 191 and ell > M
assert h > 0 and d > 0 and h*h > r and h*h+d*(h-r) == 2
assert r >= 4  # m=1 <= floor(sqrt(r)/2)
# 2^24 < r^2,q < 2^25 and 2/3 < log 2 < 7/10 imply
# 128 < log(n)^2/2 < 1225/8, so 129 <= C(n) <=154.
assert 2**24 < r*r < q < 2**25
assert Fraction(24*2, 3)**2/2 == 128
assert Fraction(25*7, 10)**2/2 < 154
assert 72 < 129 and 154//2 < ell
print("full-gap fixed control", r, p, q, "offset", r*r-p,
      "least factor", ell, "h", h, "d", d,
      "dynamic C in [129,154]; dynamic activation fails")

# 3. Bounded audit of the density statement, not evidence for its limit.
#    Computing primes here is downstream gap audit only.
roots = [r for r in PRIMES if 3 <= r <= ROOT_LIMIT]
bands = [(3, 1000), (1000, 2000), (2000, 4000),
         (4000, 8000), (8000, 16000), (16000, ROOT_LIMIT+1)]
stats = {band: Counter() for band in bands}
for r in roots:
    band = next(b for b in bands if b[0] <= r < b[1])
    c = stats[band]
    p, q = enclosing_gap(r)
    x = r*r
    c["roots"] += 1
    unique_control = (r-1)**2 < p and q < (r+1)**2
    c["both_integer_square_intervals_have_prime"] += unique_control
    for H in H_VALUES:
        c[f"both_distances_gt_{H}"] += x-p > H and q-x > H
    rough = all((x-2) % ell for ell in small_odd)
    c["m1_rough"] += rough
    c["full_fixed_left_and_rough"] += (x-p > 2*M and rough and
                                       (r-1)**2 < p)
assert sum(c["roots"] for c in stats.values()) == len(roots)
print("bounded root audit (both distances counted jointly)")
print("root range | roots | adjacent-square primes on both sides | D both>8 | >32 | >64 | m1 rough | full left>64 & rough & first")
for band, c in stats.items():
    print(f"[{band[0]},{band[1]}) | {c['roots']} | "
          f"{c['both_integer_square_intervals_have_prime']} | "
          + " | ".join(str(c[f"both_distances_gt_{H}"]) for H in H_VALUES)
          + f" | {c['m1_rough']} | {c['full_fixed_left_and_rough']}")

# 4. Exact counterexample to transporting a truncated descent interval
#    into the entire smaller containing prime gap.
assert tau_small(30) == 8
assert is_prime_exact(29) and is_prime_exact(31)
assert [m for m in range(1, 31) if 29 < 3*m < 31] == [10]
assert tau_small(10) == 4
assert [tau_small(n) for n in (8, 9, 10)] == [4, 3, 4]
assert is_prime_exact(7) and is_prime_exact(11)
print("unitary descent control: (29,31), w=30, a=3, J={10}, "
      "containing gap (7,11) winner=9")
