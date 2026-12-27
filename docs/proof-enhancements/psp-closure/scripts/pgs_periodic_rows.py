#!/usr/bin/env python3
"""PGS periodic row tests. Python 3.10+ with the standard library.

Run with python3 pgs_periodic_rows.py. The default is self-contained.
With --audit, also compare the fixed input data against independent row
arithmetic using SymPy and the two earlier scripts in this directory.
This is a standalone experiment on supplied readings, dated 2026-12-27.
The fixture definitions and the three previously known offsets come from
https://github.com/zfifteen/prime-gap-structure/blob/8959e6c5ca0e017009f95b19ee445c15ceda97e8/docs/proof-enhancements/psp-closure/square-row-moments-2026-12-26.md

For x_m = r^2 - 2m, 1 <= m <= K < r, use the note's retained rows.
Their prime divisors exceed K and proper powers have been removed.
With one maximal power per prime base, h counts the components and b
counts those above r. The signed weight s = h+b-3 is -1 on prime rows
and nonnegative on retained composites. Omitted rows have zero weight.
All prime rows in these windows survive. This program sums supplied weights.
Computing the same totals independently of the weights remains open here.

If C[a] is the sum of weights in class a modulo q, each negative unit
requires a prime. Thus L = sum(max(0,-C[a])) <= T, the number of primes.
Also T <= A = (sum(s^2)-sum(s))/2, since s*(s-1)/2 contributes 1 on
a prime and a nonnegative integer on every other row. When L=A no
negative class has any positive weight and no other class has a prime.
If every negative class has total -1, its signed first moment is minus
its unique prime position. This decoder never sees individual weights.

The log coordinates and periodic groups are finite experiments inspired by
Synthetic arithmetic cohomology I and IV. No result about L-functions is
needed. Periods were explored on the record window. They are not universal.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import cos, fsum, log1p, pi

RECORD = 424171123
MASK = (3, 19, 25, 28, 31, 34, 39, 40, 43, 54, 75, 76, 78, 81, 88,
        103, 106, 108, 120, 130, 138, 139, 144, 154, 159, 165, 169, 174,
        175, 190, 195, 196, 208, 210, 216, 220, 231, 234, 235, 243, 249,
        256, 258, 265, 274, 283, 286, 291, 298, 300, 313, 325, 334, 336,
        349, 351, 369, 370, 375, 378, 379, 381, 385, 388, 391)

# Fixed sparse signed fields. Each tuple gives K, +1 units, -1 units.
# Repeated position 229 carries +2. Zero rows are omitted.
FIELDS = {
    107: (32, (), (1, 3, 6, 13, 19, 25, 28)),
    109: (32, (), (7, 9, 21, 24, 25, 27, 30)),
    16453: (94, (), (25, 39, 46, 49, 66, 73, 88, 90, 93)),
    16631: (94, (19,), (15, 31, 36, 45, 52, 64, 70, 76, 82, 85)),
    RECORD: (395, (3, 39, 40, 159, 190, 195, 256, 274, 313, 349, 370, 385),
             (369, 378, 379)),
    1000006981: (429, (1, 31, 76, 120, 132, 142, 171, 199, 286, 325, 331, 391),
                 (36, 100, 156, 160, 174, 204, 232, 234, 237, 310, 322, 334,
                  367, 385, 405, 406, 411, 426)),
    1000000087: (429, (18, 105, 213, 225, 229, 229, 235, 258, 271, 276, 319, 378),
                 (25, 34, 54, 70, 130, 150, 153, 165, 171, 196, 208, 238,
                  241, 243, 291, 294, 363, 399, 421, 426)),
}


def supplied(r):
    k, plus, minus = FIELDS[r]
    assert len(set(minus)) == len(minus) and set(plus).isdisjoint(minus)
    assert all(1 <= m <= k for m in plus + minus)
    s = Counter(plus)
    s.subtract(minus)
    return s


def groups(s, q, degree=0):
    totals = [0] * q
    for m, weight in s.items():
        totals[m % q] += weight * m**degree
    return tuple(totals)


def lower(c):
    return sum(max(0, -v) for v in c)


def split_bound(parent, residue, modulus):
    """A parent group with total c >= 0 splits into totals b and c-b.

    If b is congruent to d modulo M with 0 <= d < M, then b >= d or
    b <= d-M. In the first case its sibling needs at least d-c primes
    when d > c. In the second case this child needs at least M-d.
    Use the weaker of these two lower bounds. This is sharp for the
    unrestricted integer totals. Actual arithmetic may impose more.
    """
    assert parent >= 0 and 0 <= residue < modulus
    return max(0, min(residue - parent, modulus - residue))


def decode(k, c, energy, first):
    """Use only the totals, energy and requested negative-class moments."""
    assert sum(c) <= energy and (energy - sum(c)) % 2 == 0
    if 2 * lower(c) != energy - sum(c) or min(c) < -1:
        return None
    positions = []
    for a, val in enumerate(c):
        if val == -1:
            m = -first[a]
            assert 1 <= m <= k and m % len(c) == a
            positions.append(m)
    return sorted(positions)


def allocations(mask, total, squares):
    """Split each nondecreasing nine-tuple uniquely after four entries.

    If the remaining five numbers have sum R and square sum H, then
    R >= 5*d for last prefix entry d, and R^2 <= 5*H. This is only
    an abstract test. Feasibility does not establish arithmetic realizability.
    """
    index = defaultdict(list)
    for x in combinations_with_replacement(mask, 4):
        rem = total - sum(x)
        if rem < 5 * x[-1]:
            continue
        rest = squares - sum(v*v for v in x)
        if rem*rem <= 5*rest:
            index[rem, rest].append(x)
    for i, m in enumerate(mask):
        if 5*m + 4*mask[0] > total:
            break
        for a, b, c, d in combinations_with_replacement(mask[i:], 4):
            key = m+a+b+c+d, m*m+a*a+b*b+c*c+d*d
            for x in index.get(key, ()):
                if x[-1] <= m:
                    yield x + (m, a, b, c, d)


def replay(s):
    assert len(set(MASK)) == len(MASK) == 65 and set(s) <= set(MASK)
    moments = [groups(s, 1, j)[0] for j in range(4)]
    assert moments == [9, 1447, 325357, 77963911]
    models = list(allocations(MASK, *moments[1:3]))
    assert len(models) == len(set(models)) == 3195
    assert all(sum(m**3 for m in t) != moments[3] for t in models)
    counts = [len(models)]
    for q in range(2, 7):
        target = groups(s, q)
        models = [x for x in models if groups(Counter(x), q) == target]
        counts.append(len(models))
        if q == 5:
            # A surviving nonnegative model, even with the same energy.
            witness = (25, 54, 76, 108, 130, 235, 235, 235, 349)
            assert witness in models and sum(v*v for v in Counter(witness).values()) == 15
            parent, child = groups(s, 3)[0], groups(s, 6)[0]
            assert (parent, child) == (2, -1)
            options = Counter(groups(Counter(x), 6)[0] for x in models)
            assert options == {0: 73, 1: 68, 2: 16}
            for width, expected in [(1, 68), (2, 0)]:
                mod = 2**width
                residue = child % mod
                remaining = sum(n for b, n in options.items() if b % mod == residue)
                assert remaining == expected
                print("Low bits", width, "residue", residue, "survivors", remaining)
            # This implication uses just the parent total and two child bits.
            assert split_bound(parent, child % 4, 4) == 1
            assert split_bound(parent, child % 2, 2) == 0
    assert counts == [3195, 2900, 908, 382, 157, 0]
    print("Candidates with moments 0..2, adding periods 2..6 cumulatively", counts)


def log_test(r, k, s, q):
    """Recover integer class totals by a scaled logarithmic shift.

    Write B=r^2 and y_m=-(B/2) log(1-2m/B). Replacing y_m by m below
    gives the exact class sum by the geometric series. The logarithm
    series yields 0 <= y_m-m <= K^2/(B-2K). Cosine is 1-Lipschitz.
    Averaging the q angular frequencies and using sum |s| <= sum s^2
    gives error <= pi*(q-1)/q * energy*K^2/(B-2K) in real arithmetic.
    The rational upper bound uses pi < 22/7. Ordinary floats below
    only illustrate the projection. Exact row totals are the control.
    """
    b = r*r
    energy = sum(w*w for w in s.values())
    limit = Fraction(22*(q-1)*energy*k*k, 7*q*(b-2*k))
    assert limit < Fraction(1, 2)
    y = {m: -0.5*b*log1p(-2*m/b) for m in s}
    projected = [fsum(w*cos(2*pi*j*(y[m]-a)/q)
                      for m, w in s.items() for j in range(q))/q
                 for a in range(q)]
    assert tuple(map(round, projected)) == groups(s, q)
    print("Period", q, "analytic shift error at most", f"{float(limit):.6g}")


def distances(r, mask):
    """Check logarithmic distances exactly by comparing rational ratios.

    With B odd, B>K^2 and B>2K, equality of two ratios for i<j and u<v
    gives B*(i+v-j-u)=2*(i*v-j*u). Then B divides i*v-j*u, whose
    magnitude is smaller than B. Both differences vanish. Equal sums
    and products force the same unordered pair {i,v}={j,u}, whence
    i=u and j=v. This does not require any primality assumption.
    """
    b = r*r
    assert r % 2 == 1 and 1 <= min(mask) <= max(mask) < r
    ratios = sorted(Fraction(b-2*i, b-2*j) for i, j in combinations(mask, 2))
    assert len(ratios) == len(set(ratios))
    delta = min((y-x)/x for x, y in zip(ratios, ratios[1:]))
    linear = len({j-i for i, j in combinations(mask, 2)})
    print(len(mask), "rows, linear and log distances", linear, len(ratios),
          "closest log spacing", f"{log1p(delta):.6g}")
    return linear, len(ratios)


def main():
    print("Root        L1  L6  L9 L12  T   A")
    actual = []
    for r, (k, _, negatives) in FIELDS.items():
        s = supplied(r)
        energy = sum(v*v for v in s.values())
        cap = (energy - sum(s.values())) // 2
        t = len(negatives)
        bounds = [lower(groups(s, q)) for q in range(1, k+1)]
        assert all(0 <= n <= t <= cap for n in bounds) and bounds[-1] == t
        assert all(bounds[i-1] <= bounds[j-1]
                   for i in range(1, k+1) for j in range(i, k+1, i))
        for q in range(1, k+1):
            c, first = groups(s, q), groups(s, q, 1)
            got = decode(k, c, energy, {i: first[i] for i, v in enumerate(c) if v < 0})
            if got is not None:
                assert got == list(negatives)
        line = [bounds[q-1] for q in (1, 6, 9, 12)] + [t, cap]
        actual.append(line)
        print(f"{r:<11}", *(f"{v:3d}" for v in line))
    assert actual == [
        [7, 7, 7, 7, 7, 7], [7, 7, 7, 7, 7, 7], [9, 9, 9, 9, 9, 9],
        [9, 9, 9, 9, 10, 10], [0, 1, 2, 3, 3, 3],
        [6, 10, 8, 10, 18, 18], [8, 10, 12, 13, 20, 21],
    ]
    s = supplied(RECORD)
    for q in (2, 3, 6, 9, 12):
        print("Period", q, "signed sums", groups(s, q))
    assert groups(s, 6) == (-1, 2, 0, 3, 5, 0)
    assert [lower(groups(s, q)) for q in range(1, 6)] == [0]*5
    assert groups(s, 12) == (0, 3, 0, 4, 2, 0, -1, -1, 0, -1, 3, 0)
    c = groups(s, 12)
    first = groups(s, 12, 1)
    moments = {a: first[a] for a, v in enumerate(c) if v < 0}
    energy = sum(v*v for v in s.values())
    assert energy == 15 and moments == {6: -378, 7: -379, 9: -369}
    positions = decode(395, c, energy, moments)
    assert positions == [369, 378, 379]
    print("Recovered offsets using supplied class moments", [2*m for m in positions])
    replay(s)
    for q in (6, 9, 12):
        log_test(RECORD, 395, s, q)
    assert distances(RECORD, MASK) == (364, 2080)
    assert distances(RECORD, range(1, 396)) == (394, 77815)
    check_small_cases()
    print("Finite replay only. Independent evaluation and universal proximity remain open.")


def check_small_cases():
    # Signed inputs include repeated positive load and partial cancellation.
    cases = 0
    for weights in product(range(-1, 4), repeat=6):
        s = dict(enumerate(weights, 1))
        energy = sum(w*w for w in weights)
        expected = [m for m, w in s.items() if w == -1]
        for q in range(1, 7):
            c = groups(s, q)
            assert lower(c) <= len(expected) <= (energy - sum(c)) // 2
            got = decode(6, c, energy, groups(s, q, 1))
            if got is not None:
                assert got == expected
            cases += 1
    assert cases == 93750
    # Brute force includes the congruent values nearest both sides of [0,c].
    splits = 0
    for c in range(18):
        for modulus in range(1, 33):
            for residue in range(modulus):
                choices = range(residue - modulus, c + modulus + 1, modulus)
                best = min(max(0, -b) + max(0, b-c) for b in choices)
                assert split_bound(c, residue, modulus) == best
                splits += 1
    assert splits == 9504
    print("Synthetic group checks", cases, "and split checks", splits)


def audit_fixtures():
    """Downstream comparison only. Nothing here supplies the decoder."""
    from math import prod
    from sympy import factorint, isprime
    from pgs_adversarial_audit_2026_12_24 import cutoff_K
    from pgs_square_row_moments import integer_certificate

    for r, (k, _, _) in FIELDS.items():
        assert isprime(r) and cutoff_K(r) == k < r and r*r < 2**64
        rows = {}
        for m in range(1, k+1):
            x = r*r - 2*m
            factors = factorint(x)
            assert prod(p**e for p, e in factors.items()) == x
            assert all(isprime(p) for p in factors)
            if min(factors) <= k or (len(factors) == 1 and max(factors.values()) > 1):
                assert not isprime(x)
                continue
            large = sum(p**e > r for p, e in factors.items())
            rows[m] = len(factors) + large - 3
            assert (rows[m] == -1) == isprime(x)
        assert {m: w for m, w in rows.items() if w} == dict(supplied(r))
        if r == RECORD:
            assert tuple(rows) == MASK
            integer_certificate(set(rows), [groups(rows, 1, j)[0] for j in range(4)])
        print("Reference comparison", r, "retained rows", len(rows))


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Replay the finite periodic row tests.")
    parser.add_argument("--audit", action="store_true",
                        help="also rebuild the seven reference inputs using SymPy")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    main()
    if args.audit:
        audit_fixtures()
