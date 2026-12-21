# Dynamic Cutoff Completion Audit

## Objective

Prove or falsify the Dynamic Cutoff for bounded GWR/DNI prime walks:

```text
For every consecutive prime gap with nonempty interior, the GWR-selected witness w satisfies
w - p <= C(q) = max(64, ceil(0.5 * log(q)^2)).
```

## Status

Universal bounded compression and Prime-Square Proximity remain open.
[PROOF.md](../../../PROOF.md#witness-placement) separates the maximizer
theorem from the proposed bounds on the winner's position. The
[counterexample at position 134](../../../PROOF.md#a-counterexample-to-the-fixed-window)
rules out a universal `K=128` for minimum 4 and satisfies `C(q)=1589`.

## Success Criteria

| Requirement | Evidence | Status |
|---|---|---|
| Prove the cutoff for every gap | [Three branches](prefix_attainment_theorem_target.md) | open |
| Falsify the cutoff law with a first explicit counterexample | No counterexample in repo through tested regimes | `no counterexample found` |
| Preserve an executable falsifier | `bounded_compression_falsification_runner.py` exists with tests | `done` |
| Preserve measured finite surfaces | `1e6` and `1e7` findings exist | `done` (audit corroboration) |
| Test the nonsquare branch | No-square fallback tested through `q <= 10,000,000` | finite |
| Identify invalidated reduction | Literal prior-square Lemma A fails at `q = 113` | `done` |
| Close square branch | [Revised reduction](square_branch_reduction.md) | open |

## Boundary

The proposed bound concerns `w - p`. It leaves the length of the suffix
after `w` uncontrolled. A proof or a counterexample to the growing
cutoff would settle a different question from the fixed-window test.
