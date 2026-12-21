# PGS adversarial research: December 19, 2026

**What changed today.** There is now a mathematically supported way to separate the question "Does the winning composite arrive early in every gap?" from the question "How frequently could it arrive late?" The first question remains open. The second has a rigorous answer from an imported theorem about almost primes: the proposed growing cutoff holds for a density-one set of prime gaps. More surprisingly, the square branch behaves very differently from the full gap population. Almost every prime square is the only square in its enclosing gap, yet for every fixed distance, almost every prime square has no prime within that distance on either side. This proves that fixed-window arguments cannot solve the square branch, even when the full winner hypothesis is imposed.

**Scope:** non-authoritative research note, with proofs using explicitly named classical imports. No claim is made that these deductions are new to the mathematical literature. No canonical proof, formal theorem, generator, or status ledger is amended. No unconditional pointwise growing-cutoff proof survived.

Pinned repository snapshot: [717112d2de1c4746428b48f48563bcc2b280f2b7](https://github.com/zfifteen/prime-gap-structure/commit/717112d2de1c4746428b48f48563bcc2b280f2b7).

## 1. Continuity and scope after the new repository revision

The December 19 repository revision supersedes the December 18 audit's former proof-status context. The updated [PROOF.md](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/PROOF.md) now proves GWR on every nonempty finite composite interval without a finite base (lines 118-245), and records PSP and universal bounded compression as open (324-345, 420-479). This is a change made by the intervening repository commit, not a status decision made in this session. The previous report's reduced finite base is therefore historical proof support, not the new requirement.

The [fixed-window obstruction at offset 134](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/PROOF.md#L347) is independently reproducible. The exact consecutive primes are p=3000000000000000004527623 and q=p+176. The interior witness is w=p+134=3342299 times 897585763571721143. The recursive Lucas certificates prove both endpoints and both factors prime, 133 preceding interior rows have at least six divisors, and 41 later rows have at least four. There is no integer square inside the gap. Another independent agent checked C(q)=1589 by rational logarithm brackets, so this is not a violation of the growing cutoff.

Starting from PGS objects, let p and q be consecutive primes with nonempty interior, d the minimum divisor count there, w the first integer attaining d, and C(x)=max(64, ceil(log(x)^2/2)). The proved GWR identifies w; it does not place w. All results below retain that distinction.

The December 18 local defects (negative d-coefficient in 4c.2b and reversed small-prime occupancy inequality in 4c.1) are now documented in both the canonical proof and the square closure note. The ensuing question is not whether old arithmetic can be reworded, but whether the full first-square condition saves a fixed-window exclusion, and how much of the growing placement claim can actually be bounded.

## 2. A zero-density bound for possible universal bounded-compression exceptions

**Surviving mathematical deduction with explicit classical import; not a universal PGS theorem promotion.**

Let X be sufficiently large. For prime starts p in [X,2X), count gaps with nonempty interior for which w-p>C(q). Then

```text
number of possible violations = O(X / log(X)^3).
```

The same order holds for p at most X, by summing dyadic ranges. Dividing by the prime count shows that the fraction of all gaps which can violate the proposed cutoff is O(1/log(X)^2). None of this proves that the exceptional set is empty, finite, or computable from the endpoint.

### Proof: pack delayed-winner prefixes into a short-interval exceptional set

Import Kaisa Matomäki, [Almost primes in almost all very short intervals](https://arxiv.org/pdf/2012.11565), Theorem 1.1, published in JLMS 106 (2022), DOI 10.1112/jlms.12592. For Y large and real h satisfying 2 ≤ h ≤ Y^(1/100), the real endpoints x in (Y/2,Y] for which (x-h log Y,x] contains no integer having at most two prime factors counted with multiplicity have exceptional Lebesgue measure O(Y/h). Her actual result includes a lower bound and a restriction on the sizes of the factors; dropping those extra conclusions is valid here.

For any integer n having at most two prime factors counted with multiplicity, tau(n)≤4. Thus a PGS delayed prefix with every divisor count at least 5 is free of such integers.

Fix a real window length L satisfying

```text
2 log(4X) <= L <= (2X)^(1/100) log(2X).
```

Consider a gap starting at a prime p in [X,2X) with d≥4 and w-p>2L. Every earlier interior integer has tau(n)≥d+1≥5. Every real x in J_p=[p+L,p+2L] therefore has its backward window (x-L,x] free of integers having at most two prime factors. The open lower endpoint excludes p, and the strict offset bound excludes w and q. Each J_p has length L and is entirely inside its own gap, so different starts yield disjoint J_p.

For sufficiently large X the J_p are contained in (X,4X]. Split them at 2X, applying Matomäki with Y=2X or Y=4X and h=L/log Y. Both choices satisfy the theorem's permitted range. Their total exceptional measure is O(X log X / L). Each offending gap contributes exactly L measure across the two regions. Consequently

```text
#{p in [X,2X): d>=4 and w-p>2L}
    = O(X log X / L^2).
```

Choose L=(log X)^2/8. It satisfies the parameter inequalities eventually, and 2L≤C(q) because q>X. Every nonsquare violation of C(q) is therefore counted, giving O(X/log(X)^3).

For d=3 the witness is a prime square r^2. Bertrand gives q&lt;2p&lt;4X, so each such gap in this dyadic block has a distinct prime-square winner with r&lt;2 sqrt(X). There are at most pi(2 sqrt(X))=O(sqrt(X)/log X) such gaps. Counting **every** square-winning gap as a potential exception still leaves the desired O(X/log(X)^3) bound. Dyadic summation preserves this upper bound for starts p≤X: the large dyadic ranges have comparable logs and a geometric sum, and the starts below sqrt(X) are at most sqrt(X).

A broader consequence is that for L=h(X) log X in the admissible range, the relative fraction of all prime starts in [X,2X) with offset greater than 2L is O(h(X)^(-2)+X^(-1/2)). For any prescribed slowly diverging h(X), this tends to zero. This is a deterministic statement about counts on increasing ranges, not a stochastic model and not a uniform bound on every witness.

### What it does and does not resolve

The first unsupported inference would be setting the exceptional measure to zero. Matomäki's result does not do that. It also gives no efficient PGS procedure for identifying the exceptional starts. The imported theorem is used as comparison in this research note; it is not a primality or factor gate in PGS generation. The square branch has not been solved by discarding its rare starts. The entire bound concerns w-p, not q-p.

## 3. The square branch is provably rare, with unbounded fixed-window offsets

**Surviving mathematical deduction with explicit classical imports.** Let r be prime, p(r) the greatest prime below r^2, q(r) the least prime above r^2, D_-(r)=r^2-p(r), and D_+(r)=q(r)-r^2. For every fixed positive integer H, as R tends to infinity, the relative proportion among prime r≤R satisfying both of the following tends to one:

1. r^2 is the only integer square in its enclosing prime gap, in particular the first prime-square winner.
2. D_-(r)>H and D_+(r)>H.

The two parts are logically independent.

### 3.1 First-square condition: count only the exceptional roots

Import D.R. Heath-Brown, [The Differences Between Consecutive Primes V](https://arxiv.org/pdf/1906.09555), Theorem 1, DOI 10.1093/imrn/rnz295. For any fixed epsilon>0 it states

```text
sum over prime p<=Y with gap g(p)>=sqrt(p) of g(p)
    = O_epsilon(Y^(3/5+epsilon)).
```

This directly controls empty consecutive-square intervals, and is stronger for this purpose than the alternative mean-square-gap argument using Julia Stadlmann, arXiv:2212.10867, Theorem 1.

Consider integer roots r in [R,2R] with R large. If the interval ((r-1)^2,r^2) contains no prime, both endpoints are composite and it sits wholly inside a consecutive-prime gap with left endpoint p≤4R^2. The gap length g is at least 2r-1, which is greater than sqrt(p) since p is below (r-1)^2. The intervals for different r have disjoint interiors, and each has length at least R. Charge their total length to eligible gaps, even if several intervals lie in the same gap. If B_R is the number of such bad roots,

```text
R B_R <= sum over eligible gaps with p<=4R^2 of g(p)
      = O_epsilon(R^(6/5+2epsilon)).
B_R   = O_eta(R^(1/5+eta)) for every fixed eta>0.
```

For ((r)^2,(r+1)^2) use the same charging argument, with p&lt;r^2 and length 2r+1. The right endpoint of an eligible prime gap may lie above the Y threshold: Heath-Brown's theorem sums by left endpoint and therefore includes such crossing gaps. Summing dyadically gives the same exponent for bad integer roots up to R, on either side. Since pi(R) is asymptotic to R/log R, these bad roots are negligible even when restricting r to primes, taking a fixed eta&lt;4/5.

Hence for almost every prime r there is a prime strictly between (r-1)^2 and r^2, and one between r^2 and (r+1)^2. Its containing gap is trapped between those integer squares and r^2 is its unique square. As its divisor count is 3 and all other interior integers have count at least 4, r^2 is its PGS winner.

### 3.2 Fixed-distance avoidance: a two-stage limit

Fix m≥1. Consider r prime for which r^2-2m is prime. For any finite collection S of distinct primes ell congruent to 1 modulo 8m, quadratic reciprocity ensures 2m is a nonzero quadratic residue modulo ell. Indeed ell is 1 modulo 8 and every odd prime factor of m; reciprocity supplies residue status for every factor. There are exactly two nonzero roots. The same is true for -2m because ell is 1 modulo 4.

Except for finitely many small r (when r or the polynomial value equals an ell), primality of r and r^2-2m requires r to avoid these two reduced residue classes modulo each ell. For the plus sign r^2+2m the forbidden residues may differ but their number is the same.

By CRT and the prime number theorem in fixed arithmetic progressions, letting R tend to infinity with S held fixed, the relative upper density of prime r with either specified sign prime is at most

```text
product over ell in S of (1 - 2/(ell-1)).
```

This follows because all reduced classes modulo Q=product(S) have the same asymptotic prime count. The sum of reciprocals of primes congruent to 1 modulo 8m diverges, by partial summation of the fixed-modulus prime number theorem. As S is enlarged after taking the upper limit in R, the product tends to zero. The relative upper density of those r is therefore zero. This even covers the case where 2m is a square; no irreducibility assumption is required.

For fixed H only finitely many positive even offsets 2m≤H occur. Odd offsets from an odd prime square give an even number larger than 2 for sufficiently large r, so cannot be prime. A finite union of the two-sided even-offset exceptional sets has relative density zero. Intersecting the resulting density-one set with the density-one unique-square condition proves both claims.

### 3.3 Full-gap roughness control: more than a local fixture

Fix an integer M≥2. The relative prime-root density for which the row r^2-2 is M-rough, meaning no prime at most M divides it, is exactly

```text
delta_M = product over odd primes ell<=M of (1-rho_ell/(ell-1)),
rho_ell = number of nonzero roots of a^2=2 mod ell.
```

The factor for 3 is 1 and every remaining factor is positive. This follows by CRT and fixed-modulus PNT in AP, again ignoring finitely many small roots. At M=32 the exact product is 49/99. Intersecting this set with the density-one conclusions above at H=2M leaves precisely delta_M relative density. Thus infinitely many genuine first-square winners have all M odd rows activated, with the first row composite and M-rough.

For large r, write that first row as (r-h)(r+h+d). Its least factor is below r, h and d are even, and m=1&lt;r forces d≥0. Symmetry would imply h^2=2, impossible, so d≥2. The corrected parity lemma from December 18 gives h>sqrt(r). Yet m=1 lies in the old locally forbidden small-row range. The full gap and actual first-square winner conditions therefore do not restore the old algebraic exclusion for arbitrary **fixed** M. The growing relation M=floor(C(r^2)/2) remains the missing ingredient.

A finite exact fixture is r=4909, p=24098209, q=24098287, r^2=24098281, and D_-=72>64. The first odd row is 24098279=191 times 126169, of least factor 191. Its h=4718 and d=116542. All 32 fixed rows are inside the actual gap; r^2 is the only integer square there. Both dynamic C(r^2) and C(q) lie in [129,154] by simple logarithm brackets, so the violation hypothesis for either growing cutoff fails. This is not a PSP counterexample. The companion script checks this fixture exactly. It improves on the r=83 control because the fixed 32-row window is now fully activated in the genuine gap.

### 3.4 The denominator matters

Let N_3(X) count prime gaps starting at p≤X whose winner has divisor count three. Each such gap corresponds to its first prime-square root. All prime roots r≤sqrt(X) contribute distinct such gaps except those which fail first-square status. At most one additional gap with p≤X can have first square r^2>X, since it must cross X. Therefore the first-square exceptional bound above gives

```text
N_3(X) = pi(sqrt(X)) + O_eta(X^(1/10+eta))
N_3(X) ~ 2 sqrt(X)/log X
N_3(X)/pi(X) ~ 2/sqrt(X).
```

The exponent follows by applying the integer-root bound at sqrt(X) and reparameterizing eta. Thus the square branch becomes vanishingly rare among all gaps, while for every fixed H almost all members of that branch eventually have offsets exceeding H. These are compatible statements about different denominators. A broad scan may be excellent implementation evidence while undersampling precisely the square branch that matters to PSP. Dedicated root-stratified controls are essential; the asymptotic formula is not an explicit count at 10^18.

### 3.5 Exact first unsupported inference

The moduli Q and the offset H were held fixed before R tended to infinity. The proof cannot exchange those limits, assert a uniform rate, or choose H=C(r^2) as r grows. Positive density delta_M at fixed M likewise does not imply uniform positive density for M growing with r. The quantitative unique-square bound controls the first-square hypothesis, not the near-square prime offset at a log-squared scale. This is the precise unclosed PSP obligation. Nothing here proves or disproves actual PSP. Diagonalization does yield some unspecified slowly increasing H(R) with density-one avoidance: for each integer j choose R_j so the exceptional fraction for H=j is at most 1/j for all R≥R_j, take the thresholds increasing, and choose H(R)=j between consecutive thresholds. But this does not specify a quantitative rate or a practical algorithm for H(R).

## 4. GWR proof hygiene and exact structural consequences

The new finite-base-free proof at PROOF.md:178-245 survived independent reconstruction: the count of nontrivial divisor pairs on the preceding H=w-k positions gives H(d-1)≤H(1+log(w/4))+w/2. Bertrand supplies H/w&lt;1/2, and strict convexity of -log(1-x) below its chord from 0 to 1/2 gives log(w/k)&lt;2(log 2)H/w. This gives the canonical strict score margin.

A useful quantitative refinement: if all integers n in [k,w-1] have tau(n)≥d+g for integer g≥1, then the same counting inequality holds with d+g-2 in place of d-1. For e=tau(k) and delta=e-d≥g, the exact score identity yields

```text
2(F(w)-F(k))
 = (delta-g) log k + g log w - (d+g-2) log(w/k)
 > (delta-g) log k + (g-1) log w + (1-log 2)log(w/4).
```

If there are no integer perfect squares in the interval, divisor counts are even, so g≥2 for the whole earlier prefix. This does not follow merely from no prime square. If only k has a larger divisor count, one must use g=1 and the individual delta term; using a high uniform g without checking the prefix would be invalid. The margin improves ordering stability, not witness placement.

For Lean formalization, the harmonic estimate can be telescoped using log t≤t-1: for a≥3, 1/a≤log a-log(a-1). That avoids introducing the integral comparison as a separate proof obligation. The finite divisor-incidence count of multiples of a in [k,w-1] is floor((w-1)/a)-floor((k-1)/a). These are proposed formal proof interfaces only, not machine-checked additions.

### Exact unitary descent of the divisor field

For a positive integer a let J_a={m:p&lt;am&lt;q}. Factor exponents give tau(am)≤tau(a)tau(m), with equality exactly when a and m are coprime: at each prime, (u+1)(v+1)-(u+v+1)=uv.

Thus every m in J_a has tau(m)≥ceil(d/tau(a)). If a is a proper unitary divisor of w, that is a divides w and gcd(a,w/a)=1, then w/a has tau(w/a)=d/tau(a). It is the leftmost minimum in J_a: an earlier m with that count would give a smaller or equal divider count at an earlier am in the original gap, contradicting the definition of w. Every minimizer of J_a is coprime to a, by equality in the product inequality. If d/tau(a)>2 then J_a consists entirely of composites and the GWR applies to this scaled interval.

**Rejected inference:** the interval J_a need not be an entire prime-gap interior. The gap (29,31) has winner 30 with tau=8. The unitary divisor a=3 gives J_a={10}, winner 10 with tau=4, yet the containing gap (7,11) has winner 9 with tau=3. For a=2 the truncated interval {15} similarly misses the earlier equal-count winner 14 in (13,17). Descent is exact only with its surviving endpoint restrictions. It does not give a recurrence for full prime gaps or a constructive factorization method. Computing the required unitary divisor may already require unavailable arithmetic information.

### Faithful query representation, not endpoint recovery

The global left-tie min-Cartesian tree (a binary tree obtained by recursively choosing the first minimum as root) of excess E and the tree of tau coincide on every finite integer interval starting at 2 or greater. If a range contains a prime, both first minimizers equal its first prime; otherwise the proved GWR applies. Recursion gives equality of the full tree. For an interval ending at a known prime b, the right spine lists all its primes in order. If both endpoints are known primes, the left subtree of each successive prime is exactly the intervening gap interior.

One structural encoding uses 2N+1 bits for a tree on N ordered positions, with the absolute starting index specified separately. This preserves all range-winner locations. It does not recover divisor magnitudes, and it is not a sublinear representation in N. A known terminal prime is essential to interpreting the right spine as exclusively primes. The earlier arithmetic-geometry information-loss lesson transfers precisely at this query boundary: faithful to winner locations is not faithful to all input arithmetic, and calculating the unknown tree may itself require the hard divisor data.

## 5. Bounded reproducibility and adversarial review

The standalone [companion audit](scripts/pgs_adversarial_audit_2026_12_19.py) uses only Python standard library, exact integer tests and fixed input ranges. Classical prime checks are strictly downstream audit, not PGS inference, and are unrelated to nth-prime validation.

```sh
python3 pgs_adversarial_audit_2026_12_19.py
```

Observed output:

```text
CRT control 50881 reduced classes 46080 survivors 37240 ratio 931/1152
fixed M=32 rough m=1 relative density formula 49/99
full-gap fixed control 4909 24098209 24098287 offset 72 least factor 191 h 4718 d 116542 dynamic C in [129,154]; dynamic activation fails
bounded root audit (both distances counted jointly)
root range | roots | adjacent-square primes on both sides | D both>8 | >32 | >64 | m1 rough | full left>64 & rough & first
[3,1000) | 167 | 167 | 38 | 0 | 0 | 83 | 0
[1000,2000) | 135 | 135 | 49 | 0 | 0 | 69 | 0
[2000,4000) | 247 | 247 | 95 | 2 | 0 | 120 | 0
[4000,8000) | 457 | 457 | 201 | 7 | 0 | 224 | 4
[8000,16000) | 855 | 855 | 393 | 15 | 0 | 415 | 6
[16000,20001) | 400 | 400 | 180 | 10 | 0 | 203 | 0
unitary descent control: (29,31), w=30, a=3, J={10}, containing gap (7,11) winner=9
```

All 2,261 odd prime roots through 20,000 had primes in both adjacent integer-square intervals in this bounded audit. Not one had both distances greater than 64. This illustrates precisely why the finite sample is not the asymptotic proof. Ten had full fixed left activation and the specified rough first row with first-square status. SHA256 of script: `98fa320add0b56f8ffbb772e66d0722d3d38a9166e67f79da7e6540666e8e968`.

The pinned exact K128 replay uses `docs/proof-enhancements/scripts/verify_k128.py`. The fetched blob hash matches `4593ce63bfcd74e67199427cb3a43bbc0f011712`. The parent and two independent agents replayed the default certificate. The parent and a separate reviewer also executed the full optional replay with `--base --residual`, exit 0 (595,339 nonempty gaps, max offset 60; 1,099 residual candidates across three specified ranges: 5+655+439, with 5+623+412 eliminated by the recorded early four-divisor condition and 59 other cases separately checked). The residual replay uses SymPy at bounded input sizes, distinct from the explicit Lucas certificates. The reviewer manually mutated five certificate inputs and all were rejected. This is local proof-support audit rather than full repository regression.

Four independent agent assignments were used: square global hypothesis, GWR algebra and representation, nonsquare and scaled descent, and fixed-window certificate audit. After their initial results, each reviewed a distinct inference: fixed versus growing moduli, gap endpoint leakage, almost-prime exceptional-measure packing, representation size, or certificate/control validity. The classical import for the square exception count was strengthened from a mean-square charging argument to Heath-Brown's direct sum over long gaps. Independent review found the same packing proof and tested its boundary conditions. No global PSP proof survived; repeated review of the fixed-modulus argument saturated at the missing uniformity. The results remain open to human and formal review.

## 6. Formal status, review gate, and next direction

The current [Lean readiness note](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/docs/proof-enhancements/lean-readiness.md) expressly distinguishes the earlier proof and the conditional Lean interface. In `lean-4/PGS/GWR.lean`, `EarlierSideClosed` is still a premise; `BoundedCompression.lean` still receives `SquareBranchCapacityContra` and `AnalyticUBCClosure`. The [SORRY_AXIOM_INVENTORY.md](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/lean-4/SORRY_AXIOM_INVENTORY.md) is a historical July milestone inventory, not a fresh discharge of the new proof. No Lean/lake executable was available. None of today's new deductions are Lean checked.

| Review criterion | Outcome | Evidence or limitation |
| --- | --- | --- |
| Claim alignment | Research proof-support review passed | No canonical theorem/status change. Pointwise UBC/PSP open. |
| Algebra and hidden hypotheses | Independent review passed | Exact disjoint-interval charging, prefix endpoints, fixed versus growing limits. |
| Reproducibility and adversarial controls | Bounded local audit executed | Standard-library fixture, fixed CRT, exact K128 replay. |
| Classical imports and representation size | Separated | Imported theorems do not implement PGS inference; query tree is not sublinear recovery. |
| Formal build and full regression | Partial | Lean toolchain unavailable; no checkout or full suite. |
| Program-level scale | Not run | No 10^18 program-level claim. |
| Documentation and diff | Local render and source comparison | Scope limited to dated research note, script and append-only log; published browser preview checked if available. |

Next session: formalize the new no-finite-base GWR earlier side with telescoping harmonic inequality and quotient incidence lemma. For placement, the useful sharp separation is now the pointwise exceptional set, not re-proving a density statement. Seek a constraint that controls prime-root square offsets at the growing length C(r^2), without exchanging the order of fixed-modulus limits. For nonsquare gaps, attempt an exact PGS-native residual signature for the rare prefixes with tau≥5. The unitary descent counterexample identifies the missing endpoint transfer; investigate what extra boundary state would make it valid. Do not infer RH from classical Dirichlet series or extrapolate a cryptographic inversion result from these arguments.

This was a substantive focused session, not a measured hour. Published proofs are imported as such, mathematical deductions were independently scrutinized, and experiments are finite checks only.

## Sources and provenance

- Pinned [AGENTS.md](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/AGENTS.md), [STATUS_TIERS.md](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/docs/STATUS_TIERS.md), [ACTIVE_TARGET.md](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/research/00-index/continuity/ACTIVE_TARGET.md), [START_HERE.md](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/research/00-index/continuity/START_HERE.md) and [continuity contract](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/research/00-index/continuity/continuity_and_shape_contract.md).
- [PROOF.md at 717112d2](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/PROOF.md): GWR 118-245; placement 324-345; K128 counterexample 347-375; finite data 376-419; PSP 420-479.
- [Square closure note](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/docs/proof-enhancements/psp-closure/s1-sublemma-4c2.md), [December 18 audit](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-18.md), [prefix attainment target](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/research/04-bounded-compression/docs/prefix_attainment_theorem_target.md) and [completion audit](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/research/04-bounded-compression/docs/current_completion_audit.md).
- [K128 verifier](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/docs/proof-enhancements/scripts/verify_k128.py); [GWR.lean](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/lean-4/PGS/GWR.lean); [BoundedCompression.lean](https://github.com/zfifteen/prime-gap-structure/blob/717112d2de1c4746428b48f48563bcc2b280f2b7/lean-4/PGS/BoundedCompression.lean).
- Kaisa Matomäki, [Almost primes in almost all very short intervals](https://doi.org/10.1112/jlms.12592), Theorem 1.1, 2022; [arXiv:2012.11565](https://arxiv.org/pdf/2012.11565).
- D.R. Heath-Brown, [The Differences Between Consecutive Primes V](https://arxiv.org/pdf/1906.09555), Theorem 1, DOI 10.1093/imrn/rnz295. Alternative comparison: Julia Stadlmann, [On the mean square gap between primes](https://arxiv.org/pdf/2212.10867), Theorem 1.
- K.S. Kedlaya, [Primes in arithmetic progressions, chapter 4](https://kskedlaya.org/ant/chap-primes-in-ap.html), fixed-modulus PNT-AP; elementary quadratic reciprocity and CRT.
- Alpöge and Furman, [arXiv:2608.13637, Appendix B](https://arxiv.org/pdf/2608.13637), adversarial discovery and review protocol. The zeta-zero findings are not used as PGS premises.
