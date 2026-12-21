"""PGS adversarial audit, 2026-12-18.

Bounded gap-winner closure and PSP residue controls. Exact arithmetic only.
Classical divisor enumeration is downstream audit, not PGS inference or
nth-prime validation. Standard library, no dependencies.
"""
N=1458  # Bertrand q<2p<1458 for p<729.
tau = [0]*(N+1)
for a in range(1,N+1):
    for n in range(a,N+1,a):
        tau[n]+=1
last=None
gaps=0
earlier=0
later=0
for q in range(2,N+1):
    if tau[q]!=2:
        continue
    if last is not None and last<729 and q>last+1:
        w=min(range(last+1,q),key=lambda n:(tau[n],n))
        for k in range(last+1,q):
            if k==w:
                continue
            assert pow(k,tau[k]-2)>pow(w,tau[w]-2), (last,q,w,k)
            earlier+=k<w
            later+=k>w
        gaps+=1
    last=q
    if last>=729:
        break
assert (last, gaps, earlier, later) == (733, 128, 131, 343)
print(f'cutoff=729; scan_limit={N}; last_endpoint={last}; nonempty_gaps={gaps}; earlier_comparisons={earlier}; later_comparisons={later}; failures=0')
# Stronger finite certificate for arbitrary contiguous composite intervals.
pairs=0
for w in range(4,729):
    d=tau[w]
    if d<3:
        continue
    for k in range(w-1,w//2,-1):
        if tau[k]<=d:
            break
        assert pow(k,tau[k]-2)>pow(w,d-2),(k,w,tau[k],d)
        pairs+=1
assert pairs == 283
print(f"all contiguous composite subintervals: earlier candidates={pairs}; failures=0")
# Exact residue controls for PSP Sub-lemma 4c.1; no generated primes.
from itertools import product
from fractions import Fraction
from math import gcd, isqrt

cases = {}
for a,b in product((2,3),(1,2,4)):
    def hit(m): return m % 3 == 2 or m % 5 == a or m % 7 == b
    assert sum(hit(m) for m in range(1,106)) == 57
    deficits = [19*k-35*sum(hit(m) for m in range(1,k+1)) for k in range(105)]
    cases[a,b] = (max(deficits), deficits.index(max(deficits)))
assert max(v[0] for v in cases.values()) == 56
print("residue case -> (max scaled deficit, prefix):", cases)

# π(M) <= 2 + #{1 <= j <= M: gcd(j,30)=1} for M>=5.
wheel_deficits = [15*sum(gcd(j,30)==1 for j in range(1,k+1))-4*k for k in range(30)]
assert max(wheel_deficits) == 14
print("max wheel discrepancy:", max(wheel_deficits))
# The remaining exact algebra is monotone in M>=32.
coeff = Fraction(19,35) - Fraction(4,15) - Fraction(1,8)
assert coeff == Fraction(127,840)
assert coeff*32 - Fraction(23,5) == Fraction(5,21)
# For M>=32, sqrt(M/2) <= M/8 follows by squaring.
# Therefore T - pi(M) - floor(sqrt(M/2)) >= 127*M/840 - 23/5 >= 5/21 > 0.
print("minimum exact strict gap lower bound:", coeff*32-Fraction(23,5))

r,M = 83,32
fixed_odd_primes = (3,5,7,11,13,17,19,23,29,31)
covered = [m for m in range(1,M+1) if any((r*r-2*m)%p==0 for p in fixed_odd_primes)]
assert len(covered)==21
assert 1+len(fixed_odd_primes)+isqrt(M//2)==15
print("local fixed fixture r=83, M=32:", len(covered), "> 15")
m,ell,h,d=1,71,12,2
assert r*r-2*m == ell*(r+h+d)==71*97
assert h==r-ell and ell>M and h*h>r and d>=1 and 4*m*m<=r
print("local rough-slot control also survives")

# Pinned local gap control only, not nth-prime validation.
p, q = 6883, 6899
assert all(p % a for a in range(2, isqrt(p)+1))
assert all(q % a for a in range(2, isqrt(q)+1))
assert all(any(n % a == 0 for a in range(2, isqrt(n)+1))
           for n in range(p+1, q))
assert p < r*r < q and r*r-p == 6
assert r*r-p < 64
print("p=6883, q=6899, square offset=6; long-gap hypothesis fails")
