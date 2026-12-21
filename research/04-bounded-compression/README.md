# Bounded Compression

Universal bounded compression and Prime-Square Proximity remain open.
[PROOF.md](../../PROOF.md#witness-placement) defines the proposed cutoff
`C(x) = max(64, ceil(log(x)^2/2))`. For consecutive primes `p < q` the
question is whether the first minimum-divisor integer `w` always satisfies
`w - p <= C(q)`. The [Gap Winner Rule](../../PROOF.md#interior-maximizer-theorem)
identifies the maximizer without bounding its position.

| Case | Outstanding obligation |
| --- | --- |
| First prime square `r^2` | Show `r^2 - p <= C(q)`. The proposed `C(r^2)` is stronger. |
| Minimum 4 | Bound the first product of distinct primes or prime cube. The constant 128 fails. |
| Minimum at least 5 | Bound the position of the true minimum when both previous classes are absent. |

## Checks

From the repository root, verify the gap with first four-divisor position
134 using standard Python. The optional residual scan needs SymPy.

```sh
python3 docs/proof-enhancements/scripts/verify_k128.py
python3 docs/proof-enhancements/scripts/verify_k128.py --base --residual
python3 -m pytest research/04-bounded-compression/tests/
```

The [tables](../../PROOF.md#finite-bounded-compression-condition) cover
595,339 nonempty gaps below `q = 8,886,111` and three distinct finite
candidate ranges. The counterexample lies outside them. It also differs
from the failure of the older map `{2:44, 4:60, 6:60}` at `q = 24,098,209`.

## Research records

- [Branch decomposition](docs/prefix_attainment_theorem_target.md) and [status](docs/current_completion_audit.md)
- [Square reduction](docs/square_branch_reduction.md) and [acceptance criteria](docs/square_branch_blocker_acceptance.md)
- [Measured results](docs/findings/README.md) and [comparison scanner](scripts/gwr_dni_cutoff_counterexample_scan.py)
- [December 18 audit](../../docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-18.md) of the [archived July argument](30-30-30-technical-note/TECHNICAL_NOTE.md)
