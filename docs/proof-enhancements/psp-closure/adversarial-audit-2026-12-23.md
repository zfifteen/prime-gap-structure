# PGS adversarial research: December 23, 2026

Proof status: non-authoritative research note. No canonical theorem or status changes.

Today we asked a very specific question: how much of a number's arithmetic structure can we recover from the PGS divisor excess, and how much of that structure do we actually need to distinguish a prime row from a composite row below a prime square?

We found a constructive answer to the first question, conditional on being able to evaluate the excess. A handful of evaluations at powers of an integer determines its entire unlabeled divisor structure. That structure also admits a provably compact, efficiently decodable representation. We found a new aggregate inequality for the second question. It gives a sufficient condition for a prime row in a full numerical square block. But we also found two such blocks with identical aggregate profiles, identical size budgets and different prime locations. The profile is not a faithful description of a PGS chamber.

The obstacle is now sharper. Access to the divisor field and access to its positional information are separate problems. We have not closed Prime-Square Proximity (PSP) or universal bounded compression (UBC).

## 1. Continuity and first-priority proof reconstruction

Pinned source: [2cb4ff0a86d4a205033e683db3f68142c8b9463e](https://github.com/zfifteen/prime-gap-structure/commit/2cb4ff0a86d4a205033e683db3f68142c8b9463e). This is yesterday's research commit. Current main had not moved at the start of this session.

We read the pinned [AGENTS.md](../../../AGENTS.md), [PROOF.md](../../../PROOF.md), [status ledger](../../STATUS_TIERS.md), [results](../../RESULTS.md), [Lean readiness](../lean-readiness.md), [active target](../../../research/00-index/continuity/ACTIVE_TARGET.md), continuity contract, generator and cryptology whitepaper, current completion and prefix-attainment audits, Lean plan and verification contract, and [December 22 note](adversarial-audit-2026-12-22.md). The repository's local `.lumos/workspace_state.json` was not available at the pinned GitHub path (404); the principal's Mac-local memory file was not available in this environment. Prior Dec 18 through 22 notes are the cumulative proof-support record. The December 18 reconstruction of GWR, December 19 density and fixed-window controls, December 20 growing roughness controls, December 21 rank and capacity, and December 22 injectivity/endpoint and sparse-relation results are not superseded.

PGS-native setup: write tau(n) for the divisor count and E(n)=(tau(n)/2-1) ln n for the DNI excess. Maximizing the score F=-E is equivalent to minimizing E. Let w be the leftmost minimum-tau position in the contiguous composite interior of a genuine prime gap (p,q). For a putative square-position violation let the first interior prime square be r², with r an odd prime, and define:

    C(x) = max(64, ceil((ln x)^2/2))
    K = floor(C(r²)/2)
    x_m = r²-2m, 1 <= m <= K.

The numerical square block exists regardless of whether its rows lie in the gap. Full activation on a violation means r²-p>C(r²), so all K rows are composite and inside the gap. We must not silently assume that full activation holds for a freely selected numerical block.

### GWR and the finite bases

The December 22 proof reconstructs the current universal score theorem. For an earlier composite k<w set H=w-k, d=tau(w), b=floor(sqrt(w)). All H earlier consecutive integers have divisor count at least d+1. Counting the nontrivial divisor-pair incidences gives

    H(d-1) <= 2 sum_{a=2}^b (H/a+1)
             <= H(1+ln(w/4))+w/2.

The harmonic bound separates 1/2 and integrates from 2 to b; 4(b-1)<=b²<=w. The classical Bertrand import in PROOF.md gives w<2k, and the convex chord of -ln(1-u) on [0,1/2] gives ln(w/k)<2 ln(2) H/w. With tau(k)>=d+1,

    2(F(w)-F(k)) >= ln(w)-(d-1)ln(w/k)
                 > (1-ln(2))ln(w/4) >= 0.

Later competitors are strictly worse because their divisor counts are at least d and their integers are larger. No earlier competitor means the first comparison is vacuous. This is a proof of the score maximizer, not of witness placement or gap width. The current direct successor theorem is also distinct from an efficient method of generating the divisor field.

The finite base q<8,886,111 and the three residual cases with 1,099 candidates belong to their exact quantified finite scopes. We did not rerun the full base or residual enumeration today. The independently replayed fixed-window certificate at offset 134 refutes universal K=128 for nonsquare minimum 4, but satisfies the growing C(q)=1589. No conclusion about growing UBC follows from the fixed-window counterexample.

### PSP and the rejected local exclusion

In [Sub-lemma 4c.2b](s1-sublemma-4c2.md), the claimed lower bound from d=1 still has the wrong monotonicity: the term d(h-r) decreases as d increases because h-r<0. The exact control 83²-2=71*97, h=12, d=2 gives 2m=144+2(12-83)=2. The real gap (6883,6899) has square offset 6, not full activation. It does not refute PSP. The earlier 3,5,7 absorption argument also fails as a cap: their union covers 57 of each 105 rows where these congruences apply. This is a fixed incidence count, not an upper restriction on all small-prime assignments.

December 21's collective capacity of bounded near-root displacement remains valid with its independent displacement bound. It has not supplied that bound. Rather than revisit the false local implication, this session takes the dual route: measure how many prime rows a supplied aggregate divisor profile can force.

## 2. Elementary aggregate obstruction to full square activation

**Lemma A (proved here, internally reviewed).** Let r>=3 be odd, 1<=K<r, and take any U>=1 selected rough rows x_m with no prime factor <=K. Put P=product of those rows. Write H=omega(P), the number of distinct prime labels in the product, and J for the number of exponents in its prime factorization that are odd and at least 3. The number T of prime rows satisfies

    T >= max(0, 2U-H-J).

Proof. Every row is odd and

    (r-1)^2 < r²-2K <= x_m < r².

Hence no row is a square or 1. Distinct rough rows have no common prime factor: a shared odd prime divides 2(m-m'), and thus divides the nonzero difference of indices of magnitude <K. That contradicts roughness. The factor labels split into disjoint row groups. Every group contains an odd exponent, because its row is nonsquare.

Let S be the number of composite groups with exactly one prime label. Such a group has odd exponent >=3, so S<=J. The remaining U-T-S composite groups have at least two labels. Counting labels yields H>=T+S+2(U-T-S)=2U-T-S. Rearrangement proves the bound. No distribution assumption is used.

This is best possible given just the unordered exponent multiset and U, if the only constraints on the grouping are disjoint labels and at least one odd exponent per group. For J>=U, seed every bin with a high odd exponent and distribute the extras. If J<U, seed J bins with all high odd exponents and the other U-J bins with exponent 1 (there must be at least U odd exponents). First use the H-U remaining atoms to add one each to as many exponent-one singleton bins as possible, then distribute any extras anywhere. Exactly max(0,2U-H-J) prime bins remain. This abstract sharpness is not a numerical realization theorem.

**Geometric improvement.** Let A=r²-2K, B=r²-2. A positive odd prime power with exponent q>=3 can occur at most once in [A,B] for each fixed q: if t^q>=A then (t+1)^q-t^q>=3 A^(2/3). For r>=3, A>(r-1)^2 and this spacing exceeds 2(r-1)>=B-A. Thus two composite singleton rows cannot have exponents sharing any odd prime divisor. Bound S by the number D of distinct odd prime divisors of the odd exponents >=3 appearing anywhere in the aggregate profile. We obtain

    T >= max(0, 2U-H-min(J,D)).

A coarser bound uses M=max{e:(K+1)^e<=B}, since every factor is >K, and D<=max(0,pi(M)-1). This does not require factor labels of P; only small exponent integers need be examined. The sharper cap is not asserted sharp for numerical rows.

An elementary baseline is T>=max(0,2U-floor(log2(tau(P)))) since each composite nonsquare row has tau>=4 and a prime has tau=2. Because log2(e+1)>=1+1_{e odd >=3}, Lemma A is never weaker than that baseline. Likewise it is never weaker than the total-multiplicity bound 2U-Omega(P), since Omega>=H+2J.

**Exact missing inference for PSP.** If the whole dynamic prefix is inside a hypothetical violating gap, all its rough rows are composite. Therefore H+min(J,D)>=2U is necessary. Proof of the opposite strict inequality for every such prefix (or a different contradiction) would close the square-position branch. Neither the rank result nor the earlier local exclusion gives that inequality. We cannot infer it from a small-prime incidence mask. For U=0 the certificate is vacuous. These results do not bound gap width.

**Hostile controls.** For r=47,K=6 the rough rows are 2207,2203,2201=31*71,2197=13³. U=4,H=5,J=1,T=2. Dropping J falsely predicts at least three primes. For r=83,K=2 both rows are composite and the lower bound is zero. For r=37 and 41, both K=2 rough blocks have U=2 and five exponents equal to one, but the prime counts are one and zero. The strongest controls are in Section 6. Classical exact primality testing of an explicitly supplied row is already a polynomial-time problem (Agrawal, Kayal, Saxena); the point of this lemma is a structural sufficient condition, not a faster conventional prime test or generation rule.

## 3. Which arithmetic information can DNI actually supply?

**Lemma B (proved here, internally reviewed).** For known integer n>=2 with n<2^L, a supplied dyadic approximation y to E(n) satisfying |y-E(n)|<=1/16 determines tau(n) in polynomial bit time. Conversely, given tau(n), such a y is polynomial-time computable.

Proof. Compute a rational approximation b to ln n with error <=2^(-L-5), b>1/2. For a=tau(n)-2, 0<=a<n<2^L, so

    |2+2y/b-tau(n)|
      <= 2*(1/16)/b + a*|ln n-b|/b
      < 1/4+1/16 < 1/2.

Nearest integer gives the exact count. To compute b, write n=2^k u, 1<=u<2. For 1<=u<=2 use the series

    ln u = 2 sum_{j>=0} z^(2j+1)/(2j+1), z=(u-1)/(u+1).

Here 0<=z<=1/3; bounding the geometric remainder gives O(L+log L) rational terms with polynomial bit lengths, including ln 2. Conversely multiply a/2 by a sufficiently precise logarithm and round to a dyadic. Output representation and precision are part of the guarantee.

Yesterday's unknown-n decoder used an independent narrow anchor and much finer precision. The known-input setting needs only fixed absolute precision. Consequently a polynomial-time coarse DNI evaluator would be polynomial-time equivalent to a divisor-count evaluator. We have not constructed one. Logarithms, an exact definition and injectivity do not supply this missing evaluation step.

### Powered responses: exact polynomial structure

For n=product p_i^e_i, e_i>=1, define

    P(k)=tau(n^k)=product_i(1+k e_i).
    Omega=sum_i e_i < L,   omega=#i.

One exact evaluation at k=L gives Omega, because P(L)=1+L Omega modulo L²; equivalently ((P(L)-1)//L) mod L equals Omega. n^L has at most L² bits.

Two evaluations at k=L,2L give omega from the strict integer inequalities

    2^(omega-1) P(L) < P(2L) < 2^omega P(L).

Indeed P(2L)/P(L)=2^omega product_i(1-1/(2(1+L e_i))). The sum of the positive defects is <1/2 since omega<L, and the product is at least one minus that sum. All upper factors are strictly less than one.

Full integer interpolation from P(0)=1 and P(1),...,P(omega) recovers the polynomial. Its rational roots -1/e and multiplicities identify the entire exponent histogram without finding the prime labels. Synthetic division by 1+e X for integer e=1,...,L-1 is polynomial bit time. Inputs have polynomial bit length; all arithmetic is over exact integers or rationals.

A single fixed power is generally not a faithful profile coordinate: (1+k)^2=1+k(k+2), so the profiles {1,1} and {k+2} can collide at that k when the bit budget permits. This is not a lower bound for arbitrary input-dependent probes. Taking k=2^L would allow base-k extraction of all coefficients without carries, since they sum to tau(n)<2^L. But n^k has exponentially many bits. This explicitly rejects the representation-size loophole.

### Fewer queries, with controlled input lengths

**Lemma C (proved here with classical exact rational LP import; clean-room review).** A supplied oracle for tau at known inputs permits recovering the complete unordered exponent histogram of an L-bit integer with O(sqrt(L/log L)) powered queries, whose maximum input length is O(L sqrt(L/log L)). There is a polynomial-bit-time reduction. This is not a claim about the time taken by the oracle.

Let m_e be the multiplicity of exponent e, 1<=e<L. Suppose the number of nonzero m_e is at most S. Section 4 proves that one can compute an integer upper bound S=O(sqrt(L/log L)) from L alone. Take q=2S+1 and k=1,...,q. Every factor of P(k) belongs to the prime catalog of integers 1+k e<=1+q(L-1). Form the exact nonnegative rational linear system

    A_{(k,p),e}=v_p(1+k e),
    b_{k,p}=v_p(P(k)),
    A u=b, u>=0.

This catalog and the right-hand valuations are computed by dividing only explicitly bounded integers or by removing those known small catalog primes from the supplied responses. No factor label of n is calculated. Matrix dimensions, coefficient sizes and the powered input sizes are polynomial in L.

Uniqueness over the reals is the key. Let d=u-m; its negative entries can occur in at most S positions. Equal valuation rows imply

    f(x)=sum_e d_e ln(1+ex), f(0)=f(1)=...=f(q)=0.

Rolle's theorem gives q distinct positive zeros z_i of g(x)=f'(x)=sum_e d_e/(x+1/e). Let N={e:d_e<0}. The rational function

    R(t)=product_{e in N}(t-1/e)^2 / product_{i=1}^q(t+z_i)

has numerator degree <=2S<q. It has a simple-pole expansion R(t)=sum_i c_i/(t+z_i). Hence

    sum_e d_e R(1/e)=sum_i c_i g(z_i)=0.

But R(1/e) vanishes at every negative component and is strictly positive elsewhere. Any positive d_e contradicts equality. If nonzero d has only negative components, f(1)<0, also impossible. Thus u=m, uniquely even among nonsparse real nonnegative vectors. Classical polynomial-time rational linear feasibility recovers that unique integer solution. The algorithm itself never evaluates a real logarithm or computes Rolle zeros. A second researcher independently recovered this proof from only the theorem statement, with a different polynomial choice from the sign-change argument of the original reviewer.

**Lemma D (a dual trade-off, using the classical prime reciprocal theorem).** With larger powered inputs, only O(log L) exact queries suffice. Choose T=L² and the small catalog of primes L<p<=T. For each exponent e<L, let X_e(k) count these primes dividing 1+k e, over all integer k=1,...,T. Each p contributes one residue, occurring at least floor(T/p)>=T/(2p) times. Mertens' reciprocal-prime estimate gives

    sum_{L<p<=L²} 1/p = ln 2 + o(1).

Moreover 1+k e<L³, so at most two distinct primes >L divide it. The fraction of k covering any fixed e is at least the average X_e divided by two, bounded below by a positive absolute constant for sufficiently large L. This is a finite deterministic counting argument, not randomness in PGS.

Greedily choose k covering the most as-yet-uncovered exponent indices. The averaging bound applies to any remaining subset, so after O(log L) choices all e are covered. For small L>=2, coverage always exists by Bertrand (a prime L<p<2L<=T provides a residue in range); the asymptotic bound absorbs finitely many sizes. No threshold needs to be known. Constructing the finite catalog and coverage table by exact trial arithmetic is polynomial in L, though expensive.

For each e take one chosen k and witness prime p>L dividing 1+k e. It cannot also divide 1+k e' for 1<=e'<L distinct from e: it cannot divide k and would have to divide e-e'. Therefore

    m_e = v_p(P(k))/v_p(1+k e).

The quotients are exact. The largest powered input uses O(L³) bits; the output and all table arithmetic are polynomial size. An optional intermediate cover with T=2L and Chebyshev/PNT counts uses O(log² L) queries and O(L²)-bit inputs. We do not claim these theoretical algorithms are practical. The sparse LP branch trades more queries for considerably smaller inputs. Neither branch proves an oracle query lower bound or a fast native DNI evaluator.

All these deductions carry through from a supplied coarse DNI evaluator by Lemma B. They recover every exponent, not the primes attached to those exponents.

## 4. A tight constructive bound on standalone profile storage

**Lemma E (proved here, with independent derivation and hostile review).** Among integers 1<n<2^L, the logarithm of the number of distinct realizable unordered exponent profiles is Theta(sqrt(L/log L)). Moreover there is an explicit, polynomial-time ranking and unranking scheme of that asymptotic bit length for a supplied profile, with shared L.

Write the exponents in nonincreasing order e_1>=...>=e_s>0, extend by zeros, and put x_j=e_j-e_{j+1}. Assigning the largest exponents to the smallest prime labels minimizes the product, by the two-term rearrangement inequality. The ith smallest prime is at least i+1. Consequently

    log2 n >= sum_i e_i log2(i+1)
            = sum_j x_j log2((j+1)!).

Set w_j=floor(log2((j+1)!)), a positive integer computable by factorial bitlength, and truncate after w_j>L. The relaxed weighted cost sum_j w_j x_j<=L contains every realizable profile. Note that the number of distinct positive exponents is exactly the number of positive x_j. Thus the support cap S in Lemma C can be the largest s for which sum_{j=1}^s w_j<=L. Since w_j=Theta(j log(j+1)), S=O(sqrt(L/log L)) by summing the lower bounds on the upper half of the terms.

Upper count: let J0=floor(L^(1/4)). The first J0 differences have at most (L+1)^J0 choices, whose logarithm is o(sqrt(L/log L)). For j>J0, w_j>=c j log L with an absolute c>0 for all sufficiently large L. The tail is therefore a partition with sum j x_j<=N=O(L/log L). The number of partitions of weights up to N is at most

    exp(t N) product_{j>=1} (1-exp(-tj))^(-1)
    <= exp(3 sqrt(N)),  t=1/sqrt(N).

For the last inequality, expand the logarithm of the product and use 1/(exp(tk)-1)<=1/(tk), and sum 1/k²<=2. Multiplying the head and tail counts proves the bound even for the relaxed profile catalog.

Lower count: the elementary central-binomial estimate gives p_k=O(k²). For completeness, binom(2m,m)>=4^m/(2m+1); a prime p appears to exponent at most floor(log_p(2m)), as each term in the factorial valuation difference is 0 or 1. Thus binom(2m,m)<=(2m)^pi(2m) and pi(2m)>=c m/log m for large m. It follows that p_k<=O(k²). Choose s=floor(c0 sqrt(L/log L)) with c0 sufficiently small. Choose independently whether to include each of the distinct exponent values 1,...,s, assigning the selected exponents to the first as many primes. The largest possible log2 n is at most s(s+1)log2(p_s)/2<L for all sufficiently large L. Each of the 2^s-1 nonempty subsets gives a different profile. Hence every standalone, uniquely decodable code needs Omega(sqrt(L/log L)) bits in its worst case.

Constructive code: let W be the last index with w_W<=L. Calculate counts F(j,c) of nonnegative suffix multiplicities with weighted cost <=c:

    F(W+1,c)=1, c>=0;
    F(j,c)=F(j+1,c)+F(j,c-w_j) if c>=w_j,
    F(j,c)=F(j+1,c) otherwise.

There are O(L²) states. Count bit lengths are bounded by the entropy upper bound (even the trivial O(L log L) bound suffices). Rank or unrank in lexicographic order by iterating possible x_j and skipping blocks of size F(j+1,c-w_j*x_j). This uses polynomial bit time. A fixed-width rank of ceil(log2 F(1,L)) bits encodes all relaxed profiles and thus all realizable profiles. The decoder returns the exact supplied histogram. Some unused ranks may decode to relaxed, nonrealizable profiles; that does not affect injectivity on the actual inputs. Sharing L is an explicit premise. A self-delimiting budget can add O(log L) bits without changing the asymptotic order.

The profile exactly classifies the abstract divisor lattice, up to isomorphism: divisors form a product of chains [0,e_i]. Conversely the join-irreducible elements (positive powers on one factor axis) have comparability components whose lengths are e_i. This is a faithful compressed representation of that unlabeled object, not the actual integer or labeled divisors. The equal-length integers 18 and 20 have the same profile {2,1} but different prime labels and totients. The number-theoretic entropy statement is about the standalone unrestricted family; it is not a lower bound with n supplied as free side information or for the more restricted square-block family.

Applied to the aggregate P in Lemma A at K=O(log² r), the product has L=O(log³ r) bits. Its exponent histogram can thus be encoded in O(log^(3/2) r/sqrt(log log r)) bits at that upper budget. This is sublinear in the explicit aggregate bit budget, not necessarily smaller than a code for r itself. Conditional on the oracle, Lemmas B to D compute H and J without obtaining the labels. Without it, we have only a codec for supplied profiles. Importantly the aggregate histogram has erased the grouping into rows, not just their numerical factor labels.

## 5. Global finite-precision separation, a missing check from December 22

**Lemma F (proved here using an explicit classical import).** The set of DNI excesses of composites below 2^L admits pairwise disjoint error boxes with O(L³) bits of fractional precision. This is a distinguishability theorem, not a polynomial-time inversion theorem.

Recall December 22's elementary injectivity: equal E on distinct composites implies n^a=m^b, a=tau(n)-2,b=tau(m)-2>0. Their valuation vectors are proportional, so n=t^u,m=t^v for one primitive integer t>1. The function u(tau(t^u)-2) is strictly increasing on composite powers, a contradiction. Prime inputs all have E=0.

Today we checked the actual statement of [Bugeaud, Mignotte and Siksek, Annals 163 (2006), Theorem 9.4, p. 989](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf) (real-field form of Matveev). For n,m<=B (B>=4) distinct composites, a,b<=B, choose the field Q, two positive integer bases n,m, exponents a,-b, degree 1, and logarithmic height bounds ln B. For nonzero Lambda=n^a m^(-b)-1 it gives

    |Lambda| > exp(-K0(1+ln B)(ln B)^2),
    K0=1.4*30^5*2^4.5 < 10^9.

Since lambda=2(E(n)-E(m)), Lambda=exp(lambda)-1. For |lambda|<=1, |exp(lambda)-1|<=exp(1)|lambda|; for larger lambda the desired lower bound is immediate. Hence

    |E(n)-E(m)| > (2 exp(1))^(-1) exp(-K0(1+ln B)(ln B)^2).

Take B=2^L, L>=2. For example P0=4*10^9 L³+20 fractional bits gives dyadic approximation errors <=2^(-P0), whose boxes are disjoint for distinct composites. The integer part also has O(L) bits since E(n)<=B ln B. For supplied tau, certified logarithms generate such approximations in polynomial bit time in L, with an enormous explicit constant. This does not claim exact canonical nearest-dyadic rounding; the bound is for a deterministic approximation within its tolerance. Primes still have the same zero coordinate. The huge bound is a useful example of mathematical effectiveness which does not imply practical effectiveness. Nor does spacing supply a global efficient inverse, or the divisor count of an unknown integer without an independent decoding mechanism.

## 6. Exact reproduction and falsification controls

New [single-file standard-library script](scripts/pgs_adversarial_audit_2026_12_23.py). From the repository root:

```sh
python3 docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_23.py
```

SHA256 script: `4722068455bca44989a58339a00bec293c3af323f931e7fa11915952e5a34063`.
SHA256 reproducible stdout: `618a32d0012a0dfd4170296612bdb14d82f4780a7b11fbad1e9474e4339b4c47`.

The new script uses exact integers and rational logarithm intervals. It checks direct divisor-count power identities on 36 bounded known inputs, 45 coarse rounded DNI examples, and finite profile catalogs. It exhaustively ranks and unranks every relaxed rank at L=12,16,20 and checks exact valuation rows and uniqueness of transcripts on the realizable profile lists. The true feasibility LP is a mathematical reduction, not a solver tested by this script. The witness-cover routine enumerates only small coefficient moduli and simulates its oracle using a supplied exponent profile.

| L | Realizable nonempty profiles | Relaxed catalog size | Sparse LP query count |
| --- | ---: | ---: | ---: |
| 12 | 61 | 112 | 7 |
| 16 | 143 | 271 | 9 |
| 20 | 290 | 588 | 9 |

| L | Greedy probes (bounded simulation) | Largest k |
| --- | ---: | ---: |
| 16 | 2 | 16 |
| 32 | 2 | 70 |
| 64 | 2 | 78 |
| 128 | 3 | 1148 |

The grouping sharpness controls exhaust assignments for 77 small profile/bin cases, testing the exact optimal abstract prime-bin count. That is an audit, not a proof of the grouping lemma.

**Dynamic exact collision:** roots 1061 and 1069 have, at their actual K=49, identical U=13 rough rows in count, identical aggregate factor histogram (21 copies of exponent 1), and identical aggregate bit budget L=262. The K values are checked using rational log bounds, not rounded floating-point thresholds. Their numerical prime row counts are 6 and 5 respectively and the preceding prime offsets are 8 and 2. In particular the aggregate profile lower bound 2U-H=5 can be tight or non-tight. Their absolute roots and rough index sets differ. They do not refute determinacy with the entire labeled field or known r supplied.

A separate collision at K=8, roots 587 and 617, has the same rough-row count U=3, same L=56, six exponent-one atoms, and identical 3/5/7 support-mask word. The first block has one prime row, the second none. This is not the dynamic PSP cutoff, and support masks are not valuation vectors. But it refutes a shortened full-activation classifier using just this mask and aggregate profile. These controls are exact small numerical arithmetic, not a search for, or validation of, an nth prime.

Regression replays: the [Dec 22 exact audit](scripts/pgs_adversarial_audit_2026_12_22.py) exited successfully, identical stdout SHA256 `f80d8e7ba042b69d5e1b2ea84f9c5b2c23903ee4dff429290bef3996a35868d3`, including the high certified square gap above 10^18, local sign, known K and actual activation distinction, and relation controls. The pinned [K128 certificate](../scripts/verify_k128.py) again printed gap 176, offset 134, all 133 earlier counts >=6 and 41 later counts >=4, stdout SHA256 `02996d448ff82916ae43b3e61a5c55dc8616f70a02f80d04b2661b8faa9393bb`. The 10^18 fixture is a local certificate, not a production regime or a program-level validation. No full generator, LP backend, or universal placement test was performed.

## 7. Adversarial review, formal status and next direction

The anti-sycophancy contract was: no new PSP/UBC theorem without a full proof; no oracle-to-algorithm leap; no empirical agreement as proof. Three independent agents investigated different branches, then exchanged targeted reviews. Their work was read-only and the leader alone prepared repository artifacts.

| Failure mode | Review outcome |
| --- | --- |
| Hidden assumptions in square activation | Independent square reviewer checked nonsquare/rough/private-label conditions, high odd singleton exclusion and abstract sharpness. Numerical blocks and actual activated interiors stay separate. |
| Algebraic correctness | Independent analytic reviewer rederived the LP uniqueness result from its statement alone using squared zeros at the negative support and Rolle. Both modular power identities and grouping proof were reconstructed. |
| Complexity and representation size | Coordinate reviewer checked exact rational LP dimensions and support budget; analytic reviewer independently derived weighted DP and O(log L) cover. Oversized one-power input rejected. Explicit Matveev constant checked against published real-field statement. |
| Validity of negative controls | Square reviewer produced tighter numerical profile collisions; the leader replayed them exactly including dynamic K. The controls exclude profile-only determinacy, not determinacy with missing data supplied. |
| Scope and formal correspondence | No canonical proof, status ledger or generator edits. No production 10^18 run. No Lean build in this environment. |

The July Lean program audit is a milestone under its stated contract, not an unconditional discharge of every mathematical hypothesis. At the pinned source:

- `lean-4/PGS/GWR.lean` retains `EarlierSideClosed` at the assembly boundary. The current prose proof still needs its explicit analytic discharge.
- `lean-4/PGS/BoundedCompression.lean` retains `SquareBranchCapacityContra` and `AnalyticUBCClosure` as hypotheses. The conditional assembly does not prove PSP or UBC.
- `lean-4/PGS/FiniteBases.lean` retains named finite interfaces and opaque `ResidualK128Holds`, rather than compiling the finite certificates as unconditional arithmetic facts.
- `lean-4/PGS/ChamberReset.lean` includes the local near-root exclusion under explicit hypotheses. Nothing in that source resolves the failed monotonicity inference.
- Neither `lean` nor `lake` was on PATH. The new lemmas have not been machine checked. A first new formal target is Lemma A's counting inequality, followed by the weighted DP and the sparse-support LP uniqueness proof. The GWR dependency discharge is still the principal extension.

The review loops saturated on the exact conditional deductions and the unsupported evaluation and placement steps. More favorable small tests cannot resolve those two steps. No further internal pass can replace formal/human validation or a new argument.

**Next focus:** seek positional aggregate information with a cheap constructive representation. A positive certificate in Lemma A can be recursively localized since 2U-H-J is additive across disjoint subsets of these rough rows; one positive child must exist. But this is conditional on supplied profile access and cannot solve a nonpositive full aggregate. A possible next arithmetic-information target, not promoted here, is whether the set of attainable tau values has strictly lower asymptotic entropy than the exponent-profile family. The reviewer suggested splitting composite e+1 factors into small atomic exponents and bounding the weighted cost; it requires a fresh independent proof review. More urgently, look for a native invariant that controls the proper versus whole label deficit in the fully activated dynamic prefix. The first unsupported inference remains a uniform inequality on that prefix, or access to the divisor state without already supplying equivalent arithmetic information. Endpoint determinacy, gap-width bounds and source-to-spectral placement remain separate. No RH, factorization, elliptic-curve or lattice break is claimed.

## 8. External sources and proof provenance

- [Alpöge and Furman, arXiv:2608.13637, Appendix B](https://arxiv.org/pdf/2608.13637): adversarial research procedure, not an arithmetic premise.
- [Bugeaud, Mignotte, Siksek, Classical and modular approaches to exponential Diophantine equations I, Annals 163 (2006), Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf): real-field explicit Matveev estimate used in Lemma F.
- [CMU, A Theorist's Toolkit, Linear Programming, Theorem 1.2](https://www.cs.cmu.edu/~odonnell/toolkit13/lecture13.pdf): standard polynomial time rational LP result underlying Lemma C (classical import). The uniqueness proof is given in this note.
- [Mertens' reciprocal-prime theorem, Theorem 35.5.7.8](https://math.mit.edu/~hao_peng/skyscraper.pdf) (classical theorem exposition): log log estimate used in Lemma D. No RH input.
- [Agrawal, Kayal, Saxena, PRIMES is in P, Annals 160 (2004)](https://annals.math.princeton.edu/2004/160-2/p12): comparison control for primality complexity, not a PGS inference gate.

All surviving statements are deductions with the displayed premises and external imports explicitly separated. They are not asserted literature-first novelty claims, proof-status promotions, or results of a full production run.
