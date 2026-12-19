# GWR And DNI

## Object

Gap Winner Rule (GWR), Divisor Normalization Identity (DNI),
divisor-count structure, chamber mechanics, and recursive next-prime walk
surfaces.

Primary homes remain:

- `docs/core/LEFTMOST_MINIMUM_DIVISOR_RULE.md`
- `docs/core/DIVISOR_NORMALIZATION_IDENTITY.md`
- `docs/core/RECURSIVE_PRIME_WALK.md`
- `research/02-gwr-dni/output/gwr_proof/`
- `research/02-gwr-dni/output/gwr_dni_recursive_gap_scaling_2_to_18/`
- `research/02-gwr-dni/docs/`

## Invariant Or Rule

GWR selects the leftmost interior integer with minimum divisor count in a
prime-gap interior. DNI supplies the fixed score:

```text
Z(n) = n^(1 - d(n)/2)
```

Every prime has `Z = 1`, and composites fall below that value.

## Proof Status

[PROOF.md](../../PROOF.md) proves the direct deterministic next-prime theorem
and the prime-gap maximizer theorem. The latter extends to any nonempty
finite interval of consecutive composites with no finite base. Universal
bounded compression and Prime-Square Proximity remain open.

## Measured Evidence

Primary measured surfaces:

- `research/02-gwr-dni/output/gwr_proof/`
- `research/02-gwr-dni/output/gwr_dni_recursive_gap_scaling_2_to_18/`
- `research/02-gwr-dni/docs/gwr_dni_exact_recursive_prime_walk_note.md`
- `research/02-gwr-dni/docs/gwr_interval_presieve_rollout/index.html`

The recursive scaling summary records exact hit rate `1.0`, `0` skipped gaps,
and sampled powers `10^2` through `10^18`.

## Audit Status

Focused validation passed after the chapter map was finalized:

```text
python3 -m pytest research/01-generator/tests/test_simple_pgs_generator.py research/02-gwr-dni/tests/test_gwr_dni_recursive_walk.py
36 passed in 1.02s
```

## Invalidated Rules

No GWR or DNI theorem was invalidated by this reorganization. Bounded cutoff
invalidations are routed to `research/04-bounded-compression/`.

## Unresolved State

No unresolved theorem state is introduced here. Open bounded-compression,
state-budget, and cryptology questions remain in their own chapters.

## Reproduce

Run the recursive walk validation:

```text
python3 -m pytest research/02-gwr-dni/tests/test_gwr_dni_recursive_walk.py
```

## Provenance

Created as a skeleton in Phase 1. Finalized as a mapped GWR/DNI chapter in
Phase 3 of the repository reorganization.
