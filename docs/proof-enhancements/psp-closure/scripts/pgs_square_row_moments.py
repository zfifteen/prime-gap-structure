#!/usr/bin/env python3
"""Finite square-block research checks. Run normally with Python 3 and SymPy.

The moment functions consume supplied data. Only the fixed comparison fixtures
in the last section use reference labels. No generator or native evaluator.
"""
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations_with_replacement, product
from math import comb, prod


def moment(weights, j):
    return sum(c * m**j for m, c in weights.items())


def nine_units(mask, first, second):
    """Enumerate all sorted 9-tuples, allowing repeats. No row labels used."""
    xs = sorted(mask)
    left = defaultdict(list)
    for a, b, c, d in combinations_with_replacement(xs, 4):
        s = a + b + c + d
        if s + 5*d > first:
            continue
        q = a*a + b*b + c*c + d*d
        if 5*(second - q) >= (first - s)**2:
            left[s, q].append((a, b, c, d))
    for i, e in enumerate(xs):
        if 5*e + 4*xs[0] > first:
            break
        for f, g, h, j in combinations_with_replacement(xs[i:], 4):
            s = first - e - f - g - h - j
            if s < 4*xs[0] or s > 4*e:
                continue
            q = second - e*e - f*f - g*g - h*h - j*j
            if 4*q < s*s or q > s*e:
                continue
            for prefix in left.get((s, q), ()):
                if prefix[-1] <= e:
                    yield prefix + (e, f, g, h, j)


def integer_certificate(mask, D):
    """Only the 65 allowed positions and four signed moments enter here."""
    assert len(mask) == 65 and D == [9, 1447, 325357, 77963911]
    candidates = sorted(nine_units(mask, D[1], D[2]))
    assert len(candidates) == len(set(candidates)) == 3195
    assert (3, 19, 75, 138, 196, 216, 231, 283, 286) in candidates
    data = ''.join(' '.join(map(str, row)) + '\n' for row in candidates)
    # Independent recursion on sorted prefixes with the final two slots
    # determined by their sum and squared difference gave this digest.
    assert sha256(data.encode()).hexdigest() == (
        '299713f9dc6eaacb81d9bf3dac59552bcf623102e2381c3f786486aec9dce895')
    errors = [sum(x**3 for x in row) - D[3] for row in candidates]
    assert len(set(errors)) == 3157 and min(map(abs, errors)) == 7560
    assert sum(x % 32768 == 0 for x in errors) == 1
    assert min(min(x % 65536, -x % 65536) for x in errors) == 8
    print('Integer test: 3195 multisets, 3157 cubic sums, min error 7560, mod 65536 distance 8')


def real_certificate(mask, D):
    """Check both sides of the real degree threshold."""
    assert D == [9, 1447, 325357, 77963911, 18881763109, 4471905292567]
    # Nonnegative rational weights that match even the fourth moment.
    model = dict(zip((31, 40, 54, 234, 249), map(Fraction, (
        '40225/14007', '71626/425733', '75763/156975',
        '3807677/1476825', '196918/67925'))))
    assert set(model) <= mask and min(model.values()) > 0
    assert all(moment(model, j) == D[j] for j in range(5))
    # Coefficients of t(t-40)^2(t-240)^2, in ascending order.
    q = [0, 1]
    for a in (40, 40, 240, 240):
        q = [x - a*y for x, y in zip([0]+q, q+[0])]
    assert sum(x*y for x, y in zip(q, D, strict=True)) == -108368046873
    print('Real test: feasible through degree 4, quintic contraction -108368046873')


