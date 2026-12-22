#!/usr/bin/env python3
"""Exact downstream controls for the Dec 22 PGS research note.

No nth-prime computation, production generator, or cryptographic target.
Only pinned fixtures and bounded arithmetic comparisons.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import isqrt, prod

SOURCE = "4e9f46ab64f04597bc447bb1f339ceebbbf07e3e"
ROOT = 1000006981
P = 1000013962048734289
Q = 1000013962048734389
ODD_DIVISORS = (
    3,19,5,3,3691,9967,3,5,298349,3,7,9901,3,1579,
    29,3,35697317,5,3,192239,19,3,5,48163,3,139,17,3,
    11,23,3,7,5,3,1201,ROOT,3,5,7,3,373,13,3,17,2411,3,89,5,3,
)
CERT = {
    4416421: (2, ((2,2),(3,1),(5,1),(73607,1))),
    563611663: (5, ((2,1),(3,3),(1487,1),(7019,1))),
    ROOT: (14, ((2,2),(3,1),(5,1),(7,1),(17,1),(140057,1))),
    1085423789171: (2, ((2,1),(5,1),(7,1),(3511,1),(4416421,1))),
    45587799145183: (5, ((2,1),(3,1),(7,1),(1085423789171,1))),
    P: (14, ((2,4),(3,1),(457,1),(45587799145183,1))),
    Q: (2, ((2,2),(7,2),(19,1),(37,1),(79,1),(163,1),(563611663,1))),
}


def tau_small(n):
    assert n > 1
    return sum(1 if d*d == n else 2
               for d in range(1, isqrt(n)+1) if n%d == 0)


@lru_cache(None)
def cert_prime(n):
    if n not in CERT and n <= 40000000:
        return n >= 2 and tau_small(n) == 2
    g, fs = CERT[n]
    assert len({p for p,e in fs}) == len(fs)
    assert all(e > 0 and 2 <= p < n and cert_prime(p) for p,e in fs)
    assert prod(p**e for p,e in fs) == n-1
    assert 1 < g < n and pow(g,n-1,n) == 1
    assert all(pow(g,(n-1)//p,n) != 1 for p,e in fs)
    return True


def high_fixture():
    assert all(cert_prime(n) for n in (ROOT,P,Q))
    w = ROOT**2
    assert 10**18 < P < w < Q
    assert (w-P,Q-w) == (72,28)
    assert (ROOT-1)**2 < P < w < Q < (ROOT+1)**2
    assert len(ODD_DIVISORS) == (Q-P)//2-1
    for n in range(P+1,Q):
        d = 2 if n%2 == 0 else ODD_DIVISORS[(n-P)//2-1]
        assert 1 < d < n and n%d == 0
    print("pinned square gap above 10^18:", P, w, Q, "offsets 72,28")


def endpoint_controls():
    observed = []
    for r,p,q in ((571,326023,326057),(2971,8826833,8826863)):
        w = r*r
        assert all(tau_small(n) == 2 for n in (r,p,q))
        assert (r-1)**2 < p < w < q < (r+1)**2
        assert all(tau_small(n) > 2 for n in range(p+1,q))
        assert p < w-6
        word = tuple(tau_small(w-i) for i in range(1,7))
        observed.append((w%105,word,w-p,q-w))
    assert observed == [
        (16,(128,8,4,8,6,8),18,16),
        (16,(128,8,4,8,6,8),8,22)]
    assert 83**2-2 == 71*97 and 2 == 12**2+2*(12-83)
    assert all(tau_small(n) == 2 for n in (83,71,97,6883,6899))
    assert all(tau_small(n)>2 for n in range(6884,6899))
    print("six-displacement endpoint collision:", observed)
    print("r=83 local control: m=1,h=12,d=2; actual offset 6, not 64")


def crt_square(labels,R,K):
    """Reconstruct the squared root, not separate square-root residue signs."""
    y,P0 = 0,1
    for m,ell in labels:
        assert 1 <= m <= K < ell <= R
        assert cert_prime(ell)
        y += P0*((2*m-y)*pow(P0,-1,ell)%ell)
        P0 *= ell
        assert 0 <= y < P0
    assert all(y%ell == 2*m%ell for m,ell in labels)
    return y,P0


def fingerprint_controls():
    labels = ((1,1201),(12,48163),(16,192239),(19,35697317))
    R = 2*ROOT
    for m,ell in labels:
        n = ROOT**2-2*m
        assert P < n < Q and 441 < ell <= ROOT and n%ell == 0 and ell<n
    y,mod = crt_square(labels,R,441)
    assert mod == 396947994949987077169 and mod > R**2
    assert prod(ell for _,ell in labels[:-1]) <= R**2
    assert y == ROOT**2 and isqrt(y) == ROOT
    # Insufficient product: both roots have the same proper label in a true gap.
    for r,p,q in ((11,113,127),(17,283,293)):
        assert tau_small(r) == tau_small(p) == tau_small(q) == 2
        assert (r-1)**2 < p < r*r < q < (r+1)**2
        assert all(tau_small(n)>2 for n in range(p+1,q))
        assert p < r*r-2 < q and (r*r-2)%7 == 0
    y0,mod0 = crt_square(((1,7),),17,1)
    assert (y0,mod0) == (2,7)
    print("CRT labels:", labels, "modulus", mod, "bits", mod.bit_length(),
          "recovered root", isqrt(y))
    print("insufficient-modulus control: roots 11 and 17, identical label (1,7)")


@lru_cache(None)
def atanh_log_bounds(num,den,bits):
    """Bounds for 2 artanh(num/den), 0<=num/den<=1/3, fixed-point integers."""
    assert 0 <= 3*num <= den and bits >= 1
    scale = 1 << bits
    np,dp = num,den
    low = 0
    for j in range(bits):
        low += (2*scale*np)//((2*j+1)*dp)
        np *= num*num
        dp *= den*den
    # Each floor loses <1 unit; the omitted tail is <=3^(-2*bits)<1 unit.
    return low, low+bits+1


@lru_cache(None)
def ln_bounds(n,bits):
    e = n.bit_length()-1
    v = 1 << e
    l2,h2 = atanh_log_bounds(1,3,bits)
    l,h = atanh_log_bounds(n-v,n+v,bits)
    d = 1 << bits
    return Fraction(e*l2+l,d),Fraction(e*h2+h,d)


def right_pin_control():
    # Pinned intervening repo falsification artifact; exact local replay.
    p,q = 9725087,9725141
    assert tau_small(p) == tau_small(q) == 2
    counts = {n:tau_small(n) for n in range(p+1,q)}
    assert min(counts.values()) == 4
    floor_rows = [n for n,d in counts.items() if d == 4]
    assert len(floor_rows) == 5
    assert (floor_rows[0],floor_rows[-1]) == (9725097,9725107)
    l,h = ln_bounds(q,128)
    assert 129 < l*l/2 <= h*h/2 < 130
    assert q-floor_rows[-1] == 34 > max(32,130//4)
    print("dual right-pin control: floor size",len(floor_rows),
          "left offset",floor_rows[0]-p,"right clearance",q-floor_rows[-1],
          "C(q)=130")


def supplied_excess(n,d,B,bits):
    # Audit producer has independently supplied n,d. Decoder receives neither.
    l,h = ln_bounds(n,bits)
    ylo,yhi = l*(d-2)/2,h*(d-2)/2
    unit = Fraction(1,1<<bits)
    y = (int((ylo+yhi)/(2*unit)))*unit
    assert max(abs(y-ylo),abs(y-yhi)) <= Fraction(1,32*B)
    return y


def decode_excess(A,B,y):
    assert 4 <= A <= B
    # Exact stronger sufficient interval condition, ln A>1.
    assert 8*(isqrt(B)+1)*(B-A) <= A
    bits = 5*B.bit_length()+16
    l,h = ln_bounds(A,bits)
    a = 2*y/((l+h)/2)
    assert max(abs(a-2*y/l),abs(a-2*y/h)) <= Fraction(1,16)
    k = (a+Fraction(1,2)).__floor__()
    assert k >= 0
    if k == 0:
        return None,2
    lo,hi = A,B
    while lo <= hi:
        j = (lo+hi)//2
        l,h = ln_bounds(j,bits)
        center = k*(l+h)/4
        assert k*(h-l)/4 <= Fraction(1,32*B)
        delta = center-y
        if abs(delta) <= Fraction(1,8*B):
            return j,k+2
        if delta < 0:
            lo = j+1
        else:
            hi = j-1
    raise AssertionError("invalid supplied coordinate")


def scalar_controls():
    # Integer-power form exp(2E)=n^(tau(n)-2); exact equality audit.
    keys = {}
    primes = 0
    for n in range(2,1001):
        d = tau_small(n)
        if d == 2:
            primes += 1
            assert n**(d-2) == 1
        else:
            v = n**(d-2)
            assert v not in keys
            keys[v] = n
    decoded = 0
    for A,B in ((100,101),(1000,1003),(10000,10010),(100000,100030)):
        for n in range(A,B+1):
            d = tau_small(n)
            y = supplied_excess(n,d,B,5*B.bit_length()+16)
            for sign in (-1,1):
                # Worst-side perturbation within the allowed bound, accounting for
                # the producer's tiny exact interval error; use half the allowance.
                z = y+sign*Fraction(1,64*B)
                l,h = ln_bounds(n,5*B.bit_length()+16)
                assert max(abs(z-l*(d-2)/2),abs(z-h*(d-2)/2)) <= Fraction(1,32*B)
                assert decode_excess(A,B,z) == (n if d>2 else None,d)
                decoded += 1
    A,B = P,Q
    n = ROOT**2
    y = supplied_excess(n,3,B,5*B.bit_length()+16)
    assert decode_excess(A,B,y) == (n,3)
    print("integer-power scalar control: composites",len(keys),"prime zero fiber",primes)
    print("anchored scalar controls:",decoded,"perturbed evaluations + pinned square above 10^18")


def sparse_relation_control():
    r,k = 97,83
    rel = {2:-534,4:-534,17:183,21:534,39:-114,46:375,47:-114,
           57:-324,70:114,74:91,79:-267,82:57,83:534}
    pos = prod((r*r-2*m)**e for m,e in rel.items() if e>0)
    neg = prod((r*r-2*m)**(-e) for m,e in rel.items() if e<0)
    assert pos == neg
    pivots = []
    for i,e in rel.items():
        if abs(e) == max(map(abs,rel.values())):
            dist = prod(abs(i-j) for j,b in rel.items() if e*b < 0)
            assert dist%(r*r-2*i) == 0
            pivots.append((i,dist))
    print("actual long multiplicative relation: support",len(rel),"maximal pivots",pivots)


def square_condition(r,k,t):
    L = t//2
    D = 2**L
    return (r*r > 2*k and
            D*2**t*(2*k)**(L+1) < r**(2*L+2-t) and
            D*D*(2**t+4**t)*(2*k)**t < r*r)


def square_tests():
    checked = 0
    for r,k in ((101,8),(1001,8),(1000001,12),(ROOT,12),(10**18+1,12)):
        for t in range(1,k+1):
            if square_condition(r,k,t):
                for inds in combinations(range(1,k+1),t):
                    value = prod(r*r-2*m for m in inds)
                    assert isqrt(value)**2 != value
                    checked += 1
    r,k = 97,96
    indices = (57,79,82)
    val = prod(r*r-2*m for m in indices)
    assert val == 891605**2 and not square_condition(r,k,len(indices))
    print("square-class sufficient-condition controls:",checked,
          "counterexample outside condition",r,k,indices)
    for k in (35,421,441):
        for m in range(1,k+1):
            n = ROOT**2-2*m
            for d in range(3,k+1,2):
                while n%d == 0:
                    n //= d
            assert isqrt(n)**2 != n
        print("private odd-valuation certificate: numerical square-class rank",k)


if __name__ == "__main__":
    print("source",SOURCE)
    high_fixture()
    endpoint_controls()
    fingerprint_controls()
    right_pin_control()
    scalar_controls()
    sparse_relation_control()
    square_tests()
    print("All bounded proof-support controls passed. No production validation.")
