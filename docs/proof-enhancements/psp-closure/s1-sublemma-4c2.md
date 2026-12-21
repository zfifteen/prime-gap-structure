Proof status: non-authoritative research note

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
