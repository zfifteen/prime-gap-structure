# PGS adversarial research: December 18, 2026

Proof status: non-authoritative research note

**Scope:** proof-support and adversarial audit, not a theorem-status amendment. Source snapshot: [de69d812f1ebac9f36b137f0ccd9189ebee61aeb](https://github.com/zfifteen/prime-gap-structure/commit/de69d812f1ebac9f36b137f0ccd9189ebee61aeb). The canonical status in PROOF.md is unchanged. Internal mathematical review is not external peer review or formal certification.

## What changed today

Two separate things happened. The Gap Winner Rule now has a much smaller finite proof obligation and a stronger interval formulation. The square proximity counting argument, however, has an earlier unsupported step than the previously identified algebraic slip. In fact, the proposed small-prime absorption cap contradicts unavoidable modular coverage under the activated-row hypotheses. That does not supply a counterexample to the complete Prime-Square Proximity Theorem. It identifies an obligation that must be discharged by a genuinely global argument.

This continues the arithmetic geometry sessions of December 15 to 18: distinguish the cost of representing arithmetic from its algebraic structure, require full hypothesis discipline, test controls that a claimed mechanism must not incorrectly exclude, and separate faithful query representations from faithful recovery of source data.

## 1. Gap Winner Rule: reduced finite closure and interval extension

**Surviving research result, mathematically reviewed; not yet Lean-discharge work.** Start with the PGS divisor field and score. For composite n, write B(n) = (tau(n)-2) ln(n), twice the DNI excess E(n), so minimizing B is equivalent to maximizing the DNI score exp(-B(n)/2). Let [a,b] be any nonempty interval of consecutive composite integers, and w its leftmost minimum of tau. This includes an entire nonempty prime-gap interior. Write d=tau(w), L=ln(w). We claim w is the unique B-minimum. For k>w, tau(k)>=d>=3 and ln(k)>ln(w), so strict comparison is immediate. For k&lt;w, e=tau(k)>=d+1.

The only classical import used in the analytic tail is Bertrand's postulate (already imported as CL-001 in PROOF.md). Because a is composite and at least 4, some prime occurs strictly between a and 2a. Consequently b&lt;2a and k>=a>w/2. The gap version can instead use q&lt;2p.

### Analytic tail for w >= 729

We have L>=6 ln(3)>6, since exp(1)&lt;3. If (d-2) ln(2)&lt;=L-ln(2), then (d-1)ln(2)&lt;=L. Since k>w/2,

```text
(e-2) ln(k) >= (d-1) ln(k)
             > (d-1)(L-ln(2))
             >= (d-2)L.
```

Otherwise d-1>L/ln(2). Using ln(2)&lt;7/10 (the first four terms of exp(7/10) already exceed 2),

```text
d-L-2 > (1/ln(2)-1)L-1
      > 3L/7-1
      > 80/(9L).
```

The last strict inequality holds at L=6 because 11/7>40/27 and improves as L grows. Set A=wL/[2(d-1)] and H=floor(A). Since d&lt;=2 sqrt(w), A>sqrt(w)L/4>40; hence H>=0.9A. Also H/w&lt;=L/[2(d-1)]&lt;ln(2)/2&lt;1/2.

For the H integers n immediately preceding w, every divisor pairs with a complementary divisor, so tau(n) is at most twice the number of its divisors not exceeding sqrt(w). Each positive integer j&lt;=sqrt(w) divides at most H/j+1 of these H consecutive integers. With J=floor(sqrt(w)), the harmonic bound sum(1/j, j=1..J)&lt;=1+ln(J)&lt;=1+L/2 yields

```text
average tau(n) <= L+2+2 sqrt(w)/H
               <= L+2+80/(9L)
               < d.
```

Thus some n in [w-H,w-1] has tau(n)&lt;d. Such n cannot belong to [a,b], so n&lt;a and k>w-H. Let x=H/w. Integrating 1/(1-t) from 0 to x shows -ln(1-x)&lt;=x/(1-x)&lt;2x for 0&lt;x&lt;1/2. We obtain

```text
ln(w/k) < -ln(1-x) < 2x <= L/(d-1).
(e-2)ln(k) >= (d-1)ln(k) > (d-2)L.
```

This proves the strict earlier-side comparison for every w>=729, including square winners, without needing a separate square-exclusion assumption.

### Exact finite remainder

For full gaps with w&lt;729 the left endpoint p&lt;729; Bertrand bounds q&lt;1458. The accompanying independent standard-library audit computes exact divisor counts in this fixed range and compares integer powers `k**(tau(k)-2)` and `w**(tau(w)-2)`, not floating logarithms. It encountered 128 nonempty gaps, 131 earlier comparisons and 343 later comparisons, zero failures. Final gap: (727,733). This is exhaustive for that specified finite remainder only. It does not validate a generator or an nth-prime estimator.

For arbitrary composite subintervals with w&lt;729, an earlier competitor k must satisfy k>w/2 and tau(j)>d for every j=k,...,w-1; the audit checks all such pairs by walking left from w until tau(j)&lt;=d. There were 283 comparisons and zero failures. Together with the analytic tail and the trivial later-side inequality, this closes the stated interval extension by bounded exhaustive arithmetic. A separate clean-room reviewer reached the same comparisons and checked the constants. Compared with the historical p below approximately five billion closure, a finite cutoff of 729 substantially reduces dependence on externally reported certificate counts.

### New structural consequence

In any composite-only interval, the new B-minima of successive prefixes occur exactly at strict decreases of tau. Moreover the left-tie minimum Cartesian tree of the entire B-field equals the minimum Cartesian tree of the lexicographic field (tau(n),n): every contiguous subinterval has the same winning index, so recursive root choices agree. The tree with ordered inorder indices represents all winner-location queries faithfully. It does not retain divisor magnitudes, factor identities or the unknown endpoint. A tree can need linear information in interval length, so neither compression of the representation nor polynomial-time discovery of its unknown input follows. This is a concrete PGS-native query representation, not a cryptographic or endpoint-recovery result.

## 2. Square proximity: an earlier obstruction

Use the actual PGS objects. Let p and q be consecutive primes with first interior prime square w=r^2 as leftmost minimum-divisor winner. Under the proposed reductio r^2-p>C(q), set M=floor(C(q)/2)>=32. All M odd rows x_m=r^2-2m, 1&lt;=m&lt;=M, are inside the gap. Every row is composite and is not a prime square, with least prime factor ell_m&lt;r. Since r itself is prime, p>=r; the activated rows satisfy x_m>p>=r. The long-offset hypothesis implies r>7. All discussions below distinguish activated rows from the full square hypothesis.

### Earliest unsupported inference: 4c.1 (small-prime absorption)

PROOF.md lines 658 to 670 and 691 to 699 assert T&lt;=pi(M)+floor(sqrt(M/2)), where T counts rows with ell_m&lt;=M. The preceding partition and injection for ell_m>M do not imply such a cap. For small primes the same prime can repeatedly occupy rows.

Here is an exact correction using only fixed moduli. For prime r>7, the rows divisible by 3, 5 or 7 correspond respectively to

- m=2 mod 3;
- m=a mod 5, a in {2,3};
- m=b mod 7, b in {1,2,4}.

These are just the nonzero quadratic residues r^2 multiplied by the inverse of 2. Over every block of 105 successive rows, the union covers `105-2*4*6=57` rows, independently of a and b. In the activated window, each such row has a least prime factor at most 7&lt;=M. To control the last partial block, define N(t) as union coverage of m=1,...,t. For the six possible (a,b) pairs the maximum of 19t-35N(t), for 0&lt;=t&lt;105, is respectively 51, 56, 31, 30, 35, 45. This is an exact, exhaustive check of six fixed residue periods; the companion script gives the integer recurrence and computes the maxima. Hence

```text
T >= 19M/35 - 8/5.
```

No prime-number asymptotics or unbounded computational observation are needed. Count integers coprime to 30 in 1..M, denoted A(M). All primes beyond 5 lie in these residues, and 1 is counted but is not prime. Thus pi(M)&lt;=2+A(M). The eight residues in one period are 1,7,11,13,17,19,23,29. For t=0,...,29, the maximum of 15A(t)-4t is 14; the full periods cancel. Consequently pi(M)&lt;=4M/15+3. Also sqrt(M/2)&lt;=M/8 for every M>=32, by squaring. Therefore

```text
T - pi(M) - floor(sqrt(M/2))
  >= (19/35 - 4/15 - 1/8)M - (8/5 + 3)
   = 127M/840 - 23/5
  >= 5/21 > 0.
```

**Interpretation:** full activation forces precisely the opposite strict inequality to 4c.1. This is not an example satisfying every PSP hypothesis and violating its conclusion. If the long-gap assumption is impossible, the conditional 4c.1 could be vacuous. Instead, the argument establishes that 4c.1 cannot be derived from a straightforward local capacity calculation; a proof of it under the global reductio would already exclude the activated window. This is the first unsupported step in the counting chain even after repairing the near-root algebra.

The corrected exact characterization is a union of row residue classes. For each odd prime s&lt;=M let a_s be the least positive solution to 2a_s=r^2 mod s. Then its row count is floor((M+s-a_s)/s); intersections are CRT residue classes modulo products of distinct primes. Inclusion-exclusion, not a one-prime/one-row cap, gives the exact T on activated rows. In particular, m=2,5,8,... are all least-factor-3 rows. The injection proof for ell>M is still valid: two distinct rows sharing ell>M would imply ell divides their difference in m, impossible when its absolute value is less than M.

A second corrected asymptotic observation, using the classical divergence of the sum of reciprocal primes, is that the M-rough proportion tends to zero uniformly in r as M increases for positive rows greater than 1. Fix any product P of odd primes all &lt;=M; the rows not divisible by those primes occupy exactly phi(P) residues per P rows, so R&lt;= (floor(M/P)+1)phi(P). Take M to infinity at fixed P, then enlarge P. This argues qualitative absorption almost everywhere, not a C(q)-scale theorem about the remaining rough rows.

### Algebraic repair and a local falsification

Write x_m=(r-h)(r+h+d) with ell=r-h. Expansion gives `h^2=2m+ell*d`. Both factors are odd and r is odd, so h and d are even. If m&lt;r, d>=0 follows: d&lt;=-2 would force 2m>=h^2+2(r-h)=2r+h(h-2)>=2r. For nonsymmetric d>=2,

```text
h^2+2h >= 2r+2m.
(h+1)^2 >= 2r+2m+1.
```

If h&lt;=sqrt(r), then h^2+2h&lt;=r+2sqrt(r)&lt;2r+2 for r>1, contradicting m>=1. Thus the strict near-root exclusion h>sqrt(r) survives, with parity supplying the missing strength. It only bounds the factor's location, not the row m. Symmetry d=0 forces m=h^2/2=2k^2, giving at most floor(sqrt(M/2)) symmetric rows. Its converse would need further conditions.

The exact relation m=(h^2+d(h-r))/2 has negative coefficient of d because h&lt;r. At fixed h, d=1 maximizes m among d>=1, not minimizes it. This is the flaw in canonical Sub-lemma 4c.2b. Its local claim fails at the pinned fixture r=83, `x=6887=71*97`, ell=71, h=12, d=2, m=1, M=32. Here h>sqrt(r), ell>M and m&lt;=floor(sqrt(r)/2). The actual surrounding gap is (6883,6899), square offset 6, C(q)=64. The reductio is not satisfied. The companion script checks exact factorizations and the full small containing gap. For the local extended window of 32 rows, 21 have a factor &lt;=M, versus the alleged cap 15, but that extended window includes primes and does not meet the full activation assumption.

A stronger control isolates why local activation is insufficient. For any fixed M, choose a different prime ell_m>2M for each row so 2m is a nonzero square mod ell_m. To see such primes exist, for any finite set of forbidden primes let B be their product; for sufficiently large t a prime divisor of 2m B^2 t^2-1 lies outside that set and satisfies (2m B t)^2=2m mod ell_m. Impose r equal to the root modulo each ell_m. Also choose nonzero residues modulo odd primes &lt;=M so r^2 is not 2; this is possible since modulo 3 there is no such square and other odd primes have more than two units. CRT gives one reduced class. Dirichlet's theorem on primes in progressions provides arbitrarily large prime r in it. Then all M odd rows are composite and m=1 is M-rough, nonsymmetric for large r, with m&lt;=floor(sqrt(r)/2). The intervening even rows are composite and no other prime square occurs within 2M of r^2 when r is sufficiently large. This is a proof that fixed-size local activation alone cannot supply zero rough capacity. It is not a counterexample to the growing cutoff M=floor(C(q)/2), nor does it guarantee r^2 is the first square in its whole gap.

### Remaining global obligations

- PROOF.md setup includes 2m&lt;=r^2-p, which at equality includes the prime endpoint p. Least-factor assignment requires strict inequality; Step A correctly supplies it. The closure README at lines 123-137 also applies near-root exclusion to all rough rows instead of just nonsymmetric ones. The exact symmetric local fixture `53^2-36=47*59`, h=6, d=0, m=18, M=32, has ell=47>32 but h&lt;sqrt(53). It is not a complete PSP counterexample.
- PROOF.md lines 619 to 729 derive a cap C(q) from a reductio using C(q), then claim the stronger cap C(r^2). Monotonicity gives C(r^2)&lt;=C(q), not the reverse. A valid assembly must use the desired cutoff consistently or add a separate comparison proof.
- The boundary audit is bounded in r, not a global implication. The script `docs/proof-enhancements/psp-closure/scripts/audit_square_branches.py` has a default exclusive root limit of 1,000,000; it computes offsets and tests earlier divisor counts, but prints row details only under a new worst ratio. Its reported rough-row count is not a universal row-coverage certificate. The cited `implementer/S1/audit_output.txt` was not found in the pinned recursive tree.
- The numerical positivity of M-pi(M)-2 floor(sqrt(M/2)) is valid (indeed >=29M/60-3 using the wheel and square-root bounds above). Its interpretation as a lower bound on rough nonsymmetric rows is not earned by the proposed 4c.1.
- Prose assumes d>=0 at setup; the proof above supplies it for m&lt;r. In the C(q)-activated regime this follows for r>=37 using Bertrand q&lt;2r^2 and C(q)/2 &lt;= max(32,(ln(2r^2))^2/4+1/2)&lt;r. The inequality holds at 37 and the derivative of the logarithmic expression is less than 1 thereafter. Smaller r need separate explicit treatment.
- Keep square witness offset distinct from total gap width. The corrected lemmas neither establish an O(log^2 r) offset theorem nor a full prime-gap bound. As comparison only, Baker, Harman and Pintz, Theorem 1 (2001), gives the weaker r^1.05 proximity at sufficiently large r by substituting x=r^2; Dudek's result conditional on RH gives proximity less than (8/pi)r ln(r). Even RH is not by itself the target logarithmic-square bound.

## 3. Partial bounded compression and the next dual formulation

Two useful weaker bounds survive, neither yielding the advertised logarithmic-square scale. Let w be the leftmost minimum-divisor winner with d=tau(w), H=w-p-1. When H>=1, every earlier interior integer has tau>=d+1. By the same divisor-pair average as in Section 1, H(d+1)&lt;=H(ln(w)+2)+2sqrt(w). Thus if d>ln(w)+1,

```text
w-p <= 1 + 2sqrt(w)/(d-ln(w)-1).
```

The bound is trivial when H=0 and does not cover the principal d=3 or d=4 branches. For a nonsquare winner with d>=4 and first prime ell>p/2 having ell>2, x=2ell has tau=4. If x>=q then w&lt;x; if x lies in the gap then d=4 and w&lt;=x by leftmost minimality. Therefore w-p&lt;=2ell-p. This is a classical comparison of witness position with a prime interval near p/2, not an independent C(q) closure or a generation mechanism.

For the square branch, let s be the prime immediately preceding r, and p the prime immediately preceding r^2. Then r^2 is the leftmost square winner iff p>s^2. This reformulation isolates the precise global hypothesis: prove one-sided prime proximity below r^2, conditional on the preceding prime square lying before the gap. Local rough-row occupancy does not exploit that hypothesis.

## 4. Lean and certificate correspondence

Source inspection at the pinned commit, no new Lean build (lean/lake/elan unavailable):

| Source | What the statement actually supplies |
| --- | --- |
| lean-4/PGS/GWR.lean:116-117,302-313 | EarlierSideClosed is an explicit premise; strict later inequality is assembled with it. The new earlier-side proof is not already formalized. |
| lean-4/PGS/GWR.lean:321-334 | Earlier square branch is closed under an explicit square-exclusion premise. |
| lean-4/PGS/ChamberReset.lean:1027-1047 | near_root_exclusion_bound yields h^2+h>=r+2m, not strict h>sqrt(r); MRough is passed arguments in the opposite order to its declaration and is unused. |
| lean-4/PGS/BoundedCompression.lean:109-110,142-156 | SquareBranchCapacityContra is C(r^2)&lt;r^2-p -> False, equivalent to the desired cap. The theorem applies it; gap and square hypotheses are unused in that assembly. |
| lean-4/PGS/BoundedCompression.lean:117-118,194-206 | AnalyticUBCClosure is itself the large-case desired bound. The assembly splits finite q&lt;8886111 from the named analytic premise. |
| lean-4/PGS/BoundedCompression.lean:225-255 | Genuine monotonicity and a valid square-cap-to-C(q) implication. |
| lean-4/PGS/FiniteBases.lean:88-127 | Explicit finite premises; residual is an opaque proposition token, not a universal discharge. |

The SORRY_AXIOM_INVENTORY.md records zero core sorry and one allowed prime-square divisor-count axiom; this is a source-reported audit, not a fresh build. No-sorry checking cannot discharge an unproved explicit premise. The historical GWR finite-base hash in PROOF.md:769 (ea668aae...) differs from the committed JSON and Lean metadata (222398f59d1ab1e6f6a7b17c691ebc44a96038a713f5218ea407f1bb5a5cff57). The latter lists 220336055 gaps and 826172978 earlier candidates. The UBC finite certificate lists 542081 rows for q&lt;8886111, generator 9e9dbc85e2c709d9369d2636f8b2427436571a28. The residual certificate is restricted to k&lt;=128. The emitter at `docs/proof-enhancements/scripts/emit_certificates.py:37-99,146-177` hardcodes reported counts and writes a hash; it does not independently replay those rows. A metadata hash certifies payload identity, not execution. The new small GWR audit is independently reproducible but is not a Lean proof object.

## 5. Adversarial review and decision

Six independent parallel agents took distinct assignments: proof reconstruction, alternate global bounds and controls, formal source audit, square algebra and counting audit, clean-room GWR review, clean-room PSP review. The parent independently re-executed the finite GWR and modular controls, checked the wheel inequality at M=32 and checked the actual small containing gap. The reviewer on earlier-side closure reproduced an additional exact finite audit at larger cutoff 32768; it was redundant for the smaller analytic tail. The two PSP review lines independently identified repeated small-prime placements and the sign error. A separate leakage/control pass distinguished a fixed M from M growing with r. The representation review separated query equivalence from recovering the unknown field; computing a tree after all field values are known does not show efficient acquisition of those values. None of the reviewers produced a rigorous global PSP closure. Further internal repetition of the same counting argument is saturated.

**Next session:** formalize the earlier-side GWR theorem and the 729 finite remainder as a reviewer-checkable Lean obligation. In parallel, replace zero rough capacity with exact row-residue coverage and test whether a structural constraint involving the *first* square in the entire gap, not merely a fixed activated window, can bound residual placement at the growing C(r^2) cutoff. If no such global constraint survives, record no surviving PSP closure and preserve the unresolved obligation. The Cartesian-tree formulation is next for endpoint determinacy only after controlling the unknown tail. No result here implies RH, a factoring algorithm, or inversion of cryptographic one-way functions.

## 6. Reproduce and check

From the directory containing the [companion script](scripts/pgs_adversarial_audit_2026_12_18.py):

```sh
python3 pgs_adversarial_audit_2026_12_18.py
```

SHA256 of script: `5e1688cf01ba1560e2a243282ff3e92296465b6a3cad2c65e41380362624efa1`.

Observed output:

```text
cutoff=729; scan_limit=1458; last_endpoint=733; nonempty_gaps=128; earlier_comparisons=131; later_comparisons=343; failures=0
all contiguous composite subintervals: earlier candidates=283; failures=0
residue case -> (max scaled deficit, prefix): {(2, 1): (51, 34), (2, 2): (56, 49), (2, 4): (31, 79), (3, 1): (30, 55), (3, 2): (35, 70), (3, 4): (45, 100)}
max wheel discrepancy: 14
minimum exact strict gap lower bound: 5/21
local fixed fixture r=83, M=32: 21 > 15
local rough-slot control also survives
p=6883, q=6899, square offset=6; long-gap hypothesis fails
```

| Review criterion | Outcome | Action |
| --- | --- | --- |
| Hypotheses and exact algebra | Local audit and proof review pass | Repaired parity; separated 4c.1 from global theorem. |
| Small finite tests and recurrence | Executed, exit 0 | Pinned exact inputs and output; no nth-prime validation. |
| Claim and scope | Pass for research note | No canonical theorem status change; no extrapolation to endpoint recovery. |
| Lean/prose and regression | Source-only, partial | No Lean toolchain or full regression run; formal proof and human review remain. |
| Program-scale 10^18 | Not run | No program-level validation claim. |
| Diff and documentation | Local render and published preview reviewed | Corrected inline inequalities and multiplication markup after the first commit. |

This session is substantive but did not consume a measured hour. It is a scoped research result and audit, not completion of the universal QA gate for theorem promotion or production validation.

## Sources

- [Pinned PROOF.md](https://github.com/zfifteen/prime-gap-structure/blob/de69d812f1ebac9f36b137f0ccd9189ebee61aeb/PROOF.md): GWR analytic chain 408-536; PSP 590-729; especially 4c.1 at 666 and 697, 4c.2b at 709, boundary at 712.
- [Pinned canonical 4c.2](https://github.com/zfifteen/prime-gap-structure/blob/de69d812f1ebac9f36b137f0ccd9189ebee61aeb/docs/proof-enhancements/psp-closure/s1-sublemma-4c2.md), lines 27, 37 and 40.
- [Pinned PSP closure README](https://github.com/zfifteen/prime-gap-structure/blob/de69d812f1ebac9f36b137f0ccd9189ebee61aeb/docs/proof-enhancements/psp-closure/README.md) and [boundary audit script](https://github.com/zfifteen/prime-gap-structure/blob/de69d812f1ebac9f36b137f0ccd9189ebee61aeb/docs/proof-enhancements/psp-closure/scripts/audit_square_branches.py), lines 81-145.
- [Pinned formal inventory](https://github.com/zfifteen/prime-gap-structure/blob/de69d812f1ebac9f36b137f0ccd9189ebee61aeb/lean-4/SORRY_AXIOM_INVENTORY.md); [BoundedCompression.lean](https://github.com/zfifteen/prime-gap-structure/blob/de69d812f1ebac9f36b137f0ccd9189ebee61aeb/lean-4/PGS/BoundedCompression.lean); [ChamberReset.lean](https://github.com/zfifteen/prime-gap-structure/blob/de69d812f1ebac9f36b137f0ccd9189ebee61aeb/lean-4/PGS/ChamberReset.lean); [GWR.lean](https://github.com/zfifteen/prime-gap-structure/blob/de69d812f1ebac9f36b137f0ccd9189ebee61aeb/lean-4/PGS/GWR.lean); [FiniteBases.lean](https://github.com/zfifteen/prime-gap-structure/blob/de69d812f1ebac9f36b137f0ccd9189ebee61aeb/lean-4/PGS/FiniteBases.lean).
- [Pinned status ledger](https://github.com/zfifteen/prime-gap-structure/blob/de69d812f1ebac9f36b137f0ccd9189ebee61aeb/docs/STATUS_TIERS.md) and [continuity index](https://github.com/zfifteen/prime-gap-structure/blob/de69d812f1ebac9f36b137f0ccd9189ebee61aeb/research/00-index/continuity/START_HERE.md).
- Alpöge and Furman, [arXiv:2608.13637, Appendix B](https://arxiv.org/pdf/2608.13637), discovery and adversarial-review protocol; no implication from their zeta-zero theorem to PGS claimed.
- Baker, Harman and Pintz, [The Difference Between Consecutive Primes, II](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf), Theorem 1. DOI: 10.1112/plms/83.3.532.
- Dudek, [On the Riemann Hypothesis and the Difference Between Primes](https://arxiv.org/abs/1402.6417), conditional comparison only.
