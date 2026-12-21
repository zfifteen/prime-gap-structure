#!/usr/bin/env python3
"""Standalone exact proof-support audit. Classical checks are NOT PGS inference."""
from fractions import Fraction
from functools import lru_cache
from math import factorial, isqrt, prod

SOURCE = "eb884bcc184aa8d362f644b4c1dc6e6a03be2482"
R = 1000006981
P = 1000013962048734289
Q = 1000013962048734389
# Supplied proper divisors for all odd interior rows (offsets 2,4,...,98).
ODD_DIVISORS = (
    3, 19, 5, 3, 3691, 9967, 3, 5, 298349, 3, 7, 9901, 3, 1579,
    29, 3, 35697317, 5, 3, 192239, 19, 3, 5, 48163, 3, 139, 17, 3,
    11, 23, 3, 7, 5, 3, 1201, R, 3, 5, 7, 3, 373, 13, 3, 17, 2411,
    3, 89, 5, 3,
)
# Complete factorization of n-1 and a Lucas order witness.
CERT = {
    4416421: (2, ((2, 2), (3, 1), (5, 1), (73607, 1))),
    563611663: (5, ((2, 1), (3, 3), (1487, 1), (7019, 1))),
    1000006981: (14, ((2, 2), (3, 1), (5, 1), (7, 1), (17, 1), (140057, 1))),
    1085423789171: (2, ((2, 1), (5, 1), (7, 1), (3511, 1), (4416421, 1))),
    45587799145183: (5, ((2, 1), (3, 1), (7, 1), (1085423789171, 1))),
    P: (14, ((2, 4), (3, 1), (457, 1), (45587799145183, 1))),
    Q: (2, ((2, 2), (7, 2), (19, 1), (37, 1), (79, 1), (163, 1), (563611663, 1))),
}


@lru_cache(maxsize=None)
def small_prime(n):
    assert n < 1_000_000
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


