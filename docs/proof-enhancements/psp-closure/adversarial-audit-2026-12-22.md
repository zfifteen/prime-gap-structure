# PGS adversarial research: December 22, 2026

Proof status: non-authoritative research note. No change to canonical theorem status.

Today's question is whether the information in a prime-square chamber can be compressed without losing what is needed to recover the chamber. The answer splits into three different facts. A sufficiently precise DNI excess coordinate in a known narrow numerical interval can be turned back into the exact composite and its divisor count. A small list of supplied labeled divisors can determine the square root, even when the root is not supplied. But a short list of divisor counts and small modulus masks can still leave both prime endpoints ambiguous. The last distinction is essential: recover the integer, recover its divisor data, and recover its neighboring primes are not the same problem.

We also found mathematical limits on sparse relations in the full numerical square block. These compound yesterday's rank argument rather than replace it. None of these results closes Prime-Square Proximity (PSP) or universal bounded compression (UBC).

## 1. Continuity, scope and the research contract

Source head: [4e9f46ab64f04597bc447bb1f339ceebbbf07e3e](https://github.com/zfifteen/prime-gap-structure/commit/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e). It includes an intervening merge on the W0-P1 measured research track. The GWR and open placement statements remain the same. The previous session's [December 21 note](adversarial-audit-2026-12-21.md) is the immediate mathematical basis.

The PGS objects are the divisor count tau(n), excess E(n)=(tau(n)/2-1) log n, score F=-E, and the winner w, the leftmost minimum tau in an interval of contiguous composites. On a putative square-position violation at odd prime root r, with consecutive prime endpoints p<r²<q and first prime square r², set C(x)=max(64,ceil(log²(x)/2)), K=floor(C(r²)/2), x_m=r²-2m for 1<=m<=K. Full activation is the statement that r²-p>C(r²), so every backward odd row is composite. This is a hypothesis when discussing a violation, not a premise for an arbitrary numerical block.

**GWR rederivation.** If k<w in a contiguous composite interval, H=w-k, b=floor(sqrt(w)), d=tau(w) is the minimum, and all earlier divisor counts are at least d+1. Divisor-pair incidence gives

    H(d-1) <= 2 sum_{a=2}^b (H/a+1)
             <= H(1+log(w/4))+w/2.

The harmonic bound keeps 1/2 separate and integrates from 2 to b; 4(b-1)<=b²<=w. Bertrand's postulate, imported as in PROOF.md, implies w<2k. Thus the chord of -log(1-u) on 0<=u<=1/2 gives log(w/k)<2log(2) H/w. Taking e=tau(k)>=d+1 yields

    2(F(w)-F(k)) >= log(w)-(d-1)log(w/k)
                 > (1-log(2))log(w/4) >= 0.

For k>w, tau(k)>=d and log k>log w give the strict later comparison. If no earlier position exists, the earlier comparison is vacuous. No finite base is necessary. This reconstructs the current prose theorem without proving any bound on w-p. The finite base q<8,886,111 and the three finite residual candidate ranges in PROOF.md are separate, scope-limited computations. The fixed-window counterexample at 134 (C(q)=1589) remains valid and does not refute growing UBC.

**Square control.** In the historical local exclusion, 2m=h²+d(h-r), where ell=r-h is the least factor, h-r<0, and d>=0 is the cofactor displacement. For d>=1, setting d=1 gives an upper, not lower, bound. The pinned control 83²-2=71*97 has h=12,d=2,m=1 and ell>32; its genuine gap (6883,6899) has offset 6, not full activation. The local exclusion fails; the full conjecture is not refuted. The small-prime absorption cap was separately reversed by the 3,5,7 incidence count (57 per 105 rows, as recorded in the current square audit). Neither argument can be silently revived. December 21's collective capacity for bounded h is a valid restriction only with an independently justified bound on h, which is still missing.

The conditional search is now sharpened: on full activation, rough rows (no factor <=K) are composites with distinct private proper factors >K. The upper sieve controls their abundance, not the existence of a prime row. Prior work gives genuine square-winning gaps at smaller logarithmic scales and growing numbers of rough rows, not full activation at K~log² r. Today's new lemmas ask what the available row and label information really determines. They do not assume the unknown endpoints.

Process: three independent workstreams covered sparse log and square-class relations, private-factor information, and endpoint/DNI determinacy. We used the anti-sycophancy and targeted review protocol of Alpöge and Furman, arXiv:2608.13637v2 Appendix B (pp. 16-19). We require a proof chain, adverse controls, and explicit first unsupported inference. The publication is research-method guidance, not a premise about PGS.

## 2. The exact scalar is faithful on composites, but not on primes

**Lemma A (elementary, internally reviewed).** E is one-to-one on composite integers n>1. All primes share the value zero.

Proof. If composites n and n' have equal E, exponentiating twice gives

    n^(tau(n)-2) = n'^(tau(n')-2).

