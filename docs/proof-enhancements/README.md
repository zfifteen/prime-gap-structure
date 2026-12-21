# Proofs and reproducible checks

Proof status: non-authoritative research note

[PROOF.md](../../PROOF.md) controls theorem status. The [dependency map](proof-spine.md)
and [Lean assumptions](lean-readiness.md) separate the analytic results from
the checks below. The [square audit](psp-closure/README.md) records why
the position bounds remain open.

## Reproduce the fixed-window counterexample

From the repository root, run

```sh
python3 -I -S -O docs/proof-enhancements/scripts/verify_k128.py
```

All certificate checks use integers and remain active with assertions
disabled. The program verifies the primality certificates for both boundary
primes and both factors of the winner, the absence of squares, and divisors
at each of the other 174 interior positions. The first four-divisor position
is 134. The proposed growing cutoff at this gap is 1589.

## Replay the finite tables

```sh
python3 docs/proof-enhancements/scripts/verify_k128.py --base --residual
```

The base check counts divisors in pairs. The residual check needs SymPy.
It enumerates all possible exponent patterns, finds the containing gap for
each candidate and evaluates every interior divisor count. See the
[reported totals](../../PROOF.md#finite-bounded-compression-condition).

## Origin and scope of 128

The historical admissibility document [sets the window](https://github.com/zfifteen/prime-gap-structure/blob/48e24f54d20d9af33358d1ef9c05ad7446a3a4cb/gwr/findings/prime_gap_admissibility_theorem.md#L48),
[assumes early arrival](https://github.com/zfifteen/prime-gap-structure/blob/48e24f54d20d9af33358d1ef9c05ad7446a3a4cb/gwr/findings/prime_gap_admissibility_theorem.md#L131)
and [reports finite observations](https://github.com/zfifteen/prime-gap-structure/blob/48e24f54d20d9af33358d1ef9c05ad7446a3a4cb/gwr/findings/prime_gap_admissibility_theorem.md#L169).
The conditional comparison survives. The universal arrival claim is false.
A bound on position also differs from a statement that an early candidate
beats later candidates when it is present.

## Earlier comparison scan

To replay the first historical row with the project's Python dependencies,
run the following from the repository root.

```sh
python3 research/02-gwr-dni/scripts/proof/asymptotic_bridge_load_scan.py --lo 2 --hi 20000001 --output research/02-gwr-dni/output/gwr_proof/asymptotic_bridge_load_scan_2e7.json
python3 research/02-gwr-dni/scripts/proof/proof_bridge_certificate.py
```

The scan compares 3,349,874 earlier integers in 1,163,198 gaps of length
at least 4. It reports zero failures and maximum `B` about 0.056642
at `k=8, w=9`. The [test fixture](../../research/02-gwr-dni/tests/proof/fixtures/bridge_2e7_summary.json)
contains the relevant summary fields from this replay.

The second command reports `5,571,362,243,795` as the upper end of its
Dusart estimate. That number comes from a calculated envelope. The scan
does not enumerate every earlier integer up to that point. The
[interval argument](../../PROOF.md#earlier-integers) bypasses the envelope.

## Historical certificate integrity

The [emitter](scripts/emit_certificates.py) uses stored totals. Running it
overwrites files, so use the [tests](tests/test_emit_certificates.py) to
exercise emission in a temporary directory. Replaying the calculations
above requires no changes to the pinned files.

Three of the four committed payloads reproduce their recorded hashes under
`finalize_certificate`. The [residual metadata](certificates/residual_k128_v1.json)
and [Lean identifier](../../lean-4/PGS/FiniteBases.lean#L72) record
`ed3afeadc81475850a64331d1f008c8ac8af8afe084659f4b37f5a56f77e1e29`.
Canonicalizing its current JSON body without `artifact_hash` gives
`b77b480fb2f4765dd5c3171f503bdb98b570f18bb6d0b90eca35b2882174bc8f`.
The original metadata is retained for provenance. Use the independent
`--residual` enumeration to check the finite mathematical claim.

See the [certificate format](certificate-schema.md), [earlier goals](goals.md)
and [original audit list](shortcomings.md).
