# Proof

## Headline Theorem

Given a known prime `p`, there is a direct deterministic next-prime algorithm.
The first integer after `p` with two positive divisors is the next prime `q`.

In any nonempty finite interval of consecutive composite integers, the
leftmost integer `w` with minimum divisor count uniquely maximizes the score
`F(n) = (1 - tau(n)/2) log n`. This includes every nonempty prime-gap
interior. The proof gives a strict margin over every earlier integer.
It requires no finite base, fixed window or estimate for large prime gaps.

**Universal bounded compression and Prime-Square Proximity remain open.**
The first four-divisor integer can occur beyond position 128 even when the
gap contains no square. [The counterexample](#a-counterexample-to-the-fixed-window)
has `w - p = 134`. It satisfies the proposed growing cutoff.

## Downstream Riemann-Hypothesis Reading

The next-prime rule and score comparison are local statements. The
[downstream reading path](docs/rh/README.md) studies the separate load
`log n + E(n)`. Neither the local theorems nor the proposed universal bounded
compression and Prime-Square Proximity bounds give a proof of the Riemann
Hypothesis or a bound on the raw gap `q - p` here.

## What This Proof Establishes

| Statement | Status | Scope |
| --- | --- | --- |
| Exact next-prime rule | Proved | Every starting prime |
| Interior maximizer and earlier score margin | Proved | Every nonempty finite interval of consecutive composites |
| Modular zero lemma | Proved | The specified remainder vector |
| First four-divisor integer always within 128 when present and no prime square occurs | False | Counterexample below |
| Three residual eliminations and the small cutoff check | Finite computations | Stated ranges only |
| Prime-Square Proximity and universal bounded compression | Open | Conjectures on witness position |

## The Algorithm

Input a known prime `p`.

Check the integers `p + 1`, `p + 2`, `p + 3`, and so on, in increasing order.
For each integer `n`, compute `tau(n)` exactly.

Stop at the first integer `n` with `tau(n) = 2`. Output that integer as `q`.

Equivalently,

$$q=\min\{n>p:\tau(n)=2\}.$$

## Why The Algorithm Returns The Next Prime

An integer `n > 1` is prime exactly when its only positive divisors are `1` and
`n`. Therefore `tau(n) = 2` exactly when `n` is prime.

There is always a prime greater than `p`. The set of primes greater than `p` is
nonempty, so it has a least element. Call that least prime `q`.

The algorithm checks integers greater than `p` in increasing order. It cannot
stop before `q`, because any integer `n` with `p < n < q` is not prime and
therefore has `tau(n) != 2`. It does stop at `q`, because `q` is prime and
therefore has `tau(q) = 2`.

Thus the algorithm determines the next prime after `p`.

## Basic Objects

The algorithm has now produced the next prime `q` after `p`. Therefore `p` and
`q` are consecutive primes, and every integer strictly between them is
composite.

Define the interval between them as

$$I=\{p+1,\ldots,q-1\}$$

For example, `tau(25) = 3` because the positive divisors of `25` are `1, 5, 25`.

## Divisor Counts And Coprime Factor Channels

The divisor count records how many independent divisor choices are available
from the prime-power factors of an integer. If
`n = r_1^{a_1}\cdots r_s^{a_s}` is the prime-power factorization of `n`, then
the factors `r_i^{a_i}` are pairwise coprime and

$$\tau(n)=\prod_{i=1}^{s}(a_i+1)$$

This product form is the coprimality structure inside the divisor count. A
divisor of `n` is formed by choosing one exponent from each prime-power factor,
and the choices multiply because the prime-power factors share no prime
divisor.

Within a prime-gap interval, every interior integer is composite. Lower
`tau(n)` means fewer independent coprime factor-choice channels. The integer
chosen below is therefore the first interior composite where this divisor-choice
load is minimal.

Inside `I`, look for the smallest divisor count that occurs. Then choose the
first integer in `I` with that divisor count. Call that integer `w`.

The comparison value used in this document is

$$F(n)=\left(1-\frac{\tau(n)}{2}\right)\log n$$

The zero-excess coordinate for the same divisor normalization is

$$E(n)=\left(\frac{\tau(n)}{2}-1\right)\log n$$

For every integer `n > 1`, primes are exactly the zero-excess integers. The
dual multiplicative coordinate is `Z(n)=e^{-E(n)}`. The comparison function in
this proof is the negative of the excess coordinate:

$$F(n)=-E(n)$$

Thus maximizing `F` is the same ordered comparison as minimizing `E`. The
selected-integer theorem below is unchanged: its older log-score statement
translates directly into a leftmost minimum-excess statement.

## Interior Maximizer Theorem

Let `I` be any nonempty finite interval of consecutive composite integers.
All logarithms are natural. Set

$$d=\min_{n\in I}\tau(n),\qquad w=\min\{n\in I:\tau(n)=d\}.$$

Then `w` uniquely maximizes `F`, and hence also its exponential, on `I`.
For every earlier `k` in the interval the stronger inequality holds

$$2(F(w)-F(k))>(1-\log 2)\log(w/4).$$

This is a statement about the maximizing index. It need not order every
pair of integers by divisor count.

## Ordered Comparison Lemma

For any two composite integers `a < b`, if `tau(a) <= tau(b)`, then
`F(a) > F(b)`.

For a composite integer `n`, `tau(n) >= 3`, so

$$\frac{\tau(n)}{2}-1>0$$

The comparison value can be rewritten as

$$F(n)=-\left(\frac{\tau(n)}{2}-1\right)\log n$$

Since `a < b`, the logarithm is increasing, so `log(a) < log(b)`.

Since `tau(a) <= tau(b)`, the positive factor `tau(a) / 2 - 1` is no larger
than the positive factor `tau(b) / 2 - 1`. Therefore

$$\left(\frac{\tau(a)}{2}-1\right)\log a<\left(\frac{\tau(b)}{2}-1\right)\log b$$

Multiplying both sides by `-1` reverses the inequality:

$$F(a)>F(b)$$

This proves the lemma.

## Later Integers

Every integer after `w` has divisor count at least `tau(w)`, because `w` has
the minimum divisor count in the interval. The ordered comparison lemma
therefore gives a smaller value of `F` for every integer after `w`.

So no later integer can match or exceed `F(w)`.

The next section makes explicit why this right-side tail is closed for every
possible value of `tau(w)`.

## Divisor-Count Tail

By definition, `tau(n) >= d` for every later member of `I`. No upper bound
on `tau(w)` is needed for this tail argument. For a prime gap the interval ends
at `q-1`. Thus no later interior composite has strictly fewer divisors.
The same conclusion for a witness selected by score follows once the
maximizer theorem is proved.

## Earlier Integers

Take `k < w` in `I` and write `e = tau(k)`. Every integer from `k` through
`w-1` has at least `d+1` divisors by the leftmost choice of `w`. Set

$$H=w-k,\qquad m=\lfloor\sqrt w\rfloor.$$

[Bertrand's postulate](#cl-001-bertrand-postulate-classical-import) supplies
a prime strictly between `k` and `2k`. The interval from `k` through `w`
consists entirely of composites. Therefore `w < 2k` and `0 < H/w < 1/2`.

### Short Divisor-Average Lemma

Count only the divisors other than 1 and the integer itself. Each remaining
divisor pair has a member between 2 and `m`. Counting a square root twice
only increases the upper bound. Each `a` divides at most `H/a+1` of these
`H` consecutive integers. Thus

$$H(d-1)\le\sum_{n=k}^{w-1}(\tau(n)-2)\le2\sum_{a=2}^{m}(H/a+1).$$

Since `w >= 4`, we have `m >= 2`. Keeping the term `a=2` separate gives

$$\sum_{a=2}^m\frac1a\le\frac12+\int_2^m\frac{dt}{t}=\frac12+\log(m/2).$$

Also `4(m-1) <= m^2 <= w` because `(m-2)^2 >= 0`. Hence

$$H(d-1)\le H(1+\log(w/4))+w/2.$$

### Strict margin

Strict convexity puts `-log(1-x)` below the chord joining its values at
0 and 1/2 for `0 < x < 1/2`. With `x=H/w` this gives

$$\log(w/k)<2(\log 2)H/w.$$

Multiply by `d-1` and apply the previous bound, using `H/w < 1/2` and
`1+log(w/4) > 0`.

$$(d-1)\log(w/k)<(\log 2)(2+\log(w/4)).$$

Since `e >= d+1` and `k > 1`,

$$2(F(w)-F(k))=(e-2)\log k-(d-2)\log w$$

$$\phantom{2(F(w)-F(k))}\ge\log w-(d-1)\log(w/k)$$

$$\phantom{2(F(w)-F(k))}>(1-\log 2)\log(w/4)\ge0.$$

If `w` is first in `I` the earlier comparison is vacuous. The later
comparison proves the other side in all cases. This completes the proof.

### Normalized comparison

For an earlier `k` the normalized quantity has a positive denominator.
Write

$$B(k,w)=\frac{(d-2)\log(w/k)}{(e-d)\log k}.$$

Rearranging the score difference gives

$$1-B(k,w)=\frac{2(F(w)-F(k))}{(e-d)\log k}>0.$$

This covers the entire range. Exponentiating the strict score margin gives
the following quantitative form for the multiplicative score.

$$\frac{Z(w)}{Z(k)}>(w/4)^{(1-\log 2)/2}.$$

This last bound is for earlier integers only. A later integer can have
the same divisor count as `w`.

## Supplementary comparisons for prime gaps

These independent comparisons explain the historical finite ranges. They
are not premises of the interval proof.

### Prime-Square Case

Suppose `w` is the square of a prime, say `w = r^2`.

The prime `r` cannot lie inside the interval between `p` and `q`, because there
is no prime strictly between two consecutive primes. Therefore `r <= p`.

Every earlier integer `k` in the interval satisfies `k > p`, hence `k > r`.
Since `w = r^2`, this gives

$$k>\sqrt{w}$$

If an earlier integer `k` had `tau(k) = 3`, then `k` would also be the square of
a prime. It would have the same divisor count as `w` and would occur before
`w`, contradicting the choice of `w` as the first integer with the minimum
divisor count. Therefore every earlier integer `k` has `tau(k) >= 4`, so

$$F(k)\le-\log k$$

and

$$F(w)=-\frac{1}{2}\log w$$

Because `k > sqrt(w)`, we have `log(k) > log(w) / 2`, and therefore
`F(k) < F(w)`.

So the prime-square case is closed.

### Witness Threshold Lemma

Assume now that `w` is not a prime square, so `d >= 4`.

By [CL-001 (Bertrand postulate)](#cl-001-bertrand-postulate-classical-import),
since `q` is the next prime after `p`, we have `q < 2p`. Therefore every
integer in the gap is less than `2p`, and every earlier integer `k` is greater
than `p`.

For an earlier integer with divisor count `e` and chosen integer divisor count
`d`, the comparison `F(k) < F(w)` is guaranteed by the stronger inequality

$$\left(e-2\right)\log p>\left(d-2\right)\log\left(2p\right)$$

This is equivalent to

$$p^{e-d}>2^{d-2}$$

Define

$$T(d,e)=2^{(d-2)/(e-d)}$$

If `p > T(d,e)`, then every earlier integer with divisor count `e` has
`F(k) < F(w)`.

For fixed `d`, `T(d,e)` decreases as `e` increases. Therefore the adjacent case
`e = d + 1` is the largest threshold for that fixed `d`. Once the adjacent
case is closed, every larger earlier divisor count for the same `d` is also
closed.

For fixed `e`, `T(d,e)` increases as `d` increases. Therefore the largest
threshold for that fixed `e` occurs at `d = e - 1`. Once that row is closed,
every smaller winner divisor count for the same `e` is also closed.

The Classification Lemma for these thresholds follows from the two
monotonicity statements. In particular, for even `e` the worst case
`d=e-1` is odd, so the candidate must be a square by divisor pairing.
This special observation is the Odd Adjacent Branch Lemma.

For `d=4` the largest threshold is 4. The sole smaller nonempty gap is
`(3,5)`, with no earlier competitor. This special case already gives the
score comparison for `d=4` regardless of its first position.

## Witness placement

For consecutive primes `p < q` with nonempty interior define

$$C(x)=\max\{64,\lceil (\log x)^2/2\rceil\}.$$

**Universal bounded compression is open.** The target is `w - p <= C(q)`.
A bound on the winner's position alone does not determine the next prime
or control the length of the suffix after the winner.

| Interior minimum | What is known | What remains to prove |
| --- | --- | --- |
| 3 | The first prime square wins. | Bound its distance from `p`. |
| 4 | The first product of two distinct primes or prime cube wins. | Bound its first occurrence by `C(q)`. |
| At least 5 | Neither of the previous two classes occurs. | Bound the first occurrence of the actual minimum by `C(q)`. |

The third case occurs even in the gap `(11,13)`, where the only interior
integer is 12 and has six divisors.

If the first four-divisor integer existed within 128 in every gap with
minimum 4, the second row would follow for `q >= exp(16)`, since then
`C(q) >= 128`. The other two rows would still require separate proofs.

## A counterexample to the fixed window

Take the following consecutive primes and interior integer.

$$p=3\cdot10^{24}+4527623,\qquad q=p+176,\qquad w=p+134.$$

$$w=3342299\cdot897585763571721143.$$

Both factors of `w` are distinct primes. The boundary primes have the same
integer square root. For each of the 133 earlier interior integers `n`,
the [arithmetic certificate](docs/proof-enhancements/scripts/verify_k128.py)
gives divisors `1 < a < b < sqrt(n)`. The six integers
`1, a, b, n/b, n/a, n` are distinct divisors. For each of the 41 later
interior integers, one divisor strictly between 1 and the square root
guarantees at least four divisors. The certificate checks all 175 interior
positions and proves primality of both boundary primes and both factors using
Lucas certificates with trial division at the leaves.

For each nonterminal primality check, the verifier proves the complete
factorization of `n-1` recursively. It checks that a supplied base has
power `n-1` congruent to 1 modulo `n`, while no power `(n-1)/s` does
for any prime `s` dividing `n-1`. The order of this base is therefore
`n-1`. All `n-1` nonzero residue classes are then units, forcing `n`
to be prime.

Thus the first four-divisor integer occurs at **134**. This disproves
the universal extension of the historical window. The conditional
comparison assuming early arrival still holds. Here `C(q) = 1589`.

## Finite Bounded-Compression Condition

### Finite Base Lemma

For `q < ceil(exp(16)) = 8,886,111` the exhaustive count is 595,339
nonempty gaps, comprising 53,258 twin gaps and 542,081 longer gaps.
The maximum offset is 60 overall and 30 among gaps with minimum 4.
The historical count of 542,081 excludes the twin gaps, each of which has
offset 1. This proves the finite inequality `w - p <= 60 <= C(q)`.

## Residual K=128 First-d4 Branch-Elimination Lemma

For the three candidate divisor counts below, consider only candidates
whose preceding prime lies in the stated range. A four-divisor integer
anywhere in the gap excludes a candidate with more divisors. The first
such integer can come **after** the candidate. In the other cases we
check the actual leftmost minimum directly.

Let `D` be the candidate divisor count and `e=D+1` the adjacent
comparison count. Each range has the same strict lower limit
`p > 5,000,000,000`. The column headed “By 128” counts gaps of minimum
4 whose first such integer occurs by position 128, once per candidate.

| `e` | `D` | Upper limit on `p` | Candidates | By 128 | Other |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 36 | 35 | `2^33` | 5 | 5 | 0 |
| 40 | 39 | `2^37` | 655 | 623 | 32 |
| 56 | 55 | `2^53` | 439 | 412 | 27 |

Among the cases counted in “By 128” the positions are as follows.

| `D` | Largest first position | First four-divisor integer after candidate |
| ---: | ---: | ---: |
| 35 | 12 | 0 |
| 39 | 38 | 109 |
| 55 | 36 | 80 |

For each candidate count `D`, the only possible exponent patterns follow
from the divisor product formula, since `D` is a product of two distinct
primes. Bertrand bounds each candidate by `2p <= 2^(D-1)`. Enumeration of
these patterns followed by exact gap checks excludes all 1,099 candidates,
including the 59 other cases. A window of 38 gives the same eliminations
on these three ranges. No global arrival bound follows.

## Prime-Square Proximity Theorem

**Open conjecture.** For `w = r^2` the first interior prime square, the
proposed stronger inequality is `r^2 - p <= C(r^2)`. Since `r^2 < q`,
monotonicity gives `C(r^2) <= C(q)`. A proof using only the larger
cutoff would establish the square case of bounded compression without
establishing the stronger inequality.

For `r=2` the gap is `(3,5)` and the inequality holds. For odd prime
`r` with `p < r^2 < q`, let `s` be the preceding prime of `r`. Then
`r^2` is the first prime square in the gap exactly when `s^2 < p`.
For a chosen cutoff `C`, assume `r^2 - p > C` and put `M = floor(C/2)`.
Every row `x_m = r^2 - 2m` for `1 <= m <= M` lies strictly inside the gap.
Write its least prime factor as `ell = r-h` and its cofactor as `r+h+d`.
Then `2m = h^2 + d(h-r)`, with `d` here denoting the cofactor adjustment.
A rough row has `ell > M`.

<!-- BEGIN S1-SUBLEMMA-4C2 -->
### Why the square counting argument remains open

**Small factors (4c.1).** A prime factor larger than `M` cannot divide two rows.
Indeed an odd prime dividing two rows also divides the difference of their
indices, whose absolute value is less than `M`. This reasoning does not apply
to the small factors. For example, whenever `r > 3` is prime, every index
`m = 2 mod 3` gives a multiple of 3. The proposed cap on the number `T` of
rows with least factor at most `M` was `pi(M) + floor(sqrt(M/2))`.
The December 18 residue count gives the opposite inequality under full
activation. For clarity, let `pi(M)` count primes at most `M`.

For `r > 7`, divisibility by 3, 5 or 7 picks out the union of `m=2 mod 3`,
`m=a mod 5` and `m=b mod 7`, with `a` in `{2,3}` and `b` in `{1,2,4}`.
The union has 57 hits per 105 rows. For its first `j` rows write `N(j)`
for the hits. Checking `0 <= j < 105` in the six cases gives maxima of
`19j - 35N(j)` equal to `51,56,31,30,35,45` in lexicographic order.
Thus `T >= 19M/35 - 8/5`. The violation hypothesis forces `r > 7`
since the proposed cutoff is at least 64.

Counting residues coprime to 30 gives `pi(M) <= 4M/15 + 3`. Indeed, let
`A(j)` count those residues from 1 to `j`. There are eight per period,
and `15A(j)-4j <= 14` for `0 <= j < 30`. The primes 2, 3 and 5 are
missing from this count, while 1 is included. For `M >= 32`,
`sqrt(M/2) <= M/8`, so the excess over the proposed cap is at least
`127M/840 - 23/5 >= 5/21 > 0`. A derivation of the cap from additional
global hypotheses would already exclude full activation.

**Nonsymmetric rows (4c.2b).** In `2m = h^2 + d(h-r)`, the coefficient
`h-r` is negative. Setting `d=1` cannot give a lower bound for `m` when
`d >= 1`. The local example `83^2 - 2 = 71 * 97` has `M=32`, `h=12`,
`d=2` and `m=1`. The least factor exceeds 32, yet `m <= floor(sqrt(83)/2)`.
The enclosing gap is `(6883,6899)` and the square offset is only 6. This
refutes the local exclusion while satisfying both proposed square cutoffs.

**Conclusion (4c.3).** Neither the asserted lower bound on required rough
rows nor zero capacity for those rows follows. A finite sweep of prime
roots cannot supply the missing implication. Prime-Square Proximity remains open.
<!-- END S1-SUBLEMMA-4C2 -->

The [December 18 audit](docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-18.md)
records the residue proof, the local example and the distinction between
a failed argument and a counterexample to the conjecture.

## Modular zero lemma on remainder vector M_v1

**Lemma.** On the fixed list of moduli `2, 3, 5, 7, 30, 210, 2310`,
four or more zero remainders occur exactly when 30 divides the witness.

If 30 divides the witness, the remainders at 2, 3, 5 and 30 all vanish.
Conversely, if 30 fails to divide it, neither 210 nor 2310 can divide it.
Four zeros would then require divisibility by all of 2, 3, 5 and 7, which
forces divisibility by 30. This is a contradiction.

This lemma is a modular fact on a fixed remainder vector. It gives no conclusion about gap length.

## Audit Tables

Run the independent checker from the repository root. The first command
uses only Python's standard library. The residual enumeration uses SymPy.

```sh
python3 docs/proof-enhancements/scripts/verify_k128.py
python3 docs/proof-enhancements/scripts/verify_k128.py --base --residual
```

### Certified Finite Bases

The [historical certificate files](docs/proof-enhancements/certificates/)
preserve the reported counts. The emitter writes metadata from stored
counts. It does not replay the enumerations. The two commands above replay
the fixed-window example and the two finite placement checks. The
[residual metadata discrepancy](docs/proof-enhancements/README.md#historical-certificate-integrity)
does not enter either replay.

The historical earlier score scans below count gaps with earlier
comparisons possible, excluding twin gaps. The interval theorem needs
none of these rows. The [first scan](docs/proof-enhancements/README.md#earlier-comparison-scan)
is independently reproducible.

| Left-prime range | Prime gaps checked | Earlier integers checked | Failures |
|---:|---:|---:|---:|
| `2 <= p < 20,000,001` | `1,163,198` | `3,349,874` | `0` |
| `20,000,001 <= p < 100,000,001` | `4,157,943` | `13,321,098` | `0` |
| `100,000,001 <= p < 1,000,000,001` | `42,101,885` | `149,214,917` | `0` |
| `1,000,000,001 <= p < 5,000,000,001` | `172,913,029` | `660,287,089` | `0` |
| Total | `220,336,055` | `826,172,978` | `0` |

The separate historical stress sample near `10^12` reports 137,771 gaps,
649,769 earlier comparisons and zero failures. See the
[certificate inventory](lean-4/SORRY_AXIOM_INVENTORY.md) for identifiers
and hashes and the [audit notes](docs/proof-enhancements/README.md) for
the scope of each check.

## Theorem Stack Summary

The next-prime rule, interval maximizer and fixed-vector lemma are proved.
The [dependency map](docs/proof-enhancements/proof-spine.md) separates the
proofs from the finite computations, the false fixed window and the open
placement questions. The Lean results take explicit hypotheses for the
earlier comparison and both placement bounds. See the
[formalization status](docs/proof-enhancements/lean-readiness.md).

## Imported Classical Lemmas

### CL-001: Bertrand postulate (`classical-import`)

**Statement.** If `p` and `q` are primes with `p < q` and no prime strictly
between `p` and `q`, then `q < 2p`.

**Integer form used in the proof.** For every integer `k > 1` there is
a prime strictly between `k` and `2k`. Indeed, let `p` be the greatest
prime at most `k`. Its successor `q` satisfies `k < q < 2p <= 2k`.

### CL-002: Divisor-pair bound (`classical-import`)

**Statement.** For every integer `n ≥ 1`, `τ(n) ≤ 2⌊√n⌋ ≤ 2√n`.

**Proof sketch (divisor pairs).** Positive divisors of `n` pair as `(d, n/d)`
with `d ≤ n/d`, hence `d ≤ √n`. Each pair contributes at most two divisors,
so `τ(n) ≤ 2⌊√n⌋`.

### CL-003: Prime-square divisor count (`classical-import`)

**Statement.** If `r` is prime and `r > 1`, then `τ(r²) = 3`.

**Proof sketch.** The positive divisors of `r²` are exactly `1`, `r`, and `r²`.

## Document Status

`PROOF.md` is the single live proof reference for the direct deterministic
next-prime theorem and the prime-gap maximizer theorem. The theorems above are universal.
Their hypotheses are given in the statements. On 2026-12-19 the interval
argument removed the earlier finite premise. The 2026-07-05 claim of
Prime-Square Proximity and universal bounded compression is withdrawn
pending proofs of the placement bounds. The fixed-window example does
not disprove either growing bound.
