# What the Lean audit establishes

Proof status: non-authoritative research note

The [July milestone record](../../lean-4/LEAN_PROGRAM_DONE.md) concerns a
specific build. Compare the actual hypotheses with [PROOF.md](../../PROOF.md).

| Lean source | What is checked | What remains |
| --- | --- | --- |
| [GWR.lean](../../lean-4/PGS/GWR.lean) | Ordered comparison and `leftmost_min_tau_maximizer` assuming `EarlierSideClosed` | Formalize the new [interval proof](../../PROOF.md#earlier-integers) |
| [ChamberReset.lean](../../lean-4/PGS/ChamberReset.lean) | `near_root_exclusion_bound` gives `h^2+h >= r+2m` under hypotheses | This inequality allows `r=83, h=12, m=1` |
| [BoundedCompression.lean](../../lean-4/PGS/BoundedCompression.lean) | `prime_square_proximity_theorem` assumes `SquareBranchCapacityContra` | Rule out the alleged violating case at `C(r^2)` |
| [BoundedCompression.lean](../../lean-4/PGS/BoundedCompression.lean) | `universal_bounded_compression` takes finite data and `AnalyticUBCClosure` for large `q` | Establish the tail at `C(q)` for all three cases |
| [FiniteBases.lean](../../lean-4/PGS/FiniteBases.lean) | Bundles assumptions, including opaque `ResidualK128Holds` | No replay of finite arithmetic in Lean |

The square premise has the form “a violation implies false.” The analytic
tail premise already states the desired bound in its range. Absence of
`sorry` leaves these explicit inputs intact. See the
[axiom inventory](../../lean-4/SORRY_AXIOM_INVENTORY.md) and the
[metadata discrepancy](README.md#historical-certificate-integrity).
