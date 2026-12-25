#!/usr/bin/env python3
"""Exact comparison audit for PGS square geometry and supplied-data coordinates.

Reference trial arithmetic is bounded and separated from the theoretical
decoder. No nth-prime validation, generator, or native divisor oracle.
"""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod

SOURCE = "555bce24c01a5592ee5413d70a2f181693659ce6"
SMALL_BLOCKS = ((13,2),(47,6),(83,32),(461,38),(487,38),
                (1061,49),(1069,49),(16453,94),(16631,94),(6563,77))


def reference_factors(n):
    """Small independent reference labels only, never a PGS selector."""
    out = {}
    d = 2
    while d*d <= n:
        while n % d == 0:
            out[d] = out.get(d,0)+1
            n //= d
        d += 1
    if n > 1:
        out[n]=1
    return out


def congruence_controls():
    for t in range(1,129):
        n=2*t
        w=len(reference_factors(n))
        for m in range(1,65):
            b=t*t+2*m
            g=gcd(b,n)
            assert g == (2 if t%2==0 else 1)*gcd(t,m)
            rr=sum((v*v-b)%n==0 for v in range(n))
            assert rr*rr <= 16*(4**w)*g
            assert rr <= 2*sum((v*v-2*m)%t==0 for v in range(t))
    print("quadratic congruence controls: 8192 exact cases")


def direct_pairs(R,K,D):
    result=set()
    for r in range(R+1,2*R+1):
        if r%2==0:
            continue
        for m in range(1,K+1):
            x=r*r-2*m
            for a in range(3,isqrt(x)+1,2):
                if x%a:
                    continue
                b=x//a
                t=(a+b)//2-r
                assert t>=0
                h=r-a
                assert 2*m==h*h-2*t*a
                if 1<=t<=D:
                    result.add((r,m,a,b,t))
    return result


def reversed_pairs(R,K,D):
    result=set()
    for m in range(1,K+1):
        for t in range(1,D+1):
            for v in range(1,isqrt(t*t+4*t*R+2*m)+1):
                r,rem=divmod(v*v-t*t-2*m,2*t)
                a,b=r+t-v,r+t+v
                if rem==0 and R<r<=2*R and r%2 and 3<=a<=b and a%2 and b%2:
                    assert a*b==r*r-2*m
                    result.add((r,m,a,b,t))
    return result


def reversal_controls():
    for R,K,D in ((16,8,8),(32,16,8),(64,32,4),(128,32,16),(256,40,24)):
        # K<=R<r, so the adjacent-square hypotheses hold in both routes.
        a,b=direct_pairs(R,K,D),reversed_pairs(R,K,D)
        assert a==b
        if R==64:
            assert (83,1,71,97,1) in a
        print("R,K,D,pairs,roots:",R,K,D,len(a),len({x[0] for x in a}))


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


def fixed_root_pairs(r,K,D):
    """Bounded direct integer-root audit, not an efficient evaluator."""
    out=[]
    for t in range(1,D+1):
        c=t*t+2*r*t
        v=isqrt(c+2*K)
        while v*v>c:
            m,rem=divmod(v*v-c,2)
            a,b=r+t-v,r+t+v
            if rem==0 and 1<=m<=K and a>1 and a%2 and b%2:
                assert a*b==r*r-2*m and (a+b)//2-r==t
                out.append((t,m,a,b,r-a))
            v-=1
    return out


