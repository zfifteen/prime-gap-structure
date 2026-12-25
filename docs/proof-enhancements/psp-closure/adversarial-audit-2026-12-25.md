# PGS adversarial research: December 25, 2026

Status: research proof support, not canonical theorem promotion.

Take the odd integers immediately below a prime square. Today we found a mathematically provable exclusion region for their divisors. For almost every prime root, the only divisors close to the root belong to the special symmetric factor pairs. Away from those pairs, there is a much wider region with no divisors. This explains why attempts to confine all rough composite rows to a narrow neighborhood of the root cannot prove the placement conjecture.

We also found a stronger prime-count lower bound from a deliberately incomplete magnitude summary. A constructive comparison shows which very coarse magnitude information suffices to locate prime rows, and why an exact response to a gigantic symbolic product does not on its own provide a computational shortcut.

Neither Prime-Square Proximity (PSP) nor universal bounded compression (UBC) is closed. The new density statement is not a uniform statement. The coordinate results do not supply a native efficient evaluator.

## 1. Source, scope, and the first-priority proof

Pinned source: [555bce24c01a5592ee5413d70a2f181693659ce6](https://github.com/zfifteen/prime-gap-structure/commit/555bce24c01a5592ee5413d70a2f181693659ce6), the December 24 research commit. Current main matched this source when work started.

Read at this source: [AGENTS.md](../../../AGENTS.md), [PROOF.md](../../../PROOF.md), [STATUS_TIERS.md](../../STATUS_TIERS.md), [RESULTS.md](../../RESULTS.md), [generator contract](../../PRIME_GAP_GENERATOR.md), [Lean readiness](../lean-readiness.md), [ACTIVE_TARGET.md](../../../research/00-index/continuity/ACTIVE_TARGET.md), START_HERE, continuity and shape contract, hourly relay, top-priority Lean note, research change log, prefix-attainment target, bounded-compression completion audit, cryptologic implications whitepaper, Lean plan and verification contract, and Lean GWR, BoundedCompression, ChamberReset and FiniteBases source. The 30 retrieved file blobs (including the older Dec20 script) were checked against their Git hashes. The .lumos/workspace_state.json cache was unavailable (404), and the Mac-local continuity memory was inaccessible in this environment.

Continuity: [Dec22](adversarial-audit-2026-12-22.md) established exact composite DNI injectivity and sparse relation bounds, with a short-field endpoint collision; [Dec23](adversarial-audit-2026-12-23.md) separated supplied divisor readings, unlabeled profile recovery, and aggregate position; [Dec24](adversarial-audit-2026-12-24.md) improved the component deficit, found a stronger collision, and gave positional tags and optimal-order scalar compression. The older Dec18-21 proof-support notes remain in the same directory: score closure, density and growing-window controls, private-label rank and capacity. Today's work compounds the near-root capacity and magnitude ideas, not the invalid local exclusion. The finite information-loss and representation lessons from arithmetic geometry enter only via the explicit model and proofs here. No ultrafilter or spectral statement is invoked.

### Score rule and placement are separate

In a contiguous composite interval let d be its minimum divisor count tau and w the first occurrence. With F(n)=(1-tau(n)/2) ln n, the later comparisons follow from monotonicity. For earlier k, write H0=w-k, b=floor(sqrt(w)). Every preceding entry in this interval has tau at least d+1. Counting nontrivial divisor-pair incidences gives

    H0(d-1) <= 2 sum_(a=2)^b (H0/a+1)
              <= H0(1+ln(w/4))+w/2.

Here sum_(a=2)^b 1/a &lt;= 1/2+ln(b/2) and 4(b-1)&lt;=w. Bertrand's postulate gives w&lt;2k, since the whole interval is composite. The strict convex chord inequality gives ln(w/k)&lt;2 ln(2) H0/w, and with tau(k)&gt;=d+1,

    2(F(w)-F(k)) >= ln(w)-(d-1)ln(w/k)
                  > (1-ln(2))ln(w/4) >= 0.

This independently reconstructs the current universal GWR proof under its stated hypotheses; no historical finite base is needed for it. The direct deterministic successor theorem likewise remains proved as stated. Neither proves a bound on w-p or on gap width q-p.

In PROOF.md the UBC target is w-p&lt;=C(q), with C(x)=max(64,ceil((ln x)^2/2)). PSP is the stronger square-specific target r²-p&lt;=C(r²) when r² is the first prime square in a genuine consecutive-prime gap (p,q). For an odd prime root r, let K=floor(C(r²)/2), x_m=r²-2m for 1&lt;=m&lt;=K. The full numerical block exists regardless of prime gaps. All its rows are strictly inside the gap only under the hypothesized violation r²-p&gt;C(r²). If s is the preceding prime root, first-square selection requires s²&lt;p; a violation requires r²-s²&gt;C(r²). The dynamic K is O(ln²r) and K&lt;r eventually; no universal small-root conclusion is inferred from an asymptotic bound.

In [Sub-lemma 4c.2b](s1-sublemma-4c2.md), 2m=h²+d(h-r) decreases with d because h-r&lt;0. The local fixture 83²-2=71*97, h=12, d=2, m=1 refutes the claimed algebraic exclusion. Its actual gap (6883,6899), offset 6, does not fully activate the dynamic window. The 3,5,7 residue union covers 57 of 105 rows; the small-prime absorption cap fails in the stated local sense (PROOF.md 4c.1). No count of fixed small moduli establishes the required rough-row deficit.

The bounded historical base q&lt;8,886,111 and 1,099 residual candidates in the specific D=35,39,55 ranges are separate finite premises. The K128 certificate was replayed: consecutive primes 3000000000000000004527623 and 3000000000000000004527799, offset 134 to the first four-divisor integer, C(q)=1589. A fixed window is false; the growing conjecture is not refuted. Full finite-base or residual enumeration was not repeated.

Lean status: GWR.lean still has EarlierSideClosed as a named premise of its assembly; BoundedCompression.lean retains SquareBranchCapacityContra and AnalyticUBCClosure; ChamberReset.lean supplies near_root_exclusion_bound, not closure; FiniteBases.lean keeps the opaque ResidualK128Holds premise. The M0-M5 milestone is the conditional core-stack mirror, not a new unconditional Lean proof of the present analytic prose. No lean or lake executable was available. No canonical file or status was changed.

## 2. A forbidden divisor band near prime squares

**Lemma A (elementary counting proof, independently rederived).** Let R,K,D be positive integers with K,D&lt;=R. For odd integer roots R&lt;r&lt;=2R, consider proper odd divisor pairs a&lt;=b with ab=r²-2m for 1&lt;=m&lt;=K. Write a=r-h, b=r+h+2t. The number of roots admitting at least one pair with 1&lt;=t&lt;=D is

    O(K sqrt(R D) ln(2D)).                                  (1)

No primality hypothesis on r is needed for this count.

Proof: the adjacent integer squares enclose every row because K&lt;r. Hence a&lt;r&lt;b (odd factors below r are at most r-2), h&gt;0, and t=(a+b)/2-r is an integer. If t&lt;0, AM-GM gives ab&lt;=(r-1)², impossible. With v=(b-a)/2=h+t,

    v²=t²+2rt+2m,
    t=(h²-2m)/(2(r-h)).

When t=0, h²=2m, so m=2j², h=2j. There are at most floor(sqrt(K/2)) such indices. The nonsymmetric case t&gt;=1 is the one counted in (1).

For fixed m,t, v is a solution of

    v² = t²+2m mod 2t,    1<=v<=sqrt(7Rt),

since r&lt;=2R and t,m&lt;=R. Each v determines at most one r. A root class modulo 2t contains at most 3 sqrt(R/t) such positive v. This replaces counting every possible displacement by counting congruence classes.

For positive modulus N, define rho(N,A) as the number of square-root residue classes of A modulo N including nonunits. Elementary prime-power analysis gives

    rho(N,A) <= 4 * 2^omega(N) * sqrt(gcd(A,N)).

To see it, for p^k dividing N, if v_p(A)&gt;=k there are p^floor(k/2) roots. If v_p(A)&lt;k is odd there are none. If the valuation is 2c&lt;k, then each root corresponds to a unit root modulo p^(k-2c), with p^c lifts. The number of unit roots of any fixed unit square is at most 2 for odd p and 4 for p=2: divide by one known root and use (z-1)(z+1)=0 mod p^a. For odd p the two factors cannot both be divisible by p; for p=2 one has valuation exactly 1 unless already in a short exceptional modulus. This proves the bound by CRT, including k=1,2. The constants are intentionally generous.

Here gcd(t²+2m,2t)=gcd(t,m) for odd t and 2 gcd(t,m) for even t. Use

    sum_(m<=K) sqrt(gcd(t,m))
        <= sum_(d|t) sqrt(d) floor(K/d)
        <= K sum_(d|t) d^(-1/2).

Since 2^omega(t)&lt;=tau(t) and 2^omega(2t)&lt;=2*2^omega(t), the count of candidate triples (m,t,v), hence of roots, is bounded by a constant times

    K sqrt(R) sum_(t<=D) tau(t)/sqrt(t) sum_(d|t) d^(-1/2).

Set t=du, and use tau(du)&lt;=tau(d)tau(u). The inner weighted divisor sum satisfies

    sum_(u<=X) tau(u)/sqrt(u)
       = sum_(ab<=X) 1/sqrt(ab)
       <= 2 sqrt(X)(1+ln X).

It follows that the displayed sum is &lt;=2 sqrt(D)(1+ln D) times sum_(d&gt;=1) tau(d)/d^(3/2), which converges (it is zeta(3/2)^2). This proves (1). This use of a classical convergent Dirichlet series is merely a numerical summability bound, not a statement about spectral zero placement.

With dynamic K bounded above by a common K_R=O(ln²R) on (R,2R], set D=floor(R/(ln R)^(8+2 delta)) for fixed delta&gt;0. For all sufficiently large R this is positive and D&lt;=R. By the classical prime number theorem, the dyadic prime-root count is asymptotic to R/ln R. Hence the exceptional fraction among prime roots is O((ln R)^(-delta)). For nonexceptional roots and all nonsymmetric pairs, t&gt;D; if h&lt;=r/2 then h²=2t(r-h)+2m&gt;Dr, and if h&gt;r/2 the desired lower bound is automatic. Therefore for all but a density-zero set of prime roots every nonsymmetric divisor pair satisfies

    h >>_delta r/(ln r)^(4+delta).

Dyadic exceptional proportions tending to zero imply relative density zero cumulatively, by summing dyadic intervals and bounding the fixed initial portion separately. This does not replace a pointwise bound by a density statement.

### A sharper classical-character comparison

**Lemma B (research proof with a named classical import).** A second independent derivation reduces the count in (1) to

    O(sqrt(R D) [K ln(2K) + sqrt(K) ln(2D)]).                (2)

For clarity, this uses quadratic reciprocity in its fundamental-discriminant Dirichlet-character form. It is not an invocation of any December 2026 claimed result.

Proof: each root modulo 2t lifts a root of v²=2m mod t, with at most two lifts per class. Thus it suffices to bound sum_(t&lt;=D) rho(t,A)/sqrt(t), where A=2m.

If A is not a perfect square, write A=s²d with squarefree d&gt;1. The associated real nonprincipal Dirichlet character chi of fundamental discriminant d or 4d has conductor q&lt;=4A; for odd p not dividing 2A the value chi(p) is the quadratic-residue sign of A. This classical fact follows from quadratic reciprocity; see Elstrodt, [The Life and Work of Gustav Lejeune Dirichlet](https://cims.nyu.edu/~tschinke/books/gauss-dirichlet/elstrodt-new.pdf), discussion of quadratic characters. For p not dividing 2A, odd prime-power root counts are 1+chi(p) by lifting the two distinct unit roots when they exist. They are bounded by the multiplicative function lambda(n)=sum_(e|n) chi(e), which is nonnegative on every n. For prime powers its local factor is k+1, 0 or 1, or 1 when chi(p)=0.

Periodicity and the zero sum of a nonprincipal character over one period imply partial sums bounded by q. Split the harmonic sum at q and use partial summation on the tail:

    |sum_(n<=X) chi(n)/n| <= O(ln(2q)).
    sum_(g<=X) lambda(g)
        = sum_(e<=X) chi(e) floor(X/e)
        <= O(X ln(2A)).

Another partial summation gives sum_(g&lt;=X) lambda(g)/sqrt(g)=O(sqrt(X) ln(2A)). All constants here are uniform in A.

Split t=b*g, where b is supported on primes dividing 2A and gcd(g,2A)=1. CRT factors rho(t,A). For each bad prime p, the prime-power root analysis gives rho(p^k,A)&lt;=4 p^floor(k/2); hence

    sum_(b supported on p|2A) rho(b,A)/b
       <= F(A) = product_(p|2A)(1+8/(p-1)).

Combining the bad and good parts gives sum_(t&lt;=D) rho(t,A)/sqrt(t)=O(sqrt(D) ln(2A) F(A)). If A is a square, use the ordinary divisor function instead of lambda on the good part, obtaining O(sqrt(D) ln(2D) F(A)). No assumption on the location of zeros of Dirichlet L-functions is used.

Average the elementary bad-prime product: expand F(2m) over squarefree divisors of m with the p=2 factor held constant. Summing m&lt;=K bounds its total by a constant times K product_p(1+8/[p(p-1)]), which converges. If 2m is a square then m=2u²; the prime support is that of 2u, so the same estimate over u&lt;=sqrt(K/2) gives O(sqrt(K)). Multiply by the sqrt(R) factor from counting v in each class, and by at most two for the lift modulo 2t. This proves (2).

Consequently at K_R=O(ln²R) choose D=floor(R/(ln R)^(6+2 delta)). Dividing (2) by the dyadic prime-root count gives O(ln ln R/(ln R)^delta), tending to zero. Using the same algebra for h yields:

    for density-one prime roots, every nonsymmetric pair has
    h >>_delta r/(ln r)^(3+delta).                           (3)

There is a two-sided consequence because b-r=h+2t&gt;=h. In every row, the symmetric divisor pair, when present, lies within distance sqrt(2K) of r. Outside a relative density-zero set, no proper divisor lies in the intermediate band

    sqrt(2K) < |divisor-r| < c_delta r/(ln r)^(3+delta)

for some positive constant c_delta and all sufficiently large nonexceptional prime roots. This is a simultaneous statement for the full numerical square block, not just an average across individual rows. It describes a forbidden divisor band.

### Symmetric least-prime exception is sparse too (additional classical comparison)

If the smaller divisor a=r-2j of a symmetric pair is the *least prime factor*, then its cofactor b=r+2j must be prime for sufficiently large r: a is near r, b&lt;a², and a composite b with all prime divisors &gt;=a would be &gt;=a². Thus such a row requires three primes r-2j,r,r+2j with 1&lt;=j&lt;=sqrt(K/2)=O(ln R).

Use the uniform fixed-three-shift upper bound of Selberg's sieve, as stated in Lichtman and Teravainen (2022), [Lemma 2.3](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/on-the-hardylittlewoodchowla-conjecture-on-average/C19085D31D180641DCE8C6208B5061DA), with X=2R and shifts -2j,0,2j. If 3 does not divide 2j, the triple is inadmissible and no such large primes occur. Otherwise the singular series is &lt;=(2j/phi(2j))²: primes not dividing 2j have three distinct residue classes and local factor &lt;=1, while primes dividing it contribute (1-1/p)^(-2). The average of this upper bound over j&lt;=J is O(J): expand the multiplicative function (n/phi(n))² over squarefree divisors, with local increments O(1/p), and sum using floor(J/d)&lt;=J/d and the convergent product of 1+O(1/p²). The factor at 2 costs at most 4. Thus at most O(R/ln²R) prime roots in (R,2R] admit any symmetric least-prime pair. Together with (3), this gives the same density-one least-factor clearance for *all composite rows*.

Do not extend the triple argument to arbitrary symmetric divisor pairs: those two divisors may be composite. The deterministic earlier-root clearance condition g=r-s&gt;sqrt(2K) separately rules out symmetric least-prime pairs, not every symmetric pair. Neither condition follows automatically from a PSP violation.

**Exact first unsupported inference:** turning this density-one forbidden band into a contradiction for every fully activated dynamic all-composite prefix. One would need a uniform reason such a prefix must have a prohibited near-root factor, or a global obstruction to covering all its rows using far-away factors. Density-one statements alone cannot supply that reason, and possible PSP exceptions may lie in the exceptional roots. This is a corrected geometric constraint, not a proof of universal placement or gap width.

### Bounded falsification controls

The new standard-library script checks 8,192 modular-root cases and exactly compares direct odd divisor-pair enumeration with congruence reconstruction on five dyadic bands, including the r=83 control. The direct counts are deliberately large at small sizes. There is no claim of asymptotic agreement from these small bands.

| R | K | D | Nonsymmetric pairs | Distinct odd roots |
| ---: | ---: | ---: | ---: | ---: |
| 16 | 8 | 8 | 19 | 8 |
| 32 | 16 | 8 | 55 | 16 |
| 64 | 32 | 4 | 97 | 32 |
| 128 | 32 | 16 | 343 | 64 |
| 256 | 40 | 24 | 760 | 127 |

An exact high-root control uses the pinned Dec20 certificate for r=1000006981, p=1000013962048734289, q=1000013962048734389, r²=1000013962048734361. The certificate was replayed, including proper divisors of all interior rows and the boundary/root prime certificates. The square offset is 72, so exactly 35 odd rows below the square are strictly inside the gap. The actual dynamic K=429 is not fully activated.

For this fixed r the new audit counts positive t&lt;=1,000,000 by checking the square interval [t²+2rt+2,t²+2rt+2K] with integer square roots. This is bounded comparison arithmetic, not a fast native prime or divisor evaluator. There are eight nonsymmetric proper pairs in the entire numerical block:

| t | m | h |
| ---: | ---: | ---: |
| 1648 | 368 | 1813848 |
| 6238 | 368 | 3525918 |
| 28532 | 148 | 7525620 |
| 86333 | 47 | 13054240 |
| 294892 | 284 | 23992452 |
| 670486 | 386 | 35955064 |
| 758126 | 64 | 38188470 |
| 783954 | 396 | 38820762 |

None is inside the genuinely activated prefix m&lt;=35. The symmetric indices there are 2,8,18,32. In particular, on these fixed activated rows every nonsymmetric pair has t&gt;1,000,000 and h&gt;sqrt(r*1,000,000) unless h&gt;r/2, in which case the same clearance holds. The presence of eight pairs outside the gap explicitly tests the activation distinction. The high fixture is local proof support, not a production 10^18 regime or an asymptotic proof.

## 3. Sharpening yesterday's aggregate deficit without disclosing singleton counts

Return to the Dec24 notation for U selected K-rough rows, H total prime-power components, B components greater than r, T prime rows, S composite singleton rows, and a supplied upper bound Smax&gt;=S. All rough rows are pairwise coprime; their component multiset is therefore the aggregate profile. Write A0=r²-2K, Z=r²-2. No atom equals r, at most one per row is larger than r, and any row of exactly two atoms must have one on each side of r. Yesterday's identity gave

    T >= max(0,3U-B-H-Smax).

**Lemma C (magnitude matching bound).** Suppose we receive a multiset of component intervals for the large and small atoms separately, and a singleton cap Smax. Construct a bipartite graph with one vertex per component (multiplicities retained). Join a large interval [l,u] to a small interval [v,w] if lv&lt;=Z and uw&gt;=A0. Each genuine two-atom row supplies a disjoint matching edge. Therefore if nu denotes the maximum matching size, the number N2 of genuine two-atom rows is &lt;=nu. All other nonsingleton rows use at least three atoms. Consequently

    H >= (T+S)+2N2+3(U-T-S-N2)
      = 3U-2(T+S)-N2,
    T >= max(0,ceil((3U-H-nu)/2)-Smax).                     (4)

Combine with the previous inequality. This uses no assumption that the graph exactly reconstructs a row. Matching on the supplied summary is polynomial time, e.g. by augmenting paths. The first unsupported inference remains obtaining such a summary natively or proving the necessary condition H+nu+2Smax&gt;=3U impossible for all fully activated prefixes.

### A deliberately coarsened magnitude interface

If we supplied the full bit length of each atom, a separate observation in section 4 would reveal the singleton count. Under that richer model (4) is dominated by the singleton count minus Smax. Do not present the matching as a computational improvement in that model.

To make the problem nontrivial, deliberately clip large-component bit lengths at the known cap

    b0=bit_length(floor(Z/(K+1))).

For small components and large components below the cap use the dyadic interval [2^(b-1),2^b-1], intersected with the appropriate side of r. For large components at or above b0, merge them into [max(r+1,2^(b0-1)),Z]. It is possible for both a proper atom and a singleton to lie in this top bucket. The input is only counts by side and clipped bucket, plus Smax; no atom labels or exact magnitudes. Equation (4) still applies.

Exact strict control at r=15061, dynamic K=93, A0=226833535, Z=226833719, b0=22: U=23, H=38, B=22, all exponent atoms have exponent 1 so Smax=0. The supplied clipped histogram is:

| Large bins | Multiplicity | Small bins | Multiplicity |
| ---: | ---: | ---: | ---: |
| 14 | 1 | 7 | 2 |
| 16 | 1 | 8 | 3 |
| 17 | 1 | 9 | 4 |
| 18 | 1 | 10 | 5 |
| 19 | 4 | 12 | 1 |
| 20 | 1 | 13 | 1 |
| 21 | 2 | | |
| 22 or higher | 11 | | |

The top bucket contains the ten singleton primes and a proper component 2202269. Hence it does not directly identify singleton count. The permitted small neighbors of successive large bins are 14:none; 16:12,13; 17:12; 18:10; 19:9,10; 20:8,9; 21:7,8; 22:7. A cover of all edges consists of the ten large slots in bins 16 through 21 plus the two small slots of bin 7. A matching of size 12 is witnessed by pairs (19,10) four times, (22,7) twice, (21,8) twice, and (18,10),(17,12),(16,13),(20,9) once each; counts fit every bucket. The cover and matching prove nu=12. The true number of two-atom rows is 11, not 12. Yesterday's deficit gives 9, (4) gives 10, and the exact prime count is 10. The first preceding prime offset is 60, not a violation of the cutoff.

A separate elementary cap refinement: compute each selected nonsquare row's maximal perfect-power exponent emax by exact integer-root tests. For a composite singleton p^e, emax=e is odd&gt;=3. Count only those candidate rows whose emax belongs to the supplied histogram of exponents of large atoms. This cap is &lt;=min(J_B,D_B,W) of Dec24: each counted emax must appear in that histogram and two candidate rows cannot share an odd prime divisor of emax by power spacing between adjacent squares. The underlying power candidates are counted even if their bases are composite, so this is an upper bound, not a primality check. We have not exhibited a strict dynamic example of this cap refinement.

## 4. Endpoint-specific information needs much less than the full positional field

**Lemma D (exact conditional size-bucket count).** For any subset of the K odd numerical rows (not necessarily rough), let P be their unweighted product and k=bit_length(A0). Then the number of distinct prime labels in P with bit_length at least k equals exactly the number of prime rows in that subset.

Proof: for r&gt;=3, K&lt;r,

    3A0-2Z = r²-6K+4 >= (r-3)²+1 > 0.

Any proper prime divisor of an odd row is &lt;=Z/3&lt;A0/2&lt;2^(k-1); every prime row is &gt;=A0. Such a large prime label cannot occur in two rows, since any common odd prime divides their index difference of size&lt;K, and A0&gt;K. Thus the high prime-label bucket counts prime rows, regardless of shared small labels. No exact prime labels need be returned by this interface. A related version uses private prime-power atom bit lengths paired with exponent 1 for an unweighted product after stripping supplied small-label valuations. Do not confuse these different data contracts.

If a hypothetical exact count evaluator is supplied on unweighted subset products, count the full block and then repeatedly count its first half to locate the least m with a prime row. At most 1+ceil(log2 K) count calls suffice and the total materialized argument length is O(K log r), since their subset sizes decrease geometrically (rounding adds O(log K)). If the full count is zero, the left endpoint is outside this block, not necessarily a PSP violation without checking p and the preceding-root condition. The right endpoint is not determined.

Alternatively use the weighted product P_tag=product_(j=1)^K x_j^j. Each prime label in the high bucket comes from exactly one prime row and its exponent in P_tag is j. A single *supplied restricted histogram* of the exponents of prime labels in that size bucket gives all prime indices. The materialized length is O(K² log r). This does not work if we instead measure prime-power bit lengths after weighting; a small label raised to a large power can enter that bucket. We are not claiming an evaluator of the bucket, and the ordinary divisor count does not supply prime-label sizes.

These interfaces are endpoint-specific and avoid the larger full-profile tag when only the first prime is needed. In the two Dec24 dynamic collision controls r=16453 and 16631, the supplied high-bucket counts return 9 and 10, and binary count queries locate m=25 and 15 using respectively eight and seven queries on total 5301 and 5278 materialized bits. These are exact simulations from reference labels, not native count evaluations.

## 5. Full positional coordinates and symbolic representation cost

**Lemma E (smaller tags, conditional on supplied divisor responses).** Keep the Dec24 full-row formulation with E=floor_log_(K+1)(Z)&gt;=1 as a bound on the total private exponent sum per row. Choose distinct coefficient primes t_j&gt;E. Then et_j for 1&lt;=e&lt;=E uniquely encodes row j and exponent e: if et_j=ft_i with i!=j, the prime t_j divides f&lt;=E, impossible. Tag primes at or below E fail, e.g. tags 2 and 3 at E=3 give the same h=6.

The aggregate P_tag=product x_j^t_j now has materialized length O(K(K+E)ln(K+E)ln r), since the first K coefficient primes above E can be bounded by O((K+E)ln(K+E)) by the classical prime number theorem. This improves Dec24's O(E K² ln r) in the growing square regime E of order ln r/ln ln r. We use bounded coefficient prime arithmetic here only as a theoretical decoder/comparison, never as a PGS prime selector.

Shared prime labels p&lt;=K have supplied valuations v_pj. Their weighted exponents V_p=sum t_j v_pj can be removed exactly at the response level. Let D0=K E, Q=E max(t_j). The private response polynomial

    R(k)=tau(P_tag^k)/product_(V_p>0)(1+k V_p)
        = product_private(1+k h)

has degree &lt;=D0, h&lt;=Q, nonnegative integer coefficients, and every coefficient &lt;=R(1)&lt;=(1+Q)^D0. Therefore the single supplied exact powered response at k=1+(1+Q)^D0 reveals the coefficients as base-k digits after shared cancellation. Exact division of the polynomial by 1+z h for candidate h decodes the private profile; restore small valuations to each row to recover its full tau. This is the base-expansion trade-off of Dec23 applied to the improved positional tag. All symbolic descriptors and the response have polynomial bit length in K,E,ln r. But the *materialized* powered argument has length proportional to k times the bit length of P_tag, exponential in D0 ln(1+Q). The symbol naming it is not the integer.

For the ten fixed small full blocks the audit reconstructs every ordered exponent profile from supplied simulated responses, not just the prime count. Some of the actual unpowered aggregate lengths:

| r | K | Old tag bits | New tag bits | Symbolic k bits | Response bits |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1061 | 49 | 170408 | 107447 | 1390 | 113074 |
| 1069 | 49 | 170592 | 107563 | 1390 | 114471 |
| 16453 | 94 | 1117768 | 617220 | 4127 | 669752 |
| 16631 | 94 | 1119007 | 617904 | 4127 | 694557 |

For r=16453, merely the number of bits in the expanded powered input has an integer lower bound requiring 4146 bits to write in binary. The powered integer is never materialized by the audit; the displayed response comes from the supplied arithmetic model.

### An exact comparison of symbolic and ordinary evaluations

**Lemma F (oracle Turing-equivalence, classical comparison only).** With positive explicit bases x_j and nonnegative binary-encoded exponents t_j, an oracle giving exact tau(product x_j^t_j) on symbolic input is polynomial-time Turing-equivalent to an ordinary exact tau oracle on explicit integer inputs. This is a statement about supplied oracle access, not a native factoring algorithm or a new PGS generator.

For pairwise coprime row residuals, Dec23 profile interpolation alone suffices: recover the exponent multiset of each explicit residual by ordinary powered tau queries at k=1,...,bit_length(residual), then evaluate product_(e)(1+t_j e), and account for supplied shared small valuations. For arbitrary overlap, there is a classical gcd-free-basis reduction (see Kaltofen, [1985, section 3](https://kaltofen.math.ncsu.edu/bibliography/85/Ka85_eurocal.pdf) for prior art). For completeness the elementary construction is as follows.

Maintain entries (b_i,v_i) with coefficient vectors of nonnegative integers so that x_j=product b_i^(v_ij), initially one entry per nonunit explicit x_j. For overlapping b_a,b_b let g be their gcd&gt;1; replace the two entries by (g,v_a+v_b),(b_a/g,v_a),(b_b/g,v_b), dropping units. The product of unweighted basis entries falls by the factor g on every split. With L=sum bit_length(x_j), at most L splits are possible. The number of entries and each base length are O(L), and the invariant implies all coefficient entries &lt;=L; all arithmetic sizes are polynomial. At termination bases are pairwise coprime. This does not require their prime labels and the bases need not be prime.

For each basis entry, recover its unlabeled exponent multiset through ordinary powered divisor-count readings as in Dec23: tau(b_i^k)=product_e(1+k e), polynomial degree at most bit_length(b_i), interpolate exactly using values at integers including P(0)=1, then test/divide the bounded factors 1+k e. All ordinary inputs b_i^k have O(L²) bits. Put y_i=sum_j v_ij t_j. Then the symbolic tau equals product_i product_(e in profile(b_i))(1+y_i e). All y_i and the output have polynomial length in the explicit base and binary weight descriptions (also when some t_j=0). Thus ordinary tau supplies a polynomial-time oracle reduction for symbolic evaluation; a single base with tag 1 proves the converse. By the Dec23 fixed-accuracy equivalence, coarse DNI on known explicit integers supplies the same ordinary oracle functionality. The classical gcd-free-basis step is confined to this mathematical comparison.

A synthetic audit with bases (12,18,75,98,1,12,343,81,221) and binary-encoded weights up to 2^100 reconstructs the pairwise coprime basis [221,25,7,2,3] in 15 splits, obtains 20 simulated ordinary divisor responses of at most 63-bit materialized arguments, and matches a 264-bit symbolic response. This tests overlap, duplicates, and composite basis entries, not a live oracle. The symbolic method is an information-preserving format, not a stronger polynomial-time oracle class. Its practical runtime and query trade-offs are distinct.

**Exact first unsupported inference:** efficient native evaluation of ordinary tau/coarse DNI or of the prime-label size-bucket count from bare inputs. Neither proof supplies it. A particular encoding's injectivity, entropy bound, or mathematical inversion does not imply an efficient evaluator. No theoretical cryptographic break, practical prime-generation speedup, or source-to-spectral placement theorem is claimed.

## 6. Protocol, reproducibility and cumulative state

We used the anti-sycophancy contract and independent branches described in [Alpoge and Furman, arXiv:2608.13637v2, Appendix B](https://arxiv.org/pdf/2608.13637), read again this session. Three independent researchers worked on near-root geometry, magnitude/Hall constraints and representation cost. The near-root bound was independently reconstructed by two other branches, with distinct summation methods; the character refinement survived specific review of bad-prime averages, congruence lifts, uniformity and the density denominator. The magnitude proof was challenged by a reviewer who found the stronger full-bitlength singleton classifier. The team therefore deliberately clipped the top bin and found a strict dynamic fixture, rather than claim a dominated certificate. The symbolic evaluator was challenged on actual expanded length and overlap; the gcd-free-basis reduction survived. The controls include the wrong-sign example, symmetric pairs, a fixed high-root genuine activated prefix and its larger numerical block, and the Dec24 aggregate collisions. This is targeted independent review and partial statement-only reconstruction, not a blind clean-room reproof of everything, human peer review, or formal machine verification. Further internal agreement cannot turn the missing uniform prefix inequality into a proof.

Named classical imports: Bertrand's postulate as in PROOF.md; elementary CRT and prime-power lifting; quadratic reciprocity and the associated real character; [DLMF 27.12, prime number theorem](https://dlmf.nist.gov/27.12) for dyadic prime counts and coefficient-prime size; the fixed-shift upper sieve in Lichtman and Teravainen, Lemma 2.3; the established gcd-free-basis technique. The derivations do not depend on a new RH, abc or arithmetic geometry announcement. Research on spectral placement has not advanced here; a convergent divisor series was used solely for a finite summation estimate.

Run from the repository root with Python standard library:

```sh
python3 docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_25.py
python3 docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_24.py
python3 docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_20.py
python3 docs/proof-enhancements/scripts/verify_k128.py
```

The new [bounded comparison script](scripts/pgs_adversarial_audit_2026_12_25.py) compiled and produced byte-identical stdout twice. It runs fixed integer-root, congruence and small reference-label arithmetic, not an nth-prime test; no primes were computed for nth-prime validation. No production generator, full residual/base enumeration, Lean compilation, human/formal review, actual divisor oracle or cryptographic test ran. The high square and K128 controls are local certificates on named large inputs, not a production 10^18 regime.

SHA-256 new script: 61ca314968fa1175cd1ed06e660d427d13847366c2f81e76448b6f64d60b0ffc.

SHA-256 new stdout: 28bfeaa622f284eba406216ad33482f16841c803b12132066d41254b32002aa0.

Regression stdout SHA-256: Dec24 494e55a9d22e8a38c7e66278bb936053727d86c611156ffbc6ebf72891b1da3c; Dec20 ac7d4da27afde893d68cd2d57fea0e4f5b06eaad0b07295aea6780c8675aab19; K128 02996d448ff82916ae43b3e61a5c55dc8616f70a02f80d04b2661b8faa9393bb.

| Surface | State |
| --- | --- |
| GWR and direct successor | Canonical proved statements under their stated hypotheses; GWR score proof reconstructed, Lean named premises remain. |
| Divisor band and density-one least-factor clearance | Research proofs, explicit elementary and classical-import variants; local exact controls. Not uniformly all roots. |
| Clipped magnitude matching | Research inequality for supplied summary; strict dynamic control, not full activation. |
| High-bucket prime-count and positional encoding | Conditional exact extraction; simulated responses only. |
| Symbolic oracle equivalence | Rigorous comparison-model reduction, not actual native evaluation. |
| Fixed-window and local sign claims | Rejected in precise scopes. |
| PSP and UBC, native evaluator, full endpoint determinacy | Open. |
| Cryptographic and spectral conclusions | None. |

## 7. Next direction

On the square branch, stop trying to force h to remain near the root. The new density result explains why that restriction is not natural even on the full dynamic numerical block. Instead investigate the collective capacity of far-from-root rough components, now with capped magnitude compatibility and the exact previous-square/activation gate. A proof must handle the exceptional roots and all nonsquare UBC cases separately. The alternative computational target is a genuinely cheap native evaluator of the *restricted prime-label size bucket*, with its input and cost specified, before returning to full profile decoding. The next Lean targets are finite divisor incidence for GWR, the integer identity and prime-power root counts in Lemma A, and the elementary matching proof. Only after formal or human review and the specific status-promotion approval should canonical proof status move.

The first unsupported inferences are unchanged in logical kind, but now much narrower: a uniform contradiction to full activated prefix occupancy, or native acquisition of the supplied magnitude information. Report unresolved rather than equate dense agreement, an exact coordinate, or a symbolic shortcut with closure.
