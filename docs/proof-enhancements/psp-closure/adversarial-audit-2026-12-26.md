# PGS adversarial research: December 26, 2026

Status: research proof support, not canonical theorem promotion.

Take a prime root and walk backward from its square in even steps. Factor each
row and ask how far the nearest proper divisor sits from the root. The December
25 note said those divisors either hug the root or sit far away, with an empty
region between. Today we measured where the near edge of that empty region
actually falls, and we found that most of the region is explained by one line of
algebra rather than by the density argument.

A cross model audit supplied the one line. It gives an unconditional floor on
every root, and that floor is the stronger statement everywhere below roots near
`8.1e6`. The December 25 band is therefore testable only above that crossover.
Measured above it on sixty prime roots, the band carries the right exponent: the
scale of the empty region tracks `r / (ln r)^c` with `c` between 2.5 and 3.0 and
a constant near 29, flat across four decades.

Neither Prime-Square Proximity (PSP) nor universal bounded compression (UBC) is
closed. Nothing here changes `PROOF.md`.

## 1. Source and scope

Pinned source: [ca63e98384cfeb820158845f76efa895a7e2ce5c](https://github.com/zfifteen/prime-gap-structure/commit/ca63e98384cfeb820158845f76efa895a7e2ce5c),
the December 25 research commit. Current main matched this source when work
started.

Read at this source: `AGENTS.md`, `PROOF.md`, `README.md`,
[`STATUS_TIERS.md`](../../STATUS_TIERS.md), the eight prior notes
`adversarial-audit-2026-12-18.md` through `-12-25.md`,
[`s1-sublemma-4c2.md`](s1-sublemma-4c2.md), and the
[research change log](../../../research/00-index/continuity/RESEARCH_CHANGELOG.md).

**Classical method role.** Factorization and primality calls in today's script
run in the downstream audit role only, at explicit user request for this
comparison. They generate no primes, choose no endpoint, and carry no PGS
inference. They are confined to the audit script and stay separate from
generator and inference paths.

**Theorem state, unchanged.** The direct deterministic next-prime theorem and
the interval GWR maximizer theorem are universal under their stated hypotheses.
Today's work touches neither. The divisor band is research tier under the
December 25 status table.

## 2. The elementary floor and the crossover

From the exact identity for a divisor pair `(r - h)(r + h + d) = r^2 - 2m`:

    h^2 = d(r - h) + 2m.

Three cases follow with no hypothesis of any kind.

- `d = 0`, the symmetric pair: `h = sqrt(2m) <= sqrt(2K)`.
- `d >= 1` and `h <= r / 2`: `h^2 >= (r - h) >= r / 2`, so **`h >= sqrt(r / 2)`
  for every root**.
- `d <= -1`: `h^2 + |d|(r - h) = 2m <= 2K`, forcing `r - h <= 2K`.

The middle case is the one that matters. It is unconditional, it needs no
character sum, no prime number theorem and no density hypothesis, and it was
contributed by Gemini during today's cross model audit. We checked it against
every nonsymmetric divisor of every row for `r` in `{6563, 16453, 16631,
100003}` and found zero violations.

Comparing the two available bounds:

| r | `sqrt(r / 2)` | `r / (ln r)^3` | stronger |
| ---: | ---: | ---: | --- |
| 1009 | 22 | 3 | elementary |
| 16453 | 91 | 18 | elementary |
| 100003 | 224 | 66 | elementary |
| `1e6` | 707 | 379 | elementary |
| `1e7` | 2236 | 2388 | December 25 band |
| `1e9` | 22361 | 112364 | December 25 band |
| `1e12` | 707107 | 47403368 | December 25 band |

**The bounds cross at `r` near `8.1e6`.** Below it the December 25 band
contributes nothing, because one line of algebra already gives more. Any
measurement of the band at a root below the crossover measures the elementary
floor instead. This is the cleanest statement we have of what the density
argument actually buys: the push from `sqrt(r)` up to `r / (ln r)^(3 + delta)`,
and only above eight million.

## 3. Measured scale of the band above the crossover

Regime: prime roots in the decades `1e7`, `1e8`, `1e9` and `1e10`, fifteen
consecutive roots from each decade, sixty roots in all, row magnitudes to
`1e20`. Measured result on exactly that regime. No program level evidence
surface language applies and none is used.

Reading the ratio `h (ln r)^3 / r` for the smallest nonsymmetric `h` per root:

- Fifty eight of sixty roots give a ratio above 1.
- Two roots give 0.83, both in the `1e10` decade.
- Smallest ratio measured: 0.83 at `r = 10000000033`.

**Neither low root is a counterexample.** The December 25 statement carries an
unspecified implied constant and permits a density zero exceptional set, and its
exponent is `3 + delta` rather than 3. A ratio of 0.83 sits inside all three
allowances. The script reports the ratio and labels no root a counterexample.

### Shape fit

If the empty region scales as `r / (ln r)^c`, then `median(h / r) * (ln r)^c` is
flat across decades, and the flattest exponent is the measured scale.

| exponent | drift `1e7` to `1e10` | `1e7` | `1e8` | `1e9` | `1e10` |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2.0 | -22% | 1.62 | 1.69 | 1.43 | 1.25 |
| 2.5 | -7% | 6.49 | 7.27 | 6.51 | 6.02 |
| 3.0 | +11% | 26.07 | 31.20 | 29.64 | 28.90 |
| 3.5 | +32% | 104.66 | 133.91 | 134.95 | 138.66 |
| 4.0 | +58% | 420.17 | 574.72 | 614.32 | 665.37 |

Exponents 2.0 and 4.0 drift by more than 20% in opposite directions. The
measured scale sits between 2.5 and 3.0, with a constant near 29 at exponent
3.0.

**What this settles.** The December 25 exponent is close to the measured one.
Before today the live question was whether the character sums capture the
mechanism or merely bound a shadow of it. A bound that threw away the structure
would drift against the data across four decades. This one tracks it with a
stable constant. The derivation is reaching the phenomenon.

**What this leaves open.** The exponent between 2.5 and 3.0. The constant, which
sixty roots probe and do not determine. Every root outside the four sampled
decades. Whether the two low roots at `1e10` are the start of an exceptional
family or ordinary tail behavior.

### A coincidence worth recording

The two low roots, `10000000019` and `10000000033`, report the identical
smallest offset `h = 678210`, at different rows (`m = 443` and `m = 121`) and
through different divisors (`9999321809` and `9999321823`). We checked this for
a script fault and found none: each divisor divides its row exactly. The roots
differ by 14 and the divisors differ by 14. For a fixed pair `(h, d)` the
identity fixes `2m = h^2 - d(r - h)`, so a shared offset across nearby roots is
a structural consequence rather than an accident, and here `d` is near 46 in
both. Whether popular offsets of this kind concentrate the low tail is an open
question and a cheap one to probe.

## 4. Prior art, corrected

Today's cross model exchange corrected the comparison recorded on December 25.

- **Chan and Letendre do not serve as the baseline.** Tsz Ho Chan, *Perfect
  squares have at most five divisors close to its square root*
  ([arXiv:1303.2069](https://arxiv.org/pdf/1303.2069)), answering an
  Erdos and Rosenfeld question, and Patrick Letendre, *Divisors of an Integer in
  a Short Interval* ([arXiv:2503.12146](https://arxiv.org/html/2503.12146)),
  bound the *count* of divisors of one integer within about `n^(1/4)` of its
  square root. For `n` near `r^2` that is `h` near `sqrt(r)`, strictly inside
  the band, so the wider statement does not follow from them by a union bound.
  Section 2 shows that window is cleared unconditionally for this family, which
  makes their content vacuous here.
- **Ford is an imperfect baseline too.** Kevin Ford, *The distribution of
  integers with a divisor in a given interval*, Annals of Mathematics 168 (2008),
  367 to 433 ([PDF](https://ford126.web.illinois.edu/wwwpapers/hxyz.pdf)), counts
  integers `n <= x` with a divisor in an interval. The rows here form a sparse
  family `r^2 - 2m` for `m <= O(ln^2 r)`, indexed by a prime root, of density
  zero in the integers. Interval divisor results over all integers do not
  transfer to a polynomial family without separate work.
- **The baseline is the method itself.** A direct first moment congruence count
  over the family is what Lemma A is. The open question is the exponent, not
  whether the statement is known, and Section 3 is the first measurement of it.

## 5. December 24 comparison, resolved on December 26

**Later correction.** The [row moment addendum](square-row-moments-2026-12-26.md)
reproduced the original code and its output hash. The December 24 comparison
selects the 21 rows with no prime divisor at most 94 from each full window.
Both selected products have 589 bits, 35 exponent ones and 19 components
larger than the root. Both scopes tested below missed that selection. The
collision stands for the stated summary. We retain the earlier attempt below
to make the discrepancy traceable.

### Original audit question

The roots `16453` and `16631` reproduce on their headline half: dynamic cutoff
189 for both, preceding primes at offsets 50 and 30. Confirmed.

The invariant half did not reproduce under the natural reading. Over all 94
rows:

| r | total prime power multiplicity | components with base above the root |
| ---: | ---: | ---: |
| 16453 | 282 | 72 |
| 16631 | 296 | 65 |

Both quantities differ, where the December 24 note records a match on aggregate
exponent pattern, component counts above the square root and total bit budget.
Either that note uses definitions other than these, with the rough part only,
the activated prefix only, or `sqrt(row)` rather than `r` as plausible
candidates, or the claim is narrower than its wording.

This matters because the collision is the strongest argument on record that
aggregate block data cannot determine the endpoint.

### Reconciliation attempt, later the same day

We tried to find a reading under which the two roots agree. Seven quantities
were computed under two scopings, the full block of 94 rows and the activated
prefix alone:

| quantity | all 94 rows | activated prefix |
| --- | --- | --- |
| rows | 94 vs 94 | 24 vs 14 |
| total prime power multiplicity | 282 vs 296 | 71 vs 51 |
| components above the root | 72 vs 65 | 18 vs 8 |
| components above the row square root | 72 vs 65 | 18 vs 8 |
| total bit budget | 2772 vs 2788 | 707 vs 416 |
| components above M | 139 vs 145 | 37 vs 22 |
| distinct exponent patterns | 12 vs 14 | 6 vs 7 |

**No reading agrees.** The only quantities that match are the dynamic cutoff
189 and the row count 94, and every prime root in the sixteen thousands shares
those, since `C` depends only on `ln(r^2)`. Two nearby roots agreeing on them
says nothing. The activated prefixes differ in size outright, 24 rows against
14, which follows from the offsets 50 and 30 and rules out that scoping
directly.

**Status: the claim appears overstated rather than merely underspecified.**
Fourteen readings were tried and none reconciles the pair. The December 24 note
may use a definition outside this set, so the item stays open rather than
invalidated, but any argument leaning on the collision should be treated as
unsupported until a definition is produced under which the two blocks agree on
something that nearby roots do not share by construction.

## 6. Protocol and reproducibility

Two models worked this session: Claude read the source and ran the measurements,
Gemini audited the resulting assessment and supplied the elementary floor of
Section 2 along with the prior art correction of Section 4. The disagreement
protocol applied once. Claude recorded the band as likely lossy; the measurement
of Section 3 contradicted that and the record now follows the measurement.
Claude also recorded Chan and Letendre as the union bound baseline; Gemini's
scale argument was correct and that comparison is withdrawn. One disagreement
stands unresolved: whether Ford's regime serves as the baseline, where Gemini
says yes and Claude says the sparse family blocks the transfer. Section 4 states
both positions.

This is targeted cross model review, not human peer review and not formal
machine verification. No Lean build ran, no generator regime ran, and no full
finite base or residual enumeration was repeated.

Run from the repository root. Requires SymPy, as used by the residual
enumeration named in `PROOF.md`.

```sh
python3 docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_26.py
python3 docs/proof-enhancements/scripts/verify_k128.py
```

The measurement script compiled and produced byte identical stdout on two
consecutive runs.

SHA-256 script: `e21f9a9498c45e9252f8e4c0f6f1f8f0f499d88d885f8927d8c9a724e453f066`.

SHA-256 stdout: `2c530ec554e8460016b378554e5e848930007e0ef688f590598bd6d26979af80`.

The K128 certificate was replayed today and also re-checked independently with a
different primality method, confirming both endpoints, both factors of the
witness, and the divisor counts across all 175 interior positions. The first
four-divisor offset of 134 stands.

## 7. Next direction

Section 5 is now settled for the December 24 selection. The next question is
whether a bound on the positional sums can be obtained without supplying
the component data for each row.

On the band, the measurement makes one target concrete: sharpen the exponent
from the sampled interval `[2.5, 3.0]` toward a stated value with error bars,
using more roots per decade and decades past `1e10`, and probe whether popular
offsets concentrate the low tail. A proof at the measured exponent would be
worth more than a weaker proof at exponent 4.

The near root geometry is now largely accounted for: unconditional below the
crossover, measured above it. The real obstruction for PSP remains the
collective occupancy of far from root rough components under the full activation
gate, with the exceptional roots and all nonsquare UBC cases needing separate
treatment.

The first unsupported inference is unchanged in kind: a uniform contradiction to
full activated prefix occupancy. Report unresolved rather than treat a measured
exponent as a proved one.