@lru_cache(maxsize=None)
def prove_prime(n):
    if n < 1_000_000:
        assert small_prime(n), n
        return True
    g, factors = CERT[n]
    assert 1 < g < n
    assert len({p for p, _ in factors}) == len(factors)
    assert all(k > 0 and 2 <= p < n and prove_prime(p) for p, k in factors)
    assert prod(p ** k for p, k in factors) == n - 1
    assert pow(g, n - 1, n) == 1
    assert all(pow(g, (n - 1) // p, n) != 1 for p, _ in factors)
    return True


def exact_gap():
    assert prove_prime(R) and prove_prime(P) and prove_prime(Q)
    w = R * R
    assert P > 10**18 and Q - P == 100 and w - P == 72
    assert len(ODD_DIVISORS) == (Q - P) // 2 - 1
    for n in range(P + 1, Q):
        d = 2 if n % 2 == 0 else ODD_DIVISORS[(n - P) // 2 - 1]
        assert 1 < d < n and n % d == 0
    assert (R - 1)**2 < P < w < Q < (R + 1)**2
    # Unique square has tau=3 since R is prime. Every other composite has tau>=4.
    ell = 1201
    assert small_prime(ell) and (w - 2) % ell == 0
    assert all((w - 2) % d for d in range(2, ell))
    assert R % 105 == 1  # the simple covering for K=3
    for m in (2, 3):
        assert (w - 2*m) % (2*m - 1) == 0
    for m in (1, 2, 3):
        assert (w + 2*m) % (2*m + 1) == 0
    # Rational enclosure for e: S_8 < e < S_8 + (1/9!)*(10/9).
    s = sum((Fraction(1, factorial(i)) for i in range(9)), Fraction(0))
    elo, ehi = s, s + Fraction(10, 9 * factorial(9))
    assert ehi**41 < w < elo**42
    assert ehi**41 < Q < elo**42
    # Thus C(w), C(Q) in [841,882], M(w)<=441. No log-squared violation.
    assert ell > 882
    h = R - ell
    adjustment = (w - 2)//ell - (R + h)
    assert h % 2 == adjustment % 2 == 0 and h > isqrt(R) and adjustment > 0
    assert h*h + adjustment*(h-R) == 2
    print("exact gap:", P, Q, "root", R, "offsets", w-P, Q-w)
    print("rough m=1:", ell, (w-2)//ell, "h", h, "d", adjustment,
          "C in [841,882]; M<=441; no PSP violation")


def crt_controls():
    # Explicit residues; construction control only. No claim about a prime
    # in the resulting class or about its actual gap without further proof.
    for k in (1, 2, 3, 4, 8, 16, 32):
        ps = [p for p in range(3, 2*k+2, 2) if small_prime(p)]
        pp = prod(ps)
        ell = next(p for p in range(2*k+2, 1000)
                   if p % 8 == 1 and small_prime(p))
        a = next(x for x in range(1, ell) if x*x % ell == 2)
        modulus = pp * ell
        b = (1 + pp * ((a-1)*pow(pp, -1, ell) % ell)) % modulus
        root = b + modulus  # not asserted prime
        for m in range(1, k+1):
            for sign in (-1, 1):
                n = root*root + sign*2*m
                assert any(n % t == 0 and n > t for t in ps+[ell])
        print("CRT covering:", k, "modulus bits", modulus.bit_length(), "ell", ell)

    # Finite independent-event polynomial: exact Bonferroni truncation.
    # This checks signs only, not distribution of primes over growing moduli.
    g = []
    for t in range(3, 1000, 2):
        if small_prime(t):
            rho = sum(x*x % t == 2 % t for x in range(1, t))
            g.append(Fraction(rho, t-1))
    e = [Fraction(1)] + [Fraction(0)]*len(g)
    for x in g:
        for j in range(len(g), 0, -1):
            e[j] += x*e[j-1]
    v = prod(1-x for x in g)
    for k in range(1, 12):
        bound = sum((-1)**j*e[j] for j in range(k+1))
        assert (bound <= v if k % 2 else bound >= v)
        assert abs(bound-v) <= sum(e[k+1:])
    assert sum((-1)**j*x for j, x in enumerate(e)) == v
    print("Bonferroni sign and remainder controls:", len(g), "odd primes, 11 truncations")

    # Count roots via affine parametrization, including negative square shifts.
    ell = 17
    counts = 0
    for t in range(3, 100, 2):
        if t == ell or not small_prime(t):
            continue
        for u in range(-20, 21):
            if u == 0 or abs(u) >= t:
                continue
            roots = {x for x in range(t) if (x*x+u) % t == 0}
            assert 0 not in roots
            avoid = {j for j in range(t) if (6+ell*j) % t in roots | {0}}
            assert len(avoid) == 1+len(roots) <= 3
            counts += 1
    print("affine sieve disjoint-root controls:", counts)


def gwr_controls():
    proper = {n: [d for d in range(2, n) if n % d == 0]
              for n in range(4, 101)}
    windows = keys = 0
    for w in range(5, 101):
        for k in range(4, w):
            H, m = w-k, isqrt(w)
            seen = set()
            for n in range(k, w):
                for d in proper[n]:
                    a = min(d, n//d)
                    j, side = (n-k)//a, int(d > n//d)
                    assert 2 <= a <= m and 0 <= j <= (H-1)//a
                    key = (a, j, side)
                    assert key not in seen
                    seen.add(key)
                    assert d == (n//a if side else a)
            capacity = 2*sum((H-1)//a+1 for a in range(2, m+1))
            assert len(seen) <= capacity <= 2*sum(
                (Fraction(H,a)+1 for a in range(2,m+1)), Fraction(0))
            windows += 1
            keys += len(seen)
    tangent = 0
    for w in range(4, 501):
        for H in range(1, (w-1)//2+1):
            k, A, B = w-H, w-2*H, 2*H
            assert A > 0 and B > 0
            assert A*(Fraction(w,k)-1)+B*(Fraction(w,2*k)-1) == 0
            tangent += 1
    print("GWR incidence windows, keys, tangent identities:", windows, keys, tangent)


if __name__ == "__main__":
    print("Pinned source:", SOURCE)
    exact_gap()
    crt_controls()
    gwr_controls()
    print("All local exact proof-support checks completed.")
