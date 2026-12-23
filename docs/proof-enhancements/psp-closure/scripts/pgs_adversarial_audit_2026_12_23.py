#!/usr/bin/env python3
"""Bounded exact PGS research controls, not a production generator or nth-prime test.

All divisibility enumeration is downstream audit of small fixed fixtures or
explicitly small valuation coefficients. No cryptographic target is used.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial, isqrt, prod

SOURCE = "2cb4ff0a86d4a205033e683db3f68142c8b9463e"
FIXED_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def factors(n):
    """Exact small fixture audit, or factor explicit small 1+k*e."""
    out = {}
    for d in range(2, isqrt(n)+1):
        if d*d > n:
            break
        while n % d == 0:
            out[d] = out.get(d, 0)+1
            n //= d
    if n > 1:
        out[n] = 1
    return out


def parts(n, cap=None):
    if n == 0:
        yield ()
        return
    for e in range(1, min(n, cap or n)+1):
        for tail in parts(n-e, e):
            yield (e,)+tail


def response(profile, k):
    return prod(1+k*e for e in profile)


def tau_small(n):
    return sum(1 if d*d == n else 2 for d in range(1, isqrt(n)+1)
               if n % d == 0)


def weights_and_dp(L):
    ws = []
    for j in range(1, L+1):
        w = factorial(j+1).bit_length()-1
        if w > L:
            break
        ws.append(w)
    dp = [[0]*(L+1) for _ in range(len(ws)+1)]
    dp[-1] = [1]*(L+1)
    for j in range(len(ws)-1, -1, -1):
        w = ws[j]
        for c in range(L+1):
            dp[j][c] = dp[j+1][c] + (dp[j][c-w] if c >= w else 0)
    return ws, dp


def differences(profile, J):
    ex = tuple(sorted(profile, reverse=True))
    assert len(ex) <= J
    a = ex + (0,)*(J+1-len(ex))
    return tuple(a[j]-a[j+1] for j in range(J))


def rank_profile(profile, L, ws, dp):
    c, rank = L, 0
    for j, x in enumerate(differences(profile, len(ws))):
        w = ws[j]
        assert 0 <= x*w <= c
        rank += sum(dp[j+1][c-v*w] for v in range(x))
        c -= x*w
    return rank


def unrank_profile(rank, L, ws, dp):
    assert 0 <= rank < dp[0][L]
    c, xs = L, []
    for j, w in enumerate(ws):
        for v in range(c//w+1):
            block = dp[j+1][c-v*w]
            if rank < block:
                xs.append(v)
                c -= v*w
                break
            rank -= block
        else:
            raise AssertionError("rank out of range")
    assert rank == 0
    ex = [sum(xs[j:]) for j in range(len(xs))]
    return tuple(e for e in ex if e)


def sparse_bound(L):
    cost, s = 0, 0
    while cost + factorial(s+2).bit_length()-1 <= L:
        s += 1
        cost += factorial(s+1).bit_length()-1
    return s


def valuation_rows(L, q):
    """Catalog bounded coefficients, not factors of the underlying n."""
    rows = []
    for k in range(1, q+1):
        cols = [factors(1+k*e) for e in range(1, L)]
        for p in sorted(set().union(*(f.keys() for f in cols))):
            rows.append((k, p, tuple(f.get(p, 0) for f in cols)))
    return rows


def valuation(n, p):
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def power_and_codec_controls():
    actual = 0
    for n in (2, 4, 6, 8, 12, 18, 20, 30, 36, 72, 120, 144):
        ex = tuple(factors(n).values())
        for k in (1, 2, 3):
            assert tau_small(n**k) == response(ex, k)
            actual += 1
    print("direct divisor-count power checks:", actual)
    for L in (12, 16, 20):
        ws, dp = weights_and_dp(L)
        s, seen, count = sparse_bound(L), set(), 0
        q = 2*s+1
        rows = valuation_rows(L, q)
        for m in range(1, L):
            for ex in parts(m):
                assert len(ex) <= len(FIXED_PRIMES) or prod(FIXED_PRIMES) >= 2**L
                if len(ex) > len(FIXED_PRIMES):
                    continue
                nmin = prod(p**e for p,e in zip(FIXED_PRIMES,ex))
                if nmin >= 2**L:
                    continue
                assert len(set(ex)) <= s
                vals = tuple(response(ex, k) for k in range(1,q+1))
                assert vals not in seen
                seen.add(vals)
                h = Counter(ex)
                for k,p,row in rows:
                    assert valuation(vals[k-1],p) == sum(row[e-1]*c for e,c in h.items())
                PL, P2L = response(ex,L), response(ex,2*L)
                assert ((PL-1)//L)%L == sum(ex)
                assert 2**(len(ex)-1)*PL < P2L < 2**len(ex)*PL
                rank = rank_profile(ex, L, ws, dp)
                assert unrank_profile(rank,L,ws,dp) == ex
                count += 1
        assert count == {12:61,16:143,20:290}[L]
        for r in range(dp[0][L]):
            ex = unrank_profile(r,L,ws,dp)
            assert rank_profile(ex,L,ws,dp) == r
        print("L, support cap, queries, realizable profiles, relaxed ranks:",
              L,s,q,count,dp[0][L])
    ex1, ex2 = tuple(factors(18).values()), tuple(factors(20).values())
    assert sorted(ex1) == sorted(ex2)
    assert all(response(ex1,k) == response(ex2,k) for k in range(1,21))
    assert 18 != 20
    print("same-bit-length unlabeled-profile collision: 18, 20")
    print("LP controls: exact valuation equations and finite transcript uniqueness; no LP solver run")


def witness_cover(L):
    """Exact greedy cover on explicit small coefficient moduli; simulated oracle."""
    T = L*L
    # Prime-modulus catalog here concerns bounded abstract exponents, not
    # enumeration or validation of any nth prime.
    ps = [p for p in range(L+1,T+1) if factors(p)=={p:1}]
    masks = [0]*(T+1)
    for p in ps:
        for e in range(1,L):
            base = (-pow(e,-1,p))%p
            for k in range(base,T+1,p):
                masks[k] |= 1<<(e-1)
    h = Counter((1,L//8,L//4))
    # Supplied synthetic profile with a feasible small weighted cost.
    ex = tuple(h.elements())
    ws,dp = weights_and_dp(L)
    rank_profile(ex,L,ws,dp)
    uncovered = (1<<(L-1))-1
    ks = []
    while uncovered:
        k = max(range(1,T+1),key=lambda j:(masks[j]&uncovered).bit_count())
        gain = masks[k]&uncovered
        assert gain
        val = response(ex,k)
        for e in range(1,L):
            if gain>>(e-1)&1:
                p = next(p for p in ps if (1+k*e)%p==0)
                v = valuation(1+k*e,p)
                assert valuation(val,p) == h[e]*v
        uncovered ^= gain
        ks.append(k)
    print("greedy cover L, probes, max k:",L,len(ks),max(ks))


def log_interval(n, bits):
    """Rational interval for ln(n) via atanh series with tail bound."""
    L = n.bit_length()-1
    z = Fraction(n-2**L,n+2**L)
    def series(x, terms):
        total = sum((2*x**(2*j+1)/Fraction(2*j+1)
                     for j in range(terms)), Fraction(0))
        tail = 2*x**(2*terms+1)/((2*terms+1)*(1-x*x))
        return total,total+tail
    terms = bits + n.bit_length() + 4
    a,b = series(Fraction(1,3),terms)
    c,d = series(z,terms)
    lo,hi = L*a+c, L*b+d
    assert hi-lo < Fraction(1,2**bits)
    return lo,hi


def coarse_controls():
    count = 0
    for n in (2,3,4,6,8,12,18,20,30,36,72,120,144,2201,2207):
        a = tau_small(n)-2
        lo,hi = log_interval(n,n.bit_length()+10)
        for error in (Fraction(-1,32), Fraction(0), Fraction(1,32)):
            # Dyadic rounding of a certified lower estimate; error < 1/16.
            raw = a*lo/2+error
            dyadic = Fraction(round(raw*1024),1024)
            assert abs(dyadic-a*lo/2)+a*(hi-lo)/2 < Fraction(1,16)
            assert round(2+2*dyadic/lo) == a+2
            count += 1
    print("coarse known-input DNI round trips:",count)


def rough_block(r,K):
    assert 1 <= K < r and r % 2
    rows = [(m,r*r-2*m,factors(r*r-2*m)) for m in range(1,K+1)]
    rough = [(m,n,fs) for m,n,fs in rows if min(fs)>K]
    labels = [p for _,_,fs in rough for p in fs]
    assert len(set(labels)) == len(labels)
    assert all((r-1)**2<n<r*r for _,n,_ in rough)
    ex = tuple(sorted(e for _,_,fs in rough for e in fs.values()))
    U,H,J = len(rough),len(ex),sum(e>=3 and e%2 for e in ex)
    count = sum(len(fs)==1 and list(fs.values())==[1] for _,_,fs in rough)
    odd_divisors = set(p for e in ex if e >= 3 and e%2 for p in factors(e))
    singleton = sum(len(fs)==1 and list(fs.values())[0]>=3 for _,_,fs in rough)
    assert singleton <= min(J,len(odd_divisors))
    assert count >= max(0,2*U-H-min(J,len(odd_divisors)))
    return U,ex,count,rough


def grouping_controls():
    ncases = 0
    # Every bin contains at least one odd exponent. Enumerate ordered assignments
    # to all bins, with the first atom fixed in bin zero by relabeling.
    for H in range(1,8):
        for ex in parts(H+4):  # selected finite exponent multisets
            if len(ex) != H:
                continue
            assert all(e>0 for e in ex)
            for U in range(1,min(H,4)+1):
                if sum(e%2 for e in ex)<U:
                    continue
                best = U+1
                for tail in product(range(U), repeat=H-1):
                    bins = [[] for _ in range(U)]
                    for i,e in zip((0,)+tail,ex):
                        bins[i].append(e)
                    if any(not any(e%2 for e in b) for b in bins):
                        continue
                    best = min(best,sum(b==[1] for b in bins))
                J = sum(e>=3 and e%2 for e in ex)
                assert best == max(0,2*U-H-J)
                ncases += 1
    print("abstract grouping exact-minimum controls:",ncases)


def square_controls():
    # The fixed numerical blocks need not be full dynamic gap activations.
    for r,K in ((47,6),(83,2),(37,2),(41,2)):
        U,ex,T,rough=rough_block(r,K)
        print("rough block r,K,U,profile,prime rows:",r,K,U,ex,T)
        print("  rows:",rough)
    a,b=rough_block(37,2),rough_block(41,2)
    assert a[:2]==b[:2] and (a[2],b[2])==(1,0)
    U,ex,T,_=rough_block(47,6)
    assert U==4 and ex==(1,1,1,1,3) and T==2
    assert 2*U-len(ex)==3 > T
    assert 83**2-2==71*97
    assert (12**2+2*(12-83))//2 == 1
    # At the actual growing cutoff, two numerical blocks with the same
    # aggregate profile and K can still have different first prime rows.
    dynamic=[]
    for r in (1061,1069):
        lo,hi=log_interval(r,32)
        def ceil_fraction(x):
            return -(-x.numerator//x.denominator)
        c0,c1=ceil_fraction(2*lo*lo),ceil_fraction(2*hi*hi)
        assert c0==c1 and c0>64
        K=c0//2
        U,ex,T,rough=rough_block(r,K)
        idx=[m for m,_,fs in rough if len(fs)==1 and list(fs.values())==[1]]
        assert idx
        # Every earlier odd row is accounted for by exact factor audit.
        assert all(factors(r*r-2*m)!={r*r-2*m:1} for m in range(1,min(idx)))
        assert prod(n for _,n,_ in rough).bit_length() == 262
        dynamic.append((K,U,ex,T,2*min(idx)))
    assert dynamic[0][:3]==dynamic[1][:3] == (49,13,(1,)*21)
    assert dynamic[0][3:]==(6,8) and dynamic[1][3:]==(5,2)
    print("dynamic profile collision: r=1061,1069; K=49,U=13,L=262,21 exponent ones;"
          " prime rows 6,5; preceding prime offsets 8,2")
    masks=[]
    for r in (587,617):
        U,ex,T,rough=rough_block(r,8)
        assert (U,ex)==(3,(1,)*6)
        assert prod(n for _,n,_ in rough).bit_length()==56
        mask=tuple(tuple(p for p in (3,5,7) if (r*r-2*m)%p==0)
                   for m in range(1,9))
        masks.append((mask,T))
    assert masks[0][0]==masks[1][0]
    assert (masks[0][1],masks[1][1])==(1,0)
    print("same K=8, U=3, L=56, profile, and 3/5/7 support-mask;"
          " r=587,617 prime rows 1,0")
    grouping_controls()


if __name__ == "__main__":
    print("PGS source:",SOURCE)
    power_and_codec_controls()
    coarse_controls()
    for L in (16,32,64,128):
        witness_cover(L)
    square_controls()
    print("bounded proof-support checks passed; no production, LP solver, or Lean run")