def high_root_control():
    # Fixed certified gap from the pinned Dec20 audit (separately replayed).
    r,p,q=1000006981,1000013962048734289,1000013962048734389
    assert r*r-p==72 and q-r*r==28 and p>10**18
    K=cutoff_K(r)
    assert K==429
    D=10**6
    pairs=fixed_root_pairs(r,K,D)
    assert [(t,m) for t,m,a,b,h in pairs]==[
        (1648,368),(6238,368),(28532,148),(86333,47),
        (294892,284),(670486,386),(758126,64),(783954,396)]
    assert all(m>35 for t,m,a,b,h in pairs)
    # m=36 is the left boundary prime, not an activated interior row.
    symmetric=[2*j*j for j in range(1,isqrt(K//2)+1)]
    assert [m for m in symmetric if m<=35]==[2,8,18,32]
    print("high fixture r,K,D,strictly activated odd prefix:",r,K,D,35)
    print("nonsymmetric pairs (t,m,h), full numerical band:",[(t,m,h) for t,m,a,b,h in pairs])
    print("positive-t pairs in activated prefix: 0; symmetric indices:",[m for m in symmetric if m<=35])


def exponent_cap(Z,K):
    E=0
    while (K+1)**(E+1)<=Z:
        E+=1
    return E


def poly_div_linear(a,h):
    q=[0]*(len(a)-1)
    for j in range(len(q)):
        q[j]=a[j]-(h*q[j-1] if j else 0)
    return q if a[-1]==h*q[-1] else None


def reference_response(fs,tags,power=1):
    # Simulated supplied response, independent of the decoder below.
    totals=Counter()
    for f,t in zip(fs,tags):
        for p,e in f.items():
            totals[p]+=t*e
    return prod(1+power*v for v in totals.values())


def tag_list(K,E):
    # A bounded coefficient catalog, not prime-row or nth-prime validation.
    tags=[]
    v=E+1
    while len(tags)<K:
        if reference_factors(v)=={v:1}:
            tags.append(v)
        v+=1
    return tags


def recover_symbolic(fs_small,tags,E,y):
    K=len(tags)
    Q=E*max(tags); D=K*E
    base=(Q+1)**D+1
    shared=reference_response(fs_small,tags,base)
    v,rem=divmod(y,shared)
    assert rem==0
    coefficients=[]
    while v:
        v,digit=divmod(v,base)
        coefficients.append(digit)
    hmap={e*t:(i,e) for i,t in enumerate(tags) for e in range(1,E+1)}
    assert len(hmap)==K*E
    result=[list(f.values()) for f in fs_small]
    for h,(j,e) in sorted(hmap.items()):
        while len(coefficients)>1:
            q=poly_div_linear(coefficients,h)
            if q is None:
                break
            coefficients=q
            result[j].append(e)
    assert coefficients==[1]
    return result,base


def size_bucket(fs,threshold,weights):
    # Supplied simulated histogram of actual prime LABEL bit lengths.
    # Large prime-power size after weighting would be the wrong statistic.
    high=Counter()
    for f,t in zip(fs,weights):
        for p,e in f.items():
            if p.bit_length()>=threshold:
                high[p]+=e*t
    return tuple(sorted(high.values()))


def coarse_geometry_and_tags():
    for r,K in SMALL_BLOCKS:
        A,Z=r*r-2*K,r*r-2
        xs=[r*r-2*m for m in range(1,K+1)]
        fs=[reference_factors(n) for n in xs]
        threshold=A.bit_length()
        assert 2*Z<3*A and Z<3*(1<<(threshold-1))
        real=[j for j,(n,f) in enumerate(zip(xs,fs),1) if f=={n:1}]
        for f,n in zip(fs,xs):
            for p,e in f.items():
                assert ((p**e).bit_length()>=threshold)==(len(f)==1)
                assert (p.bit_length()>=threshold)==(f=={n:1})
        supplied=size_bucket(fs,threshold,range(1,K+1))
        assert list(supplied)==real
        # Simulated binary count queries; the decoder sees only counts.
        calls=bits=0
        def query(lo,hi):
            nonlocal calls,bits
            calls+=1
            bits+=prod(xs[lo-1:hi]).bit_length()
            return len(size_bucket(fs[lo-1:hi],threshold,[1]*(hi-lo+1)))
        count=query(1,K)
        assert count==len(real)
        if count:
            lo,hi=1,K
            while lo<hi:
                mid=(lo+hi)//2
                if query(lo,mid):
                    hi=mid
                else:
                    lo=mid+1
            assert lo==min(real)
        E=exponent_cap(Z,K)
        tags=tag_list(K,E)
        base=(E*max(tags)+1)**(K*E)+1
        y=reference_response(fs,tags,base)
        small=[{p:e for p,e in f.items() if p<=K} for f in fs]
        rec,b=recover_symbolic(small,tags,E,y)
        assert b==base and all(sorted(a)==sorted(f.values()) for a,f in zip(rec,fs))
        M=E*K+1
        oldbits=prod(n**(M+j) for j,n in enumerate(xs,1)).bit_length()
        newbits=prod(n**t for n,t in zip(xs,tags)).bit_length()
        # No expanded P^base materialization. The *bit count* lower bound
        # needs this many bits just to represent it.
        countbits=((newbits-1)*base).bit_length()
        print("r,K,T,first index,count calls,total query bits,old/new tag bits,symbolic k bits,response bits,expanded-bitcount bits:",
              r,K,len(real),real[0] if real else None,calls,bits,oldbits,newbits,base.bit_length(),y.bit_length(),countbits)
    assert 3*2==2*3  # tags at or below E=3 would collide


def capped_matching_control():
    r,K=15061,93
    assert cutoff_K(r)==K and reference_factors(r)=={r:1}
    A,Z=r*r-2*K,r*r-2
    fs=[reference_factors(r*r-2*m) for m in range(1,K+1)]
    rough=[f for f in fs if min(f)>K]
    U=len(rough)
    atoms=[(p**e,e) for f in rough for p,e in f.items()]
    H=len(atoms)
    cut=(Z//(K+1)).bit_length()
    # The summary exposes only side and capped bit-length, not atom labels.
    large=Counter(min(a.bit_length(),cut) for a,e in atoms if a>r)
    small=Counter(a.bit_length() for a,e in atoms if a<r)
    B=sum(large.values())
    assert all(a!=r for a,e in atoms)
    assert all(e==1 for a,e in atoms)  # zero singleton penalty from profile
    assert (cut,U,H,B)==(22,23,38,22)
    assert large=={22:11,19:4,21:2,18:1,17:1,16:1,20:1,14:1}
    assert small=={10:5,9:4,8:3,7:2,12:1,13:1}
    def env(bit,large_side):
        lo,hi=1<<(bit-1),(1<<bit)-1
        if large_side:
            lo=max(lo,r+1)
            hi=Z if bit==cut else min(hi,Z)
        else:
            hi=min(hi,r-1)
        return lo,hi
    left=[env(b,True) for b in sorted(large.elements())]
    right=[env(b,False) for b in sorted(small.elements())]
    adj=[[j for j,(c,d) in enumerate(right) if lo*c<=Z and hi*d>=A]
         for lo,hi in left]
    match={}
    def augment(i,seen):
        for j in adj[i]:
            if j in seen:
                continue
            seen.add(j)
            if j not in match or augment(match[j],seen):
                match[j]=i
                return True
        return False
    nu=sum(augment(i,set()) for i in range(len(left)))
    T=sum(len(f)==1 for f in rough)
    N2=sum(len(f)==2 for f in rough)
    old=max(0,3*U-B-H)
    new=max(old,(3*U-H-nu+1)//2)
    assert N2<=nu and (nu,N2,old,new,T)==(12,11,9,10,10)
    assert large[cut]==11
    assert any(2202269 in f and len(f)>1 for f in rough)
    assert next(m for m,f in enumerate(fs,1) if f=={r*r-2*m:1})==30
    print("masked magnitude matching: r,K,cap,U,H,B,matching,N2,old,new,T,top count:",
          r,K,cut,U,H,B,nu,N2,old,new,T,large[cut])
    print("capped histogram top bucket merges one proper atom with ten singleton atoms")


def gcd_free_basis(xs):
    """Classical comparison reduction for symbolic products, not PGS inference."""
    entries=[(x,tuple(int(i==j) for j in range(len(xs)))) for i,x in enumerate(xs) if x>1]
    steps=0
    while True:
        pair=next(((i,j,gcd(a,b)) for i,(a,_) in enumerate(entries)
             for j,(b,_) in enumerate(entries) if i<j and gcd(a,b)>1),None)
        if pair is None:
            break
        i,j,g=pair
        a,u=entries[i]; b,v=entries[j]
        before=prod(x for x,_ in entries)
        entries=[entry for s,entry in enumerate(entries) if s not in (i,j)]
        entries.extend((x,w) for x,w in ((g,tuple(z+y for z,y in zip(u,v))),
                       (a//g,u),(b//g,v)) if x>1)
        assert prod(x for x,_ in entries)*g==before
        steps+=1
        assert steps<=sum(x.bit_length() for x in xs)
    assert all(prod(b**v[i] for b,v in entries)==x for i,x in enumerate(xs))
    assert all(gcd(a,b)==1 for i,(a,_) in enumerate(entries)
               for j,(b,_) in enumerate(entries) if i<j)
    return entries,steps


def profile_from_values(values,L):
    # Interpolation by Newton forward differences from supplied values at 0..L.
    coeff=[Fraction(0)]*(L+1)
    basis=[Fraction(1)]
    diffs=list(values)
    for j in range(L+1):
        for i,c in enumerate(basis):
            coeff[i]+=diffs[0]*c
        if j==L:
            break
        nextbasis=[Fraction(0)]*(len(basis)+1)
        for i,c in enumerate(basis):
            nextbasis[i]-=c*j/(j+1)
            nextbasis[i+1]+=c/(j+1)
        basis=nextbasis
        diffs=[b-a for a,b in zip(diffs,diffs[1:])]
    assert all(x.denominator==1 for x in coeff)
    p=[int(x) for x in coeff]
    while len(p)>1 and p[-1]==0:
        p.pop()
    ans=[]
    for h in range(1,L+1):
        while len(p)>1:
            q=poly_div_linear(p,h)
            if q is None:
                break
            p=q; ans.append(h)
    assert p==[1]
    return ans


def symbolic_equivalence_control():
    # General shared factors, overlapping powers, duplicate and unit bases.
    xs=(12,18,75,98,1,12,343,81,221)
    tags=(2**80+1,7,2**83+3,13,2**100,11,17,19,23)
    basis,steps=gcd_free_basis(xs)
    y=1; calls=0; maxbits=0
    for b,v in basis:
        L=b.bit_length()
        # Reference simulator for ordinary exact tau(b^k), not a native evaluator.
        f=reference_factors(b)
        response=[prod(1+k*e for e in f.values()) for k in range(L+1)]
        ex=profile_from_values(response,L)
        assert ex==sorted(f.values())
        t=sum(a*w for a,w in zip(tags,v))
        y*=prod(1+t*e for e in ex)
        calls+=L
        maxbits=max(maxbits,(b**L).bit_length())
    assert y==reference_response([reference_factors(x) for x in xs],tags)
    print("symbolic equivalence synthetic control: basis,steps,ordinary supplied calls,max input bits,response bits:",
          [b for b,v in basis],steps,calls,maxbits,y.bit_length())


if __name__=="__main__":
    print("PGS source:",SOURCE)
    congruence_controls()
    reversal_controls()
    high_root_control()
    coarse_geometry_and_tags()
    capped_matching_control()
    symbolic_equivalence_control()
    print("local exact controls complete; no native oracle, generator, or Lean run")
