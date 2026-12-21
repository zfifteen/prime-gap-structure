# Prefix Attainment Theorem Target

Proof status: proof target

Universal bounded compression and Prime-Square Proximity remain open.
[PROOF.md](../../../PROOF.md#witness-placement) separates the maximizer
theorem from the proposed bounds on the winner's position. The
[counterexample at position 134](../../../PROOF.md#a-counterexample-to-the-fixed-window)
rules out a universal `K=128` for minimum 4 and satisfies `C(q)=1589`.

## Theorem Target

Let `p < q` be consecutive primes with nonempty interior

```text
I = {p + 1, ..., q - 1}.
```

Let

```text
d_I = min_{n in I} tau(n)
```

and

```text
w = min{n in I : tau(n) = d_I}.
```

The bounded compression theorem reduces to the prefix-attainment statement:

```text
w - p <= max(64, ceil(0.5 * log(q)^2)).
```

Equivalently, the prefix

```text
P_C = {p + 1, ..., min(q - 1, p + C(q))}
```

must already contain the first occurrence of the global interior minimum
divisor count.

## Non-Circular Branch Decomposition

### Branch 1: `d_I = 3`

The selected witness is the first interior prime square.

Required lemma:

```text
If d_I = 3 and w = r^2, then r^2 - p <= C(q).
```

This is the square-offset envelope theorem target.

### Branch 2: `d_I = 4`

The selected witness is the first interior integer with divisor count `4`.

Required lemma:

```text
If d_I = 4, then the smallest n in I with tau(n) = 4 satisfies n - p <= C(q).
```

A four-divisor integer is either the product of two distinct primes or
a prime cube. The [three finite checks](../../../PROOF.md#residual-k128-first-d4-branch-elimination-lemma)
exclude specific larger divisor counts whenever a four-divisor integer
occurs anywhere in the gap. Its order relative to the candidate is immaterial.

If all gaps of minimum 4 had such an integer by position 128, this branch
would follow for `q >= exp(16)`. That sufficient condition is false.
The growing cutoff could still hold. For `q < exp(16)` the exhaustive
maximum in this branch is 30.

### Branch 3: `d_I >= 5`

The selected witness is the first occurrence of a higher divisor-count minimum.

Required lemma:

```text
If d_I >= 5, then the first occurrence of d_I in I satisfies w - p <= C(q).
```

A stronger sufficient statement would be that the whole gap interior is already
inside the cutoff in this branch.

A statement conditional on the presence of a four-divisor integer says
nothing about this case. The residual enumerations exclude specific
candidates over their finite ranges only.

## Invalidated Or Insufficient Routes

The Interior Maximizer Theorem is not a prefix-attainment theorem. It proves
that the leftmost global divisor-count minimum is the unique maximizer after
the full interval is specified. It does not bound where that minimum first
appears.

The expression

```text
Z = ((w - p) * B) / C(q)
```

is not currently a proved PGS invariant. Without a theorem defining `B` and
proving `Z < 1`, it is a heuristic diagnostic or theorem candidate only.

The literal d=4 fallback

```text
If no square undercutter appears before the first d=4 carrier, then the first
d=4 carrier is selected.
```

is false. The first recorded failure is `q = 113`: the first `d=4` carrier is
`115`, but the exact selected witness is the later prime square `121 = 11^2`.

The corrected d=4 branch cannot argue that a late first `d=4` carrier forces a
smaller prefix divisor count. If the first `d=4` carrier is after the cutoff,
the prefix simply has divisor counts at least `5`; that is the bad case to
exclude.

## Current assessment

A proof needs all three branches. The square branch alone cannot settle
the other two. See the [current audit](current_completion_audit.md).
