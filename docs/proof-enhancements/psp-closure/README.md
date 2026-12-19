# Square-branch audit

Proof status: non-authoritative research note

Universal bounded compression and Prime-Square Proximity remain open.
See the [current statement](../../../PROOF.md#prime-square-proximity-theorem),
[original argument](https://github.com/zfifteen/prime-gap-structure/blob/ba9f1a5a925129312a7ab33241d4cea764115f4c/PROOF.md#L590),
[December 18 audit](adversarial-audit-2026-12-18.md) and
[discussion](https://github.com/zfifteen/prime-gap-structure/discussions/23).

## The attempted contradiction

Suppose the first prime square `r^2` in a gap is more than `C` positions
from `p`. Put `M=floor(C/2)`. All `M` rows `r^2-2m` must be composite.
For the least factor `r-h` write the cofactor as `r+h+d`. We then have
`2m = h^2 + d(h-r)`. A rough row has least factor larger than `M`.
For the stronger square conjecture use `C=C(r^2)` throughout. A proof
at `C=C(q)` would suffice for the square case of the general bound.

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

## Verification

Run the following from the repository root. The first command checks the
residues and local example using the standard library. The second checks
the two copies of the argument, runs the arithmetic checks and calls the
finite square sweep with root limit 300. The sweep needs SymPy and gmpy2.

```sh
python3 docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_18.py
python3 docs/proof-enhancements/psp-closure/scripts/verify_s1_lemma.py
```

A successful run verifies the recorded controls. The general square theorem
remains open. To edit the shared explanation, update [the source](s1-sublemma-4c2.md)
and run [the sync script](scripts/sync_s1_sublemma.py). Exit code 2 reports
a write. Run it again to check that no further changes are needed.