The exponents are positive integers. By unique factorization the prime valuation vectors are positive rational multiples with equal supports. Divide each vector by the gcd of its entries: both have the same primitive vector (e_1,...,e_j). Consequently n=b^u and n'=b^v with b=product p_i^e_i and positive integer u,v. For any t>=1, tau(b^t)=product_i(t e_i+1) strictly increases with t. Restricted to composite powers, t(tau(b^t)-2) is positive and strictly increasing. Equality of the initial powers implies equality of these products, hence u=v. For n>1 the exponent in E is zero exactly at tau=2, i.e. primes. This proves both claims.

This matters for yesterday's rank bound: the exact scalar contains the composite identity in the set-theoretic sense, even when no fixed rational-linear coordinate space captures the relations of the full block. There is no contradiction. Real numbers can have arbitrarily complicated exact representations.

A straightforward exact integer representative n^(tau(n)-2) is not generally compact. For n equal to the product of the first k primes, tau(n)=2^k, while repeated Bertrand gives log n=O(k²). The exact integer exponentiation therefore has (2^k-2)log_2(n)+O(1) bits, superpolynomial in the bit length of n as k grows. A symbolic pair (n,tau(n)) is much smaller, but it already gives n and requires the divisor count. Exact injectivity alone neither supplies the scalar efficiently nor gives an efficient full-range inverse from a finite approximation.

A bounded comparison with Matveev's linear-form estimates suggests global polynomial-bit distinguishability, but that external result is not needed for the elementary local decoder below and is not asserted as a separately checked new theorem here. The primary Math-Net PDF retrieval redirected rather than returning the theorem text to the session leader. No global rounding or inversion claim rests on it.

## 3. Constructive decoder for a narrow interval

**Lemma B (elementary, clean-room rederived by a separate agent).** Let unknown integer n belong to an independently supplied integer interval [A,B], A>=4. Assume

    2 sqrt(B) (B-A)/(A log A) <= 1/4.

Suppose a rational or dyadic value y is independently supplied with

    |y-E(n)| <= 1/(32B).

Then tau(n) is recoverable in polynomial bit time. If n is composite, n itself is recoverable in polynomial bit time in the bit lengths of B and the rational input y. The precision can be chosen with O(log B) integer and fractional bits. If n is prime the decoder reports tau=2 but cannot recover its identity from zero alone.

**Proof.** Write a=tau(n)-2 and e=y-E(n). Divisor pairing gives 0<=a<=2 sqrt(B). The scaled readout satisfies

    2y/log A - a = a log(n/A)/log A + 2e/log A.

The first term lies between 0 and 1/4, by log(n/A)<= (B-A)/A and the interval condition. The second term has absolute value at most 1/(16B log A)<1/16. Therefore even approximating the quotient to within 1/16 puts it within 3/8 of a. Rounding to its nearest integer gives a exactly. If a=0, tau=2 and the identity is not recovered.

For a>=1 define f(j)=a log j/2 for every integer A<=j<=B, whether or not tau(j)=a. This monotone function is a numerical decoding device, not a candidate-selection rule. Adjacent values satisfy f(j+1)-f(j)>=a/(2(j+1))>=1/(2B), by integrating 1/t. Compute f(j) to abs error <=1/(32B). At the true j=n the difference of the approximation from y is <=1/(16B); at any other j it is >=7/(16B). The threshold 1/(8B) therefore identifies n uniquely, and the sign of the difference reliably directs binary search. O(log B) such comparisons suffice. Alternatively compute exp(2y/a); its difference from n is at most B exp(1/(16B))/(16B)<1/8, so a further approximation within 1/8 suffices to round n.

**Bit cost.** The integer part of y has O(log B) bits since E(n)<=sqrt(B) log B. Approximation to error 1/(32B) uses O(log B) fractional bits. For an arbitrary supplied rational, include its full encoding length in the input cost. Range-reduce log j=e_j log 2+log(j/2^e_j) with e_j=floor(log_2 j). For t=(u-1)/(u+1) in [0,1/3], the expansion log u=2 sum_{v>=0} t^(2v+1)/(2v+1) has geometrically decreasing error. O(log B) terms and O(log B) precision plus guard bits suffice for all comparisons, including multiplication by a<=2sqrt(B). The exact rational implementation in today's audit bounds every truncation and does not depend on machine floating point for separation. This is a polynomial-time decoder of a supplied value, not a polynomial-time evaluator of E.

