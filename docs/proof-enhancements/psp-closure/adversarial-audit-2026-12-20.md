# PGS adversarial research: December 20, 2026

**The principal finding.** The first prime square in a gap can remain far from both prime endpoints while its nearest odd composite row is rough even at the actual growing PGS threshold, not just at a fixed test threshold. This happens for infinitely many genuine square-winning gaps. We also obtain growing lower bounds for winner placement in a family of nonsquare gaps with minimum divisor count between four and eight. These results narrow the problem: a global argument at the proposed log-squared cutoff must do more than exclude individual rough rows or invoke a fixed prefix length.

**Scope and status.** This is a non-authoritative research note. The mathematical deductions below use named, unconditional classical imports for comparison, not PGS inference. They are not claims of priority in the wider mathematical literature. The canonical GWR is proved; the proposed uniform bounded compression (UBC) and Prime-Square Proximity (PSP) remain open. No canonical proof, generator, or theorem status is changed. No counterexample to the growing cutoff was found.

Pinned source: [eb884bcc184aa8d362f644b4c1dc6e6a03be2482](https://github.com/zfifteen/prime-gap-structure/commit/eb884bcc184aa8d362f644b4c1dc6e6a03be2482), unchanged from yesterday's research commit when this session began.

## 1. Continuity and exact obligations

Start with consecutive primes p and q, the ordered divisor-count field tau, its interior minimum d, and the first location w attaining d. The canonical Gap Winner Rule (GWR) identifies w as the unique maximum of F(n)=(1-tau(n)/2)log n and the minimum of the nonnegative excess E=-F. This is independent of placement. In [PROOF.md](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/PROOF.md#L118), lines 118-245 are the finite-base-free proof. Lines 324-345 and 420-479 define the open targets:

```text
C(x) = max(64, ceil((log x)^2/2))
UBC: w-p <= C(q)
PSP: r²-p <= C(r²), when w=r² is the first interior prime square.
```

The [prefix attainment target](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/research/04-bounded-compression/docs/prefix_attainment_theorem_target.md), [completion audit](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/research/04-bounded-compression/docs/current_completion_audit.md), [status tiers](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/docs/STATUS_TIERS.md) and [Lean audit](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/docs/proof-enhancements/lean-readiness.md) agree on this separation. The [December 18](adversarial-audit-2026-12-18.md) and [December 19](adversarial-audit-2026-12-19.md) research notes are prerequisites, not alternative canon. In particular:

- Small-prime absorption in 4c.1 had the inequality in the wrong direction. The bounds on large primes do not extend to small primes with repeated row occupancy.
- In [4c.2b](s1-sublemma-4c2.md), 2m=h²+d'(h-r), where d' is the cofactor adjustment, not the divisor-count minimum. Since h-r is negative, d'=1 is not a lower-bound argument. The local 83²-2=71*97 control does not violate PSP. The r=4909 fixture from yesterday is a genuine unique-square winner, with offset 72 and a first-row least factor 191 above even its growing M=floor(C(r²)/2), but with only the fixed 32-row window fully activated.
- Yesterday's theorem comparison bounds possible UBC violations among prime starts p≤X by O(X/log³ X), hence their relative fraction by O(1/log² X). It does not exclude all violations. It separately proves that square-winning gaps occur with count asymptotic to pi(sqrt X), and almost every prime root has its square as the only integer square in its enclosing gap.
- Finite-base status: the K128 offset-134 example, finite q<8,886,111 table and three residual branches are separate. They are no longer premises for the universal score proof. Replayed the pinned exact K128 certificate today. The full optional finite-base/residual replay was executed yesterday, not again today.

Today we attack growing square offsets and remaining local capacity assumptions, then use the dual frequency of low-divisor rows to get a result about genuine nonsquare winner placement. We also make the GWR formalization simpler. The arithmetic geometry controls from Dec 15-18 remain useful specifically as warnings against inference from scalar projections, exact-copy assumptions, ineffective bounds, and large or uncomputable witnesses. No ultrafilter, Gaussian rank, entropy or exact-copy bound is assumed to transfer to PGS; the applicable distinctions are stated explicitly below.

## 2. Square branch: quantitative growing-window avoidance

Let r be prime, and p(r) and q(r) the consecutive primes immediately below and above r². Write D_-(r)=r²-p(r), D_+(r)=q(r)-r².

### A. Counting near-square prime pairs uniformly

For any fixed 0&lt;epsilon&lt;1, put H=floor((log R)^(1-epsilon)). As R tends to infinity, the relative fraction of prime roots r≤R with either D_-(r)≤H or D_+(r)≤H tends to zero. Thus the fixed-H result of yesterday improves to an explicit almost-logarithmic growing H, in an asymptotic and potentially ineffective sense.

Proof. Two published imports are required.

1. Tao and Teräväinen, [The Hardy-Littlewood-Chowla conjecture in the presence of a Siegel zero](https://doi.org/10.1112/jlms.12663), Lemma 3.2, is an unconditional upper-bound sieve (despite the topic of the paper). If a set of integers up to Y avoids b_t residue classes modulo every prime t≤Y, with b_t uniformly bounded, its cardinality is at most a constant times Y times the product of 1-b_t/t. No assumption about a Siegel zero is used in this lemma.
2. Ford, Heath-Brown and Konyagin, [Large gaps between consecutive prime numbers containing perfect powers](https://arxiv.org/pdf/1411.6543), Lemma 3.1, for rho_u(t)=#{a mod t: a²+u=0 mod t}, gives for fixed delta>0, uniformly in every nonzero signed integer u and 2<B≤Z:

```text
product_{B<t<=Z}(1-rho_u(t)/t) <<_delta |u|^delta log B/log Z.
```

The cited lemma handles reducible polynomials as well. Its proof uses Siegel's theorem, so the constant can be ineffective. These are uniform upper bounds, not lower bounds or assertions of independent primality.

Discard r≤sqrt R once, at cost at most sqrt R roots. Fix 0&lt;|u|≤H and set Z=R^(1/4), B=max(3,H). For r prime and r²+u prime, both exceed Z. For every prime t≤Z, r must avoid zero modulo t. For B&lt;t≤Z it must also avoid the rho_u(t) roots of a²+u. Because t>|u|, these added classes do not overlap zero. The total number forbidden per prime is at most three; use zero forbidden classes above Z. Since

```text
1-(1+rho)/t <= (1-1/t)(1-rho/t),
```

Mertens' product estimate and the two cited lemmas give at most

```text
O_delta(R |u|^delta log B/(log R)^2)
```

prime pairs for this u among the remaining roots. Sum over at most 2H signed offsets. The total exceptional count is

```text
O_delta(R H^(1+delta) log(H+3)/(log R)^2 + sqrt R).
```

Divide by pi(R) and choose delta&lt;epsilon/(1-epsilon). This tends to zero. Odd offsets additionally give even values for odd roots, and negative square shifts cause no exception to the upper bound. This is a finite union bound at each R with a uniform polynomial estimate, not an exchange of fixed-modulus limits.

The independent first-square restriction from yesterday still applies: Heath-Brown, [The Differences Between Consecutive Primes V](https://arxiv.org/pdf/1906.09555), Theorem 1, bounds the total length of gaps of width at least sqrt p with starts p≤Y by O_eta(Y^(3/5+eta)). Charge each empty adjacent-square interval to such a gap; integer roots in [R,2R] with no prime in either of ((r-1)²,r²) or (r²,(r+1)²) number O_eta(R^(1/5+eta)), after adjusting eta. The charged intervals have disjoint interiors on each side and length at least R, and a gap can contain more than one interval but is charged by total length. Both odd and even roots are covered by this upper bound. For the remaining prime roots, their square is the only integer square in the gap, hence the GWR winner. Intersecting the exceptional sets proves the quantitative square-winning claim. By slightly reducing the exponent one can express it along roots with D_±>(log r)^(1-epsilon); the statement at common sample bound R already suffices.

### B. A simultaneous dynamic roughness and growing activation family

For every fixed 0&lt;epsilon&lt;1 there are infinitely many genuine first-square winners with both D_±>(log r)^(1-epsilon) and with the least prime factor v of r²-2 satisfying

```text
M(r) < v,  v asymptotic in order to (log r)^2,
M(r) = floor(C(r²)/2).
```

In particular, the rough m=1 row survives at the actual growing M(r), even in genuine gaps with a large increasing number of preceding odd rows activated. This is a stronger obstruction to the proposed local exclusion than the fixed-M result. It is not a full activation example at C(r²).

Proof. Work on prime roots R&lt;r≤2R. Set z=ceil(2(log(2R))²). For sufficiently large R we have C(r²)≤z. Fixed-modulus prime distribution supplies a prime ell congruent to 1 modulo 8 in (z,2z]; quadratic reciprocity gives a nonzero root a of 2 modulo ell. Restrict r to a modulo ell. Now r²-2 is composite, because ell divides it and the value exceeds ell. Seek r in that residue class for which no prime t≤z divides r²-2. The prime 2 is automatically excluded for our odd roots. For odd t≤z let rho(t) count the nonzero roots of 2 modulo t. Then rho(3)=0 and rho(t) is 0 or 2; write g_t=rho(t)/(t-1).

Here is a finite inclusion-exclusion proof of the necessary lower bound, with a quantitative distribution theorem rather than a heuristic independence assumption. For squarefree d formed from the odd primes t≤z write rho(d)=product rho(t), g(d)=product g_t. By CRT there are exactly rho(d) reduced classes modulo ell*d satisfying the congruences for r. Define

```text
T = (pi(2R)-pi(R))/(ell-1)
N_d = #{R<r<=2R : r prime, r=a mod ell, d divides r²-2}.
N_d = T g(d) + O(rho(d) E(ell*d)),
```

where E(q) is the maximum absolute error in the dyadic prime count in a reduced class relative to (pi(2R)-pi(R))/phi(q). The ordinary Bombieri-Vinogradov theorem for prime counts gives, for each fixed A>0, sum E(q) over q≤(2R)^(1/2)/(log(2R))^B = O_A(R/(log R)^A), with B depending on A, by taking the difference of the two endpoint counts. See Jie Wu, [On values taken by the largest prime factor of shifted primes](https://doi.org/10.1017/S144678871800023X), equation (2.1), for this standard imported formulation.

Use the lower Bonferroni truncation through the least odd integer k≥100 loglog z. Namely sum mu(d) N_d over squarefree d with at most k prime factors from the sieving set. For a root with j hits, its truncated alternating coefficient is bounded above by the indicator j=0, with equality for j≤k; this is the ordinary binomial identity and proves the lower bound. Every modulus ell*d is at most ell*z^k=R^o(1); these are distinct as d varies, and rho(d)≤2^k=(log z)^O(1)≤log R eventually. Thus taking A sufficiently large makes the total weighted BV error O_A(R/log^(A-1) R), negligible compared with the main lower bound below.

For the main term let V=product_{3≤t≤z}(1-g_t) and S=sum g_t, over primes. Every factor is positive. From g_t≤2/(t-1), rho(3)=0 and Mertens,

```text
S <= 3 loglog z + O(1)
V >> (log z)^(-2).
```

For the latter compare 1-2/(t-1), t≥5, with (1-1/t)^2: their ratio is 1+O(1/t²), positive, so the product of ratios is bounded below. The omitted main terms in the truncation have absolute sum at most sum_{j>k} S^j/j!, by nonnegative elementary symmetric sums. The factorial bound j!≥(j/e)^j and the successive ratio S/(j+1) show this tail is O(2^(-k))=o(V) with the chosen k. Hence at least

```text
>> R/(ell log R (log z)^2)
```

prime roots in the class have no factor of r²-2 at most z. All satisfy z&lt;v≤ell≤2z. This calculation is deterministic; the product V is a main-term coefficient, not a probability model. It counts a large set of genuine arithmetic roots.

Now exclude roots which have a prime r²+u at any signed offset 0&lt;|u|≤H=floor((log R)^(1-epsilon_0)), for fixed 0&lt;epsilon_0&lt;epsilon. Apply the previous upper-bound sieve again, this time to the integer parameter j with r=a+ell*j and 1≤j≤2R/ell. For primes t≤Z'=(R/ell)^(1/4), t≠ell, prohibit r=0 modulo t. For t>B'=max(ell,H,3)=ell eventually, prohibit the roots of r²+u as well. The affine map j↦a+ell*j is invertible modulo t, so the same counts of distinct prohibited residue classes apply. Restrict attention to r>R, so both candidate primes exceed the sieving limit. The product over t≠ell from the first prohibition changes Mertens' bound by at most 1/(1-1/ell); the second product is bounded by the uniform Ford-Heath-Brown-Konyagin lemma. We have log Z' comparable to log R and log B'=O(loglog R). The count of bad roots for all signed offsets is at most

```text
O_delta(R H^(1+delta) loglog R/(ell (log R)^2)).
```

Dividing this by the lower rough-root count gives O_delta(H^(1+delta)(loglog R)^3/log R)=o(1) if delta&lt;epsilon_0/(1-epsilon_0). Hence almost all of the lower-count family avoid every prime offset in that range. Finally remove the O_eta(R^(1/5+eta)) roots failing the adjacent-square condition, negligible against R divided by a fixed power of log R. This proves the simultaneous result. The slack epsilon_0&lt;epsilon converts H at R to the displayed bound in terms of r≤2R after absorbing floors, and all these roots tend to infinity.

In the canonical factor coordinates for m=1, put h=r-v and d'=(r²-2)/v-(r+h). Both are even, and d'>0 for large r since v has order log²r. In fact h=r-O(log²r)>sqrt r, d' has order r²/log²r, and exactly h²+d'(h-r)=2. The row index satisfies 1≤floor(sqrt r/2). Thus the large displacement cancels h² exactly within the true local geometry. Our rough row occurs inside an actual first-square gap, but we have only floor(H/2) odd rows activated, not the full M(r). The first unsupported inference in a proposed closure is replacing H by C(r²), or claiming that the remainder of the activated rows is impossible based on the m=1 algebra. Neither follows.

### C. An independent logarithmic lower bound for some square winners

A different route starting from the prefix row field yields a complementary result. For any fixed 0&lt;epsilon&lt;1/8, infinitely many genuine square winners have both D_±>(1/8-epsilon)log r. This does not require the lower-bound sieve in B, and demonstrates why moving from a fixed window to a logarithmic window is not enough by itself.

Fix 0&lt;c&lt;1/16 and set K=floor(c log X). Form P0 as the product of odd primes ≤2K+1; choose ell congruent to 1 modulo 8 in (2K+1,4K+2], and prescribe r=1 mod each prime of P0, r²=2 mod ell (one nonzero root). The reduced CRT class has modulus Q0=P0*ell, with log Q0=2c log X+o(log X), by PNT. For every r in the class with sqrt X&lt;r≤X, each r²-2m, 2≤m≤K, is divisible by some prime factor of 2m-1; r²-2 is divisible by ell; r²+2m is divisible by a prime factor of 2m+1 for 1≤m≤K. Row values exceed these divisors, and odd offsets yield even composites for an odd prime r. Therefore both D_±>2K for prime roots in the class.

James Maynard, [On the Brun-Titchmarsh theorem](https://www.impan.pl/shop/publication/transaction/download/product/83060), Theorem 3.2 (Acta Arithmetica 157 (2013), DOI 10.4064/aa157-3-3), gives a uniform lower bound of order X log Q0/(sqrt Q0 phi(Q0) log X) for prime roots ≤X in each reduced class when Q0 is sufficiently large and X≥Q0^8. Here Q0<X^(1/8) by the strict choice of c; the count is at least a constant times X^(13/16)/log X. Remove at most sqrt X small roots and the Heath-Brown O_eta(X^(1/5+eta)) bad square roots. Many remain. Since log r≤log X, choose 2c>1/8-epsilon and absorb the floor. This gives the claimed genuine first-square, two-sided offset bound. The first row's forced divisor is of order log X, so this construction does not by itself establish growing-M roughness. Increasing K to order log²X breaks the condition X≥Q0^8.

### D. A stronger literature route not promoted

Maier and Rassias, [Large gaps between consecutive prime numbers containing square-free numbers and perfect powers of prime numbers](https://arxiv.org/pdf/1504.01645), Theorem 1.2, already establishes prime avoidance on both sides of infinitely many prime-root k-th powers at a Rankin-scale width proportional to log t log_2 t log_4 t/(log_3 t)^2. A bare infinitude result cannot be intersected with a density-one unique-square property. Their Section 6 matrix count suggests that the exceptional-square count could be subtracted; the available text has indexing ambiguities in the exceptional-character set and congruence assignment (Definitions 5.5 and 5.9), and column offset u-1 requires care. Independent agents outlined repairs using the quadratic large sieve and a good-primorial progression estimate. We did not promote the repaired argument without a separate complete audit of those steps. Their later [arXiv:1512.03936](https://arxiv.org/pdf/1512.03936) gap-width theorem by itself also does not place the square relative to the left endpoint. The robust comparison in C survived; the stronger first-square extension is a separate research target. None of these scales is the proposed log-squared cutoff.

## 3. Nonsquare branch: a growing obstruction to early bounded-load winners

The same dual approach applies to nonsquare PGS winners. Instead of immediately bounding the location of the global minimum, ask how many short prefixes can even contain a row below a specified divisor load.

### A. A prefix length versus divisor-load phase bound

Use Kevin Ford's [A Hardy-Ramanujan type inequality for shifted primes and sifted sets](https://www.ford126.web.illinois.edu/wwwpapers/HR_shift.pdf), Lithuanian Mathematical Journal 61 (2021), author's corrected version March 19, 2025, Corollary 1. Write omega(n) for the number of distinct prime divisors. For every nonzero integer a, x≥2|a|, k≥1, put s=2 if a is odd and 1 otherwise. In its uniform upper bound,

```text
#{-a<p<=x : omega((p+a)/s)=k}
 << (|a|/phi(|a|)) pi(x) (loglog x+O(1))^(k-1)/((k-1)! log x).
```

We restrict to odd prime starts and positive shifts; (p+a)/s is then an integer greater than 1, excluding k=0. Since tau(n)≥2^omega(n), any row with tau(p+a)≤D has omega((p+a)/s)≤floor(log_2 D). Because

```text
a/phi(a) = sum_{b|a} mu(b)^2/phi(b)
sum_{a<=H} a/phi(a) <= H product_t (1+1/(t(t-1))) = O(H),
```

the sum over a≤H≤X/2 costs only O(H). The Euler product converges since the sum of reciprocals of squares converges. For fixed D with K=floor(log_2 D)≥1, the number of prime starts p≤X having some row of count at most D among p+1,...,p+H is at most

```text
O_D(pi(X) H (loglog X)^(K-1)/log X + 1).
```

The extra one permits p=2. This controls all such rows, regardless of gap membership, so also bounds the count of winners with d≤D and w-p≤H.

There is a growing-load refinement. Fix 0&lt;c&lt;1, set L0=loglog X, K=floor(c L0), D=(log X)^(c log 2), and define I(c)=1-c+c log c. If a row has tau≤D then omega((p+a)/s)≤K. For the sum over k≤K in Ford's bound, majorize loglog X+O(1) by L0+C0 for a fixed constant C0. The ratios backwards from the last term are at most (K-1)/(L0+C0), bounded away from one. Stirling's formula gives the sum at most

```text
O_c(L0^(-1/2) exp(c(1-log c)L0)).
```

For H=floor((log X)^alpha), 0≤alpha≤I(c), the fraction of prime starts with at least one low-load row is consequently

```text
O_c((log X)^(alpha-I(c))/sqrt(loglog X)) + O(1/pi(X)).
```

It tends to zero even at equality. Thus for a density-one set of prime starts all first H rows have tau greater than (log X)^(c log 2). For sufficiently large X this also forces the entire H-row prefix to be composite, hence q-p>H. This last statement is a lower bound on raw gap width on that set, not a lower bound on witness offset. Only if the actual gap minimum is at most D does the conclusion force w-p>H. We do not assume bounded or tight minimum counts for almost all gaps.

### B. Genuine late nonsquare winners, not just a prefix statistic

For each fixed eta>0 and all sufficiently large X, at least a constant times

```text
X/(log X (loglog X)^(6+eta))
```

consecutive prime gaps wholly inside [X,2X) have 4≤d≤8 and

```text
w-p > floor(log X/(loglog X)^(8+2eta)).
```

Therefore at least one specific divisor count in {4,5,6,7,8} has unbounded winner offsets. This is not a proof for d=4 individually, and no log-squared counterexample follows.

Proof. Import Joni Teräväinen [Almost primes in almost all short intervals](https://arxiv.org/pdf/1510.06005), Theorem 1: all but o(X) integer starts x≤X have an interval of length log x*(loglog x)^(6+epsilon) containing a product of exactly three distinct primes. Such a composite has tau=8. Let L=ceil(2 log X (loglog X)^(6+eta)), partition [X,2X) into disjoint half-open integer cells of length L, discarding the last partial cell. Apply Teräväinen with epsilon=eta/2. Every cell devoid of such a product contributes at least L/3 distinct bad integer starts in its initial third: the corresponding theorem intervals fit strictly within that cell for all sufficiently large X. Distinct cells contribute disjoint starts. There are only o(X/L) such bad cells.

Let n_i be the number of primes in cell i. PNT gives sum n_i of order X/log X. Every unordered distinct-prime pair in a cell has positive even shift a<L. Ford's Corollary 1 at x=2X, s=1, k=1 upper-bounds the number of pairs for that shift by O((a/phi(a)) X/log² X); allowing prime powers only enlarges this upper bound. Odd shifts are impossible here. Thus

```text
sum_i n_i^2 = sum_i n_i + 2 sum_i #{unordered pairs in cell i}
             << X L/(log X)^2.
```

By Cauchy-Schwarz the number of cells containing primes is at least a constant times X/L. After removing the o(X/L) cells lacking an exact-three-prime composite, at least that order of cells contain both objects.

For each mixed cell choose one such composite t and one prime P1 in the cell. The consecutive prime endpoint of the gap containing t in the direction of P1 lies between t and P1 inclusive of P1 and is therefore in that cell. Charge the cell to the gap containing t. A given gap has only two endpoints; distinct half-open cells cannot contain the same endpoint. Thus at most two mixed cells charge a single gap. Remove at most two gaps crossing the dyadic boundaries. The remaining gaps have d≤8. At most O(sqrt X) of them contain prime-square winners, since each has a distinct prime square below 2X. The others have 4≤d≤8.

Now apply A with D=8, K=3, and H=floor(log X/(loglog X)^(8+2eta)), at 2X for all starts. It bounds the count landing at or before H by

```text
O(X/(log X (loglog X)^(6+2eta))) = o(X/L).
```

Subtract these early cases. This proves the late-winner bound in genuine prime gaps. The pigeonhole conclusion follows because H grows and there are only five possible divisor counts.

This deduction compounds only earlier checked parts. The two-endpoint charging is necessary: a generic short interval containing almost primes need not correspond to a gap that contains a composite of a given divisor count. In particular, the Matomäki P2 theorem used yesterday cannot replace the exact E3 import here. It permits primes and does not ensure any composite of the needed load. First unsupported inference: selecting d=4 alone from the d≤8 bound, or concluding any upper placement bound. Neither is justified.

## 4. Formalization support: eliminate strict convexity from the GWR proof

The newest canonical GWR proof needs only the explicit Bertrand import, short divisor average and a strict logarithmic chord estimate. A simpler proof of the exact same chord estimate is available, with a discrete count interface that avoids an integral estimate and handles perfect squares explicitly.

Take k&lt;w in the finite composite interval and H=w-k. Bertrand supplies a prime t with k&lt;t≤2k for k>1. If w≥2k, t belongs to the all-composite interval, contradiction. Thus 0&lt;2H&lt;w. Set A=w-2H, B=2H, both positive. Then A+B=w, and

```text
A*(w/k-1) + B*(w/(2k)-1) = 0.
```

The elementary log tangent is strict at w/k>1 and weak at w/(2k)>0. Multiply the two inequalities log x≤x-1 by A and B respectively and sum. The weighted left side equals w log(w/k)-2H log 2 and the weighted right side is exactly zero. Therefore

```text
log(w/k) < (2H/w) log 2.
```

This proves the identical strict margin input without strict convexity. It needs no numerical bound for log 2 beyond log 2&lt;1, itself the same strict tangent at x=2.

The short divisor average can be proved by finite injection. Let m=floor(sqrt w), and consider all pairs (n,f) with k≤n&lt;w and proper nontrivial divisor f of n. Map each to

```text
a = min(f,n/f)
j = floor((n-k)/a)
b = 1 if f>n/f, else 0
(a,j,b), 2<=a<=m, 0<=j<=floor((H-1)/a), b in {0,1}.
```

A fixed a,j puts n in a half-open bin of a consecutive integers. Because a divides n, the bin contains at most one such n. With a,n,b fixed, f equals a when b=0 and n/a otherwise. The map is injective, including when f=n/f (then b=0). Its capacity is at most 2 sum_{a=2}^m(floor((H-1)/a)+1), which is bounded above by 2 sum_{a=2}^m(H/a+1). Since all earlier n have at least d+1 divisors, this implies the canonical inequality. For a≥3, log((a-1)/a)≤-1/a gives 1/a≤log a-log(a-1); summing telescopes. Hence

```text
H(d-1) <= H(1+log(w/4))+w/2
2(F(w)-F(k)) > (1-log 2) log(w/4) >= 0.
```

The latter follows exactly as in PROOF.md: use H/w&lt;1/2, e=tau(k)≥d+1, and the strict chord estimate just derived. If the earlier interval is empty, the claim is vacuous; later rows are handled by the canonical ordered comparison. This reconstructs GWR on all finite consecutive-composite intervals without finite-base reliance.

Lean handoff (not code claimed compiled): [GWR.lean](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/lean-4/PGS/GWR.lean) defines EarlierSideClosed, IsLeftmostMinTau, InteriorComposite and the conditional maximizer. [Basic.lean](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/lean-4/PGS/Basic.lean) defines tau by an explicit filtered list. Do not replace it silently by an arithmetic-function sigma. First prove equivalence, for n>0, to n.divisors.card (using nodup filter and membership). Pinned Mathlib v4.30.0 (see [lakefile.lean](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/lean-4/lakefile.lean)) has these relevant source interfaces:

| Mathlib module | Existing names to use |
| --- | --- |
| NumberTheory/Bertrand.lean | Nat.exists_prime_lt_and_le_two_mul |
| Analysis/SpecialFunctions/Log/Basic.lean | Real.log_lt_sub_one_of_pos, Real.log_le_sub_one_of_pos |
| NumberTheory/Divisors.lean | Nat.filter_dvd_eq_divisors, Nat.mem_divisors |
| Data/Nat/Sqrt.lean | Nat.le_sqrt, Nat.sqrt_le |
| Data/Finset/Card.lean | Finset.card_le_card_of_injOn |
| Algebra/BigOperators/Group/Finset/Sigma.lean | Finset.card_sigma |
| Data/Finset/Prod.lean | Finset.card_product |

These names were source-inspected by an independent reviewer at v4.30.0, not typechecked in this environment. Proposed proof order: list/finset bridge, composite-tau versus Nat.Prime bridge, finite injection with Nat.div bin inequalities, real harmonic telescoping, purely real earlier margin, then construct EarlierSideClosed from existing IsLeftmostMinTau and InteriorComposite hypotheses. Preserve the old conditional wrapper for compatibility. The predicates permit arbitrary endpoints; represent a finite interval [a,b] as (a-1,b+1), rather than restricting to prime endpoints. First machine-unclosed step is the divisor-list/cardinality bridge and finite injection, not a new analytic axiom. The PSP and UBC Lean statements still receive SquareBranchCapacityContra and AnalyticUBCClosure; today's comparison theorems do not discharge them.

## 5. Reproducibility and adversarial audit

Run the [companion standard-library script](scripts/pgs_adversarial_audit_2026_12_20.py) from the closure scripts directory:

```sh
python3 pgs_adversarial_audit_2026_12_20.py
python3 -m py_compile pgs_adversarial_audit_2026_12_20.py
```

The pinned high-magnitude control in that script is:

```text
r = 1000006981
p = 1000013962048734289
q = 1000013962048734389
w = r² = 1000013962048734361
w-p = 72, q-w = 28
w-2 = 1201 * 832651092463559
h = 1000005780, d' = 832649092450798
C(w), C(q) in [841,882], so M(r)<=441
```

The script checks complete recursive Lucas certificates for r, p and q: given a certified complete prime factorization of n-1, the displayed base has power n-1 equal to 1 modulo n and no power (n-1)/s equal to 1 for a prime divisor s of n-1. Its order is exactly n-1, forcing all nonzero classes to be units and n to be prime. Trial division at leaves below 10^6 is finite exact audit. It checks a supplied proper divisor for every one of 99 interior rows, that w is the only square in the gap, and that no integer from 2 to 1200 divides w-2. The square has exactly three divisors, so this determines the actual winner without computing all divisor magnitudes. The cutoff interval is rationally certified by enclosing e via its factorial series and comparing the 41st and 42nd powers. The offset is 72, so full dynamic activation fails. No proposed uniform cutoff is violated. This fixture reaches 10^18 in magnitude but is only an exact local proof-support control, not a program-level generator regime or validation of any asymptotic estimate. Fixture discovery was an offline classical audit (SymPy); replay requires no search or external library. No nth-prime validation was performed.

Observed execution on this session:

```text
exact gap: 1000013962048734289 1000013962048734389 root 1000006981 offsets 72 28
rough m=1: 1201 832651092463559 h 1000005780 d 832649092450798 C in [841,882]; M<=441; no PSP violation
CRT covering: K in {1,2,3,4,8,16,32}
Bonferroni sign and remainder controls: 167 odd primes, 11 truncations
affine sieve disjoint-root controls: 784
GWR incidence windows, keys, tangent identities: 4656 453088 62249
All local exact proof-support checks completed.
```

SHA256: f0ebd8bd781797422cfb5e6667a01c3727772290e86bb172114b0db10738fdf7. Both commands exited 0. Three altered Lucas records (base 1, missing final factor, base 2) rejected in a separate local corruption test; restoring the original record succeeded. The independent GWR reviewer also checked 19,306 integer windows with 4,647,264 incidence keys and 998,999 rational tangent identities on larger bounded ranges. Such checks illustrate, but do not prove, the universal arguments. The exact pinned repo K128 verifier was fetched as bytes, Git blob 4593ce63bfcd74e67199427cb3a43bbc0f011712, and its default certificate replay exited 0. It still shows offset 134 with no square in the gap and is not a violation of C(q)=1589.

Four independent agents pursued different initial hypotheses (growing square offset, local roughness capacity, nonsquare prefix duality, formal GWR algebra). Targeted review explicitly attacked hidden global hypotheses, parity and factor coordinates, uniformity of growing moduli and shifts, first-square and half-open-cell endpoint leakage, sieve dimension, representation/certificate costs, and exact control validity. A separate agent rederived the divisor-load bound from Ford's theorem statement including the equality exponent; another independently reviewed the nonsquare charging proof and the weighted tangent proof. The initial loglog activation result was strengthened by attaching a uniform upper sieve to the growing-roughness lower count. The stronger repaired Rankin-scale construction did not meet the promotion gate. At saturation, more repetition of the same comparisons would not exclude log-squared violations. Human analytic-number-theory and Lean review remain appropriate.

| QA criterion | Outcome | Evidence or correction |
| --- | --- | --- |
| Claim alignment and PGS boundaries | Research support reviewed | All imports are comparison arguments; UBC and PSP open. GWR unchanged. |
| Algebra, controls and explicit premises | Independent hostile checks completed | Growing roughness plus activation strictly below C; no d=4 inference; distinct roots and endpoints. |
| Local reproducibility | Executed | Exact 10^18-magnitude fixture, CRT/Bonferroni, affine sieve and incidence controls, pinned K128 replay. |
| Theorem versus effectivity | Separated | Ineffective imported estimates cannot supply explicit thresholds or cheap construction. |
| Lean and full project regression | Partial | No Lean/lake/elan installed, no local git checkout, no full suite. No new formal result claimed. |
| Documentation and diff | Local render and scoped comparison | Dated note, standalone script, append-only log; published preview checked if available. |

## 6. Cumulative ledger and next research direction

- The exact GWR ordering theorem survives. A formalization route is now shorter, with explicit natural-number incidence and log-tangent components. It is not an algorithm for discovering w cheaply.
- The fixed 128-window theorem for minimum four remains false by the explicit K128 certificate, and the new nonsquare result independently rules out a uniform fixed window for the full bounded-count family 4..8. Individual d=4 growing lower bounds are still unresolved. The quantitative density-one upper bound on UBC violations from yesterday is consistent with today's lower bounds, because today's scales are strictly smaller than log².
- Fixed-window and isolated growing-roughness exclusions of the square branch fail under actual first-square conditions. The full activation hypothesis D_->C(r²) is not established by these controls. Small-prime occupancy remains repeated; it cannot be converted to one-prime/one-row capacity.
- Endpoint determinacy: GWR fixes the winner in a specified complete interval. The prefix lower-tail theorem does not reconstruct the suffix after w or q. Yesterday's exact unitary descent loses full endpoint information; the Cartesian-tree equality is faithful to range-winner indices but not to divisor magnitudes and has storage linear in interval length. No new compressed endpoint decoder survives today. The sieve lower count likewise establishes existence, not efficient extraction from a public integer, and the Lucas witness representation may require computing substantial factorizations to obtain it. Its successful replay is not a cryptographic inversion result. This is the concrete connection with prior exact-copy, rank/entropy and effective-versus-constructive controls. Do not infer RH from the classical DNI Dirichlet series identities.
- Next session: attack the full growing activated block directly. A possible concrete target is to quantify the intersection incidence of rough rows at lengths comparable to log²r while retaining exclusions from *the actual earlier prime endpoint*, not just local factor capacity. The comparison lower bound with exact E3 witnesses gives a nonsquare control population for any proposed placement invariant. For formal work, begin by implementing and compiling the divisor-incidence bridge under pinned Mathlib, then the two-point log tangent. If possible, independently audit the repaired Rankin-scale first-square proof without mistaking gap width for position. Report unresolved if the mechanism does not survive.

This session was substantive but shorter than a measured hour. Reviewed mathematical deductions survived; no proof of universal placement did. No formal or external peer endorsement is claimed.

## Sources and pinned repository paths

- [AGENTS.md](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/AGENTS.md), [START_HERE.md](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/research/00-index/continuity/START_HERE.md), [ACTIVE_TARGET.md](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/research/00-index/continuity/ACTIVE_TARGET.md), [continuity contract](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/research/00-index/continuity/continuity_and_shape_contract.md). Local Lumos cache and principal machine-only memory were unavailable.
- [PROOF.md](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/PROOF.md) lines 118-245 GWR, 324-345 placement, 347-375 K128 example, 376-418 finite checks, 420-479 PSP.
- [Square closure](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/docs/proof-enhancements/psp-closure/s1-sublemma-4c2.md), [bounded compression chapter](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/research/04-bounded-compression/README.md), [K128 certificate](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/docs/proof-enhancements/scripts/verify_k128.py).
- [GWR.lean](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/lean-4/PGS/GWR.lean), [BoundedCompression.lean](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/lean-4/PGS/BoundedCompression.lean), [SORRY_AXIOM_INVENTORY.md](https://github.com/zfifteen/prime-gap-structure/blob/eb884bcc184aa8d362f644b4c1dc6e6a03be2482/lean-4/SORRY_AXIOM_INVENTORY.md) (historical July milestone).
- Tao and Teräväinen, [JLMS, DOI 10.1112/jlms.12663](https://doi.org/10.1112/jlms.12663), Lemma 3.2; Ford, Heath-Brown and Konyagin, [arXiv:1411.6543](https://arxiv.org/pdf/1411.6543), Lemma 3.1.
- Wu, [J. Aust. Math. Soc. 107 (2019), DOI 10.1017/S144678871800023X](https://doi.org/10.1017/S144678871800023X), equation (2.1), BV; Mertens, Bertrand, PNT and fixed-modulus PNT-AP are ordinary classical imports.
- Maynard, [Acta Arithmetica 157 (2013), DOI 10.4064/aa157-3-3](https://www.impan.pl/shop/publication/transaction/download/product/83060), Theorem 3.2; Heath-Brown, [arXiv:1906.09555](https://arxiv.org/pdf/1906.09555), Theorem 1.
- Ford, [HR_shift.pdf, corrected 2025 author version](https://www.ford126.web.illinois.edu/wwwpapers/HR_shift.pdf), Corollary 1; Teräväinen, [arXiv:1510.06005](https://arxiv.org/pdf/1510.06005), Theorem 1.
- Maier and Rassias, [arXiv:1504.01645](https://arxiv.org/pdf/1504.01645), Theorem 1.2 and Section 6, and [arXiv:1512.03936](https://arxiv.org/pdf/1512.03936). Listed as a stronger comparison and pending first-square repair, not promoted by this report.
- Alpöge and Furman, [arXiv:2608.13637, Appendix B](https://arxiv.org/pdf/2608.13637), research protocol only. Its zeta-zero conclusion is not a premise here.
