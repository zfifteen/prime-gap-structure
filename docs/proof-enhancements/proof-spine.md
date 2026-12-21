# Proof dependencies

Proof status: non-authoritative research note

[PROOF.md](../../PROOF.md) gives the statements and proofs.

| Result | Inputs | Status |
| --- | --- | --- |
| [Successor](../../PROOF.md#the-algorithm) | Two-divisor characterization and existence of a larger prime | Proved |
| [Later comparison](../../PROOF.md#later-integers) | Minimum divisor count and increasing logarithm | Proved |
| [Earlier comparison](../../PROOF.md#earlier-integers) | All earlier counts strictly larger, Bertrand, divisor-pair average, strict convexity | Proved |
| [Interval maximizer](../../PROOF.md#interior-maximizer-theorem) | Both comparisons | Proved without a finite base |
| No later smaller count | Definition of the minimum, plus the maximizer theorem if selected by score | Proved |
| [Remainder zeros](../../PROOF.md#modular-zero-lemma-on-remainder-vector-m_v1) | Divisibility on the specified moduli | Proved |
| [Small and residual checks](../../PROOF.md#finite-bounded-compression-condition) | Enumerations with explicit limits | Finite |
| [Universal fixed 128 window](../../PROOF.md#a-counterexample-to-the-fixed-window) | Arithmetic certificate for position 134 | Refuted |
| [Prime-Square Proximity](psp-closure/README.md) | Missing square-tail estimate at `C(r^2)` | Open |
| [Universal bounded compression](../../PROOF.md#witness-placement) | Position at `C(q)` for minima 3, 4 and at least 5 | Open |

The analytic comparison strengthens the [December 18 argument](psp-closure/adversarial-audit-2026-12-18.md).
Omitting the trivial divisors, keeping the term for 2 separate, and using
`4(m-1) <= m^2` remove its small remaining range. The previous threshold
comparisons are supplementary. The placement conjectures are independent
obligations and supply no premise to the score proof.