A simpler sufficient interval premise is 8 ceil(sqrt(B))(B-A)<=A, using log A>1. The condition holds eventually for every width polynomial in log B with A near B. In particular, it fits a numerical PGS log-squared block. If r and m are already given, n=r²-2m is known; the extra readout recovers tau, not a new unknown n. This is the critical availability distinction.

**First unsupported inference.** Supplying y to this precision is not free. In fact, if an algorithm could evaluate E at the promised precision given n in such an interval, the same rounding would recover tau(n). Conversely, given n and tau(n), the log series produces the needed y. Thus on these anchored intervals efficient high-precision excess evaluation has essentially the same access requirement as recovering the divisor count, not a shortcut around it. No result says which interval contains an unknown winner or supplies its excess without equivalent information. In particular, no statement releases a prime from the E=0 fiber.

Fixed absolute precision for Z_raw=e^-E is different from precision for E. Along the product-of-first-k-primes sequence, E grows as (2^(k-1)-1)log n. Fixed-point Z with a polynomial number of fractional bits can round distinct large composites to zero. A log representation, arbitrary exponent notation, or symbolic pair has different information properties. Do not conflate these representation models.

## 4. A small labeled certificate determines the root, not the gap

**Lemma C (elementary).** Fix K and an upper root bound R. Let r be a positive odd integer <=R with all selected rows x_m=r²-2m positive. Suppose we are independently supplied labeled proper factors (m,ell_m) at distinct indices 1<=m<=K, with K<ell_m<=r and ell_m prime. These conditions hold for least prime factors of genuine rough composite rows. The labels are distinct: a repeated odd prime divides 2(m-m'), hence divides a nonzero index difference of magnitude <K. If the product Q0 of these label primes exceeds R², they uniquely determine r. Indeed

    r² = 2m (mod ell_m).

CRT gives a unique residue modulo Q0. The actual square belongs to [1,R²], strictly below Q0, so the canonical nonnegative representative is r², and exact integer square root recovers r. This is computationally constructive once the labels and R are available. No separate square-root choices modulo primes are needed. More generally two distinct compatible roots r,s<=R have every shared label prime dividing (r-s)(r+s), so the product of shared labels is <=R²-1. The number of shared private labels is at most floor(log(R²)/log(K+1)), with the bound improved to log(2RH)/log(K+1) if |r-s|<=H. These are bounds on compatible labeled incidences, not prime locations.

**Size bound.** If the supplied full product exceeds R², retain a sequential subset stopping at the first crossing of R². Each prime <=R, so the retained product is <=R³. The sum of their binary logarithms is <=3log_2 R, and each index m<ell_m can be self-delimited using O(log ell_m) bits along with its prime. A self-delimiting encoding of list count or terminator costs at most O(log R) additional bits. Total retained certificate length is O(log R). The condition U>2log R/log(K+1) for U supplied rows is sufficient, not necessary. If the complete product is insufficient, the argument makes no uniqueness claim.

**Pinned control.** At the previous high fixture r=1000006981, p=1000013962048734289, q=1000013962048734389, actual square offset 72, four genuine backward rows have these supplied proper prime labels (m,ell):

| m | ell |
|---:|---:|
| 1 | 1201 |
| 12 | 48163 |
| 16 | 192239 |
| 19 | 35697317 |

With R=2r=2000013962 and catalog cutoff K=441, all selected indices are inside the actual 35-row backward prefix. Their label product is 396947994949987077169 (69 bits). CRT gives 1000013962048734361, the exact square, without r as a direct reconstruction input. The numerical catalog contains 441 rows but only 35 here are activated. R is a declared range for this control, not a claim of an independent bound for all problem instances. No claim is made that the four labels are minimal or produced by PGS.

The short control r=11 and r=17, K=1, R=17, defeats an unqualified determinacy statement: both have x_1 divisible by 7, namely `119=7*17` and `287=7*41`. The genuine square gaps are (113,127) and (283,293), respectively. Same label, different roots, because 7<=R².

**Further compression check.** The full labeled SMALL-prime mask itself determines r in a bounded range if its known catalog of odd primes t<=K has product exceeding R²: each column covers at least one index m, and a marked row gives r² congruent to 2m. This follows by the same CRT. It does not require every row composite. By the prime number theorem (classical comparison only), at K of log-squared order and R comparable to r, that catalog is more than large enough. In this bounded-root setting at most R distinct masks are possible, and one can store r in O(log R) bits and regenerate the mask. This is consistent with yesterday's exponential labeled-mask entropy lower bound at a MUCH SMALLER scale K=c log X: the family there allows sufficiently large roots for every mask to occur. Different bounds and different side information must not be merged. The affine dimension of the family is still a separate quantity.

**First unsupported inference.** The existence of the short determining subset conditional on a sufficient label product is not the existence of a method extracting those proper factors from the rough-row state. A reconstructed r can regenerate small labeled incidence, but it does not give the missing large-factor multiplicities, tau values, prime occurrence, or either endpoint. A direct encoding of r also takes O(log R) bits; the fingerprint proves a sufficiency property of independently supplied arithmetic information, not an asymptotic improvement over storing r. If labels are chosen only after factoring, the original access cost remains. Prior smaller genuine gap families do not guarantee a product above R², and the log-squared full activation remains precisely the missing hypothesis.

## 5. An actual gap endpoint collision

The normalized data sometimes proposed as a compressed chamber state can lose the endpoint information even on genuine square-winning gaps. This is not a statement about every possible compressed state.

The following fixed fixtures have prime roots, prime endpoints, all interior integers composite, and (r-1)²<p<r²<q<(r+1)². The last inequality chain is more than sufficient for the square to be the unique prime square.

| r | p | r² | q | r²-p | q-r² |
|---:|---:|---:|---:|---:|---:|
| 571 | 326023 | 326041 | 326057 | 18 | 16 |
| 2971 | 8826833 | 8826841 | 8826863 | 8 | 22 |

Both root squares equal 16 modulo 105. Therefore their labeled divisibility masks for 3,5,7 agree at ANY matching relative displacement. The actual divisor-count word at the first SIX CONSECUTIVE integer displacements k=1,...,6 backward from the square is in both cases

    (128, 8, 4, 8, 6, 8).

All these positions are interior in both gaps. The three odd backward rows (k=2,4,6) therefore have word (8,8,8). This is not a six-odd-row claim. At displacement 7 the words already diverge.

This exact pair refutes a universal endpoint decoder whose sole input is the six-displacement tau word, its named 3,5,7 masks and the common fixed index convention. It even refutes determining relative endpoint distances from that input. It does not refute a decoder supplied r, a sufficiently precise absolute E readout, a complete field, additional labels, or a longer prefix. Neither square violates PSP. Consequently the first unsupported extension is from this finite, deliberately lossy state to all possible compact faithful states. We do not make it.

## 6. Sparse relation barriers in the numerical field

These are exact algebraic companions to the previous rank argument, not distribution claims. Assume r odd, 1<=K<r, x_m=r²-2m>1. Use the whole numerical block, without assuming full activation. The results also apply to any activated subblock.

**Lemma D (coefficient-independent sparse log relation obstruction).** Let a nonzero integer relation product x_i^a_i=1 be given. Choose j with |a_j| maximal, reverse signs if necessary so a_j>0. For each prime ell dividing x_j, valuation comparison gives

    a_j v_ell(x_j) <= sum_{a_i<0} |a_i| v_ell(x_i)
                     <= a_j sum_{a_i<0} v_ell(x_i).

After cancellation and using x_j odd, this shows

    x_j divides product_{a_i<0} gcd(x_i,x_j)
        divides product_{a_i<0} |i-j|.

For the first divisibility, if one opposing valuation is at least v_ell(x_j), its gcd supplies all of that valuation; otherwise all are smaller and their sum meets it. The second follows from x_i-x_j=2(j-i). This gives a necessary divisibility condition depending only on the signed support and maximal-coefficient pivot, not on the values of the coefficients.

For K>=3, if t is the number of opposite-sign indices and x_min=r²-2K, then x_min<=(K-1)^t. Thus every relation has support size at least

    1+ceil(log(x_min)/log(K-1)).

For K=1 or 2 there is no relation (distinct consecutive odd rows are coprime). For any fixed signed support such a relation cannot persist at arbitrarily large r. Clear denominators to obtain the same rational-log result. In particular every sufficiently small subset is rational-linearly independent, regardless of the size of proposed rational coefficients. On actually activated composites, multiplying log x_i by nonzero rational (tau(x_i)/2-1) preserves this independence for any subset in the excess field. Outside activation E=0 for primes, so one must not transfer this result to all numerical excess rows.

Yesterday's ownership rank theorem gives dimension >=K-floor(log W/log x_min) where W divides (K-1)!. For K of log-squared order this is near-full rank. Today's support bound is a different assertion: no relation supported on fewer than order log r/loglog r rows. It does NOT prove full rank. In particular rank deficiency alone does not bound the support of a relation. A row can have no private factor and still be independent. An arbitrary real scalar code or a nonlinear parameterized representation is not ruled out. A rational-linear representation preserving the relation structure of every small subset must carry that subset's rank.

Control: the pre-existing r=97,K=83 relation has 13 nonzero coefficients including maximal magnitude 534 at four indices, 2,4,21,83. The exact products of opposing index distances are 397845043200, 264244060080, 315630432, 1054145664 respectively. Each is divisible by its associated x_j. This is a case where a global relation actually exists; the new obstruction correctly allows it. The proof above, not the control, establishes the bound.

## 7. Independent square-class obstruction

Rational-linear logs and square classes (parities of valuations in positive rationals modulo squares) are different algebraic objects. A perfect-square product need not be a log relation. A separate exact claim is useful.

**Lemma E (explicit sufficient conditions).** For t>=1 distinct chosen indices S in {1,...,K}, put L=floor(t/2), D=2^L. Under the three strict inequalities

    r² > 2K,
    D*2^t*(2K)^(L+1) < r^(2L+2-t),
    D²*(2^t+4^t)*(2K)^t < r²,

product_{m in S}(r²-2m) is not an integer square. These are sufficient, not necessary, conditions.

Proof. Expand

    C(z)=product_{m in S}(1-2mz)^(1/2)=sum_{j>=0} c_j z^j.

For one factor, the coefficient at degree j>=1 is -Catalan_{j-1} m^j/2^(j-1), by the binomial series. Thus 2^j c_j is integral. At z=1/(2K), the sum of absolute coefficients of each factor weighted by z^j is 2-sqrt(1-m/K)<=2, since every coefficient after the constant is nonpositive. Absolute convergence holds even at the boundary. Multiplication and the triangle inequality yield sum_j |c_j|/(2K)^j<=2^t. At z=1/r², the square root of the desired product differs from the truncation

    H=r^t sum_{j=0}^L c_j/r^(2j)

by at most 2^t (2K)^(L+1) r^(t-2L-2). The second hypothesis makes this <1/D. Since H is a rational with denominator dividing D, if the product were a square the integer square root would have to equal H exactly.

Let P(Y)=product_{m in S}(Y-2m), Q(Y)=sum_{j=0}^L c_j Y^(L-j). We would have P(r²)=(r²)^(t-2L) Q(r²)^2. But

    G(Y)=D²[P(Y)-Y^(t-2L)Q(Y)^2]

is an integral nonzero polynomial: P has t distinct nonzero simple roots, whereas the other product has only even multiplicity at each nonzero root. The absolute weighted coefficient norm of the reversed P is <=2^t at z=1/(2K), by the product of (1+m/K). The reversed Q truncation has norm <=2^t by the previous series bound, so its square has norm <=4^t. Consequently each coefficient of G has absolute magnitude at most D²(2^t+4^t)(2K)^t, strictly less than r² by the third premise. Strip any initial power of Y from G; the remaining nonzero constant coefficient would have to be divisible by r² if G(r²)=0. Impossible. The claimed exclusion follows.

**Consequence.** For K asymptotic to a positive constant times (log r)², any fixed epsilon>0 with epsilon<2 allows all t<=floor((2-epsilon)log r/log K) for sufficiently large r. Taking logs in the hypotheses, the tail bound has log left side <=(t/2+1)log(2K)+O(t)<log r (the smaller of the two right exponents), and the coefficient bound has log left side <=t log(2K)+O(t)<2log r. Hence there is no square relation on a subset through those sizes. If t0 is this guaranteed size, all products of at most floor(t0/2) distinct rows represent different square classes, since a collision would leave a nonempty symmetric difference of at most t0 rows. The F2 rank is at least log_2(sum_{j<=floor(t0/2)} binomial(K,j)). The binomial lower bound (K/h)^h for h=floor(t0/2) yields rank at least (1/2-o(1))log_2 r, using epsilon arbitrarily small. This is a binary-linear representation lower bound, not a bit-cost lower bound for a parameterized block description.

There is a simpler uniform control: for K<r, every x_i is strictly between (r-1)² and r². For distinct i,j, x_i x_j=(r²-i-j)²-(i-j)², strictly between consecutive squares because (i-j)²<2(r²-i-j)-1. Thus all K square classes are nonzero and pairwise different. But pairwise distinction does not imply independence: for r=97,K=96, the three indices 57,79,82 give `9295=55*13²`, `9251=11*29²`, `9245=5*43²` with product 891605². All three are composite numerical rows; no common gap activation is asserted. The stronger lemma's hypotheses fail there.

**Parity audit without residual factorization on a pinned finite block.** Given r,K, repeatedly remove all divisor powers with odd divisors <=K from each row, forming residual v_i. If v_i is nonsquare, some prime >K has odd exponent in that row; it is private by the row-difference argument. If this holds for every row, the F2 rank is exactly K without factoring the residuals. Today's script checks this for all 35, 421 and 441 rows of the high numerical fixture, so the actual 35 backward rows and both larger numerical blocks have full square-class rank on this certificate. It is an arithmetic certificate for those specific inputs, not a universal theorem of full rank. No new primality inference is used in the PGS generator.

The classical primary paper Erdős and Turk, Products of integers in short intervals (1984), already treats multiplicative dependence and perfect powers in short intervals. The present explicit conditions are a PGS-focused deduction; no priority claim over that literature is made.

**First unsupported inference for both sparse obstructions:** a prime row can be at least as independent as a composite row with private factors. Neither a large rank nor the absence of short relations excludes full activation, and neither ensures that a compressed state can compute the divisor count. The proof of a universal occurrence of a prime row at the actual cutoff would need an additional predicate sensitive to the properness of its factors.

## 8. Exact audit, regression, reviewer findings and limitations

Run from the research directory, using Python 3 standard library:

```sh
python3 scripts/pgs_adversarial_audit_2026_12_22.py
```

[Audit source](scripts/pgs_adversarial_audit_2026_12_22.py). SHA256: `8dff9eae69bfb98948f57acc38df7062d85f545040351667785dffd50e972a54`.

Executed local transcript:
```text
source 4e9f46ab64f04597bc447bb1f339ceebbbf07e3e
pinned square gap above 10^18: 1000013962048734289 1000013962048734361 1000013962048734389 offsets 72,28
six-displacement endpoint collision: [(16, (128, 8, 4, 8, 6, 8), 18, 16), (16, (128, 8, 4, 8, 6, 8), 8, 22)]
r=83 local control: m=1,h=12,d=2; actual offset 6, not 64
CRT labels: ((1, 1201), (12, 48163), (16, 192239), (19, 35697317)) modulus 396947994949987077169 bits 69 recovered root 1000006981
insufficient-modulus control: roots 11 and 17, identical label (1,7)
dual right-pin control: floor size 5 left offset 10 right clearance 34 C(q)=130
integer-power scalar control: composites 831 prime zero fiber 168
anchored scalar controls: 96 perturbed evaluations + pinned square above 10^18
actual long multiplicative relation: support 13 maximal pivots [(2, 397845043200), (4, 264244060080), (21, 315630432), (83, 1054145664)]
square-class sufficient-condition controls: 8233 counterexample outside condition 97 96 (57, 79, 82)
private odd-valuation certificate: numerical square-class rank 35
private odd-valuation certificate: numerical square-class rank 421
private odd-valuation certificate: numerical square-class rank 441
All bounded proof-support controls passed. No production validation.
```

The intervening repository updates are relevant adverse controls. The [right-pin falsification](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/experiments/dual-endpoint-pin-min-tau-level-set-falsification-2026-07/FINDINGS.md) gives multi-tie gap (9725087,9725141) with leftmost minimum at 9725097 and rightmost at 9725107. The new script independently checks both prime endpoints, all interior divisor counts, five floor entries, left offset 10, right clearance 34, and C(q)=130 using exact log bounds. It therefore refutes the specified P2 right-pin bound 32. The [unique-floor dichotomy audit](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/experiments/unique-floor-dichotomy-falsification-2026-07/FINDINGS.md) records only 1421/1507 multi-tie long minimum-four gaps on its sampled decade ladder, contrary to the proposed 99% floor. That separate high-scale result is reported evidence, not rerun here. Both are consistent with the new distinction between winner position and endpoint state. The [intervening W0-P1 Stage-6 note](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/research/06-cryptology-rsa/docs/experiments/rsa/ladder-rung-success-w0-p1-2026-09-06/README.md) explicitly labels its rung measured, not factorization, and says the original source certificates are uncommitted; we do not promote or independently adjudicate that result.

No nth-prime validation was performed. Trial divisor counts are only on fixed small mathematical controls; the root and large endpoint certificates reuse the pinned Lucas chain. In the scalar test, the audit producer independently computes or supplies tau on bounded controls and creates y with exact error bounds; the decoder receives neither n nor tau. Both-sided perturbations are tested. The decoder's interval condition is conservatively checked with integer arithmetic. In the high fixture the audit uses the square count 3 supported by the prime root certificate. Nothing in the script attempts to infer or generate an unknown next prime.

Replayed default [K128 certificate](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/docs/proof-enhancements/scripts/verify_k128.py), SHA256 daf32313ee1a62054571a5c9f50f82dad225a7e1ae61a28f6809edeb477716a2: certified gap length 176, 133 earlier counts >=6, 41 later counts >=4, winner offset 134. Replayed the Dec 20 and Dec 21 audit scripts: the former included three GWR incidence/key/tangent control counts 4656, 453088, 62249; the latter included 3660 small rank blocks, 153 exact matrix rank checks, 302 prime-root capacity controls and 7130 composite rows. All local scripts exited successfully. The full base and finite residual options were not rerun today; see Dec 20 for their scope and replay. The new script was compiled with py_compile, rerun with output identical to the saved audit log, and checked for the restricted research scope. The output log SHA256 is f80d8e7ba042b69d5e1b2ea84f9c5b2c23903ee4dff429290bef3996a35868d3.

### Targeted reviews

| Failure mode | Result | Correction or remaining limit |
|---|---|---|
| Hidden assumptions and activation (root/factor workstream) | Survives conditional claims | Explicit distinction between numerical 441 rows and actual 35 interior rows; require sufficient product of available labels and independent upper bound R. |
| Algebra (relation and endpoint workstreams) | Survives the stated elementary proofs | Maximal-coefficient valuation argument independently rediscovered. Scalar decoder independently rederived with binary search rather than exponentiation. Square-class proof reconstructed independently from its inequality statement; alternate coefficient-norm proof also survived. |
| Complexity and representation | Survives restricted decoding | Charge the entire rational input and moduli; include self-delimiting variable-length labels. Do not infer efficient forward scalar evaluation or extraction of labels. |
| Validity of controls | Pass, bounded scope | Endpoint collision confirmed independently, explicitly six consecutive integer offsets, three odd offsets. Exact r=97 counterexamples prevent unwarranted full independence. |
| Local reproducibility | Pass | Fixed a missing trial-certification case for the supplied label 35697317 and reran successfully. No production validation. |
| Diff discipline | Pass, local | Reviewed new note and test; preserved the full prior changelog byte-for-byte. Only three planned paths; no canonical edits. Detached diff checked before main update. |
| Rendered documentation | Pre-push gate | Inspect detached commit note and log before advancing main; outcome in session handoff. |
| Lean or full production suite | Not executed | Lean and lake executable unavailable; no fresh 10^18 production surface. The local above-10^18 fixture is not a full surface. |

### Formal status

Current Lean source references, pinned:
- [GWR.lean](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/lean-4/PGS/GWR.lean), lines 116,302-306: EarlierSideClosed remains a named input; the new prose proof still needs its unconditional formal bridge.
- [ChamberReset.lean](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/lean-4/PGS/ChamberReset.lean), line 1038: near_root_exclusion_bound gives the weaker h²+h>=r+2m, compatible with r=83. It is not the failed local exclusion.
- [BoundedCompression.lean](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/lean-4/PGS/BoundedCompression.lean), lines 109,117,142-152,194-202: PSP and large-q UBC take SquareBranchCapacityContra and AnalyticUBCClosure respectively.
- [FiniteBases.lean](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/lean-4/PGS/FiniteBases.lean), line 108: ResidualK128Holds is opaque. The finite arithmetic is not silently machine-checked by that constant.

No new Lean theorem was compiled. A useful first formal target is Lemma D: isolate max-coefficient selection, min-valuation bound for gcd, and divisibility of index differences. Lemma A uses primitive valuation vectors; Lemma B can first be formalized as strict separation and unique rounding, then analyzed in a separate bit-complexity layer. These new lemmas are research deductions and await formal or human peer review. The Lean program milestone remains distinct from the current proof obligations.

## 9. Cumulative conclusion and next direction

The most important positive result is the explicit distinction between a faithful coordinate and an available coordinate. The project has a provably injective excess on composites, and a constructive, polynomial-bit decoder with a narrow independent anchor. The CRT label argument can likewise recover the square root from a very small supplied certificate. The actual two-gap collision simultaneously shows why a tau-only signature and small modulus marks cannot simply be treated as complete endpoint state. Yesterday's nearly full rational rank and today's sparse relation barriers are compatible with these nonlinear encodings; they do not forbid all compression.

If UBC were proved, a given winner w would satisfy p>=w-C(q)>=w-C(2w) by Bertrand (q<2p<2w); PSP gives p>=w-C(w) for a square winner. This would constrain the preceding endpoint to a polylogarithmic interval in w. It would still not bound q-w nor provide w itself. This is only a conditional implication, not an inference rule or placement proof.

No general PSP/UBC closure survives. The first missing square step remains a uniform theorem distinguishing a prime row from a rough composite with a proper private factor in the entire actual dynamic block. Neither independence nor CRT nor the local decoder supplies that predicate. The next concrete target is to find a PGS-native, quantitatively controlled summary of the **proper factor versus whole-row factor** distinction that is available without first supplying tau or a private factor certificate. Test it against r=83, the high-root fixture, the two endpoint-collision gaps, and a genuine fixed-window obstruction. If no such summary survives, formalize Lemma D and the GWR incidence bridge rather than repeating local capacity counts.

Lessons from the prior arithmetic geometry research carry over only in these precise senses: finite-support relation preservation has rank restrictions; forgetting labels loses determinacy in a specific model; a short exact symbolic representation is not an efficient method of obtaining its contents; numerical effectivity is not polynomial-bit computability. No ultrafilter computability assumption enters any lemma. No source-to-spectral placement theorem was found. Classical Dirichlet series identities do not locate zeta zeros.

Cryptographic interpretation is purely theoretical. For a product of two distinct primes, tau=4 and E(n)=log n, so the exact excess readout adds no factor information beyond the given integer. Recovering n from its own logarithm is not reversing the factorization problem. No inference here about RSA factor recovery, elliptic curve discrete logarithms or structured lattice hardness is established. The new coordinate lemmas do not give an interface from those problems to supplied PGS excess or private-factor labels. No operational cryptographic target was considered.

The review loop stopped once the different proof chains and exact controls agreed on the hypotheses and no additional status-changing result survived. Remaining gaps warrant formalization and human mathematical review. This is a substantive session shorter than a measured hour; no assertion of an hour of work. Machine-only Lumos state, the principal's private local continuity file, Lean build, and full generator regression surface were not available. This is a research note, not the full repository implementation validation.

## Sources and continuity links

- [AGENTS.md](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/AGENTS.md), [PROOF.md](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/PROOF.md) (GWR 118-245; witness placement 324-345; fixed cutoff 347-375; finite scope 376-418; PSP 420-479), [status tiers](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/docs/STATUS_TIERS.md), [results](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/docs/RESULTS.md), [generator boundary](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/docs/PRIME_GAP_GENERATOR.md).
- [Historical square audit](s1-sublemma-4c2.md), [December 18](adversarial-audit-2026-12-18.md), [December 19](adversarial-audit-2026-12-19.md), [December 20](adversarial-audit-2026-12-20.md), [December 21](adversarial-audit-2026-12-21.md), [Lean readiness](../lean-readiness.md).
- [Continuity START_HERE](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/research/00-index/continuity/START_HERE.md), [ACTIVE_TARGET](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/research/00-index/continuity/ACTIVE_TARGET.md), [continuity contract](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/research/00-index/continuity/continuity_and_shape_contract.md), [prefix target](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/research/04-bounded-compression/docs/prefix_attainment_theorem_target.md), [completion audit](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/research/04-bounded-compression/docs/current_completion_audit.md), [cryptologic whitepaper](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/research/06-cryptology-rsa/docs/cryptology/pgs_cryptologic_implications_whitepaper.md).
- [Lean README](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/lean-4/README.md), [plan](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/lean-4/PGS_LEAN_FORMALIZATION_PLAN.md), [verification contract](https://github.com/zfifteen/prime-gap-structure/blob/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e/lean-4/LEAN_PGS_VERIFICATION_CONTRACT.md).
- Alpöge and Furman, [More than two thirds of the zeros of the Riemann zeta function are simple and on the critical line](https://arxiv.org/pdf/2608.13637), arXiv:2608.13637v2, Appendix B. Research method only.
- Erdős and Turk, [Products of integers in short intervals](https://users.renyi.hu/~p_erdos/1984-17.pdf), 1984, introduction and sections 4, 6. Comparison context only.
