# Current Headline Results

- **The single live proof reference is [../PROOF.md](../PROOF.md).** It is the
  definitive status source for the direct deterministic next-prime theorem, the
  prime-gap maximizer theorem, and universal bounded compression.
- **The direct deterministic next-prime theorem is universal under its stated
  hypotheses.** Given a known prime `p`, exact divisor counts determine the next
  prime `q`.
- **The prime-gap maximizer theorem is universal under its stated hypotheses.**
  In every prime gap with a nonempty interior, the log-score maximizer is the
  first interior integer with the smallest divisor count.
  This holds for any nonempty finite interval of consecutive composites.
  The [strict earlier margin](../PROOF.md#earlier-integers) gives `B(k,w) < 1` without a finite base.
- **Universal bounded compression and Prime-Square Proximity remain open.**
  The [square counting argument](../PROOF.md#why-the-square-counting-argument-remains-open)
  does not establish the required exclusion. The proposed bound concerns
  `w - p`. The raw length `q - p` is a separate question.
- **The universal K=128 extension is false.** The first four-divisor integer
  can occur at position [134](../PROOF.md#a-counterexample-to-the-fixed-window)
  with no square in the gap. The [three finite residual checks](../PROOF.md#residual-k128-first-d4-branch-elimination-lemma)
  still hold over their specified ranges.
- **The exact DNI/GWR next-prime oracle remains exact by construction.** Given
  a known prime `p`, the unbounded walker recovers the next prime from the
  ordered divisor structure of the next-gap interior. See
  [../research/02-gwr-dni/docs/gwr_dni_exact_recursive_prime_walk_note.md](../research/02-gwr-dni/docs/gwr_dni_exact_recursive_prime_walk_note.md).
- **The recursive walk surface remains exact on the committed tested ladder.**
  The DNI transition rule is exact on `743,075 / 743,075` rows from the
  combined `10^6 + 10^7` next-gap surface, and the recursive walk records
  `664,578 / 664,578` exact consecutive next-prime recoveries from prime `11`
  through prime `10,000,121` with `0` skipped gaps.
- **Square-branch falsification surfaces remain clean through tested regimes**
  (audit corroboration, not proof boundary): e.g. prime roots `300M to 400M`,
  `5,084,001` tested, no counterexample, max utilization `0.70`.
- **The semiprime branch clears its first full `127`-bit official gate.** The
  centered `PGS` audit on the committed `12`-case surface passes at rung `2`,
  with `1.0` top-1 routed-window recall, `1.0` top-4 routed-window recall,
  `0.75` exact recovery recall, and the archived exact `127`-bit case recovered
  on the official path. See
  [../research/06-cryptology-rsa/docs/semiprime_branch/pgs_127_official_gate_breakthrough.md](../research/06-cryptology-rsa/docs/semiprime_branch/pgs_127_official_gate_breakthrough.md).
- **The old fixed cutoff theorem is false and stays archived as false.** The
  fixed map `{2:44, 4:60, 6:60}` fails at `q = 24,098,209`.
- **The bounded walker tests a conjecture.** The [compare scan](../research/04-bounded-compression/scripts/gwr_dni_cutoff_counterexample_scan.py)
  checks `C(q) = max(64, ceil(log(q)^2/2))` on finite ranges.
- **Deterministic prefilter performance remains the practical payoff.** The
  current production Python path rejects about `91%` of tested odd candidates
  before Miller-Rabin and produced `2.09x` and `2.82x` end-to-end deterministic
  RSA key-generation speedups on the curated `2048`-bit and `4096`-bit corpora.
  See [research/06-cryptology-rsa/legacy-prefilter/docs/benchmarks.md](../research/06-cryptology-rsa/legacy-prefilter/docs/benchmarks.md).
- **RSA moduli do expose deterministic endpoint structure on the measured RSA
  v2/v3 surface.** The resolved `40`-bit rung is emitted by reciprocal
  deadline-signature correction as endpoint class `(1048559, 1048589)`. The
  `50`-bit rung is resolved under V3 carrier reciprocal closure as endpoint
  class `(32047633, 32059651)` (`N//L == U`, `N//U == L`, remainder `6170868`,
  `delta_c = 30 ≤ boundD = 45`, deadline=tail signatures match, historical
  false class blocked). Status: measured-on-regime-only / hypothesis. Not a
  theorem. Not a factorization claim. First-tail window fixed at `[-12, 6]`.
  See [research/06-cryptology-rsa/docs/endpoint_structure_law.md](../research/06-cryptology-rsa/docs/endpoint_structure_law.md).
