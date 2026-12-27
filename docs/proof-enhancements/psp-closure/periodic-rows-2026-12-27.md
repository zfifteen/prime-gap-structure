# What two low bits can tell us about a square window

**December 27, 2026. Finite experiment and conditional counting argument.**

In the window below 424171123², the signed weights of the retained rows
with indices divisible by three add up to 2. Within that group, the total
for indices divisible by six has remainder 3 modulo 4. Those two facts
alone force a prime somewhere in the larger group.

This is a test of supplied information. The replay reads the weights to
obtain both facts. Finding a cheaper way to establish them remains open.

[Starting commit](https://github.com/zfifteen/prime-gap-structure/commit/8959e6c5ca0e017009f95b19ee445c15ceda97e8) · [Row definitions and earlier experiment](square-row-moments-2026-12-26.md) · [Python replay](scripts/pgs_periodic_rows.py) · [Canonical proof](../../../PROOF.md)

## The two-bit test

For an odd prime root `r`, use `K = floor(max(64, ceil(2 ln² r))/2) < r`.
Row `m` represents `x_m = r² - 2m` for `1 <= m <= K`. Keep rows whose
prime divisors all exceed K and remove proper perfect powers. For a
retained row let `h` count its maximal prime-power components, one per
prime base, and `b` count those components above r. Set `s_m = h+b-3`
on retained rows and zero elsewhere.

As shown in the earlier note, all prime rows survive and have weight
−1. Retained composites have nonnegative integer weight. Indeed, a
remaining singleton must be prime. A row with two components needs one
above r because both components are odd, neither can equal r, and the
row exceeds `(r-1)²`. Three or more components already suffice.

Write `C(q,a)` for the sum of weights at indices with remainder a modulo q.
In the record window `K=395` and 65 rows remain. The following sums list
classes in order starting at remainder zero.

| Period | Signed totals |
| ---: | --- |
| 2 | 4, 5 |
| 3 | 2, 7, 0 |
| 6 | −1, 2, 0, 3, 5, 0 |

The multiples of 3 split into classes 0 and 3 modulo 6. Put
`c = C(3,0)` and `z = C(6,0)`. Their two totals are z and c−z.
If every row were composite, both totals would be nonnegative.
Even the weaker input `c <= 2` would force z to be 0, 1 or 2.
But `z mod 4 = 3`. This contradiction uses only the bound and two low
bits. It needs neither the mask nor any power moments once those inputs
are supplied.

The residue alone cannot say which half contains a prime. At c=2 both
`z = -1` and `z = 3` give the same residue and put the negative total
in opposite halves. Knowing the exact value −1 resolves that ambiguity.

**General split bound.** Suppose c is a nonnegative integer and the
first part has residue d modulo M, with `0 <= d < M`. The number of
primes in the parent group is at least

    max(0, min(d-c, M-d)).

Either the first part totals at least d, forcing the second part to total
at most c−d, or the first totals at most d−M. Each unit of deficit needs
a distinct prime. At least one of the totals d and d−M attains the
minimum deficit in the unrestricted integer model. Actual row constraints
can be stronger.

## Comparing the same measurements

The [December 26 experiment](square-row-moments-2026-12-26.md) allows any
nine units on the 65 retained positions, including repetitions. With
`D_j = sum s_m m^j`, the first three readings are 9, 1447 and 325357.
Every all-composite window consistent with those readings would supply
one such allocation. A surviving allocation need not occur in arithmetic.

| Cumulative information supplied | Nonnegative integer allocations left |
| --- | ---: |
| Mask and moments of degrees 0, 1, 2 | 3,195 |
| Also all totals for period 2 | 2,900 |
| Also period 3 | 908 |
| Also period 4 | 382 |
| Also period 5 | 157 |
| Also the lowest bit of C(6,0) | 68 |
| Also the second lowest bit of C(6,0) | 0 |

Among the 157, the possible values of C(6,0) are 0, 1 and 2 with counts
73, 68 and 16. The actual reading is odd. Its next bit removes all 68
survivors. This compares successive low bits of this particular sum.
A sign test on its exact value would also suffice. The period was chosen
after inspecting this example. Selection, supplying the parent bound,
and obtaining the residue all have a cost.

## Counting and locating primes

Let T count prime rows, `D = sum s_m` and `E = sum s_m²`. For every q,

    L(q) = sum over a of max(0, -C(q,a))
    L(q) <= T <= A = (E-D)/2.

Each class requires at least its deficit in prime rows. The upper bound
follows because `s(s-1)/2` is 1 on a prime and nonnegative elsewhere.
Refining a partition cannot reduce the lower bound, so `L(q) <= L(kq)`
for positive integers k. Comparing unrelated periods need not give an
increase.

| Root | K | L(1) | L(6) | L(9) | L(12) | Reference T | A |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 107 | 32 | 7 | 7 | 7 | 7 | 7 | 7 |
| 109 | 32 | 7 | 7 | 7 | 7 | 7 | 7 |
| 16453 | 94 | 9 | 9 | 9 | 9 | 9 | 9 |
| 16631 | 94 | 9 | 9 | 9 | 9 | 10 | 10 |
| 424171123 | 395 | 0 | 1 | 2 | 3 | 3 | 3 |
| 1000006981 | 429 | 6 | 10 | 8 | 10 | 18 | 18 |
| 1000000087 | 429 | 8 | 10 | 12 | 13 | 20 | 21 |

At the record root, `E=15` and `D=9`. Period 12 gives −1 in classes
6, 7 and 9 and nonnegative totals elsewhere. Since `L(12)=A=3`, each
negative class has one prime and no positive contribution. All other
classes contain no primes. The three additional signed first moments
`sum m s_m` in those classes are −378, −379 and −369. Negating, sorting
and doubling recovers the known offsets **738, 756 and 758**.

Period 12 misses primes in three controls, including both windows near
`10^18`. At root 1000000087, row 229 has weight 2, making the upper bound
strict as well. The two-bit existence test by itself gives no count or
position beyond its lower bound.

## Why logarithmic shifts led to this test

The shifted measurements in [Synthetic arithmetic cohomology I](https://github.com/openai/math/tree/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026)
and the logarithmic time coordinate in [part IV](https://github.com/openai/math/tree/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026)
motivated the experiment. The arguments here use finite sums and elementary
algebra. They require no result about L-functions.

Put `B=r²`. Moving from m to `log(B-2m)` makes all positive pairwise
distances distinct. For `i<j` and `u<v`, equal distances give equal ratios.
Cross multiplication yields

    B(i+v-j-u) = 2(iv-ju).

Since B is odd, B divides iv−ju. Its absolute value is less than B since
`K<r`. Thus both differences vanish. The pairs (i,v) and (j,u) have the
same sum and product. The ordering forces i=u and j=v.

On the 65 retained rows, 364 ordinary distances become 2,080 distinct
logarithmic distances. On all 395 rows the counts are 394 and 77,815.
Exact rational ratios distinguish them, but the closest log distances
on the mask differ by only about `1.11e-33`. Distinctness alone offers
no practical speedup.

A coarser measurement avoids resolving individual distances. Set
`y_m = -(B/2) log(1-2m/B)` and average the following expression over
`j = 0,...,q-1`.

    sum over m of s_m cos(2 pi j (y_m-a)/q)

Replacing y_m with m gives C(q,a) by the finite geometric series.
The logarithm series gives `0 <= y_m-m <= K²/(B-2K)`. Cosine changes
by at most the change in its argument, and `sum |s_m| <= E` for integer
weights. Averaging the frequencies bounds the change in real arithmetic by

    pi (q-1) E K² / (q (B-2K)).

For the record and q equal to 6, 9 or 12 the bound is below `3.75e-11`.
The replay checks the rounded projections against exact sums. The bound
covers the coordinate change only. Floating-point roundoff is separate.

## Reproduce and challenge the result

From the repository root with Python 3.10 or later, run

```sh
python3 docs/proof-enhancements/psp-closure/scripts/pgs_periodic_rows.py
```

The default uses the standard library and supplied weights. It checks
all periods through K on seven windows, 93,750 grouped cases from six
weights in {-1, 0, 1, 2, 3} and six periods, and 9,504 split cases.
To rebuild the seven inputs independently with SymPy and compare them
with the fixtures, run

```sh
python3 docs/proof-enhancements/psp-closure/scripts/pgs_periodic_rows.py --audit
```

**Open question.** Can we establish a small upper bound on a parent
total and a conflicting residue for a subgroup without reading all the
weights? A useful follow-up would fix the period and bit width before
testing fresh windows and charge for all inputs. Prime-Square Proximity
and universal bounded compression remain open. No canonical proof or
Lean statement changes here.
