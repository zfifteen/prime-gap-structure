# PGS research change log

This is the running record of the daily adversarial research routine. Each dated entry explains what we tried, what survived, what did not, and where to go next. The detailed notes and reproducible checks are linked so that the next session can pick up without repeating settled work. PROOF.md and the status ledgers remain the canonical project references. New research findings do not change their status without the project's approval process.

## December 18, 2026

Today we went back to the foundations rather than building on an unexamined assumption. We worked from [the pinned repository snapshot](https://github.com/zfifteen/prime-gap-structure/commit/de69d812f1ebac9f36b137f0ccd9189ebee61aeb).

The most encouraging result is a simpler way of closing the Gap Winner Rule. We reconstructed the earlier-side inequality and reduced the finite remainder to left boundary primes below 729, instead of the historical cutoff near five billion. A standard-library Python audit checked 128 nonempty gaps and all 474 competing positions exactly. It also checked 283 earlier competitors for a stronger result: the same winner rule works in every contiguous subinterval consisting only of composites. That gives us a useful route toward an exact representation of winner locations, although it does not yet recover unknown endpoints. Independent internal reviewers checked the argument.

We also found that the square proximity argument needs attention earlier than we thought. It is not just the sign of the displacement term in Sub-lemma 4c.2b. Small primes necessarily occupy repeated rows, and a fixed modular count shows the proposed absorption cap in 4c.1 runs in the opposite direction under full activation. The familiar 83-squared fixture illustrates the local algebraic problem, but its actual prime gap is too short to be a counterexample to the full theorem. We recovered a stronger near-root inequality by using parity. We did not find a corrected proof of the global proximity cap.

The Lean source makes several analytic closure assumptions explicit. We left the canonical theorem statements and status ledger unchanged. No fresh Lean build or program-scale run was performed. The short exact tests are proof-support checks, not production validation.

Next time, formalize the smaller Gap Winner Rule closure, then look for a real global constraint on the first interior prime square at the growing cutoff. We should not repeat the disproved local one-prime/one-row argument.

[Read the detailed research note](../../../docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-18.md) and [run the exact audit script](../../../docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_18.py).

After inspecting the published preview, we made a formatting-only correction to keep inequality signs and multiplication visible and added a direct link to the script. The mathematical conclusions and test inputs are unchanged.
