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

## December 19, 2026

Today we picked up from [the revised source snapshot](https://github.com/zfifteen/prime-gap-structure/commit/717112d2de1c4746428b48f48563bcc2b280f2b7). The intervening commit removed the finite-base requirement from the Gap Winner Rule, explicitly reopened the two witness-position bounds, and certified the fixed-window counterexample at position 134. We independently replayed the arithmetic certificate and all three finite residual checks. We did not edit the canonical proof.

We made two substantial deductions. First, using a published theorem of Matomäki, we showed that the proposed growing compression cutoff can fail in at most an order of X/log(X)^3 prime gaps starting below X. This is a mathematical density result, not a proof that there are no exceptions. Second, using Heath-Brown's large-gap estimate and fixed-modulus prime distribution, we showed that almost every prime square is the unique square in its gap, and almost every such square has no prime within any prescribed fixed distance on either side. The square-winning branch is itself vanishingly rare among all prime gaps. These two facts explain why high aggregate coverage cannot settle the square branch.

The fixed-window obstruction now extends beyond the earlier r=83 local example. For every fixed M, there are infinitely many actual first-square winners with all M odd rows activated and a rough first row. The exact small control r=4909 has a square offset of 72, so all 32 fixed rows are activated. It still satisfies the growing cutoff. The missing condition is a quantitative argument at M growing with r, not another count of fixed local placements.

We also sharpened the GWR score margin and proved an exact divisor-count descent for a truncated interval under unitary division. The descent does not preserve full prime-gap endpoints; a small exact counterexample shows why. No global PSP proof or endpoint-recovery algorithm survived. No Lean build or program-scale 10^18 run occurred.

Next time, formalize the new GWR analytic proof, then attack the exceptional prefixes rather than the density-one bulk. Use dedicated square-root strata for PSP, and investigate which endpoint state is lost in the exact truncated descent.

[Read today's detailed research note](../../../docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-19.md) and [run the exact audit](../../../docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_19.py).

## December 20, 2026

We continued from [yesterday's source snapshot](https://github.com/zfifteen/prime-gap-structure/commit/eb884bcc184aa8d362f644b4c1dc6e6a03be2482). The main proof and status ledger have not changed.

Today we found a stronger reason not to rely on the old local prime-square argument. Using published uniform sieve estimates and a lower bound for prime roots in residue classes, we proved that infinitely many genuine first-square winners have no prime within a growing almost-logarithmic window on either side. At the same time, the nearest odd row below the square can have its least prime factor above the actual growing PGS threshold, and of order log-squared in the root. That is much stronger than a fixed roughness control. An independent CRT construction also produces genuine square winners with both distances exceeding a fixed positive multiple of the logarithm. Neither construction reaches the proposed log-squared activation window.

We used a different approach for nonsquare gaps, counting where small divisor counts can first appear rather than trying to derive a universal arrival bound from the score theorem. The resulting proof gives infinitely many genuine gaps with minimum divisor count between four and eight whose winner offsets grow without bound. The first unsupported step would be selecting divisor count four specifically, or extending the proof to the log-squared cutoff. The density-one upper bound from yesterday remains consistent with these lower bounds.

The GWR formalization also became simpler. We replaced strict convexity by a two-point logarithm inequality and expressed the divisor average as an injective finite count. A Lean reviewer identified the actual Mathlib interfaces, but no Lean build was available. We replayed the K128 certificate and checked a new exact square-gap fixture above 10^18 with offset 72, a dynamically rough first row, and no cutoff violation. These are local proof-support checks, not a production validation run.

Next time, attack the full growing square prefix at its actual endpoint, and compile the divisor-incidence bridge for GWR. A stronger Rankin-scale first-square construction is worth separately reviewing, but we did not promote a repaired argument today. No canonical theorem status, generator, or cryptographic claim changed.

[Read today's detailed research note](../../../docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-20.md) and [run the exact audit](../../../docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_20.py).


## December 21, 2026

Today we moved from individual prime-square rows to the arithmetic information carried by an entire block. We worked from [yesterday's source commit](https://github.com/zfifteen/prime-gap-structure/commit/461e0e97be7a1501c37d064aa24ee0d346673714). The [detailed note](../../../docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-21.md) includes the proof chains and precise limits, and the [single-file audit](../../../docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_21.py) replays the exact controls.

The most useful result is a rank bound. Assign every prime factor to a row where its valuation is largest; the product of its contributions to all other rows divides a factorial. A column-stochastic ownership matrix then shows that a log-squared square block has almost full rational-linear rank. This transfers to the DNI excess field when every row is genuinely composite. It does not forbid a compact algorithmic description or a nonlinear representation. Independently, the corrected near-root capacity lemma bounds the number of nonsymmetric rows with displacement confined to a chosen range. We cannot yet bound that range tightly enough to prove Prime-Square Proximity.

We also strengthened yesterday's single rough row to a positive-proportion family of genuine square winners with a growing collection of nonsymmetric rough rows inside the gap. An independent comparison showed that every feasible small-prime incidence mask can occur in a genuine square-winning gap at a smaller logarithmic scale. Merging prime labels loses exponentially many distinct masks even though it leaves a compact Boolean coverage vector. This is a loss of labeled incidence, not a proof about endpoint ambiguity.

Four independent agents reconstructed and cross-reviewed these arguments, including the uniformity, exact algebra, and representation assumptions. The Python checks replayed the old K128 certificate, the certified square gap above 10^18, the rank and capacity identities, and small CRT catalogs. Lean compilation and full generator regressions were not available. We changed no canonical proof or status. The log-squared activation step remains the exact missing inference; next we need a global mechanism distinguishing a rough prime row from a rough composite with a proper private factor in the full activated block, not another local capacity bound.


## December 22, 2026

Today we worked from [the current source commit](https://github.com/zfifteen/prime-gap-structure/commit/4e9f46ab64f04597bc447bb1f339ceebbbf07e3e) and picked up yesterday's question about what information a square block really carries. We found a precise and useful distinction. The exact DNI excess is unique to each composite integer. If we independently receive that excess to a controlled accuracy and know a narrow numerical interval containing the integer, we can recover both the integer and its divisor count in polynomial bit time. But the result does not give us a way to obtain the excess in the first place. All primes still share the zero value.

We also showed that a small collection of supplied labeled divisors can determine a bounded square root exactly. Four labels in our existing high-root square-gap fixture suffice. This does not determine the prime endpoints or the rest of the divisor field. We found two actual square-winning gaps with identical first six consecutive backward divisor counts and the same small-prime masks for 3, 5 and 7, yet different distances to both endpoints. The shortened state is therefore not enough on its own. The intervening right-pin falsification was also replayed exactly; its right clearance is 34 rather than the proposed 32.

A separate algebraic line strengthened yesterday's rank result. Any multiplicative relation among the backward odd rows must use many distinct indices, regardless of the size of its coefficients. An independent square-root expansion gives an explicit exclusion of small square-class relations and a separate binary-linear rank bound. We checked the hypotheses and tried existing relation counterexamples, not just favorable examples. The numerical block, the genuinely activated part of it, and the full dynamic violation hypothesis are still separate objects.

Three parallel research agents independently derived and cross-reviewed the surviving proof chains, including a clean-room reconstruction of the narrow-window decoder and square-product exclusion. The new exact Python controls and prior local audit scripts passed. No new Lean build or full generator validation was performed. PSP and universal bounded compression remain open; no canonical theorem status was changed. Next time we should attack the actual missing information: distinguishing a proper private factor from the entire prime row without having to supply the factor or divisor count first. If that fails, formalize the sparse relation lemma and GWR bridge rather than claiming a new placement theorem.

[Read today's detailed research note](../../../docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-22.md) and [run the exact audit](../../../docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_22.py).

## December 23, 2026

We returned to the question of what a divisor-count coordinate actually tells us, using [the pinned source commit](https://github.com/zfifteen/prime-gap-structure/commit/2cb4ff0a86d4a205033e683db3f68142c8b9463e). The main proof and Lean assembly have not changed.

Today's strongest constructive result is that the complete unlabeled factor-exponent pattern can be recovered from a small number of supplied powered divisor-count readings. A constant-accuracy DNI excess reading at a known integer is already enough to recover its exact divisor count. One powered reading recovers total multiplicity; a sparse linear system or a deterministic cover using bounded coefficients recovers the full exponent pattern. We proved a tight worst-case size bound for the standalone pattern and built an exact ranking and unranking method. These are extraction and compression theorems about supplied information. We have not found a fast PGS-native way of obtaining those readings from a bare integer.

The square branch gave us a new exact aggregate inequality. If a rough block has too few distinct labels and too few possible odd prime-power singleton rows, then it must contain a prime. That identifies a precise missing global inequality for the growing square cutoff. We also found two actual numerical blocks at their dynamic cutoff with identical aggregate profiles and bit budgets but different prime counts and preceding prime offsets. Another short pair shares the same small-prime support mask and aggregate profile, although only one block has a prime. This tells us exactly why the shortened information cannot substitute for positional state.

We checked the real-field Matveev estimate in the published source and proved a global finite-precision separation of the composite DNI values. It requires enormous explicit precision and does not supply an efficient inverse. The independent reviewers reconstructed the central counting, sparse linear feasibility and profile-compression proofs; the new exact audit and previous local controls passed. No Lean build, LP solver run or full production validation was performed. Neither placement conjecture is closed.

The next step is to seek a native invariant that controls the private-label deficit at the fully activated dynamic square prefix, rather than claiming that an aggregate profile determines the chamber. A second concrete target is to distinguish the entropy of the single divisor count from that of the full exponent profile.

[Read today's detailed research note](../../../docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-23.md) and [run the exact audit](../../../docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_23.py).

## December 24, 2026

Today we picked up the full square block from [yesterday's source commit](https://github.com/zfifteen/prime-gap-structure/commit/8dfeb881ca872717eaafbecb10d263f65c2f4e59). Instead of trying to rule out a composite one row at a time, we counted how many prime-power components fall above the square root. The new exact inequality forces more prime rows than yesterday's inequality in several local controls. We also reduced the exceptional singleton penalty via exact integer roots and a density estimate. None of this yet forces a prime in every fully activated growing prefix.

The strongest warning is a new pair of numerical square blocks at roots 16453 and 16631. They have the same dynamic cutoff, aggregate exponent pattern, component counts above the square root and total bit budget, but their preceding primes are at offsets 50 and 30. The extra magnitude information improves a bound without determining the endpoint. Neither offset violates the placement conjecture.

We then found a constructive way to keep the row indices in a weighted aggregate. With supplied exact divisor-count readings we can recover the whole ordered divisor field, even when small prime labels are shared. A one-reading construction also works for a bounded number of supplied exponent values. The cost of forming the weighted integer is part of the contract, not free. Separately we located the classical 1952 divisor-count entropy theorem and constructed a bounded-coefficient rank codec that can match the leading counting constant. The scalar count loses nearly all unlabeled profile entropy under the explicit uniform-profile model. This is a finite information distinction, not a cryptographic hardness result.

Three independent branches reconstructed the key arguments and challenged the activation, algebra, representation and control assumptions. Exact local tests, the preceding audit and K128 certificate were replayed. No Lean build, full generator regime or native powered divisor evaluator was available. No canonical proof or status was changed. Next time, work on a native constraint for the joint square-block deficit, or a genuinely cheap evaluator for a position-preserving coordinate. Do not confuse the coordinate's exact decoding with the cost of obtaining it.

[Read today's detailed research note](../../../docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-24.md) and [run the exact bounded audit](../../../docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_24.py).


## December 25, 2026

Today we started from [yesterday's committed research](https://github.com/zfifteen/prime-gap-structure/commit/555bce24c01a5592ee5413d70a2f181693659ce6) and returned to the square branch. The wrong-sign exclusion is still invalid, but reversing the divisor-pair identity gave us something stronger than a local numerical pattern. We proved a forbidden band around the square root on the full growing numerical block for almost every prime root. Symmetric pairs need separate treatment, and a named classical upper-sieve bound rules out the least-prime symmetric exception on a density-one set. This is not the uniform result we need for Prime-Square Proximity. The exceptional roots and the possibility of covering all activated rows using distant factors remain the real obstruction.

We also improved the aggregate prime-count bound by matching coarse component magnitudes. A reviewer pointed out that supplying full bit lengths would give away the singleton count, so we deliberately clipped the highest bucket. In the dynamic root-15061 control, the old inequality forces nine primes and the new one forces ten, even though the top bucket contains eleven components. The true count is ten. A separate exact result identifies prime rows using only a supplied restricted prime-label size count, with position recovered by binary queries or weighted tags. We still do not have a cheap native evaluator for that information.

Finally, the full positional tag can be made smaller, and a symbolic powered divisor-count oracle is polynomial-time Turing-equivalent to the ordinary explicit divisor-count oracle. The huge symbolic exponent does not confer a new complexity class or a free computational shortcut. Three independent branches checked the proof chains and attacked the activation, algebra, control and representation assumptions. The new exact comparison audit and the Dec20, Dec24 and K128 regressions ran locally. Lean, a native evaluator and full production validation were not run. No canonical proof or status change was made.

Next time, focus on the joint occupancy of the far-from-root rough components under the full activation gate, using the coarse magnitude constraints rather than a false near-root exclusion. In parallel the narrow computational question is how to acquire the restricted size-bucket count without already supplying the underlying divisor information.

[Read today's detailed research note](../../../docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-25.md) and [run the exact bounded audit](../../../docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_25.py).

## December 26, 2026

We started from [yesterday's committed research](https://github.com/zfifteen/prime-gap-structure/commit/ca63e98384cfeb820158845f76efa895a7e2ce5c) and asked a measurement question instead of a derivation question: where does the near root empty region actually begin?

The most useful result came from a cross model audit rather than from new machinery. From the exact divisor pair identity, any nonsymmetric pair with the cofactor adjustment at least 1 and the offset at most half the root satisfies an unconditional floor of the square root of half the root. No density hypothesis, no character sum, no prime number theorem. That floor is the stronger of the two available statements everywhere below roots near eight million, which means the December 25 band is testable only above that crossover and contributes nothing below it. Every earlier numerical check we ran on the band, including the roots in yesterday's note, sat below the crossover and was therefore measuring the elementary floor.

Above the crossover the band holds up well. On sixty prime roots across the decades ten million through ten billion, fifty eight give a ratio above one against the cutoff, and the two that fall to 0.83 are both inside the allowances of a statement that carries an unspecified constant and permits a density zero exceptional set. Fitting the shape matters more than the count: the scale of the empty region tracks the cutoff with an exponent between 2.5 and 3.0 and a constant near 29, flat across four decades, where exponents 2.0 and 4.0 drift more than twenty percent in opposite directions. A bound that discarded the structure would drift against the data. This one does not, so the December 25 derivation is reaching the mechanism rather than bounding a shadow of it. The exponent, the constant and every root outside the sampled decades stay open.

Two corrections went onto the record. The Chan and Letendre results on divisors near a square root are withdrawn as the comparison baseline, because their window sits at the fourth root scale, strictly inside the band, and the section two floor clears that window unconditionally for this family in any case. Ford's interval divisor theorem is a closer regime but counts all integers up to a bound, while these rows form a density zero polynomial family indexed by a prime root, so the transfer needs separate work. The baseline for Lemma A is the first moment congruence count that Lemma A already is.

One audit item opened against our own December 24 note. The roots 16453 and 16631 reproduce their offsets of 50 and 30 at a shared cutoff of 189, but the claimed match on aggregate exponent pattern and component counts above the root did not reproduce under the natural reading: we measured 282 against 296 and 72 against 65. Either the note uses other definitions or the claim is narrower than its wording. The collision is the strongest argument on record that aggregate data cannot fix the endpoint, so this is unresolved and it is the first task for next session.

The K128 certificate was replayed and also re-checked with an independent primality method across all 175 interior positions. The first four-divisor offset of 134 stands. No Lean build, generator regime, or full enumeration ran. No canonical proof or status changed.

Next time, pin the December 24 invariant definitions, then sharpen the band exponent toward a stated value with error bars using more roots per decade and decades past ten billion, and check whether popular offsets concentrate the low tail.

[Read today's detailed research note](../../../docs/proof-enhancements/psp-closure/adversarial-audit-2026-12-26.md) and [run the exact measurement](../../../docs/proof-enhancements/psp-closure/scripts/pgs_adversarial_audit_2026_12_26.py).

### December 26 follow-up on the disputed square blocks

We replayed the December 24 script and got the original output hash. The
comparison takes 21 rows from each block of 94. Each selected row has no
prime divisor at most 94. The two scopes we tried earlier today missed
that selection. The collision stands. One block puts two units of load on
row 19, so it can hold an extra prime despite identical totals.

The 738-offset record gave us a way to test what position adds. The first
three signed sums allow 3,195 whole-number allocations on the supplied
mask. The fourth eliminates all of them. Fractional allocations survive
through the fifth reading. With additional information about how the load
is distributed, nine numbers recover all three known prime positions.

We also recovered the full list of 395 divisor counts from 137 exact sums.
Those sums took more than 18 times the original payload bits. The remaining
problem is to obtain useful bounds on a few sums without first reading
the rows. Both placement conjectures remain open.

[Read the proof and limits](../../../docs/proof-enhancements/psp-closure/square-row-moments-2026-12-26.md)
and [run the fixed comparisons](../../../docs/proof-enhancements/psp-closure/scripts/pgs_square_row_moments.py).

## December 27, 2026

We returned to the 65 rows below 424171123² from [yesterday's experiment](https://github.com/zfifteen/prime-gap-structure/commit/8959e6c5ca0e017009f95b19ee445c15ceda97e8).
The rows whose indices are multiples of three have a signed total of 2.
If every row were composite, the multiples of six could contribute at
most 2 and at least 0. Their total has remainder 3 modulo 4. That forces
a prime in the larger group.

The low bit alone left 68 possible allocations after our other checks.
The next bit ruled them all out. With more information, period 12 also
recovered all three known offsets. It undercounted in three other windows,
including both near 10^18.

We still read the weights to get the totals. Next we need to bound the
larger sum and obtain the smaller sum's residue independently. Both
placement questions stay open.

[Read the argument and controls](../../../docs/proof-enhancements/psp-closure/periodic-rows-2026-12-27.md)
and [run the replay](../../../docs/proof-enhancements/psp-closure/scripts/pgs_periodic_rows.py).