def three_positions(K, D, E, J):
    """Decode from nine supplied numbers and K. No mask or row labels."""
    assert J == 0 and len(D) == len(E) == 4
    assert all((a-b) % 2 == 0 for a, b in zip(E, D))
    count, p1, p2, p3 = [(a-b)//2 for a, b in zip(E, D)]
    assert count == 3
    e2, rem2 = divmod(p1*p1 - p2, 2)
    e3, rem3 = divmod(p3 - p1*p2 + e2*p1, 3)
    assert rem2 == rem3 == 0
    roots = [m for m in range(1, K+1) if ((m-p1)*m + e2)*m == e3]
    assert len(roots) == 3
    return roots


def differences(values):
    return [b-a for a, b in zip(values, values[1:])]


def endpoint_filter(n, bound):
    """Binomial coefficients of an endpoint polynomial on 0,...,n-1."""
    assert n >= 1 and bound >= 1
    q = Fraction(1)
    weights = []
    for j in range(n):
        nxt = q * Fraction(n-1-j, n+j)
        weights.append(q-nxt)
        q = nxt
        if q * (1 + 4*(n-1)*bound**2) < 1:
            break
    L = len(weights)
    values = [Fraction(0)]*L
    for j, weight in enumerate(weights):
        v = [comb(t, j)*comb(n+j-1-t, j) for t in range(L+j)]
        for _ in range(j):
            v = differences(v)
        c = weight / (comb(n-1, j)*(1-q))
        values = [x+c*y for x, y in zip(values, v, strict=True)]
    coeffs = []
    while values:
        coeffs.append(values[0])
        values = differences(values)
    # Check the entire grid in exact arithmetic using forward differences.
    v = coeffs.copy()
    assert v[0] == 1
    norm = 0
    for _ in range(n-1):
        v = [x+y for x, y in zip(v, v[1:]+[0])]
        norm += v[0]**2
    assert norm == q/(1-q) and 4*(n-1)*bound**2*norm < 1
    return coeffs


def binomial_readings(field, L):
    return [sum(comb(t, j)*x for t, x in enumerate(field)) for j in range(L)]


def recover(n, coeffs, readings):
    """Assumes exact, consistent input moments and the stated field bound."""
    v = list(readings)
    out = []
    for _ in range(n):
        x = round(sum(a*b for a, b in zip(coeffs, v, strict=True)))
        out.append(x)
        v[0] -= x
        for j in range(1, len(v)):
            v[j] -= v[j-1]
    assert not any(v)
    return out


def check_field(field, bound):
    assert max(map(abs, field)) <= bound
    coeffs = endpoint_filter(len(field), bound)
    readings = binomial_readings(field, len(coeffs))
    assert recover(len(field), coeffs, readings) == field
    print('Ordered tau: rows, readings, unsigned payload bits (raw, readings):',
          len(field), len(readings), sum(map(int.bit_length, field)),
          sum(map(int.bit_length, readings)))


# Downstream comparison only. Reconstruct fixed fixtures independently of
# the moment tests. No SymPy or row-level arithmetic in the functions above.
def audit():
    from sympy import factorint, isprime
    from pgs_adversarial_audit_2026_12_24 import cutoff_K, floor_root

    for n in range(1, 8):
        c = endpoint_filter(n, 1)
        for v in product((-1, 0, 1), repeat=n):
            assert recover(n, c, binomial_readings(v, len(c))) == list(v)
    print('Exact short fields: 3279 signed round trips')
    controls = {
        # r: K,U,H,B,bit length of selected product,D0,E0,J,T,offset
        107: (32, 9, 11, 9, 122, -7, 7, 0, 7, 2),
        109: (32, 9, 11, 9, 122, -7, 7, 0, 7, 14),
        16453: (94, 21, 35, 19, 589, -9, 9, 0, 9, 50),
        16631: (94, 21, 35, 19, 589, -9, 11, 0, 10, 30),
        424171123: (395, 65, 151, 53, 3726, 9, 15, 0, 3, 738),
        1000006981: (429, 82, 173, 67, 4904, -6, 30, 0, 18, 72),
        1000000087: (429, 79, 167, 62, 4724, -8, 34, 6, 20, 50),
    }
    for r, expected in controls.items():
        assert isprime(r) and r*r < 2**64
        K = cutoff_K(r)
        assert 1 <= K < r
        # Every row is between consecutive squares. An odd power of a
        # given exponent can occur only if its largest value <= Z is in range.
        Z = r*r-2
        assert all(floor_root(Z, e)**e < r*r-2*K for e in range(3, Z.bit_length(), 2))
        field, prime_rows, selected, profile = [], [], [], []
        s = {}
        H = B = 0
        for m in range(1, K+1):
            x = r*r-2*m
            f = factorint(x)
            assert prod(p**e for p, e in f.items()) == x and all(map(isprime, f))
            field.append(int(prod(e+1 for e in f.values())))
            if isprime(x):
                prime_rows.append(m)
            if min(f) <= K:
                continue
            h = len(f)
            b = sum(p**e > r for p, e in f.items())
            H += h
            B += b
            selected.append(x)
            profile.extend(f.values())
            s[m] = h+b-3
        assert prime_rows == [m for m, c in s.items() if c == -1]
        D = [moment(s, j) for j in range(6)]
        E = [moment({m: c*c for m, c in s.items()}, j) for j in range(4)]
        J = sum(c**3-c for c in s.values())
        obs = (K, len(s), H, B, prod(selected).bit_length(), D[0], E[0], J,
               len(prime_rows), 2*prime_rows[0])
        print(r, obs)
        assert obs == expected
        if r in (107, 109, 16453, 16631):
            assert profile == [1]*H
        if r in (107, 109):
            assert sorted(s.values()) == [-1]*7 + [0]*2
        if r in (16453, 16631):
            assert [m for m, c in s.items() if c > 0] == ([] if r == 16453 else [19])
        assert J % 6 == (E[0]-D[0]) % 2 == 0
        approx = (E[0]-D[0])//2
        assert max(0, approx-J//6) <= len(prime_rows) <= approx
        if J == 0:
            assert approx == len(prime_rows)
        if r == 424171123:
            integer_certificate(set(s), D[:4])
            real_certificate(set(s), D)
            positions = three_positions(K, D[:4], E, J)
            assert positions == prime_rows == [369, 378, 379]
            print('Nine readings:', D[:4], E, J, 'offsets:', [2*m for m in positions])
        if r == 1000000087:
            assert J == 6 and approx == 21 and len(prime_rows) == 20 and s[229] == 2
        if r in (424171123, 1000006981):
            check_field(field, 2*r)
    assert 47**2 - 2*6 == 13**3 and 13 > 6 and 13**3 > 47
    assert floor_root(47**2-2, 3) == 13
    print('Singleton exception: 2197 is a cube. Fixed comparisons only.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O. The finite checks require assertions.')
    audit()
