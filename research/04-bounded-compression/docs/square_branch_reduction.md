# Square Branch Reduction

Universal bounded compression and Prime-Square Proximity remain open.
[PROOF.md](../../../PROOF.md#witness-placement) separates the maximizer
theorem from the proposed bounds on the winner's position. The
[counterexample at position 134](../../../PROOF.md#a-counterexample-to-the-fixed-window)
rules out a universal `K=128` for minimum 4 and satisfies `C(q)=1589`.

## PGS Object

Let `p < q` be consecutive primes with nonempty interior

```text
I = {p + 1, ..., q - 1}.
```

Let

```text
w = min{n in I : tau(n) = min_{m in I} tau(m)}.
```

The square branch is the case

```text
tau(w) = 3.
```

Since the composite integers with divisor count `3` are exactly prime squares,
there is a prime `r` such that

```text
w = r^2.
```

Because `w` is the leftmost interior minimum, `r^2` is the first prime square
inside the gap after `p`.

## Exact Reduction (Historical Framing)

The dynamic cutoff target on the square branch is exactly

```text
r^2 - p <= C(q),
```

where

```text
C(q) = max(64, ceil(0.5 * log(q)^2)).
```

Since `r^2 < q`, it is enough to prove the slightly stronger bound

```text
r^2 - p <= max(64, ceil(0.5 * log(r^2)^2)).
```

The implication runs from `C(r^2)` to `C(q)`. The reverse requires
additional information because the two ceilings can differ.

## Why GWR Alone Does Not Prove This

The Interior Maximizer Theorem identifies the selected witness after the full
gap interior is specified. In the square branch, it says that the first
interior prime square is the selected witness because divisor count `3` is
lower than every other composite divisor count.

That theorem does not bound the distance from `p` to the first interior prime
square. A later divisor-count-`4` integer cannot undercut a prime square. An
earlier divisor-count-`4` integer also cannot undercut it. The square branch
requires a separate argument.

## Audit Corroboration

Falsification sweeps provide audit corroboration, not proof boundaries. The
retained square-branch search through prime roots `<= 100,000,000` found no
dynamic-cutoff counterexample. Its sharp row is:

```text
r = 82,357,433
r^2 = 6,782,746,770,349,489
p = 6,782,746,770,348,949
r^2 - p = 540
C(p) = 665
utilization = 0.8120300751879699
```

The reported segment from 300 million to 400 million prime-root bounds
tested 5,084,001 roots and found no counterexample.

## Missing step

A small prime may divide several active rows. In the nonsymmetric
factorization, increasing the cofactor adjustment decreases the row index
for fixed `h`. The [audit](../../../docs/proof-enhancements/psp-closure/README.md)
explains both failures. See the [acceptance criteria](square_branch_blocker_acceptance.md).
