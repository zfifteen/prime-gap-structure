#!/usr/bin/env python3
"""Exact downstream proof-support checks, not a PGS generator or nth-prime test."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial, isqrt, prod

SOURCE = "461e0e97be7a1501c37d064aa24ee0d346673714"
R = 1000006981
P = 1000013962048734289
Q = 1000013962048734389
# Pinned Dec 20 certificate: proper divisors at p+2,p+4,...,q-2.
ODD_DIVISORS = (
    3,19,5,3,3691,9967,3,5,298349,3,7,9901,3,1579,
    29,3,35697317,5,3,192239,19,3,5,48163,3,139,17,3,
    11,23,3,7,5,3,1201,R,3,5,7,3,373,13,3,17,2411,3,89,5,3,
)
CERT = {
    4416421: (2, ((2,2),(3,1),(5,1),(73607,1))),
    563611663: (5, ((2,1),(3,3),(1487,1),(7019,1))),
    R: (14, ((2,2),(3,1),(5,1),(7,1),(17,1),(140057,1))),
    1085423789171: (2, ((2,1),(5,1),(7,1),(3511,1),(4416421,1))),
    45587799145183: (5, ((2,1),(3,1),(7,1),(1085423789171,1))),
    P: (14, ((2,4),(3,1),(457,1),(45587799145183,1))),
    Q: (2, ((2,2),(7,2),(19,1),(37,1),(79,1),(163,1),(563611663,1))),
}


def is_small_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def cert_prime(n):
    if n < 1000000:
        return is_small_prime(n)
    g, fs = CERT[n]
    assert len({p for p, e in fs}) == len(fs)
    assert all(e > 0 and 2 <= p < n and cert_prime(p) for p, e in fs)
    assert prod(p**e for p, e in fs) == n-1
    assert 1 < g < n and pow(g, n-1, n) == 1
    assert all(pow(g, (n-1)//p, n) != 1 for p, e in fs)
    return True


def fixture():
    assert all(cert_prime(n) for n in (R,P,Q))
    w = R*R
    assert 10**18 < P < w < Q and (w-P,Q-w) == (72,28)
    assert (R-1)**2 < P and Q < (R+1)**2
    assert len(ODD_DIVISORS) == (Q-P)//2-1
    for n in range(P+1,Q):
        d = 2 if n%2 == 0 else ODD_DIVISORS[(n-P)//2-1]
        assert 1 < d < n and n%d == 0
    # Reproduce rational cutoff enclosure, not floating-point log.
    s = sum((Fraction(1,factorial(j)) for j in range(9)),Fraction())
    hi = s+Fraction(10,9*factorial(9))
    assert hi**41 < w < s**42 and hi**41 < Q < s**42
    rough = [m for m in range(1,36)
             if all((w-2*m)%d for d in range(2,442))]
    assert rough == [1,12,16,19,22,24,27,30,31]
    print("certified genuine prefix: 35 odd rows, 9 rough at M<=441:",rough)


def valuation(n,p):
    v = 0
    while n%p == 0:
        n //= p
        v += 1
    return v


def private_rank(r,k):
    xs = [r*r-2*m for m in range(1,k+1)]
    assert r%2 and 1 <= k < r and min(xs) > 1
    ps = [p for p in range(3,k+1,2) if is_small_prime(p)]
    divs = [[valuation(n,p) for n in xs] for p in ps]
    marked = {max(range(k),key=lambda i:vs[i]) for vs in divs}
    # Exact small parts, no residual factorization or residual primality test.
    parts = [prod(p**vs[i] for p,vs in zip(ps,divs)) for i in range(k)]
    assert all(n%s == 0 for n,s in zip(xs,parts))
    F = factorial(k-1)
    assert F%prod(s for i,s in enumerate(parts) if i not in marked) == 0
    W = prod(p**(sum(vs)-max(vs)) for p,vs in zip(ps,divs))
    assert F % W == 0
    c, u = 0, 1
    while u*xs[-1] <= W:
        c += 1
        u *= xs[-1]
    assert u <= W < u*xs[-1]
    b, power = 0, 1
    while power*xs[-1] <= F:
        b += 1
        power *= xs[-1]
    assert power <= F < power*xs[-1]
    lower = max(0,k-len(ps)-b)
    private = [i for i,(n,s) in enumerate(zip(xs,parts)) if n>s]
    assert len(private) >= lower
    return len(ps), b, lower, len(private), W.bit_length(), c, k-c


def rank_controls():
    cases = 0
    for r in range(3,122,2):
        for k in range(1,r):
            private_rank(r,k)
            cases += 1
    print("rank and factorial small-part identity:", cases, "small blocks")
    for k, expected in [(35,(10,2,23,35,75,1,34)),(421,(81,51,289,421,2340,39,382)),(441,(84,54,303,441,2474,41,400))]:
        row = private_rank(R,k)
        assert row == expected
        print("r,K,pi_odd,b,private lower,private,W bits,c,trace rank lower:",R,k,*row)




def capacity_controls():
    roots = rows = 0
    for r in range(3,2000,2):
        if not is_small_prime(r):
            continue
        k = isqrt(r)
        pairs = []
        for m in range(1,k+1):
            x = r*r-2*m
            ell = next((a for a in range(3,isqrt(x)+1,2) if x%a == 0),None)
            if ell is None:
                continue
            h = r-ell
            d = x//ell-r-h
            assert h>0 and h%2 == 0 and d%2 == 0 and d>=0
            assert h*h+d*(h-r) == 2*m
            if d:
                assert h*h > r
            else:
                assert h*h == 2*m
            pairs.append((h,d))
        assert len({d for h,d in pairs if d}) == sum(d>0 for h,d in pairs)
        for H in {0,r-1,*(h for h,d in pairs)}:
            assert sum(h<=H for h,d in pairs) <= isqrt(k//2)+H*H//(2*(r-H))
        roots += 1
        rows += len(pairs)
    print("near-root capacity controls:",roots,"prime roots,",rows,"composite rows")


def rational_rank(rows):
    a = [list(map(Fraction,row)) for row in rows]
    if not a:
        return 0
    i = 0
    for j in range(len(a[0])):
        pivot = next((u for u in range(i,len(a)) if a[u][j]),None)
        if pivot is None:
            continue
        a[i],a[pivot] = a[pivot],a[i]
        for u in range(i+1,len(a)):
            if a[u][j]:
                t = a[u][j]/a[i][j]
                a[u] = [v-t*w for v,w in zip(a[u],a[i])]
        i += 1
        if i == len(a):
            break
    return i


def trace_rank_controls():
    # Exact small valuation matrix rank; this is separate from high-root audit.
    cases = 0
    for r in range(5,40,2):
        for k in range(1,min(r,10)):
            xs = [r*r-2*m for m in range(1,k+1)]
            ps = [p for p in range(3,r*r+1,2) if is_small_prime(p)
                  and any(n%p == 0 for n in xs)]
            mat = [[valuation(n,p) for n in xs] for p in ps]
            W = prod(p**(sum(v)-max(v)) for p,v in zip(ps,mat))
            assert factorial(k-1)%W == 0
            for j,n in enumerate(xs):
                assert prod(p**v[j] for p,v in zip(ps,mat)) == n
            rank = rational_rank(mat)
            assert rank >= private_rank(r,k)[-1]
            cases += 1
    print("exact valuation-matrix rank checks:",cases)
    # A hostile control against unconditional full rank for K<r.
    rel = {2:-534,4:-534,17:183,21:534,39:-114,46:375,47:-114,
           57:-324,70:114,74:91,79:-267,82:57,83:534}
    left = prod((97**2-2*m)**e for m,e in rel.items() if e>0)
    right = prod((97**2-2*m)**(-e) for m,e in rel.items() if e<0)
    assert left == right and left.bit_length() == 24892
    assert all(not is_small_prime(97**2-2*m) for m in rel)
    print("rank-deficient control: r=97, K=83, relation bits",left.bit_length())


def wheel_mean():
    ps = (3,5,7,11,13)
    K = 32
    choices = list(product(*(range(1,p) for p in ps)))
    ms = [m for m in range(1,K+1) if m%3 != 2]
    hits = 0
    for m in ms:
        cnt = sum(all((a*a-2*m)%p for p,a in zip(ps,aa)) for aa in choices)
        expected = prod(Fraction(p-1-sum((a*a-2*m)%p == 0 for a in range(1,p)),p-1)
                        for p in ps)
        assert Fraction(cnt,len(choices)) == expected
        hits += cnt
    assert (len(choices),len(ms),hits) == (5760,21,68224)
    print("wheel mean:",len(choices),len(ms),hits,Fraction(hits,len(choices)))


def crt_append(a,Q,b,p):
    return a+Q*((b-a)*pow(Q,-1,p)%p),Q*p


def mask(a,k,ps):
    ms = [m for m in range(-k,k+1) if m]
    return tuple(tuple((a*a-2*m)%p == 0 for m in ms) for p in ps)


def completion_controls():
    # Exhaustive finite catalog, arbitrary unit-square residues.
    k = 7
    ps = (3,5,7,11,13)
    ms = [m for m in range(-k,k+1) if m]
    ts = {}
    for m in ms:
        t = next(t for t in range(8*abs(m)+1,10000,8*abs(m))
                 if t>2*k and t not in ts.values() and is_small_prime(t))
        ts[m] = t
    roots = [{a*a%p:a for a in range(1,p)} for p in ps]
    masks, codes, columns, max_bits = set(), set(), [set() for p in ps], 0
    for residues in product(*(tuple(v) for v in roots)):
        code, radix = 0,1
        for v,b in zip(roots,residues):
            code += tuple(v).index(b)*radix
            radix *= len(v)
        assert 0 <= code < radix
        decoded, u = [], code
        for v in roots:
            u,j = divmod(u,len(v))
            decoded.append(tuple(v)[j])
        assert u == 0 and tuple(decoded) == residues
        codes.add(code)
        a, mod = 0,1
        for p,v,b in zip(ps,roots,residues):
            a,mod = crt_append(a,mod,v[b],p)
        before = mask(a,k,ps)
        masks.add(before)
        for s,c in zip(columns,before):
            s.add(c)
        for i,m in enumerate(ms):
            if any(col[i] for col in before):
                continue
            t = ts[m]
            b = next(b for b in range(1,t) if (b*b-2*m)%t == 0)
            a,mod = crt_append(a,mod,b,t)
        r = a+mod
        if r%2 == 0:
            r += mod
        assert r*r-2*k > max([*ps,*ts.values()])
        assert mask(r,k,ps) == before
        assert all(any((r*r-2*m)%p == 0 for p in [*ps,*ts.values()]) for m in ms)
        # Assigned large factor cannot hit a second signed row.
        assert all(sum((r*r-2*m)%t == 0 for m in ms) <= 1 for t in ts.values())
        max_bits = max(max_bits,mod.bit_length())
    n = prod((p-1)//2 for p in ps)
    assert len(masks) == n and codes == set(range(n))
    for p,cols in zip(ps,columns):
        assert len(cols) == (p-1)//2 and all(any(c) for c in cols)
        assert all(sum(c[i] for c in cols)<=1 for i in range(len(ms)))
    D = sum((p-3)//2 for p in ps)
    flat = [tuple(int(b) for c in block for b in c) for block in masks]
    assert rational_rank([[a-b for a,b in zip(v,flat[0])] for v in flat[1:]]) == D
    print("signed masks:",n,"affine dimension",D,"bits",(n-1).bit_length(),
          "max covering modulus bits",max_bits,"(CRT roots not asserted prime)")
    fibers = Counter(tuple(any(c[i] for c in block) for i in range(len(ms))) for block in masks)
    assert sum(fibers.values()) == n
    print("union masks:",len(fibers),"max labeled fiber:",max(fibers.values()))
    print("assigned t_m:",ts)


if __name__ == "__main__":
    print("pinned source:",SOURCE)
    fixture()
    rank_controls()
    trace_rank_controls()
    capacity_controls()
    wheel_mean()
    completion_controls()
    print("All exact local proof-support controls passed.")
