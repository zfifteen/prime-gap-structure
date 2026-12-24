#!/usr/bin/env python3
"""Exact bounded PGS comparison audit, not a generator or nth-prime validation.

Small fixed rows are factored solely to create independent reference data and
simulate supplied arithmetic responses. No native divisor oracle is exercised.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import isqrt, prod

SOURCE = "8dfeb881ca872717eaafbecb10d263f65c2f4e59"
FIXED_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71)


def factor_small(n):
    assert n >= 1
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


def tau_profile(ex):
    return prod(e+1 for e in ex)


def profile_catalog(L):
    """All minimal representatives within bit budget, including the empty one."""
    assert prod(FIXED_PRIMES) >= 2**L
    def visit(i, cap, n, ex):
        yield ex, n
        if i == len(FIXED_PRIMES):
            return
        p, value = FIXED_PRIMES[i], n
        for e in range(1, cap+1):
            value *= p
            if value >= 2**L:
                break
            yield from visit(i+1, e, value, ex+(e,))
    yield from visit(0, L-1, 1, ())


def atomic_profile(t, L):
    """Only divide supplied divisor count by the fixed bounded atom catalog."""
    out = []
    for p in FIXED_PRIMES:
        if p > L:
            break
        while t % p == 0:
            t //= p
            out.append(p-1)
    assert t == 1
    return tuple(sorted(out, reverse=True))


def codec(L, C=None, weights=None):
    # This finite fixture uses fixed known primes sufficient for all tested L.
    assert L <= FIXED_PRIMES[-1]
    atoms = tuple(p-1 for p in FIXED_PRIMES if p <= L)
    C = 4*L//3 if C is None else C
    v = weights or (lambda i: (i+1).bit_length()-1)

    @lru_cache(None)
    def count(i,j,c):
        if j == 0 or (weights is not None and i>L):
            return 1
        w = v(i)*atoms[j-1]
        return count(i,j-1,c)+(count(i+1,j,c-w) if w <= c else 0)

    def rank(ex):
        assert ex == tuple(sorted(ex, reverse=True))
        i,j,c,k,answer=1,len(atoms),C,0,0
        while j and (weights is None or i<=L):
            a=atoms[j-1]
            if k<len(ex) and ex[k] == a:
                w=v(i)*a
                assert w<=c
                answer+=count(i,j-1,c)
                i,c,k=i+1,c-w,k+1
            else:
                assert k==len(ex) or ex[k]<a
                j-=1
        assert k==len(ex)
        return answer

    def unrank(rank):
        assert 0<=rank<count(1,len(atoms),C)
        i,j,c=1,len(atoms),C
        ex=[]
        while j and (weights is None or i<=L):
            first=count(i,j-1,c)
            if rank<first:
                j-=1
            else:
                rank-=first
                a=atoms[j-1]
                w=v(i)*a
                assert w<=c
                ex.append(a)
                i,c=i+1,c-w
        assert rank==0
        return tuple(ex)
    return C,count(1,len(atoms),C),rank,unrank


def entropy_controls():
    assert tau_profile((3,1,1)) == 16
    assert 120 == 2**3*3*5 < 128 < 2*3*5*7
    assert atomic_profile(16,7) == (1,1,1,1)
    print("same-budget atomicization control: 120 -> tau16 -> minimum atomic n210")
    for L in (4,7,8,12,16,20,24,28,32):
        C,size,rank,unrank=codec(L)
        fibers=Counter()
        for ex,n in profile_catalog(L):
            t=tau_profile(ex)
            fibers[t]+=1
            atoms=atomic_profile(t,L)
            h=[]
            # Pairing inequality and injectivity, exact audit of integer weights.
            for i,e in enumerate(ex,1):
                b=atomic_profile(e+1,L)
                assert sum(j*v for j,v in enumerate(b,1))<=e
                for j,v in enumerate(b,1):
                    h.append((2**(j-1)*(2*i-1),v))
            assert len({i for i,v in h})==len(h)
            w=sum(((i+1).bit_length()-1)*v for i,v in enumerate(atoms,1))
            assert w<=C
        ranks=set()
        for t in fibers:
            ex=atomic_profile(t,L)
            a=rank(ex)
            assert unrank(a)==ex and tau_profile(ex)==t
            assert a not in ranks
            ranks.add(a)
        for a in range(size):
            assert rank(unrank(a))==a
        print("L,profiles,tau-values,max-fiber,budget,relaxed-ranks:",
              L,sum(fibers.values()),len(fibers),max(fibers.values()),C,size)


def quantized_codec_controls():
    # Adaptive budget, small fixed coefficient catalog. No asymptotic test.
    for L in (4,7,8,12):
        M=L.bit_length()
        weights=lambda i: (FIXED_PRIMES[i-1]**M).bit_length()-1
        by_budget={}
        seen=set()
        for ex,n in profile_catalog(L):
            t=tau_profile(ex)
            b=atomic_profile(t,L)
            if t in seen:
                continue
            seen.add(t)
            c=sum(e*weights(i) for i,e in enumerate(b,1))
            if c not in by_budget:
                by_budget[c]=codec(L,c,weights)
            _,size,rank,unrank=by_budget[c]
            k=rank(b)
            assert 0<=k<size and unrank(k)==b and tau_profile(unrank(k))==t
        print("adaptive quantized codec L,distinct tau,budgets:",L,len(seen),len(by_budget))


def log_interval(n,bits=40):
    k=n.bit_length()-1
    z=Fraction(n-2**k,n+2**k)
    def series(x):
        terms=bits+n.bit_length()+4
        y=sum((2*x**(2*j+1)/(2*j+1) for j in range(terms)),Fraction(0))
        err=2*x**(2*terms+1)/((2*terms+1)*(1-x*x))
        return y,y+err
    a,b=series(Fraction(1,3))
    c,d=series(z)
    lo,hi=k*a+c,k*b+d
    assert hi-lo<Fraction(1,2**bits)
    return lo,hi


def cutoff_K(r):
    lo,hi=log_interval(r)
    def ceil(x): return -(-x.numerator//x.denominator)
    a,b=max(64,ceil(2*lo*lo)),max(64,ceil(2*hi*hi))
    assert a==b
    return a//2


def floor_root(n,e):
    lo,hi=1,1<<(1+(n.bit_length()-1)//e)
    while lo<hi:
        m=(lo+hi+1)//2
        if m**e<=n:
            lo=m
        else:
            hi=m-1
    assert lo**e<=n<(lo+1)**e
    return lo


def exponent_cap(B,K):
    e=0
    while (K+1)**(e+1)<=B:
        e+=1
    return e


def rows(r,K):
    assert r%2 and 1<=K<r
    return [(m,r*r-2*m,factor_small(r*r-2*m)) for m in range(1,K+1)]


def size_bound(r,K,verbose=True):
    rs=[(m,n,fs) for m,n,fs in rows(r,K) if min(fs)>K]
    U=len(rs)
    ex=[(p,e) for _,_,fs in rs for p,e in fs.items()]
    H=len(ex)
    assert len({p for p,e in ex})==H
    B=[(p,e) for p,e in ex if p**e>r]
    assert len(B)<=U
    assert all(p**e!=r for p,e in ex)
    J=sum(e>=3 and e%2 for p,e in ex)
    D={q for p,e in ex if e>=3 and e%2 for q in factor_small(e)}
    jb=[e for p,e in B if e>=3 and e%2]
    db={q for e in jb for q in factor_small(e)}
    A,Z=r*r-2*K,r*r-2
    cand=set()
    mids={m for m,_,_ in rs}
    for e in range(3,exponent_cap(Z,K)+1,2):
        t=floor_root(Z,e)
        v=t**e
        if t>K and t%2 and v>=A and (r*r-v)//2 in mids:
            cand.add((r*r-v)//2)
    # Compare to exhaustive odd-power test at each selected row.
    direct={m for m,n,_ in rs if any(t>K and t**e==n
            for e in range(3,exponent_cap(Z,K)+1,2)
            for t in (floor_root(n,e),))}
    assert cand==direct
    T=sum(len(fs)==1 and tuple(fs.values())==(1,) for _,_,fs in rs)
    S=sum(len(fs)==1 and tuple(fs.values())!=(1,) for _,_,fs in rs)
    W=len(cand)
    V=0
    for m,n,fs in rs:
        big=any(p**e>r for p,e in fs.items())
        if not big:
            V+=len(fs)-3
            assert len(fs)>=3
        elif len(fs)>1:
            V+=len(fs)-2
    assert V>=0 and T==3*U-len(B)-H-S+V
    old=max(0,2*U-H-min(J,len(D)))
    new=max(0,3*U-len(B)-H-min(len(jb),len(db),W))
    assert S<=min(len(jb),len(db),W)
    assert old<=new<=T
    if verbose:
        print("size r,K,U,H,B,J_B,D_B,W,old,new,T:",
              r,K,U,H,len(B),len(jb),len(db),W,old,new,T)
    return (U,H,len(B),tuple(sorted(e for p,e in ex)),W,T,new)


def power_response(profile,k):
    return prod(1+k*e for e in profile)


def tagged_full(r,K):
    rs=rows(r,K)
    E=exponent_cap(r*r-2,K)
    assert E>=1
    M=E*K+1
    tags={m:M+m for m,_,_ in rs}
    actual=Counter()
    small={}
    W=1
    for m,n,fs in rs:
        W*=n**tags[m]
        for p,e in fs.items():
            actual[p]+=tags[m]*e
            if p<=K:
                small[p]=small.get(p,0)+tags[m]*e
    assert W==prod(p**e for p,e in actual.items())
    entire=Counter(actual.values())
    private=entire-Counter(small.values())
    # Counter subtraction drops negative counts; explicitly audit containment.
    assert all(entire[v]>=c for v,c in Counter(small.values()).items())
    assert sum(private.values())+len(small)==len(actual)
    decoded={m:[] for m,_,_ in rs}
    for h,c in private.items():
        e,rem=divmod(h,M)
        assert 1<=e<=E and rem%e==0
        m=rem//e
        assert 1<=m<=K
        decoded[m].extend([e]*c)
    for m,_,fs in rs:
        decoded[m].extend(e for p,e in fs.items() if p<=K)
        assert sorted(decoded[m])==sorted(fs.values())
    for k in (1,2,3,7):
        y=power_response(actual.values(),k)
        known=power_response(small.values(),k)
        assert y%known==0
        assert y//known==power_response(private.elements(),k)
    prime_indices=[m for m,_,_ in rs if tau_profile(decoded[m])==2]
    print("full positional tags r,K,E,M,W bits,prime rows:",
          r,K,E,M,W.bit_length(),prime_indices)


def squarefree_control(r,K):
    rs=[(m,n,fs) for m,n,fs in rows(r,K) if min(fs)>K]
    assert all(e==1 for _,_,fs in rs for e in fs.values())
    assert len(rs)<=len(FIXED_PRIMES)
    W=prod(n**(p-1) for p,(_,n,_) in zip(FIXED_PRIMES,rs))
    # Supplied hypothetical response simulated from independent row references.
    y=prod(p**len(fs) for p,(_,_,fs) in zip(FIXED_PRIMES,rs))
    yy=y
    indices=[]
    for p,(m,_,fs) in zip(FIXED_PRIMES,rs):
        e=0
        while yy%p==0:
            e+=1
            yy//=p
        assert e==len(fs)
        if e==1:
            indices.append(m)
    assert yy==1
    print("one-query squarefree tags r,K,W bits,response bits,prime indices:",
          r,K,W.bit_length(),y.bit_length(),indices)


def tag_collision_control():
    # Synthetic consecutive odd rows are not asserted here; only the private
    # support condition matters. A shared valuation collides with a private one.
    K,E=3,2
    M=E*K+1
    rs=(33,169,51)
    f=[factor_small(n) for n in rs]
    actual=Counter()
    small=Counter()
    for j,fs in enumerate(f,1):
        for p,e in fs.items():
            actual[p]+=e*(M+j)
            if p<=K:
                small[p]+=e*(M+j)
    assert actual[3]==actual[13]==18
    h=Counter(actual.values())
    assert h[18]==2
    private=h-Counter(small.values())
    assert private[18]==1
    assert divmod(18,M)==(2,4)
    print("shared/private exponent collision: one occurrence, not all, removed")


def crt_support_control():
    # Synthetic independent row components. The response is supplied by
    # simulation, not obtained from an efficient tau implementation.
    tags=((17,19),(23,29),(31,37))
    support=(1,2)
    U,S=len(tags),len(support)
    Z=U*S*S+1
    ts=[]
    for j,ps in enumerate(tags):
        v=prod(ps)
        t0=sum((-pow(e,-1,p))*(v//p)*pow(v//p,-1,p)
               for e,p in zip(support,ps))%v
        outside=[p for i,qs in enumerate(tags) if i!=j for p in qs]
        t=next(t0+v*z for z in range(Z+1)
               if all((1+e*(t0+v*z))%p for p in outside for e in support))
        ts.append(t)
    ex=((2,1),(1,2),(1,1))
    y=prod(1+e*t for t,es in zip(ts,ex) for e in es)
    def val(n,p):
        e=0
        while n%p==0:
            e+=1
            n//=p
        return e
    for j,ps in enumerate(tags):
        for e,p in zip(support,ps):
            v=val(1+e*ts[j],p)
            assert v>0
            assert all((1+f*t)%p for i,t in enumerate(ts) for f in support
                       if (i,f)!=(j,e))
            assert val(y,p)==ex[j].count(e)*v
    print("fixed exponent-support CRT: tags,response",ts,y)


def square_controls():
    for r,K in ((13,2),(47,6),(83,2),(461,38),(487,38),
                (1061,49),(1069,49),(587,8),(617,8)):
        assert factor_small(r)=={r:1}
        size_bound(r,K)
        tagged_full(r,K)
    for r in (461,487,1061,1069):
        assert cutoff_K(r)==(38 if r<500 else 49)
    assert size_bound(1061,49,False)[-2:]==(6,6)
    assert size_bound(1069,49,False)[-2:]==(5,5)
    for r in (1061,1069):
        squarefree_control(r,49)
    a,b=16453,16631
    assert factor_small(a)=={a:1} and factor_small(b)=={b:1}
    assert cutoff_K(a)==cutoff_K(b)==94
    aa,bb=size_bound(a,94),size_bound(b,94)
    assert aa[:5]==bb[:5] and aa[-2:]==(9,9) and bb[-2:]==(10,9)
    for r,offset in ((a,50),(b,30)):
        rs=rows(r,94)
        prime_rows=[m for m,n,f in rs if f=={n:1}]
        assert 2*min(prime_rows)==offset
        rough=[n for m,n,f in rs if min(f)>94]
        assert prod(rough).bit_length()==589
    print("strengthened collision: identical U,H,B,profile,W and 589-bit budget, different T and left offsets")
    tag_collision_control()
    crt_support_control()
    assert 83**2-2==71*97
    assert (12**2+2*(12-83))//2==1


if __name__=="__main__":
    print("PGS source:",SOURCE)
    entropy_controls()
    quantized_codec_controls()
    square_controls()
    print("bounded exact controls complete; no production, native oracle, or Lean run")
